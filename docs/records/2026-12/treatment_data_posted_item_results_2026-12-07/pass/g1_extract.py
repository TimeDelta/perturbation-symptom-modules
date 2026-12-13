"""Pass G1: write every posted per-item value of the census trials to ctgov/item_values.csv and the between-arm
analyses to ctgov/item_analyses.csv, and print a per-trial summary. Reads the cache only; no request."""
import sys, csv, re, collections
sys.path.insert(0, ".")
import g1_scan as g
seen, rows = g.scan()
FULL = {"HAMD": "NCT02942004 NCT02942017 NCT02614547 NCT03672175 NCT02978326 NCT03000530 NCT00296517 NCT00330616 NCT00406848 NCT00536471",
        "MADRS": "NCT01138007 NCT01370499 NCT01185340 NCT01155661 NCT01173601 NCT01187407 NCT01299272 NCT04829318",
        "HAMA": "NCT00616655", "YMRS": "NCT00931723", "QIDS": "NCT00840034"}
PARTIAL = {"HAMD": "NCT02191397 NCT00824291 NCT00420641 NCT01833897 NCT00775203 NCT00105989", "MADRS": "NCT00985504 NCT00384033 NCT00420641 NCT02094898 NCT01507181 NCT03395314 NCT02106325 NCT00789854 NCT01256177 NCT00388973",
           "HAMA": "NCT01118780", "YMRS": "NCT03256162 NCT00672490", "QIDS": "NCT03395314"}
vals, ans, summary = [], [], []
for tier, table in (("full", FULL), ("partial", PARTIAL)):
    for scale, ncts in table.items():
        for nct in ncts.split():
            st = seen[nct]["study"]; oms = st["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
            idx = sorted({int(r["outcome_index"]) for r in rows if r["nct"] == nct and r["scale"] == scale and r["kind"] in ("table", "title") or (r["nct"] == nct and r["scale"] == scale and nct in ("NCT00931723", "NCT01507181", "NCT02106325", "NCT03256162"))})
            nv = na = nae = 0; params = set(); disps = set(); labels = set(); groups = None; den = None
            for i in idx:
                o = oms[i]; gt = {x["id"]: x.get("title", "") for x in o.get("groups", [])}
                if "Path Analysis" in o["title"] or "Sum of Scores" in o["title"]: continue
                groups = list(gt.values()); den = [c["value"] for dn in o.get("denoms", [])[:1] for c in dn.get("counts", [])]
                params.add(o.get("paramType")); disps.add(o.get("dispersionType"))
                for c in o.get("classes", []):
                    for k in c.get("categories", []):
                        for m in k.get("measurements", []):
                            vals.append({"tier": tier, "nct": nct, "scale": scale, "outcome_index": i, "outcome_title": o["title"], "row": c.get("title") or "", "category": k.get("title") or "", "arm": gt.get(m["groupId"], m["groupId"]),
                                         "value": m.get("value"), "spread": m.get("spread"), "lower": m.get("lowerLimit"), "upper": m.get("upperLimit"), "param": o.get("paramType"), "dispersion": o.get("dispersionType"), "unit": o.get("unitOfMeasure"), "time_frame": o.get("timeFrame")})
                            nv += 1
                    labels.add(re.sub(r"(,|:|-| –)?\s*(change|cfb|week|day|hour|baseline|n=|mean|\().*$", "", (c.get("title") or o["title"]), flags=re.I).strip().lower())
                for a in o.get("analyses", []):
                    na += 1; nae += a.get("paramValue") is not None
                    ans.append({"tier": tier, "nct": nct, "scale": scale, "outcome_index": i, "outcome_title": o["title"], "description": a.get("groupDescription", ""), "arms": " vs ".join(gt.get(x, x) for x in a.get("groupIds", [])), "method": a.get("statisticalMethod"),
                                "p": a.get("pValue"), "estimate_type": a.get("paramType"), "estimate": a.get("paramValue"), "dispersion_type": a.get("dispersionType"), "dispersion": a.get("dispersionValue"), "ci_pct": a.get("ciPctValue"), "ci_low": a.get("ciLowerLimit"), "ci_high": a.get("ciUpperLimit")})
            ps = st["protocolSection"]; d = ps.get("designModule", {}).get("designInfo", {})
            summary.append((tier, scale, nct, len(idx), nv, na, nae, sorted(params), sorted(x or "" for x in disps), groups, den, d.get("allocation"), d.get("maskingInfo", {}).get("masking"), ps.get("statusModule", {}).get("resultsFirstPostDateStruct", {}).get("date"), len(labels)))
for name, data in (("item_values.csv", vals), ("item_analyses.csv", ans)):
    with open("ctgov/" + name, "w", newline="") as h:
        w = csv.DictWriter(h, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
print(len(vals), "values;", len(ans), "analyses")
for s in summary: print(*s, sep=" | ")
