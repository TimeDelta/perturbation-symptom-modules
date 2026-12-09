"""Per-place model for the draft record: subject, new state, agreement, and curated disagreements."""
import json, re, sys, collections, os

D = os.environ["LRD"]
sys.path.insert(0, D + "/draft_tools")
from lic import name_url, label

P = json.load(open(f"{D}/draft_tools/compared.json"))
CRJ = json.load(open(f"{D}/crossref_licences.json"))
CR = {x["doi"]: x for x in CRJ["dois"]}
RECORD = "docs/records/2026-12/licence_recheck_crossref_2026-12-08.md"
PAGES = "docs/records/2026-12/licence_recheck_crossref_2026-12-08_pages/"

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def fdate(s):
    y, m, d = s.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def lic_desc(url):
    n = name_url(url)
    lab = label(n)
    if n[0] == "CC":
        return lab
    if "text-and-data-mining" in lab:
        return lab
    return f"{lab} (the publisher's own terms, not a Creative Commons licence)"


def entry_of(doi):
    r = CR.get(doi)
    if not r or r["verdict"] != "verified_by_crossref":
        return None
    return r["entry_used"]


def entry_sentence(doi):
    r = CR[doi]
    e = r["entry_used"]
    kind = "version-of-record" if e["content-version"] == "vor" else "unspecified-version"
    return (f"{lic_desc(e['URL'])}: Crossref's {kind} entry {e['URL']}, in force from {fdate(e['start'])} "
            f"({r['crossref_record_address']})")


def entry_cell(doi):
    r = CR.get(doi)
    if r is None:
        return "DOI not fetched"
    v = r["verdict"]
    if v == "verified_by_crossref":
        e = r["entry_used"]
        s = f"{e['URL']} ({e['content-version']}, from {e['start']})"
        if r.get("other_entries_in_force"):
            s += "; second vor entry in force: " + "; ".join(
                f"{o['URL']} ({o['content-version']}, from {o['start']})" for o in r["other_entries_in_force"])
        return s
    if v == "tdm_only":
        return "tdm only: " + ", ".join(sorted({l["URL"] for l in r["licences"]}))
    if v == "no_licence_entry":
        return "no licence entry"
    if v == "other_versions_only":
        kinds = sorted({l["content-version"] for l in r["licences"]})
        return "no vor/unspecified entry; entries of kind " + ", ".join(kinds)
    return v


# ---- curated disagreements (section 3.1) and other differences (section 3.2) ----
DIS = {
    "10.1093/nar/gkt1079": "3.1.1",
    "10.1002/psp4.12250": "3.1.2",
    "10.1523/jneurosci.1244-20.2021": "3.1.3",
    "10.1093/nar/gku1267": "3.1.4",
    "10.1016/s0140-6736(19)31135-3": "3.1.5",
    "10.1016/j.biopsych.2023.04.004": "3.1.6",
    "10.1016/j.neuron.2015.09.043": "3.1.7",
    "10.1186/1745-6215-13-120": "3.1.8",
    "10.1085/jgp.201812297": "3.1.9",
}
DIFF2 = {
    "10.1007/s00213-016-4382-y": "3.2.1",
    "10.1159/000335208": "3.2.2",
    "10.1523/jneurosci.2014-09.2009": "3.2.3",
    "10.1016/j.ajhg.2008.01.013": "3.2.4",
    "10.1016/j.cell.2013.07.037": "3.2.4",
    "10.1016/j.cell.2016.04.051": "3.2.4",
    "10.1016/j.cell.2021.04.021": "3.2.4",
    "10.1016/j.neuron.2010.09.014": "3.2.4",
    "10.1016/j.neuron.2013.07.043": "3.2.4",
    "10.1038/s41594-024-01263-0": "3.2.5",
    "10.1016/j.tins.2019.09.003": "3.2.6",
}
NOTCMP = {
    "10.1038/s41586-020-2188-x": "not comparable: the CC BY 4.0 recorded is HuRI's data licence, not the article's",
    "10.1038/s42256-025-01026-6": "not comparable: the CC BY 4.0 recorded is the Zenodo deposit's, not the article's",
    "10.1016/j.artmed.2025.103177": "another version: CC BY 4.0 is the arXiv manuscript's; Crossref's entry is the version of record's",
    "10.1523/jneurosci.4305-09.2010": "agrees (Europe PMC, OpenAlex and Semantic Scholar: CC BY-NC-SA)",
}


def subject(p, doi):
    """'article' unless the place is about a supplement, an accepted manuscript or a disputed identity."""
    w = p["work"].lower()
    cur = p["cur"].lower()
    if re.search(r"supplement|appendix", w) and doi in (
            "10.1016/s0140-6736(19)31135-3", "10.1016/j.biopsych.2023.04.004", "10.1136/bmjopen-2025-100282"):
        return "supplement"
    if doi == "10.1016/s0140-6736(19)31135-3" and "appendix" in cur and "owner_question_sheet" in p["path"]:
        return "supplement"
    if doi == "10.1136/bmjopen-2025-100282" and "supplement states no licence" in cur:
        return "supplement"
    if doi == "10.1016/j.biopsych.2023.04.004" and "supplement states no terms" in cur:
        return "supplement"
    if doi == "10.1038/s42256-025-01026-6" and not p["path"].endswith(".bib") and re.search(
            r"manuscript|osti|no reuse licence", cur):
        return "accepted_manuscript"
    if doi == "10.1002/psp4.12250" and p["path"] == "docs/open_decisions.md":
        return "identity_disputed"
    return "article"


