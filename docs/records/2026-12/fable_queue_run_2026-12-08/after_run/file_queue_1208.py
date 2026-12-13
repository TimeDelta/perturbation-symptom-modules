"""File the verified records of the Fable queue of 8 December 2026 into the filing worktree (session engineering).

For each record base: copy its files from the queue worktree into docs/records/2026-12/ of the filing worktree, except its
saved-page folders, which go to data/raw/public_pages/fable_queue_2026-12-08/ in the main checkout (gitignored, as earlier
records keep their pages) with a SHA-256 manifest committed beside the record; copy the pass's progress logs that live in
the session's scratch directory; make every path the files name repo-relative; register every new Markdown file.

Usage: python file_queue_1208.py [--apply]   (without --apply it only reports what it would do)
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

QUEUE = Path("/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208")
SOURCE_WORKTREE = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208")
SOURCE = SOURCE_WORKTREE / "docs/records/2026-12"
FILING_WORKTREE = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208")
DESTINATION = FILING_WORKTREE / "docs/records/2026-12"
MAIN_CHECKOUT = Path("/home/user/perturbation-symptom-modules")
PAGES_RELATIVE = "data/raw/public_pages/fable_queue_2026-12-08"
PAGES_ROOT = MAIN_CHECKOUT / PAGES_RELATIVE
TEXT_SUFFIXES = {".md", ".bib", ".csv", ".tsv", ".txt", ".py", ".json", ".sh", ".log"}

# base -> (what the record is, the scratch progress logs to file beside it as {scratch name: filed suffix})
RECORDS = {
    "mar11311_calcium_channels_2026-12-08": ("a Fable pass on MAR11311, Human-GEM v2.1.1's plasma-membrane calcium entry reaction (sheet question 12), with TRPV5 and TRPV6 against item 37a (question 27): which merge added which genes, the seven references, direction, and options for the owner",
        {"P1_mar11311_calcium_channels.progress.md": ".progress.md", "P1_mar11311_calcium_channels.check.progress.md": ".check.progress.md"}),
    "item21_9151_transmitter_calcium_changes_2026-12-08": ("a Fable pass on decision 9.151 step (3): the transmitter and ion reactions Human-GEM v2.1.1 changed, the 155 reactions upstream removed, and the three calcium-store steps to be merged, with options for the owner",
        {"P2_9151_transmitter_calcium_changes.progress.md": ".progress.md"}),
    "nax_scn7a_pore_class_2026-12-08": ("a Fable pass on Nax (SCN7A): its permeability, its gating at resting extracellular sodium, and which conductance its split node takes",
        {"P3_nax_scn7a_pore_class.progress.md": ".progress.md"}),
    "cyclase_gnb5_and_ac3478_2026-12-08": ("a Fable pass on decision 9.97's cyclase edges: GNB5 into ADCY5, and G beta gamma into ADCY3, ADCY4, ADCY7 and ADCY8",
        {"P4_cyclase_edges.progress.md": ".progress.md"}),
    "golgi_calcium_pair_2026-12-08": ("a Fable pass reading the full texts on the Golgi calcium pair MAR20213 and MAR20216 for neurons (sheet question 29), with options for the owner",
        {"P6_golgi_calcium_pair.progress.md": ".progress.md", "P6_golgi_calcium_pair.check.progress.md": ".check.progress.md"}),
    "item21_gpx_rows_question32_2026-12-08": ("a Fable pass sourcing, enzyme by enzyme, the glutathione peroxidase rows of sheet question 32 (MAR02559 and MAR02545) under the owner's rule GPX1 or GPX2 or GPX4, with the six proposed correction rows",
        {"P10_gpx_rows.progress.md": ".progress.md"}),
    "ph_optimum_curation_9135_2026-12-08": ("the first return of the Fable curation of decision 9.135: per-protein pH optima, localisations and pH-curve widths (UniProt coverage counts and tranche 1), with the curated rows and questions for the owner",
        {"S1_9135_ph_optimum_curation.progress.md": ".progress.md"}),
    "ph_optimum_controls_reading_2026-12-08": ("a Fable reading of decision 9.135's planted pH-optimum controls 2 and 3 against their proposed criteria at three rank tolerances",
        {"S2_9135_controls_2_3_reading.progress.md": ".progress.md"}),
    "planted_treatment_differentiation_reading_2026-12-08": ("a Fable reading of the 7 December 2026 build of test 1 of decision 9.162, with seeds 5 to 14 rerun",
        {"S3_test1_reading_1207_build.progress.md": ".progress.md"}),
    "treatment_data_posted_item_results_2026-12-07": ("pass G1 of 7 December 2026 (Fable, checked on Fable the same day), filed on 8 December: per-item results posted on ClinicalTrials.gov as a public source for test 3 of decision 9.162", {}),
    "treatment_data_participant_level_access_2026-12-07": ("pass G2 of 7 December 2026 (Fable, checked on Fable the same day), filed on 8 December: participant-level data for the treatment-differentiation case and what reaching it takes", {}),
    "treatment_data_precedent_and_sufficiency_2026-12-07": ("pass G3 of 7 December 2026 (Fable), filed on 8 December with its check (Fable to step 6, then Opus 5.5 under the owner's waiver) and the Fable recheck: precedent and sufficiency for the treatment-differentiation case of decision 9.162", {}),
    "treatment_data_g3_check_recheck_2026-12-08": ("the Fable recheck, by pass S4 on 8 December 2026, of the part of the G3 check that ran on Opus 5.5 under the owner's waiver of 7 December",
        {"S4_treatment_data_G1_G3_records.progress.md": ".progress.md"}),
    "ph_optimum_compartment_tracking_2026-12-07": ("a Fable pass of 7 December 2026 (record A), filed on 8 December after its check: do enzyme pH optima track the pH of their compartment (decision 9.135)", {}),
    "ph_optimum_isozymes_and_brenda_2026-12-07": ("a Fable pass of 7 December 2026 (record B), filed on 8 December after its check: whether the EC number or the protein keys a curated pH optimum, isozymes across compartments, BRENDA, orthologues (decision 9.135)", {}),
    "ph_optimum_predictors_2026-12-07": ("a Fable pass of 7 December 2026 (record C), filed on 8 December after its check: whether a published predictor of an enzyme's pH optimum can stand in for a missing measurement, and its error (decision 9.135)", {}),
    "label_view_audit_9165_2026-12-07": ("a Fable pass of 7 December 2026 (record D), filed on 8 December after its check: which recorded choices were made with real symptom labels or their scores in view (decision 9.165, point 6)", {}),
    "ph_optimum_identifiability_controls_2026-12-07": ("a Fable pass of 7 December 2026 (record E), assembled and filed on 8 December after its check: whether a learned compartment-shared pH optimum is identifiable and which label-blind control would show it (decision 9.135)",
        {"S5_records_1207_checks_and_identifiability_record.progress.md": "@ph_optimum_records_1207_checks_2026-12-08.progress.md"}),
    "decision_9166_recount_check_2026-12-08": ("the Fable check of decision 9.166's recounted figures (1,283 / 1,051 / 232 / 51) and whether they support the row's sentence on the bias of the two methods", {}),
}
PAGE_FOLDERS = {"mar11311_calcium_channels_pages": "mar11311_calcium_channels_2026-12-08"}


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def top_entries():
    """{top-level name in SOURCE: its record base} for every untracked entry belonging to a filed record."""
    owned = {}
    for entry in SOURCE.iterdir():
        name = entry.name
        if name in PAGE_FOLDERS:
            owned[name] = PAGE_FOLDERS[name]
            continue
        for base in RECORDS:
            if name == base or name.startswith(base + ".") or name.startswith(base + "_"):
                owned[name] = base
    return owned


def page_folders(owned):
    """[(source folder, folder name under PAGES_ROOT, record base)]: <base>_pages folders and <base>/pages subfolders."""
    found = []
    for name, base in owned.items():
        path = SOURCE / name
        if path.is_dir() and (name.endswith("_pages")):
            found.append((path, name, base))
        elif path.is_dir() and (path / "pages").is_dir():
            found.append((path / "pages", f"{name}/pages", base))
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    arguments = parser.parse_args()
    owned = top_entries()
    pages = page_folders(owned)
    report = []
    replacements = []  # the verified records are filed byte for byte; their page folders keep the paths they cite
    planned_files = []
    for name, base in sorted(owned.items()):
        source = SOURCE / name
        if source.is_dir():
            for path in sorted(source.rglob("*")):
                if path.is_file() and not any(path == p or p in path.parents for p, _, _ in pages):
                    planned_files.append((path, DESTINATION / path.relative_to(SOURCE)))
        else:
            planned_files.append((source, DESTINATION / name))
    for base, (_, logs) in RECORDS.items():
        for scratch_name, suffix in logs.items():
            target = DESTINATION / (suffix[1:] if suffix.startswith("@") else base + suffix)
            existing = SOURCE / target.name
            scratch = QUEUE / scratch_name
            if existing.exists():
                if existing.read_text() == scratch.read_text():
                    continue
                if not scratch.read_text().startswith(existing.read_text()[:2000]):
                    report.append(f"CONFLICT: {existing.name} beside the record differs from {scratch_name}; the scratch log is filed as {target.name}")
            planned_files = [(s, d) for s, d in planned_files if d != target]
            planned_files.append((scratch, target))
    # 2. copy (or report) the files, rewriting paths in text files
    counts = {}
    for source, target in planned_files:
        if source.suffix in TEXT_SUFFIXES:
            text = source.read_text(encoding="utf-8", errors="strict")
            total = 0
            for old, new in replacements:
                if isinstance(old, str):
                    total += text.count(old)
                    text = text.replace(old, new)
                else:
                    text, made = old.subn(new, text)
                    total += made
            counts[str(target.relative_to(FILING_WORKTREE))] = total
            if arguments.apply:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8")
        elif arguments.apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    # 3. page folders: copy to PAGES_ROOT and write the manifest beside the record
    for folder, relative, base in pages:
        rows = []
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                rows.append((str(path.relative_to(folder)), path.stat().st_size, sha256(path)))
        manifest = DESTINATION / (relative.replace("/", "_") + "_manifest.tsv")
        report.append(f"pages {relative}: {len(rows)} files, {sum(r[1] for r in rows):,} bytes -> {PAGES_RELATIVE}/{relative}; manifest {manifest.name}")
        if arguments.apply:
            shutil.copytree(folder, PAGES_ROOT / relative, dirs_exist_ok=True)
            with open(manifest, "w", encoding="utf-8") as handle:
                handle.write(f"# The saved pages of docs/records/2026-12/{base}.md, which cites them under docs/records/2026-12/{relative}/. Not committed (docs/records/2026-12/.gitignore); a copy is kept at {PAGES_RELATIVE}/{relative}/ (gitignored, as data/raw/ is) on the machine where the pass ran. Filed 8 December 2026.\n")
                handle.write("path\tbytes\tsha256\n")
                for row in rows:
                    handle.write("\t".join(map(str, row)) + "\n")
    ignore_path = DESTINATION / ".gitignore"
    ignore_lines = ["# Saved-page folders of the Fable queue records of 7 and 8 December 2026: kept on disk, not in git, each pinned by the",
                    "# SHA-256 manifest beside its record (<folder>_manifest.tsv), with a copy at data/raw/public_pages/fable_queue_2026-12-08/."]
    ignore_lines += [f"/{relative}/" for _, relative, _ in sorted(pages, key=lambda x: x[1])]
    if arguments.apply:
        existing = ignore_path.read_text(encoding="utf-8").splitlines() if ignore_path.exists() else []
        ignore_path.write_text("\n".join(existing + ignore_lines) + "\n", encoding="utf-8")
    report.append(f".gitignore: {len(ignore_lines) - 2} folders")
    # 4. register every new Markdown file
    sys.path.insert(0, str(FILING_WORKTREE))
    from mechanistic_pathway_learning.documentation import REGISTRY_PATH, registry_text  # noqa: E402
    registry_path = FILING_WORKTREE / "configs/documentation_registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    added = 0
    for _, target in planned_files:
        if target.suffix != ".md":
            continue
        key = str(target.relative_to(FILING_WORKTREE))
        if key in registry["documents"]:
            continue
        name = target.name
        base = next((b for b in RECORDS if name.startswith(b) or f"/{b}/" in key), None)
        if name == "ph_optimum_records_1207_checks_2026-12-08.progress.md":
            what = "the working log of pass S5 (Fable, 8 December 2026), which wrote the checks of the four 7 December 2026 records on pH optima and the label view (records A to D) and assembled record E"
            base = "ph_optimum_identifiability_controls_2026-12-07"
        elif name == base + ".md":
            what = RECORDS[base][0]
        elif name == base + ".check.md":
            what = f"the independent check of docs/records/2026-12/{base}.md"
        elif name == base + ".check.progress.md":
            what = f"the working log of the independent check of docs/records/2026-12/{base}.md"
        elif name == base + ".recheck.md":
            what = f"the independent verifications of docs/records/2026-12/{base}.md after its corrections"
        elif name == base + ".recheck.progress.md":
            what = f"the working log of the verifications of docs/records/2026-12/{base}.md after its corrections"
        elif name == base + ".fix.progress.md":
            what = f"the working log of the corrections made to docs/records/2026-12/{base}.md after its check"
        elif name == base + ".progress.md":
            what = f"the working log of the pass that wrote docs/records/2026-12/{base}.md"
        else:
            what = f"a file of the folder beside docs/records/2026-12/{base}.md ({key.split(base + '/', 1)[-1]})"
        recorded = "2026-12-07" if base.endswith("2026-12-07") and name in (base + ".md", base + ".progress.md") else "2026-12-08"
        if base.endswith("2026-12-07") and "/pass/" in key:
            recorded = "2026-12-07"
        registry["documents"][key] = {"class": "record", "recorded": recorded, "append_only": True, "what": what}
        added += 1
    if arguments.apply:
        registry_path.write_text(registry_text(registry), encoding="utf-8")
    print("\n".join(report))
    print(f"files {len(planned_files)}; text files rewritten {sum(1 for v in counts.values() if v)} ({sum(counts.values())} replacements); registry entries added {added}")
    if not arguments.apply:
        for key, value in sorted(counts.items()):
            if value:
                print(f"  {value:4d}  {key}")


if __name__ == "__main__":
    main()
