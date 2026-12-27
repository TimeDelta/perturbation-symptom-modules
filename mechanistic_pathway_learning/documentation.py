"""The documentation process, as code: the register of documents, the checks that keep stale statements from passing
for current ones, and the provenance stamp every generated document carries (docs/documentation_process.md).

The defect this exists to stop is the one the owner named on 15 October 2026: sessions "keep getting tripped up by
stale things". The mechanism of 15 October (a frozen registration baseline, a generated amendment history from commit
trailers, and registered rules asserted against the code) covers the registration. This module extends the same
three ideas to every document the repository holds:

  1. A register. `configs/documentation_registry.json` names every tracked Markdown document and its class. A document
     that is not registered fails the suite, so a new file has to say what kind of thing it is before it is committed.
  2. Derived state, never hand-kept. `docs/status.md` (experiments/generate_status.py) and
     `docs/decision_history.md` (experiments/generate_decision_history.py) are generated from the manifest, the
     register and the git log, and a test fails when the committed copy no longer matches what the generator says.
  3. Checks that catch the ways a statement goes stale: a path that no longer exists, a decision or item number that
     is not in the log, a generated table with no date and no commit behind it, a frozen file that changed, a living
     document that describes a container or a session as though it were the repository, a decision id that was
     renumbered or dropped.

Classes, which decide what is checked (the register's `class` field):

  generated   written by a script from data, a run or the git log. Must say which script in its first lines. Once
              regenerated after the policy date it must carry the provenance stamp `provenance_stamp` produces
              (script, date, commit, inputs). Never edited by hand.
  living      hand-written and kept current by overwriting, as the owner ruled for the registration on 15 October:
              "a copy ... that stays unmodified ... as starting file for the current state", with the living document
              "free to be overwritten". Carries `reviewed` (a date) and `as_of_commit` in the register, and never
              describes a container or a session.
  record      dated, written once and corrected by a later dated addition rather than an edit: a review, a reading of a
              source, a rebuild report, the decision log. `append_only: true` in the register means the committed text
              must be a prefix of the working-tree text.
  frozen      byte-exact, SHA-256 pinned in the register: the registration baseline.
  draft       text for the owner to act on; no claim about the current state, no checks beyond registration.

Where each class lives (20 November 2026, after the owner called docs/ "insanely bloated"; docs/documentation_process.md,
"Where documents live"): living and frozen documents at the top of docs/, generated pages and the data files their
scripts write in docs/generated/, records in docs/records/<YYYY-MM>/ by the month the register says they were recorded,
drafts in docs/drafts/, with the exceptions TOP_LEVEL_EXCEPTIONS names. `expected_location` is that rule; the moves
made and planned are in configs/moved_paths.json. The dates read from git follow a pure rename
(`content_change_commits`), so moving a file is not mistaken for changing it.

The topic a document is listed under on docs/README.md is the register's `topic` field, one of DOCUMENT_TOPICS.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = REPOSITORY_ROOT / "configs" / "documentation_registry.json"
DECISION_LOG_PATH = REPOSITORY_ROOT / "docs" / "open_decisions.md"
PREREGISTRATION_PATH = REPOSITORY_ROOT / "docs" / "preregistration.md"
DOCUMENT_CLASSES = ("generated", "living", "record", "frozen", "draft")
# Generated documents last changed after this date must carry the provenance stamp; the ones generated before it are
# listed by the audit as unstamped until their generator runs again, because a stamp that was not produced by the
# generator would assert a date and a commit the file cannot support.
STAMP_POLICY_DATE = date(2026, 10, 16)
# Paths under these roots exist only on a container's disk (gitignored), so a reference to one is not a dangling
# reference to the repository.
RUNTIME_ROOTS = ("data/raw/", "data/processed/", "data/cache/", "runs/", "checkpoints/")
TRACKED_ROOTS = ("docs/", "configs/", "experiments/", "mechanistic_pathway_learning/", "scripts/", "slurm/", "tests/", "data/releases/", ".claude/")
# A living document describes the repository, not the machine a session happened to run on. These phrases are the
# ones that have carried container or session state into the documents so far (docs/job_harness.md, decision 9.47).
SESSION_STATE_PHRASES = ("this container", "this session", "the earlier session's disk", "the old container", "the new container's disk")
STAMP_PATTERN = re.compile(r"Generated by `?(?P<generator>[A-Za-z0-9_./-]+\.py)`? on (?P<date>\d{4}-\d{2}-\d{2}) at commit (?P<commit>[0-9a-f]{7,40}(?:-dirty)?)")
# Where each class lives (docs/documentation_process.md, "Where documents live"). Records go under RECORDS_DIRECTORY
# in a folder per month, the month of the register's `recorded` field.
GENERATED_DIRECTORY = "docs/generated"
RECORDS_DIRECTORY = "docs/records"
DRAFTS_DIRECTORY = "docs/drafts"
CLASS_DIRECTORY = re.compile(r"^docs/(?:generated|drafts|records/\d{4}-\d{2})/")
# Folders the rule leaves where they are: the pages that show the figures link into them relatively.
FIGURE_DIRECTORIES = ("docs/figures/", "docs/study_sheet_figures/")
MOVED_PATHS_PATH = REPOSITORY_ROOT / "configs" / "moved_paths.json"
# The headings docs/README.md lists documents under, in the page's order. Each register entry names its own in `topic`.
# Until 27 December 2026 the topic was a file-name rule in experiments/generate_docs_index.py, so filing a record meant
# editing that script: 90 commits of that month did, 72 of them changing no other code.
DOCUMENT_TOPICS = (
    "Design, registration and decisions",
    "Documentation and jobs",
    "The physiology graph",
    "Drugs: targets, exposure and entry",
    "Labels, evidence and symptoms",
    "Splits and leakage",
    "Models, pilots and results",
)
# Files that stay at the top of docs/ although their class would put them elsewhere, each with the reason. Every
# living document and the frozen baseline are at the top by the rule itself and are not listed.
TOP_LEVEL_EXCEPTIONS = {
    "docs/README.md": "process page: the landing page of docs/, named by CLAUDE.md and the generators",
    "docs/status.md": "process page: what is current, named by CLAUDE.md and the generators",
    "docs/file_index.md": "process page: every file under docs/, named by CLAUDE.md and the generators",
    "docs/decision_history.md": "process page: the chronology of the decision log, named by CLAUDE.md and .claude/hooks/session-start.sh",
    "docs/amendment_history.md": "process page: the amendments of the registration, named by its generator and its test",
    "docs/registered_core.md": "process page: the digest of configs/registered_rules.json, named by CLAUDE.md",
    "docs/graph_summary.md": ("generated, but one of the reference documents docs/README.md lists first; moving it means changing "
                              "its generator experiments/summarise_graph.py, which another branch was changing on 20 November 2026"),
    "docs/open_decisions.md": "the decision log: a running record that CLAUDE.md, the tests and experiments/check_study_sheet_diagrams.py name",
    "docs/label_source_review.md": "a running record that CLAUDE.md names",
    "docs/development_sessions.md": "a running record that CLAUDE.md names",
    "docs/data_layer_rebuild.md": "a running record that the rebuilds append to, named by README.md and the session-start hook",
    "docs/alternative_sources.md": "a record that the licence statement of the immutable release v0.4 names (data/releases/v0.4/MANIFEST.json)",
    "docs/item37_rulings_draft_2026-11-13.md": "the owner's working draft of amendment item 37, kept in place while item 37 is open",
    "docs/references.bib": "the bibliography, named by CLAUDE.md, tests/test_bibliography_check.py and experiments/check_bibliography_dois.py",
}
# The form experiments/write_descriptor_column_doc.py used before the stamp existed; it carries the same three facts.
EARLIER_STAMP_PATTERN = re.compile(r"generated (?P<date>\d{4}-\d{2}-\d{2}) by (?P<generator>[A-Za-z0-9_./-]+\.py) from the code at commit (?P<commit>[0-9a-f]{7,40})")


# ----------------------------------------------------------------------------------------------------------------------
# git and files


def git_output(*arguments: str, cwd: Path = REPOSITORY_ROOT) -> str:
    return subprocess.run(["git", *arguments], cwd=cwd, capture_output=True, text=True, check=True).stdout


def repository_is_shallow(root: Path = REPOSITORY_ROOT) -> bool:
    """True when the clone holds truncated history, so anything read from `git log` is incomplete."""
    return git_output("rev-parse", "--is-shallow-repository", cwd=root).strip() == "true"


def refuse_on_shallow_history(generator: str, allow_shallow: bool = False, root: Path = REPOSITORY_ROOT) -> None:
    """Stop a generator that reads git history from writing a page in a shallow clone.

    Every page generated from the decision log or from commit trailers is read from `git log`, so a truncated
    history produces a plausible page that is wrong while nothing fails. In a depth-1 clone on 27 October 2026
    generate_amendment_history.py reported "0 amendments, 0 unparsed trailers" where there are 6, and
    generate_decision_history.py reported "159 decisions over 2 versions" where there are 217; the diff was 215
    lines of deletions and would have been committed had the counts not been read. Deepening the clone fixed both.
    """
    if allow_shallow or not repository_is_shallow(root):
        return
    raise SystemExit(
        f"{generator}: this clone is shallow, so the git history this page is generated from is truncated and the "
        "page would be written wrong without anything failing. Run `git fetch --depth=1000 origin main` first, or "
        "pass --allow-shallow to write an incomplete page on purpose."
    )


def strip_class_directory(path: str) -> str:
    """The path without its class directory: docs/generated/x.md, docs/drafts/x.md and docs/records/2026-10/x.md all
    give docs/x.md, and docs/generated/mechanism_cards/run/a.md gives docs/mechanism_cards/run/a.md. A move keeps the
    file's name, so this is the path the document had before the move."""
    match = CLASS_DIRECTORY.match(path)
    return "docs/" + path[match.end():] if match else path


