"""Write `clearing_enzyme_coverage_resume_2026-12-23_rows.csv` from `rows_spec.json` (restart of 23 December 2026).

The spec is the pass's reading: one object per row, with the row's cells and a list of evidence items. An evidence
item names its saved copy by the stem it was saved under in `data/raw/public_pages/fable_2026-12-23_p5resume/` and
carries the quotation. This script decides nothing. It refuses to write a row unless every quotation is literally in
its saved copy (white space collapsed; for a Europe PMC response, in the abstract of the PubMed id named, tags
removed) and the saved file's SHA-256 begins with its stem. It then composes `curation_note` from the row's note and
its evidence, each with address, saved copy and SHA-256, so that no quotation is retyped into the CSV.
Column order: that of `clearing_enzyme_coverage_2026-12-08/proposed_clears_rows.csv`.

Run from the checkout root: python <this file>
"""
import csv, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = Path("data/raw/public_pages/fable_2026-12-23_p5resume")
OUT = HERE.parent / "clearing_enzyme_coverage_resume_2026-12-23_rows.csv"
COLS = ("perturbation_id,drug,enzyme_gene,enzyme_as_named,role,fraction_or_size,gives_a_candidate_edge,n_sources,sources,"
        "n_literature_papers,fda_label_set_id,fda_label_effective_time,fda_label_quote,ema_brand,ema_quote,ema_address,"
        "chembl_literature_refs,chembl_label_refs,fda_examples_table,cpic_level,cpic_used_for_recommendation,cpic_pmids,"
        "committed_fda_pgx_row,curation_note,curation_file").split(",")
ADDRESS = {}
for line in (HERE / "pages_index.tsv").read_text().splitlines():
    p = line.split("\t")
    if len(p) > 6 and p[6]:
        ADDRESS[Path(p[6]).name.split(".")[0]] = p[0]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def load(stem, pmid=None, set_id=None):
    pdf = PAGES / f"{stem}.pdf"
    if pdf.exists():
        return pdf.name, hashlib.sha256(pdf.read_bytes()).hexdigest(), (PAGES / f"{stem}.pdf.txt").read_text(errors="replace")
    txt = PAGES / f"{stem}.txt"
    raw = txt.read_bytes()
    data = json.loads(raw)
    if pmid:
        hit = [r for r in data["resultList"]["result"] if r.get("pmid") == pmid]
        body = re.sub(r"<[^>]+>", " ", hit[0].get("abstractText") or "") + " " + (hit[0].get("title") or "")
    elif set_id:
        hit = [r for r in data["results"] if r.get("set_id") == set_id]
        body = " ".join(" ".join(v) for v in hit[0].values() if isinstance(v, list) and v and isinstance(v[0], str))
    else:
        body = raw.decode("utf-8", "replace")
    return txt.name, hashlib.sha256(raw).hexdigest(), body


rows, bad = [], 0
for spec in json.loads((HERE / "rows_spec.json").read_text()):
    row = {c: spec.get(c, "") for c in COLS}
    parts = [spec["note"]] if spec.get("note") else []
    for ev in spec.get("evidence", []):
        name, sha, body = load(ev["stem"], ev.get("pmid"), ev.get("set_id"))
        ok = sha.startswith(ev["stem"]) and all(norm(q) in norm(body) for q in ev["quotes"])
        if not ok:
            bad += 1
            print("REFUSED", spec["drug"], spec.get("enzyme_gene"), ev["stem"], [q[:60] for q in ev["quotes"] if norm(q) not in norm(body)])
            continue
        where = ev.get("address") or ADDRESS.get(ev["stem"], "")
        parts.append(f'{ev["label"]} ({where}; saved {name}, SHA-256 {sha}): ' + " ... ".join(f'"{norm(q)}"' for q in ev["quotes"]))
        if ev.get("fda_label_quote"):
            row["fda_label_quote"] = norm(ev["quotes"][0])
    row["curation_note"] = " | ".join(parts)
    row["curation_file"] = "rows_spec.json"
    rows.append(row)
if bad:
    sys.exit(f"{bad} quotation(s) not in the saved copy; nothing written")
with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
    w.writeheader(); w.writerows(rows)
print("wrote", len(rows), "rows to", OUT)
