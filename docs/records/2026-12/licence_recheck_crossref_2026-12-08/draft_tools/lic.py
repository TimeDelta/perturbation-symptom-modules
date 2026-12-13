"""Licence-name helpers: name a Crossref licence URL, and find licence names in free text."""
import re

CC_URL = re.compile(r"creativecommons\.org/licenses/([a-z-]+)/(\d\.\d)", re.I)


def name_url(url):
    u = url.strip()
    m = CC_URL.search(u)
    if m:
        return ("CC", m.group(1).upper(), m.group(2))
    if "publicdomain/zero" in u:
        return ("CC", "CC0", "1.0")
    lu = u.lower()
    table = [
        ("onlinelibrary.wiley.com/termsandconditions", "Wiley terms and conditions"),
        ("doi.wiley.com/10.1002/tdm_license", "Wiley TDM licence"),
        ("elsevier.com/open-access/userlicense", "Elsevier open-archive user licence"),
        ("elsevier.com/tdm/userlicense", "Elsevier TDM user licence"),
        ("elsevier.com/legal/tdmrep-license", "Elsevier TDMRep licence"),
        ("springernature.com/gp/researchers/text-and-data-mining", "Springer Nature text-and-data-mining page"),
        ("springer.com/tdm", "Springer text-and-data-mining page"),
        ("academic.oup.com/pages/standard-publication-reuse-rights", "OUP standard publication reuse rights"),
        ("academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model", "OUP standard publication model (CHORUS)"),
        ("academic.oup.com/journals/pages/about_us/legal/notices", "OUP legal notices"),
        ("pubs.acs.org/page/policy/authorchoice_termsofuse", "ACS AuthorChoice terms of use"),
        ("pnas.org/site/aboutpnas/licenses", "PNAS licences page"),
        ("rupress.org/terms", "Rockefeller University Press terms"),
        ("cambridge.org/core/terms", "Cambridge Core terms"),
        ("acm.org/publications/policies/copyright_policy", "ACM copyright policy"),
        ("karger.com/pages/terms-and-conditions", "Karger terms and conditions"),
        ("biologists.com/user-licence", "Company of Biologists user licence 1.1"),
        ("journals.sagepub.com/page/policies/text-and-data-mining-license", "SAGE TDM licence"),
        ("journals.asm.org/non-commercial-tdm-license", "ASM non-commercial TDM licence"),
        ("bmj.org/licenses/tdm", "BMJ TDM terms"),
        ("10.15223/policy-", "STM Article Sharing Framework policy"),
    ]
    for k, v in table:
        if k in lu:
            return ("PUB", v, "")
    return ("OTHER", u, "")


def label(n):
    fam, t, v = n
    if fam == "CC":
        return "CC0 1.0" if t == "CC0" else f"CC {t} {v}".strip()
    return t


# --- free text ---
CC_TXT = re.compile(r"\bcc[\s_-]?(by(?:[\s_-](?:nc|nd|sa)){0,3})(?:[\s_-]?(\d\.\d))?\b", re.I)
CC_LONG = re.compile(r"Creative Commons Attribution((?:[\s-]+(?:Non-?Commercial|NoDerivs|NoDerivatives|No-?Derivatives|No Derivative Works|Share-?Alike))*)(?:[\s-]+(?:International\s+)?(?:License\s+)?\(?(\d\.\d))?", re.I)


def cc_terms_from_long(s):
    s = s.lower()
    t = ["BY"]
    if "commercial" in s:
        t.append("NC")
    if "deriv" in s:
        t.append("ND")
    if "share" in s:
        t.append("SA")
    return "-".join(t)


def text_mentions(text):
    """Return a list of (kind, value) found in free text."""
    out = []
    if not text:
        return out
    for m in CC_URL.finditer(text):
        out.append(("CC", m.group(1).upper(), m.group(2)))
    for m in CC_TXT.finditer(text):
        t = re.sub(r"[\s_-]+", "-", m.group(1)).upper()
        out.append(("CC", t, m.group(2) or ""))
    for m in CC_LONG.finditer(text):
        out.append(("CC", cc_terms_from_long(m.group(1) or ""), m.group(2) or ""))
    if re.search(r"\bCC0\b|publicdomain/zero", text):
        out.append(("CC", "CC0", ""))
    if re.search(r"all rights? reserved", text, re.I):
        out.append(("ARR", "All rights reserved", ""))
    if re.search(r"termsandconditions|wiley(?:'s)? terms|wiley t&c", text, re.I):
        out.append(("PUB", "Wiley terms and conditions", ""))
    if re.search(r"open-access/userlicense|elsevier(?:'s)? (?:open[- ]archive )?user licen[cs]e|els-?user", text, re.I):
        out.append(("PUB", "Elsevier open-archive user licence", ""))
    if re.search(r"isOpenAccess:? N\b|not open access|\bnot open\b|behind (?:a )?subscription|paywall", text, re.I):
        out.append(("ACCESS", "not open", ""))
    if re.search(r"\(c\)\s*\d{4}|©|copyright", text, re.I):
        out.append(("COPY", "copyright line", ""))
    if re.search(r"\btdm\b|text[- ]and[- ]data[- ]mining|text-mining licen", text, re.I):
        out.append(("TDM", "tdm", ""))
    return out


def compare(cr, ments):
    """cr: name tuple of Crossref entry used. ments: list from text_mentions.
    Returns (verdict, details) with verdict in
    agree, disagree_licence, tension, consistent_restrictive, no_licence_named."""
    fam, t, v = cr
    ccs = [m for m in ments if m[0] == "CC"]
    arr = any(m[0] == "ARR" for m in ments)
    pubs = [m for m in ments if m[0] == "PUB"]
    acc = any(m[0] == "ACCESS" for m in ments)
    cop = any(m[0] == "COPY" for m in ments)
    det = []
    if fam == "CC":
        diff = [m for m in ccs if m[1] != t or (m[2] and v and m[2] != v)]
        same = [m for m in ccs if m[1] == t and (not m[2] or not v or m[2] == v)]
        if diff:
            det.append("CC named differs: " + ", ".join(sorted({f'CC {m[1]} {m[2]}'.strip() for m in diff})))
        if arr:
            det.append("All rights reserved")
        if pubs:
            det.append("publisher terms named: " + ", ".join(sorted({m[1] for m in pubs})))
        if det:
            return "disagree_licence", det
        if acc or cop:
            if same:
                return "agree_with_tension", (["same CC terms named"] + (["access flag: not open"] if acc else []) + (["copyright line"] if cop else []))
            return "tension", (["access flag: not open"] if acc else []) + (["copyright line, no licence"] if cop else [])
        if same:
            return "agree", ["same CC terms named"]
        return "no_licence_named", []
    else:  # publisher terms
        if ccs:
            return "disagree_licence", ["CC named: " + ", ".join(sorted({f'CC {m[1]} {m[2]}'.strip() for m in ccs}))]
        samepub = [m for m in pubs if m[1] == t]
        if samepub:
            return "agree", ["same publisher terms named"]
        if t.startswith("Elsevier open-archive") and arr:
            return "tension", ["All rights reserved vs Elsevier open-archive user licence"]
        if arr or acc or cop:
            return "consistent_restrictive", [x for x, f in (("All rights reserved", arr), ("not open", acc), ("copyright line", cop)) if f]
        return "no_licence_named", []