def expected_location(path: str, fields: dict) -> str:
    """Where the placement rule puts a registered document, from its register entry (docs/documentation_process.md,
    "Where documents live"): living and frozen documents and TOP_LEVEL_EXCEPTIONS at the top of docs/, generated
    pages in GENERATED_DIRECTORY, records in RECORDS_DIRECTORY/<the month of `recorded`>, drafts in DRAFTS_DIRECTORY.
    A folder inside docs/ moves whole and keeps its name: docs/mechanism_cards/<run>/ went to
    docs/generated/mechanism_cards/<run>/ on 20 November 2026, and docs/exposure_sources/ to
    docs/records/2026-10/exposure_sources/ on 27 November 2026."""
    plain = strip_class_directory(path)
    if not plain.startswith("docs/") or plain.startswith(FIGURE_DIRECTORIES) or plain in TOP_LEVEL_EXCEPTIONS:
        return plain
    rest = plain[len("docs/"):]
    document_class = fields.get("class")
    if document_class in ("living", "frozen"):
        return plain
    if document_class == "generated":
        return f"{GENERATED_DIRECTORY}/{rest}"
    if document_class == "record":
        return f"{RECORDS_DIRECTORY}/{str(fields['recorded'])[:7]}/{rest}"
    if document_class == "draft":
        return f"{DRAFTS_DIRECTORY}/{rest}"
    raise ValueError(f"{path}: class {document_class!r} is not one of {DOCUMENT_CLASSES}")


