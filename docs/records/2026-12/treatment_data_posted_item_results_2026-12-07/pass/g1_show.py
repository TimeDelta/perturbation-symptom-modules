"""Print one cached study's per-item outcomes compactly (no request)."""
import sys, json, re
sys.path.insert(0, ".")
import g1_scan as g
seen, rows = g.scan()
def show(nct, indexes=None, maxcls=2, maxan=1):
    st = seen[nct]["study"]; ps = st["protocolSection"]
    d = ps.get("designModule", {}).get("designInfo", {})
    print("=====", nct, "|", ps["identificationModule"].get("briefTitle"), "|", ps.get("statusModule", {}).get("overallStatus"), "| results first posted", ps.get("statusModule", {}).get("resultsFirstPostDateStruct", {}).get("date"))
    print("  design:", d.get("allocation"), d.get("interventionModel"), d.get("maskingInfo", {}).get("masking"), "| arms:", [(a.get("label"), a.get("type")) for a in ps.get("armsInterventionsModule", {}).get("armGroups", [])])
    oms = st["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    idx = indexes if indexes is not None else sorted({int(r["outcome_index"]) for r in rows if r["nct"] == nct})
    for i in idx:
        o = oms[i]
        print("  --- outcome", i, o.get("type"), "|", o.get("title"))
        print("     desc:", (o.get("description") or "")[:300])
        print("     pop:", (o.get("populationDescription") or "")[:200])
        print("     param:", o.get("paramType"), "| disp:", o.get("dispersionType"), "| unit:", o.get("unitOfMeasure"), "| time:", o.get("timeFrame"), "| status:", o.get("reportingStatus"))
        print("     groups:", [(x["id"], x.get("title")) for x in o.get("groups", [])], "| denoms:", [(c["groupId"], c["value"]) for dn in o.get("denoms", [])[:1] for c in dn.get("counts", [])])
        cls = o.get("classes", [])
        print("     classes:", len(cls), "| titles:", [c.get("title") for c in cls][:40])
        for c in cls[:maxcls]:
            for k in c.get("categories", []):
                print("       ", c.get("title"), "/", k.get("title"), [(m["groupId"], m.get("value"), m.get("spread"), m.get("lowerLimit"), m.get("upperLimit")) for m in k.get("measurements", [])])
        an = o.get("analyses", [])
        print("     analyses:", len(an))
        for a in an[:maxan]:
            print("       ", {k: a.get(k) for k in ("groupIds", "groupDescription", "statisticalMethod", "pValue", "paramType", "paramValue", "dispersionType", "dispersionValue", "ciPctValue", "ciLowerLimit", "ciUpperLimit", "nonInferiorityType") if a.get(k) is not None})
if __name__ == "__main__":
    for arg in sys.argv[1:]:
        nct, _, ix = arg.partition(":")
        show(nct, [int(x) for x in ix.split(",")] if ix else None)
