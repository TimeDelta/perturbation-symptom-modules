"""flux_sampling_perturbation_features runs one gene per task of a runtime-limited Slurm array, and the array "can be
resubmitted as-is" (slurm/flux_sampling_array.sbatch) because a task skips a file that exists. Until 28 November 2026
a task that found no baseline_samples.parquet wrote the samples and then the flux variability, and every file was
written in place: a task killed between the two writes, or during one, left a file that every later task took as
finished, and the array then failed on every resubmission until the file was deleted by hand. Here cobra and Human-GEM
are replaced by a fake model and fake sampling, so the test needs neither; the kill is a KeyboardInterrupt raised at
the point the wall-time limit would stop the task. A kill by signal (SIGTERM, then SIGKILL) runs no Python cleanup, so
the tests of a kill during a write also check what sits under the final name at the moment of the kill, which is what
the next task finds whatever the killed task would have cleaned up."""
import io
from pathlib import Path

import pandas as pd
import pytest

import mechanistic_pathway_learning.graph.human_gem_corrections as human_gem_corrections
import mechanistic_pathway_learning.perturbation.flux_sampling_perturbation_features as flux_features

GENE_IDS = ["G1", "G2"]
REACTION_IDS = ["R1", "R2", "R3"]


class FakeGene:
    def __init__(self, gene_id: str, model: "FakeModel") -> None:
        self.id, self.model = gene_id, model

    def knock_out(self) -> None:
        self.model.knocked_out_gene_ids.append(self.id)


class FakeGeneList(list):
    def get_by_id(self, gene_id: str) -> FakeGene:
        return next(gene for gene in self if gene.id == gene_id)


class FakeModel:
    """The parts of a cobra model the module uses: its genes, a knock-out, and the context that undoes it."""

    def __init__(self) -> None:
        self.knocked_out_gene_ids: list[str] = []
        self.genes = FakeGeneList(FakeGene(gene_id, self) for gene_id in GENE_IDS)

    def __enter__(self) -> "FakeModel":
        return self

    def __exit__(self, *exception) -> None:
        self.knocked_out_gene_ids.clear()


def fake_samples(model, num_samples, processes, random_seed) -> pd.DataFrame:
    """Deterministic samples, shifted by the number of genes knocked out, so a recomputed baseline equals the first."""
    shift = float(len(model.knocked_out_gene_ids))
    return pd.DataFrame({reaction_id: [index + shift + sample for sample in range(num_samples)]
                         for index, reaction_id in enumerate(REACTION_IDS)})


def fake_flux_variability(model) -> pd.DataFrame:
    shift = float(len(model.knocked_out_gene_ids))
    return pd.DataFrame({"minimum": [-1.0, -2.0, -3.0], "maximum": [1.0, 2.0 - shift, 3.0]}, index=REACTION_IDS)


@pytest.fixture
def fake_cobra(monkeypatch) -> None:
    monkeypatch.setattr(human_gem_corrections, "read_human_gem_cobra_model", lambda model_path: FakeModel())
    monkeypatch.setattr(flux_features, "sample_fluxes", fake_samples)
    monkeypatch.setattr(flux_features, "flux_variability", fake_flux_variability)


def run_task(output_directory, gene_index: int):
    return flux_features.run_for_gene_index(model_path=None, output_directory=output_directory, gene_index=gene_index,
                                            num_samples=4, processes=1, random_seed=0)


def output_of_an_uninterrupted_task(tmp_path, gene_index: int) -> pd.DataFrame:
    return pd.read_parquet(run_task(tmp_path / "uninterrupted", gene_index))


def test_a_task_killed_between_the_baseline_samples_and_the_flux_variability_is_recovered_by_the_next(fake_cobra, monkeypatch,
                                                                                                         tmp_path) -> None:
    output_directory = tmp_path / "interrupted"

    def killed_during_the_flux_variability(model):
        raise KeyboardInterrupt("the wall-time limit, after the baseline samples were computed")

    monkeypatch.setattr(flux_features, "flux_variability", killed_during_the_flux_variability)
    with pytest.raises(KeyboardInterrupt):
        run_task(output_directory, gene_index=0)
    monkeypatch.setattr(flux_features, "flux_variability", fake_flux_variability)
    resubmitted_output = pd.read_parquet(run_task(output_directory, gene_index=0))
    pd.testing.assert_frame_equal(resubmitted_output, output_of_an_uninterrupted_task(tmp_path, gene_index=0))
    pd.testing.assert_frame_equal(pd.read_parquet(output_directory / "baseline_fva.parquet"), fake_flux_variability(FakeModel()))


@pytest.mark.parametrize("file_name_killed_during_its_write", ["baseline_samples.parquet", "baseline_fva.parquet", "G2.parquet"])
def test_a_task_killed_while_it_writes_a_file_leaves_no_partial_file_for_the_next_to_read(fake_cobra, monkeypatch, tmp_path,
                                                                                         file_name_killed_during_its_write) -> None:
    output_directory = tmp_path / "interrupted"
    writing_parquet = pd.DataFrame.to_parquet
    final_name_held_a_file_when_killed = []

    def killed_halfway_through_one_write(frame, path, *arguments, **keyword_arguments):
        # "in" rather than "==": the file may be written under a temporary name that holds its own
        if file_name_killed_during_its_write not in Path(path).name:
            return writing_parquet(frame, path, *arguments, **keyword_arguments)
        whole_file = io.BytesIO()
        writing_parquet(frame, whole_file, *arguments, **keyword_arguments)
        with open(path, "wb") as partial_file:
            partial_file.write(whole_file.getvalue()[: len(whole_file.getvalue()) // 2])
        # a kill by signal stops the task here with no cleanup, so this is what the next task would find
        final_name_held_a_file_when_killed.append((output_directory / file_name_killed_during_its_write).exists())
        raise KeyboardInterrupt(f"the wall-time limit, halfway through writing {file_name_killed_during_its_write}")

    monkeypatch.setattr(pd.DataFrame, "to_parquet", killed_halfway_through_one_write)
    with pytest.raises(KeyboardInterrupt):
        run_task(output_directory, gene_index=1)
    assert final_name_held_a_file_when_killed == [False]
    assert not (output_directory / file_name_killed_during_its_write).exists()
    monkeypatch.setattr(pd.DataFrame, "to_parquet", writing_parquet)
    resubmitted_output = pd.read_parquet(run_task(output_directory, gene_index=1))
    pd.testing.assert_frame_equal(resubmitted_output, output_of_an_uninterrupted_task(tmp_path, gene_index=1))
