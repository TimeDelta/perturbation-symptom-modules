"""Amendment item 50: the trial relief comparisons are pinned by hash and carried by a release.

The 245 relief comparisons are test 3's evaluation data (amendment item 45, decision 9.185) and they live in a
generated page written at a dirty commit, so the release cannot reproduce test 3 yet. Item 50 registers the
three files' SHA-256 before they land. These guards hold the registration and the release to each other: the
hashes below must be the ones the preregistration states, and any release that carries the directory must
carry exactly those bytes.
"""
import hashlib
import re
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
PREREGISTRATION = REPOSITORY_ROOT / "docs" / "preregistration.md"
RELEASE_ROOT = REPOSITORY_ROOT / "data" / "releases"
RELEASE_DIRECTORY_NAME = "clinical_trial_outcomes"

# Registered by amendment item 50 from the Perturbation-symptom-modules session's report of 21 December 2026,
# of the tables it generated on 14 December 2026 at commit 82368b95-dirty.
REGISTERED_TRIAL_OUTCOME_FILES: dict[str, tuple[int, str]] = {
    "clinical_trial_outcome_reports.parquet": (120_066, "ffb3e8045cb525ee7fd3d50fd2c9281f7bc9662634cab2a8ca4ed28d5a5838cd"),
    "clinical_trial_outcome_comparisons.parquet": (247_987, "c7b278c531375308abdaa16d8aa5ba879cba491bf3d26dd22bf155c3fbbc2867"),
    "clinical_trial_outcome_summary.json": (54_941, "7a7a319d9a5613e938230775a60a28a392607c44225a373d37b20fcfaaed37a9"),
}
REGISTERED_COMPARISON_COUNTS = {"relief": 245, "worsening": 83, "no effect": 11}
GENERATED_PAGE = REPOSITORY_ROOT / "docs" / "generated" / "clinical_trial_outcome_evidence.md"


def releases_carrying_the_directory() -> list[Path]:
    if not RELEASE_ROOT.is_dir():
        return []
    return sorted(path for path in RELEASE_ROOT.iterdir() if (path / RELEASE_DIRECTORY_NAME).is_dir())


def test_the_preregistration_states_every_hash_this_guard_holds() -> None:
    """The item and this file must not drift apart: each registered hash is written in the preregistration."""
    preregistration = PREREGISTRATION.read_text(encoding="utf-8")
    for name, (byte_count, digest) in REGISTERED_TRIAL_OUTCOME_FILES.items():
        assert digest in preregistration, f"item 50 does not state the SHA-256 this guard holds for {name}"
        assert f"{byte_count:,}" in preregistration, f"item 50 does not state the byte count this guard holds for {name}"


def test_the_registered_counts_are_the_generated_page_s_own() -> None:
    """Item 50's 245, 83 and 11 are what the page reports, so the registration describes the tables it pins."""
    if not GENERATED_PAGE.is_file():
        pytest.skip(f"{GENERATED_PAGE} is not in this checkout")
    page = GENERATED_PAGE.read_text(encoding="utf-8")
    for label, count in REGISTERED_COMPARISON_COUNTS.items():
        assert re.search(rf"\*\*{count:,} {re.escape(label)}\*\*", page), f"the page does not report {count:,} {label}"


@pytest.mark.parametrize("release", releases_carrying_the_directory() or [None])
def test_a_release_that_carries_the_tables_carries_the_registered_bytes(release: Path | None) -> None:
    """Until a rebuild is cut no release carries them, which is item 50's own statement, so this skips.

    Once one does, every registered file must be there with its registered size and hash. A release that
    carried a different extraction under the same name would make test 3 unreproducible in a way nothing else
    would catch: verify_release only holds a release to its own manifest, not to what was registered.
    """
    if release is None:
        pytest.skip("no release carries a clinical_trial_outcomes directory yet (amendment item 50, timing)")
    carried = release / RELEASE_DIRECTORY_NAME
    for name, (byte_count, digest) in REGISTERED_TRIAL_OUTCOME_FILES.items():
        path = carried / name
        assert path.is_file(), f"{release.name} carries {RELEASE_DIRECTORY_NAME} without {name}"
        content = path.read_bytes()
        assert len(content) == byte_count, f"{release.name}/{name} is {len(content):,} bytes, registered as {byte_count:,}"
        assert hashlib.sha256(content).hexdigest() == digest, f"{release.name}/{name} is not the registered extraction"


def test_no_release_carries_a_relief_comparison_outside_that_directory() -> None:
    """The release's own clinical_trials directory is the adverse-event fetch: every row of it is `induces`.

    This is why correction 3 exists, and the guard states it so that a later build which quietly puts relief
    rows in that table is noticed. Checked on whichever releases the checkout holds.
    """
    import pandas as pd

    checked = 0
    for release in sorted(RELEASE_ROOT.iterdir()) if RELEASE_ROOT.is_dir() else []:
        comparisons = release / "clinical_trials" / "clinical_trial_comparisons.parquet"
        if not comparisons.is_file():
            continue
        checked += 1
        relations = set(pd.read_parquet(comparisons, columns=["relation"]).relation.unique())
        assert relations == {"induces"}, f"{release.name} has {sorted(relations)} in its adverse-event comparisons"
    if not checked:
        pytest.skip("no release in this checkout carries a clinical_trials comparison table")