def load_moved_paths(path: Path = MOVED_PATHS_PATH) -> dict:
    """configs/moved_paths.json: the moves made (`moves`: from, to, date, phase) and the ones planned (`planned`:
    from, to, phase). Empty lists when the file does not exist."""
    moved = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    moved.setdefault("moves", [])
    moved.setdefault("planned", [])
    return moved


def whole_path_pattern(path: str) -> re.Pattern:
    """A repository path as a whole path in text: not preceded by a path character and not followed by a name
    character, so docs/x.md is not found inside other/docs/x.md or docs/x.md_v2."""
    return re.compile(r"(?<![A-Za-z0-9_\-./])" + re.escape(path) + r"(?![A-Za-z0-9_\-])")


def moved_paths_text(moved: dict) -> str:
    """configs/moved_paths.json as it is written: the notes, then one move per line, so recording or planning a move
    changes one line and a branch that rebases over it meets no conflict elsewhere."""
    lines = ["{"]
    for key, value in moved.items():
        if key not in ("moves", "planned"):
            lines.append(f"  {json.dumps(key)}: {json.dumps(value, ensure_ascii=False)},")
    for section in ("moves", "planned"):
        entries = moved.get(section, [])
        lines.append(f'  "{section}": [')
        lines.extend("    " + json.dumps(entry, ensure_ascii=False) + ("," if index < len(entries) - 1 else "") for index, entry in enumerate(entries))
        lines.append("  ]" + ("," if section == "moves" else ""))
    lines.append("}")
    return "\n".join(lines) + "\n"


def registry_text(registry: dict) -> str:
    """configs/documentation_registry.json as it is written: two-space JSON in the register's own order, so a key
    renamed in place or a field added changes only its own lines."""
    return json.dumps(registry, indent=2, ensure_ascii=False) + "\n"


def renamed_in_place(entries: dict, renames: dict[str, str]) -> dict:
    """The same mapping with the keys `renames` names replaced where they stand, every value and every other key's
    position kept."""
    return {renames.get(key, key): value for key, value in entries.items()}


