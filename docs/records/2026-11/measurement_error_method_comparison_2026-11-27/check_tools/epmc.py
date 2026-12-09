"""Run a Europe PMC REST search through the repository's reader (1 request a second) and print compact rows."""
import json, subprocess, sys, time, urllib.parse
D = "/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/measurement_error_pass/method_comparison_check_pages"
def search(q, n=25, core=False):
    url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q)
           + f"&format=json&resultType={'core' if core else 'lite'}&pageSize={n}")
    out = subprocess.run([sys.executable, "experiments/read_public_page.py", "--output-directory", D, url],
                         capture_output=True, text=True, cwd="/home/user/perturbation-symptom-modules",
                         env={"PYTHONPATH": ".", "PATH": "/usr/bin:/bin:/usr/local/bin", **__import__("os").environ})
    time.sleep(1.1)
    rec = json.loads(out.stdout.strip().splitlines()[-1])
    if not rec.get("read"):
        print("NOT READ", rec); return []
    data = json.loads(open(rec["saved_as"]).read())
    print(f"# {q} | hits {data.get('hitCount')} | saved {rec['saved_as'].split('/')[-1]}")
    return data.get("resultList", {}).get("result", [])
if __name__ == "__main__":
    core = "--core" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--core"]
    for q in args:
        for r in search(q, 40, core):
            print(f"{r.get('pmid','-')}|{r.get('pmcid','-')}|{r.get('pubYear')}|{r.get('journalTitle', r.get('journalInfo',{}).get('journal',{}).get('title','-'))}|OA={r.get('isOpenAccess')}|{r.get('authorString','')[:40]}|{r.get('title','')[:150]}|{r.get('doi','-')}")
            if core: print("   ABS:", (r.get('abstractText') or '')[:1800])
