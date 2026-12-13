"""P5 pass tool: read EMA's product-information PDF (the SmPC) of a centrally authorised brand for study medications, through the
project's reader, and extract the sentences that name a metabolising enzyme. PDFs are saved outside the repository (refetchable);
the extract is ema_extract.jsonl beside this file. Resumable. Run: PYTHONPATH=. python .../fetch_ema.py"""
import json, re, subprocess
from pathlib import Path
from experiments.read_public_page import PublicPageReader
HERE = Path(__file__).parent
RAW = Path("/home/user/perturbation-symptom-modules/data/raw/public_pages/fable_2026-12-08_p5_ema"); RAW.mkdir(parents=True, exist_ok=True)
OUT = HERE / "ema_extract.jsonl"
BRANDS = {"agomelatine": "valdoxan", "brivaracetam": "briviact", "cariprazine": "reagila", "lurasidone": "latuda", "Lu": "brintellix",
 "pitolisant": "wakix", "hydroxybutyrate": "xyrem", "aripiprazole": "abilify", "asenapine": "sycrest", "brexpiprazole": "rxulti",
 "olanzapine": "zyprexa", "paliperidone": "invega", "duloxetine": "cymbalta", "lacosamide": "vimpat", "levetiracetam": "keppra",
 "perampanel": "fycompa", "eslicarbazepine": "zebinix", "rufinamide": "inovelon", "zonisamide": "zonegran", "pregabalin": "lyrica",
 "rotigotine": "neupro", "rasagiline": "azilect", "pramipexole": "mirapexin", "opicapone": "ongentys", "entacapone": "comtess",
 "tolcapone": "tasmar", "memantine": "ebixa", "rivastigmine": "exelon", "cannabidiol": "epidyolex", "cenobamate": "ontozry",
 "fenfluramine": "fintepla", "esketamine": "spravato", "daridorexant": "quviviq", "melatonin": "circadin", "tasimelteon": "hetlioz",
 "atogepant": "aquipta", "eptinezumab": "vyepti", "lasmiditan": "rayvow", "remimazolam": "byfavo", "dexmedetomidine": "dexdor",
 "ziconotide": "prialt", "nalmefene": "selincro", "ganaxolone": "ztalmy", "amifampridine": "firdapse", "varenicline": "champix",
 "vigabatrin": "kigabeq", "buprenorphine": "buvidal", "fentanyl": "instanyl", "retigabine": "trobalt", "zaleplon": "sonata",
 "quetiapine": "seroquel", "ziprasidone": "zeldox", "risperidone": "risperdal", "midazolam": "buccolam", "ketamine": "ketamine",
 "methylphenidate": "concerta", "modafinil": "provigil", "sumatriptan": "imigran", "galantamine": "reminyl", "donepezil": "aricept",
 "naltrexone": "mysimba", "bupropion": "zyban", "apomorphine": "kynmobi", "ropinirole": "adartrel", "lofexidine": "lucemyra",
 "safinamide": "xadago", "valproate": "depakine", "lamotrigine": "lamictal", "pimavanserin": "nuplazid", "istradefylline": "nouryant"}
ENZ = re.compile(r"CYP\s?-?\d|P-?450|UGT|glucuronosyl|acetyltransferase|NAT2|\bMAO|monoamine oxidase|esteras|aldehyde oxidase|\bFMO|sulfotransfer|\bCOMT|carbonyl reductase|aldo-keto|epoxide hydrolase|not metaboli|unchanged", re.I)
import time
# A 429, 500 or 503 (or a timeout) is transient, not a refusal: such rows are dropped here and the same address is requested again,
# at a slower pace (12 s between requests; EMA answered 429 to about half the requests at the reader's 2 s pace on 8 Dec 2026).
if OUT.exists():
    kept = [l for l in OUT.open() if json.loads(l).get("read") or json.loads(l).get("status") not in (429, 500, 503, None)]
    OUT.write_text("".join(kept))
done = {json.loads(l)["drug"] for l in OUT.open()} if OUT.exists() else set()
reader = PublicPageReader(RAW)
with OUT.open("a") as out:
    for drug, brand in BRANDS.items():
        if drug in done: continue
        address = f"https://www.ema.europa.eu/en/documents/product-information/{brand}-epar-product-information_en.pdf"
        time.sleep(12)
        rec = reader.read(address); rec.pop("text", None)
        row = {"drug": drug, "brand": brand, "address": address, "read": rec.get("read"), "status": rec.get("status_code"), "reason": rec.get("reason"), "sha256": rec.get("sha256"), "requested_at": rec.get("requested_at")}
        if rec.get("read") and str(rec.get("saved_as", "")).endswith(".pdf"):
            text = subprocess.run(["pdftotext", rec["saved_as"], "-"], capture_output=True, text=True).stdout
            cut = text.find("ANNEX II")
            text = " ".join(text[: cut if cut > 0 else len(text)].split())
            sents = [s for s in re.split(r"(?<=[.;])\s+(?=[A-Z(])", text) if ENZ.search(s) and 20 < len(s) < 700]
            seen, keep = set(), []
            for s in sents:
                if s not in seen: seen.add(s); keep.append(s)
            row["sentences"] = keep
        out.write(json.dumps(row) + "\n"); out.flush()
        print(drug, brand, row["read"], row.get("status"), len(row.get("sentences", [])), flush=True)