def tracked_markdown_documents(root: Path = REPOSITORY_ROOT) -> list[str]:
    """Every Markdown file git tracks under docs/ plus the two root documents sessions read first."""
    listed = git_output("ls-files", "README.md", "CLAUDE.md", "docs", cwd=root).split()
    return sorted(path for path in listed if path.endswith(".md"))


def head_commit(root: Path = REPOSITORY_ROOT, short: bool = True) -> str:
    return git_output("rev-parse", "--short" if short else "--verify", "HEAD", cwd=root).strip()


def staged_renames(root: Path = REPOSITORY_ROOT, exact: bool = True) -> dict[str, str]:
    """{new path: old path} for the renames the index stages against HEAD. `exact` keeps the pure renames only (git's
    R100, the text unchanged); otherwise a rename with an edit counts too (git's default similarity of 50%)."""
    status = git_output("diff", "--cached", "-M100%" if exact else "-M", "--name-status", cwd=root)
    renames = {}
    for line in status.splitlines():
        fields = line.split("\t")
        if len(fields) == 3 and fields[0].startswith("R") and (fields[0] == "R100" or not exact):
            renames[fields[2]] = fields[1]
    return renames


def pure_rename_source(commit: str, path: str, root: Path = REPOSITORY_ROOT) -> str | None:
    """The path `commit` renamed to `path` without changing its text (git's R100), or None. A merge commit has no
    diff of its own here, so it is never taken for a rename."""
    changes = git_output("diff-tree", "-r", "--no-commit-id", "-M100%", "--name-status", commit, cwd=root)
    for line in changes.splitlines():
        fields = line.split("\t")
        if len(fields) == 3 and fields[0] == "R100" and fields[2] == path:
            return fields[1]
    return None


def content_change_commits(path: str, root: Path = REPOSITORY_ROOT, since: str | None = None, limit: int | None = None) -> list[tuple[str, str]]:
    """(short sha, date) of the commits that changed the file's text, newest first, following it back through pure
    renames (git's R100) and leaving those renames out: moving a document is not a change to what it says.

    `since` limits the walk to the commits after that one (`since..HEAD`); `limit` stops it after that many. The
    commits are the ones `git log -- path` lists, merges included, so a file that was never renamed gets exactly
    those (`git log --follow` would drop a merge that added the file, as the merge of 22 October 2026 did three).
    """
    commits: list[tuple[str, str]] = []
    current, end = path, "HEAD"
    while limit is None or len(commits) < limit:
        revision = f"{since}..{end}" if since else end
        logged = git_output("log", "--format=%x00%H %h %ad", "--date=short", "--name-status", revision, "--", current, cwd=root)
        renamed = False
        for block in logged.split("\x00")[1:]:
            header, _, changes = block.partition("\n")
            full, short, day = header.split()
            # limited to one path, git log shows the destination of a rename as an addition; only an addition (or a
            # rename or copy, should git pair it) can be one, so the commit's full diff is read only then
            if any(line[:1] in "ARC" for line in changes.splitlines() if line.strip()):
                source = pure_rename_source(full, current, root)
                if source is not None:
                    current, end, renamed = source, f"{full}^", True
                    break
            commits.append((short, day))
            if limit is not None and len(commits) >= limit:
                break
        if not renamed:
            break
    return commits


def last_change_date(path: str, root: Path = REPOSITORY_ROOT) -> date | None:
    """The date of the last commit that changed the file's text; today when the working tree differs from HEAD.

    A move is not a change (20 November 2026, the docs/ reorganization): a file renamed unchanged, committed or only
    staged, keeps the date of the last change to its text, so a page generated before the provenance stamp existed is
    not taken for one regenerated on the day it moved. A rename with an edit is dated by the edit.
    """
    status = git_output("status", "--porcelain", "--", path, cwd=root).strip()
    if status:
        source = staged_renames(root).get(path)
        unstaged = subprocess.run(["git", "diff", "--quiet", "--", path], cwd=root).returncode != 0
        if source is None or unstaged:
            return date.today()
        path = source
    commits = content_change_commits(path, root, limit=1)
    return date.fromisoformat(commits[0][1]) if commits else None