IN_SCOPE = lambda p: p["kind"] == "published_work" and p["state_class"] not in ("verified_already", "not_about_this_work")


def place_units(p):
    if p["members"] is not None:
        return [(m["doi"], m) for m in p["members"]]
    return [(d, None) for d in p["dois"]]


def new_state(p):
    """Return (code, text) for the place."""
    if p["kind"] == "dataset_or_database":
        return "out", "unchanged: a dataset or database, not re-checked by this route"
    if p["kind"] == "web_page_or_other":
        return "out", "unchanged: a web page or other source, not re-checked by this route"
    if p["state_class"] == "not_about_this_work":
        return "out", "unchanged: not a licence statement about this work"
    if p["state_class"] == "verified_already":
        if p["dois"] and all(CR.get(d) for d in p["dois"]):
            v = CR[p["dois"][0]]["verdict"]
            return "already", f"unchanged: already verified (Crossref: {v.replace('_', ' ')})"
        return "already", "unchanged: already verified (DOI not fetched)" if p["dois"] else "unchanged: already verified"
    if p["members"] is not None:
        n = len(p["members"]) + len(p.get("collective_nodoi_rows") or [])
        c = collections.Counter((CR[m["doi"]]["verdict"] if m["doi"] in CR else "not_fetched") for m in p["members"])
        k = c.get("verified_by_crossref", 0)
        parts = ", ".join(f"{v} {kk.replace('_', ' ')}" for kk, v in sorted(c.items()))
        nd = len(p.get("collective_nodoi_rows") or [])
        txt = f"{'PARTLY VERIFIED' if k else 'unchanged'}: {k} of {n} works verified ({parts}" + (f", {nd} without a DOI" if nd else "") + "); section 2.1"
        return ("partly" if k else "unchanged"), txt
    if not p["dois"]:
        return "nodoi", "unchanged: no DOI found; other routes (section 4)"
    d = p["dois"][0]
    r = CR.get(d)
    if r is None:
        return "notfetched", "not re-checked: DOI not fetched"
    v = r["verdict"]
    sub = subject(p, d)
    if v == "verified_by_crossref":
        if sub == "supplement":
            return "supp", "unchanged: the place is about a supplement, which the article's entry does not reach (article verified)"
        if sub == "accepted_manuscript":
            return "am", "unchanged: the place is about the accepted manuscript (no am entry); the vor entry names a TDM page"
        if sub == "identity_disputed":
            return "ident", "unchanged: which paper the row means is disputed (3.1.2)"
        e = r["entry_used"]
        return "verified", f"VERIFIED ({e['content-version']})"
    if v == "tdm_only":
        return "unchanged", "unchanged: tdm entry only; other routes"
    if v == "no_licence_entry":
        return "unchanged", "unchanged: no licence entry; other routes"
    if v == "other_versions_only":
        return "unchanged", "unchanged: stm-asf (and tdm) entries only; other routes"
    return "unchanged", "unchanged: " + v


def agreement(p, doi, cur=None, sec=None):
    """Short agreement verdict for one DOI of a place."""
    if p["members"] is None and CR.get(doi) and CR[doi]["verdict"] == "verified_by_crossref" and IN_SCOPE(p):
        sub = subject(p, doi)
        if sub == "supplement":
            return "not compared: the place is about the supplement"
        if sub == "accepted_manuscript":
            return "not compared: the place is about the accepted manuscript"
    if doi in DIS:
        base = f"DIFFERS: see {DIS[doi]}"
    elif doi in DIFF2:
        base = f"a rights line or earlier reading differs: see {DIFF2[doi]}"
    elif doi in NOTCMP:
        base = NOTCMP[doi]
    else:
        base = None
    r = CR.get(doi)
    if r is None:
        return "not re-checked"
    if r["verdict"] != "verified_by_crossref":
        return base or "not compared: no verifying Crossref entry"
    c = p["cmp"].get(doi)
    if base:
        return base
    if not c:
        return "-"
    sv, pv = c["second"][0], c["place"][0]
    sec_text = sec if sec is not None else p["second"]
    m = {"agree": "agrees", "agree_with_tension": "agrees (beside a copyright line or access flag)",
         "consistent_restrictive": "consistent: names no open licence", "tension": "names no licence: a copyright line or access flag only",
         "no_licence_named": "names no licence" if (sec_text or "").strip() else "none recorded",
         "disagree_licence": "DIFFERS (unreviewed)"}
    out = "second source: " + m[sv]
    pm = {"agree": "agrees", "agree_with_tension": "agrees", "consistent_restrictive": "consistent",
          "tension": "copyright line or access flag only", "no_licence_named": "names none", "disagree_licence": "DIFFERS (unreviewed)"}
    out += "; the place's own wording: " + pm[pv]
    return out