def newest_content_changes(paths: Iterable[str], root: Path = REPOSITORY_ROOT, since: str | None = None) -> dict[str, tuple[str, str]]:
    """{path: (short sha, date)} of the newest commit that changed each path's text, from one read of the git log.

    What `content_change_commits(path, root, since, limit=1)` answers for one path, answered for many: that function
    starts git at least once per path, and by 27 December 2026 the status page and its tests asked it about more than a
    thousand paths, which took minutes. The rules are the same. A pure rename (git's R100) is not a change, and the
    file is followed back to its earlier name; a merge counts for a path only when it differs there from every parent
    (`-c`); a directory changes with anything under it. A path absent from the result has no such commit in the range.
    An unknown `since` raises CalledProcessError.
    """
    log = git_output("-c", "core.quotePath=false", "log", "-c", "--topo-order", "--format=%x00%h %ad", "--date=short", "--raw", "-M100%",
                     f"{since}..HEAD" if since else "HEAD", cwd=root)
    followed = {path: [path] for path in paths}  # the name a file has at the commit being read -> the paths asked about
    directories = {path for path in followed if (root / path).is_dir()}
    newest: dict[str, tuple[str, str]] = {}
    for block in log.split("\x00")[1:]:
        header, _, changes = block.partition("\n")
        short, day = header.split()
        touched, renamed_from = set(), {}
        for line in changes.splitlines():
            fields = line.split("\t")
            if len(fields) < 2:
                continue
            touched.update(fields[1:])
            if len(fields) == 3 and fields[0].split()[-1] == "R100":
                renamed_from[fields[2]] = fields[1]
        for name in touched & followed.keys():
            asked = followed.pop(name)
            if name in renamed_from:
                followed.setdefault(renamed_from[name], []).extend(asked)
            else:
                newest.update(dict.fromkeys(asked, (short, day)))
        for path in [path for path in directories if any(name.startswith(f"{path}/") for name in touched)]:
            directories.discard(path)
            newest[path] = (short, day)
    return newest


def last_change_dates(paths: Iterable[str], root: Path = REPOSITORY_ROOT) -> dict[str, date | None]:
    """`last_change_date` for many paths, from one `git status` and one read of the log. Only a path the working tree
    or the index changes, which is rare, is asked about on its own."""
    paths = list(paths)
    entries = iter(git_output("status", "--porcelain", "-z", "--untracked-files=all", cwd=root).split("\x00"))
    differing = set()
    for entry in entries:
        if entry:
            differing.add(entry[3:])
            if entry[0] in "RC":
                differing.add(next(entries))  # -z puts a rename's source in a field of its own
    newest = newest_content_changes([path for path in paths if path not in differing], root)
    return {path: last_change_date(path, root) if path in differing else date.fromisoformat(newest[path][1]) if path in newest else None
            for path in paths}


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ----------------------------------------------------------------------------------------------------------------------
# the register


@dataclass(frozen=True)
class RegisteredDocument:
    path: str
    document_class: str
    fields: dict

    @property
    def generator(self) -> str | None:
        return self.fields.get("generator")


def load_registry(registry_path: Path = REGISTRY_PATH) -> dict[str, RegisteredDocument]:
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    documents = {}
    for path, entry in registry["documents"].items():
        document_class = entry.get("class")
        if document_class not in DOCUMENT_CLASSES:
            raise ValueError(f"{path}: class {document_class!r} is not one of {DOCUMENT_CLASSES}")
        documents[path] = RegisteredDocument(path, document_class, entry)
    return documents


def unregistered_and_missing(registry: dict[str, RegisteredDocument], root: Path = REPOSITORY_ROOT) -> tuple[list[str], list[str]]:
    """(tracked documents the register does not name, registered paths that are not tracked)."""
    tracked = set(tracked_markdown_documents(root))
    return sorted(tracked - set(registry)), sorted(set(registry) - tracked)


# ----------------------------------------------------------------------------------------------------------------------
# the provenance stamp for generated documents


def provenance_stamp(generator: str, inputs: list[str] | None = None, root: Path = REPOSITORY_ROOT, today: date | None = None) -> str:
    """The line every generated document carries first: which script, when, at which commit, from which inputs.

    `inputs` names what the script read, as paths or short labels ("the git log"), so a reader can tell whether the
    table reflects the data in front of them. The commit is HEAD, which is the code that ran; a dirty tree is marked
    so the stamp never claims a clean commit it did not have.
    """
    commit = head_commit(root)
    if git_output("status", "--porcelain", "--untracked-files=no", cwd=root).strip():
        commit = f"{commit}-dirty"
    read = f" from {', '.join(inputs)}" if inputs else ""
    return f"Generated by `{generator}` on {(today or date.today()).isoformat()} at commit {commit}{read}; do not edit by hand."


def without_stamp(text: str) -> str:
    """The page without its stamp line, whose date and commit change with every run."""
    return "\n".join(line for line in text.splitlines() if not line.startswith("Generated by `"))


def write_generated_page(path: Path, rendered: str) -> bool:
    """Write a page unless its stamp is all that would change, and say whether it was written. The stamp therefore
    names the run that last changed the page. Until 27 December 2026 every run rewrote every page: 736 of the 1,232
    page changes committed that month changed the stamp line alone, and two sessions landing at once met a conflict in pages
    that said the same thing."""
    if path.exists() and without_stamp(path.read_text(encoding="utf-8")) == without_stamp(rendered):
        return False
    path.write_text(rendered, encoding="utf-8")
    return True


def parse_stamp(text: str) -> dict | None:
    """The stamp's fields when one of the first five lines carries it, else None."""
    for line in text.splitlines()[:5]:
        for pattern in (STAMP_PATTERN, EARLIER_STAMP_PATTERN):
            match = pattern.search(line)
            if match:
                return match.groupdict()
    return None


def names_its_generator(text: str, generator: str | None) -> bool:
    """A generated document says in its first lines which script wrote it (the convention every generator here uses)."""
    head = "\n".join(text.splitlines()[:6])
    if generator and generator in head:
        return True
    # "generated by", "written by", "measured by", "built by", "read from openFDA by": the generators here all say
    # which script wrote the file, in one of those forms, within the first lines
    return bool(re.search(r"\bby `?(?:experiments|mechanistic_pathway_learning|scripts)/[A-Za-z0-9_./-]+\.py", head, flags=re.IGNORECASE))


# ----------------------------------------------------------------------------------------------------------------------
# references: paths, decisions, items


PATH_REFERENCE = re.compile(r"`(?P<path>(?:" + "|".join(re.escape(root) for root in TRACKED_ROOTS + RUNTIME_ROOTS) + r")[A-Za-z0-9_./<>*{}-]*)`")
BARE_PATH_REFERENCE = re.compile(r"(?<![\w/`])(?P<path>(?:" + "|".join(re.escape(root) for root in TRACKED_ROOTS) + r")[A-Za-z0-9_./-]*\.(?:py|md|json|yaml|csv|sh|bib|sbatch|png|txt))(?![\w/`])")
MARKDOWN_LINK = re.compile(r"\]\((?P<target>[^)\s#]+)(?:#[^)]*)?\)")


def referenced_repository_paths(text: str) -> set[str]:
    """Repository paths the text names, in backticks or bare, with runtime roots and placeholders left out."""
    found = set()
    for pattern in (PATH_REFERENCE, BARE_PATH_REFERENCE):
        for match in pattern.finditer(text):
            path = match.group("path").rstrip(".,:;")
            if path.startswith(RUNTIME_ROOTS) or any(character in path for character in "<>*{}"):
                continue
            if path.endswith("/"):
                path = path[:-1]
            found.add(path)
    return found


def dangling_paths(text: str, root: Path = REPOSITORY_ROOT) -> list[str]:
    return sorted(path for path in referenced_repository_paths(text) if not (root / path).exists())


def dangling_links(text: str, document: str, root: Path = REPOSITORY_ROOT) -> list[str]:
    """Relative Markdown links whose target is not in the tree (web links and anchors are left alone)."""
    missing = []
    for match in MARKDOWN_LINK.finditer(text):
        target = match.group("target")
        if re.match(r"[a-z]+:", target) or target.startswith("#"):
            continue
        resolved = (root / document).parent / target
        if not resolved.exists():
            missing.append(target)
    return sorted(set(missing))


# "decision 9.5", "decisions 4.2b and 4.4", "decision 9.10(a)" (the form the code uses for a lettered sub-decision)
DECISION_ID = re.compile(r"\b(?:decision|decisions)\s+(?P<id>\d+\.\d+)(?:(?P<letter>[a-z])\b|\((?P<bracketed>[a-z])\))?", flags=re.IGNORECASE)
ITEM_ID = re.compile(r"\bitem\s+(?P<id>\d+[a-z]?)\b", flags=re.IGNORECASE)


def decision_ids_in_log(text: str) -> list[str]:
    """Every decision id the log carries, in file order, struck-through or not, duplicates kept.

    Two forms are read. A table row, `| 9.100 | ... |`, is what the log has used throughout. A subsection heading,
    `### 9.100` or `### ~~9.100~~`, is the form a restructuring of the log out of the table would use, and it is
    read here so that such a restructuring needs no change to this parser or to the pages generated from it (the
    owner, 27 October 2026, asking for both versions of the generator fix). The history keys decisions by id and
    not by row text, so moving a decision from a row to a subsection keeps the commit it was first recorded in.
    """
    ids = []
    for line in text.replace("\\n", "\n").splitlines():
        match = re.match(r"^\|\s*(~~)?(?P<id>\d+\.\d+[a-z]?)(~~)?\s*\|", line) or re.match(
            r"^#{2,6}\s*(~~)?(?P<id>\d+\.\d+[a-z]?)(~~)?\s*$", line)
        if match:
            ids.append(match.group("id"))
    return ids


def closed_decision_ids(text: str) -> set[str]:
    unrolled = text.replace("\\n", "\n")
    rows = re.finditer(r"^\|\s*~~(?P<id>\d+\.\d+[a-z]?)~~\s*\|", unrolled, flags=re.MULTILINE)
    headings = re.finditer(r"^#{2,6}\s*~~(?P<id>\d+\.\d+[a-z]?)~~\s*$", unrolled, flags=re.MULTILINE)
    return {match.group("id") for match in (*rows, *headings)}


# An open row that is kept as a record and asks the owner for nothing starts its last cell with this marker, so the
# status page can count the decisions waiting on the owner apart from the measurements recorded for the record (the
# owner, 21 October 2026: the log's header called every open row a decision waiting on them, and several were not).
NOTHING_OWED_MARKER = "**nothing owed**"
# The marker as written, with punctuation inside the bold allowed: 9.105 writes "**nothing owed.**", which the exact
# marker missed, so the status page listed it as waiting on the owner (found by the triage of 24 November 2026,
# docs/records/2026-11/open_decision_triage_2026-11-24.md). Only the marker opening the cell counts; a row that says
# it owes nothing in other words is corrected in the log, not matched here.
NOTHING_OWED_PATTERN = re.compile(r"^\*\*nothing owed[.:;]?\*\*", flags=re.IGNORECASE)


def decision_ids_owing_nothing(text: str) -> set[str]:
    """Ids of open (not struck-through) rows whose last cell starts with the marker (NOTHING_OWED_PATTERN)."""
    ids = set()
    open_subsection: str | None = None  # the id of the subsection being read, in the restructured form
    for line in text.replace("\\n", "\n").splitlines():
        heading = re.match(r"^#{2,6}\s*(?P<id>\d+\.\d+[a-z]?)\s*$", line)
        if heading:
            open_subsection = heading.group("id")
            continue
        if line.startswith("#"):
            open_subsection = None  # any other heading ends the subsection, including a struck (closed) one
            continue
        match = re.match(r"^\|\s*(?P<id>\d+\.\d+[a-z]?)\s*\|", line)
        if not match:
            if open_subsection and NOTHING_OWED_PATTERN.match(line.strip()):
                ids.add(open_subsection)
            continue
        last_cell = line.rstrip().rstrip("|").rsplit(" | ", 1)[-1].strip()
        if NOTHING_OWED_PATTERN.match(last_cell):
            ids.add(match.group("id"))
    return ids


def item_ids_in_registration(text: str) -> set[str]:
    """Items are headed `**14. ...**`, and a sub-item added later may sit in a bullet, `- **23a. ...**`."""
    return {match.group("id") for match in re.finditer(r"^(?:- )?\*\*(?P<id>\d+[a-z]?)\.\s", text, flags=re.MULTILINE)}


def decision_references(text: str) -> set[str]:
    found = set()
    for match in DECISION_ID.finditer(text):
        found.add(match.group("id") + (match.group("letter") or match.group("bracketed") or ""))
    return found


def unresolved_decision_references(text: str, known_ids: set[str]) -> list[str]:
    """A reference resolves when the log carries the id, or the decision it is a lettered sub-point of (decision
    1.3(c) is stated inside 1.3's row)."""
    return sorted(identifier for identifier in decision_references(text)
                  if identifier not in known_ids and identifier.rstrip("abcdefghijklmnopqrstuvwxyz") not in known_ids)


def unresolved_item_references(text: str, known_items: set[str]) -> list[str]:
    """An item reference resolves when the registration heads that item, or heads the item it is a sub-point of
    (item 25c is the third stratum stated inside item 25's text)."""
    unresolved = set()
    for match in ITEM_ID.finditer(text):
        identifier = match.group("id")
        if identifier not in known_items and identifier.rstrip("abcdefghijklmnopqrstuvwxyz") not in known_items:
            unresolved.add(identifier)
    return sorted(unresolved)


def literal_newline_escapes(text: str) -> list[int]:
    """Line numbers holding a literal backslash-n, which Markdown renders as text and which hides table rows from
    any reader that splits on real newlines (docs/open_decisions.md line 204 on 15 October 2026)."""
    return [number for number, line in enumerate(text.splitlines(), start=1) if "\\n" in line and not line.lstrip().startswith(("`", "    "))]


DATED_LINE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December)\b")


def session_state_phrases(text: str) -> list[str]:
    """Container or session phrases on lines that carry no date. A dated line ("on 14 October", a row of a dated
    table) scopes its claim to that day, which is what makes it a record rather than a statement about now."""
    found = []
    for line in text.splitlines():
        lowered = line.lower()
        if DATED_LINE.search(line):
            continue
        found.extend(phrase for phrase in SESSION_STATE_PHRASES if phrase in lowered and phrase not in found)
    return found


# ----------------------------------------------------------------------------------------------------------------------
# records that only grow


def committed_versions(path: str, commits: Iterable[str], root: Path = REPOSITORY_ROOT) -> list[str]:
    """The text each commit holds at `path`, in the order given, from one git process (`git cat-file --batch`)."""
    commits = list(commits)
    batch = subprocess.run(["git", "cat-file", "--batch"], input="".join(f"{commit}:{path}\n" for commit in commits).encode(), cwd=root,
                           capture_output=True, check=True).stdout
    versions, position = [], 0
    for commit in commits:
        header_end = batch.index(b"\n", position)
        header = batch[position:header_end].split()
        if header[-1] == b"missing":
            raise ValueError(f"{commit} does not hold {path}")
        size = int(header[-1])
        text = batch[header_end + 1:header_end + 1 + size].decode("utf-8")
        versions.append(text.replace("\r\n", "\n").replace("\r", "\n"))  # as text mode reads it, so it compares with the working tree
        position = header_end + 1 + size + 1
    return versions


def committed_text(path: str, root: Path = REPOSITORY_ROOT, revision: str = "HEAD") -> str | None:
    """The text `revision` holds at `path`. When HEAD does not hold the path because the index stages it as the
    destination of a rename, the text HEAD holds at the rename's source: a record moved and edited in one commit is
    then compared with what it said before the move, rather than passing as a new file (20 November 2026)."""
    try:
        return git_output("show", f"{revision}:{path}", cwd=root)
    except subprocess.CalledProcessError:
        pass
    if revision != "HEAD":
        return None
    source = staged_renames(root, exact=False).get(path)
    if source is None:
        return None
    try:
        return git_output("show", f"HEAD:{source}", cwd=root)
    except subprocess.CalledProcessError:
        return None


def append_only_violation(path: str, root: Path = REPOSITORY_ROOT) -> str | None:
    """None when the committed text is a prefix of the working-tree text; otherwise what was changed."""
    before = committed_text(path, root)
    if before is None:
        return None
    before_lines = before.rstrip("\n").splitlines()
    after_lines = (root / path).read_text(encoding="utf-8").splitlines()
    for number, (old_line, new_line) in enumerate(zip(before_lines, after_lines), start=1):
        if old_line != new_line:
            return f"committed text changes at line {number}; a record is corrected by a dated addition, not an edit"
    if len(after_lines) < len(before_lines):
        return f"committed text is cut at line {len(after_lines) + 1}; a record is corrected by a dated addition, not an edit"
    return None


def append_only_violations(paths: Iterable[str], root: Path = REPOSITORY_ROOT) -> dict[str, str]:
    """{path: what was changed} for the records whose committed text the working tree does not keep. A file git reports
    as identical to HEAD keeps it, so only the files that differ are read."""
    differing = set(git_output("diff", "HEAD", "--name-only", "--no-renames", "-z", cwd=root).split("\x00"))
    violations = {path: append_only_violation(path, root) for path in paths if path in differing}
    return {path: why for path, why in violations.items() if why}


def decision_ids_dropped_or_renumbered(path: str = "docs/open_decisions.md", root: Path = REPOSITORY_ROOT) -> list[str]:
    """Ids the committed log carried that the working tree no longer does. Closing a decision keeps its id."""
    before = committed_text(path, root)
    if before is None:
        return []
    after = (root / path).read_text(encoding="utf-8")
    return sorted(set(decision_ids_in_log(before)) - set(decision_ids_in_log(after)))


def duplicated_decision_ids(text: str) -> list[str]:
    """Ids that name more than one row. When 9.5 closed on 15 October 2026 a second row was appended instead of the
    first being struck; the two were merged into one row the same day, and this keeps it from recurring."""
    ids = decision_ids_in_log(text)
    return sorted({identifier for identifier in ids if ids.count(identifier) > 1})
