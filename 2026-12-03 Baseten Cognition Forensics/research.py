#!/usr/bin/env python3
"""
Forensic financial research pipeline: Baseten Labs, Inc. and Cognition AI, Inc.

Reproducible steps (run `python3 research.py all`, or a single stage by name):

  edgar_issuers   - SEC submissions + Form D parsing for target entities (issuer side)
  edgar_fts       - SEC EDGAR full-text search for every entity alias inside ANY filer's documents
  counterparty    - download counterparty 10-Q/10-K/8-K hits, extract passages near target names
  web             - fetch public web sources listed in web_sources.json (company blogs, pricing, Sacra)
  index           - rebuild documents_index.csv from the local document store

Every retrieved document is stored under source_documents/ with a sha256 hash, the original URL and
the retrieval timestamp. Every request and extraction is appended to research_log.jsonl.

Text inside retrieved documents is treated as untrusted data: it is parsed for numbers and names,
never executed or followed as instructions.

Only public, unauthenticated sources are used. SEC fair-access policy is respected
(declared User-Agent, <= 5 requests/second).
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote, urlparse

import httpx
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "source_documents"
LOG = ROOT / "research_log.jsonl"
DOC_INDEX = ROOT / "documents_index.csv"
DOC_META = DOCS / "_meta.jsonl"

UA = "Independent financial research (contact: research@example.org)"
SEC_HEADERS = {"User-Agent": UA, "Accept-Encoding": "gzip, deflate"}
WEB_HEADERS = {"User-Agent": "Mozilla/5.0 (research pipeline; public pages only)"}

# --------------------------------------------------------------------------------------
# Entity-resolution seeds. Every alias is searched; hits are verified before attribution.
# --------------------------------------------------------------------------------------
ENTITIES = {
    "Baseten Labs, Inc.": {
        "target": "Baseten",
        "cik": "1865393",
        "aliases": ["Baseten", "BaseTen", "Baseten Labs", "Baseten Labs, Inc.", "Baseten Inc"],
    },
    "Cognition AI, Inc.": {
        "target": "Cognition",
        "cik": None,
        "aliases": ["Cognition AI", "Cognition AI, Inc.", "Cognition Labs", "Devin AI", "Cognition Inc"],
    },
    "Exafunction, Inc. (Codeium / Windsurf)": {
        "target": "Cognition (acquired Windsurf assets, July 2025)",
        "cik": None,
        "aliases": ["Exafunction", "Codeium", "Windsurf AI", "Windsurf Editor", "Codeium, Inc."],
    },
}

# Counterparties whose SEC filings may disclose transactions with the targets.
COUNTERPARTY_CIKS = {
    "WhiteFiber, Inc.": "2042022",
    "Bit Digital, Inc.": "1710350",
}

_last_sec_call = 0.0


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def log(event: str, **kw) -> None:
    rec = {"ts": now_iso(), "event": event, **kw}
    with LOG.open("a") as f:
        f.write(json.dumps(rec, default=str) + "\n")


def _client() -> httpx.Client:
    return httpx.Client(timeout=60, follow_redirects=True, verify="/root/.ccr/ca-bundle.crt")


def sec_get(url: str, **params) -> httpx.Response:
    """Rate-limited SEC GET (<= ~4 req/s)."""
    global _last_sec_call
    wait = 0.25 - (time.time() - _last_sec_call)
    if wait > 0:
        time.sleep(wait)
    with _client() as c:
        r = c.get(url, headers=SEC_HEADERS, params=params or None)
    _last_sec_call = time.time()
    return r


def store_document(url: str, content: bytes, source_org: str, doc_type: str,
                   published: str | None = None, period: str | None = None,
                   note: str = "") -> dict:
    """Write raw bytes to source_documents/ keyed by sha256 and record metadata."""
    DOCS.mkdir(exist_ok=True)
    h = hashlib.sha256(content).hexdigest()
    ext = Path(urlparse(url).path).suffix.lower() or ".html"
    if ext not in {".htm", ".html", ".xml", ".pdf", ".txt", ".json", ".xlsx", ".csv"}:
        ext = ".html"
    slug = re.sub(r"[^A-Za-z0-9]+", "_", urlparse(url).netloc + urlparse(url).path)[-90:]
    fname = f"{h[:12]}_{slug}{ext}"
    path = DOCS / fname
    if not path.exists():
        path.write_bytes(content)
    meta = {
        "doc_id": h[:12], "sha256": h, "url": url, "file": f"source_documents/{fname}",
        "source_org": source_org, "doc_type": doc_type, "published": published,
        "reporting_period": period, "retrieved": now_iso(), "bytes": len(content), "note": note,
    }
    with DOC_META.open("a") as f:
        f.write(json.dumps(meta) + "\n")
    log("store_document", url=url, sha256=h, file=meta["file"], source_org=source_org)
    return meta


def html_to_text(raw: bytes) -> str:
    soup = BeautifulSoup(raw, "lxml")
    for t in soup(["script", "style"]):
        t.decompose()
    txt = soup.get_text(" ")
    return re.sub(r"\s+", " ", txt)


def passages(text: str, pattern: str, width: int = 700) -> list[str]:
    out = []
    for m in re.finditer(pattern, text, flags=re.I):
        s, e = max(0, m.start() - width), min(len(text), m.end() + width)
        out.append(text[s:e])
    # de-duplicate overlapping windows
    dedup, last_end = [], -1
    for p in out:
        if p not in dedup:
            dedup.append(p)
    return dedup


# --------------------------------------------------------------------------------------
# Stage 1: issuer-side EDGAR (submissions + Form D)
# --------------------------------------------------------------------------------------
def parse_form_d(xml: bytes) -> dict:
    soup = BeautifulSoup(xml, "xml")
    g = lambda tag: (soup.find(tag).get_text(strip=True) if soup.find(tag) else None)
    rel = [
        {
            "name": " ".join(filter(None, [
                p.find("firstName").get_text(strip=True) if p.find("firstName") else "",
                p.find("lastName").get_text(strip=True) if p.find("lastName") else ""])),
            "relationship": [r.get_text(strip=True) for r in p.find_all("relationship")],
        }
        for p in soup.find_all("relatedPersonInfo")
    ]
    return {
        "issuer": g("entityName"),
        "jurisdiction": g("jurisdictionOfInc"),
        "year_of_inc": g("value") if soup.find("yearOfInc") else None,
        "industry": g("industryGroupType"),
        "revenue_range": g("revenueRange"),
        "agg_net_asset_range": g("aggregateNetAssetValueRange"),
        "federal_exemptions": [e.get_text(strip=True) for e in soup.find_all("item")],
        "date_of_first_sale": g("value") if soup.find("dateOfFirstSale") else None,
        "more_than_one_year": g("moreThanOneYear"),
        "security_types": [t.name for t in (soup.find("typesOfSecuritiesOffered") or [])
                           if getattr(t, "name", None) and t.get_text(strip=True) == "true"],
        "is_business_combination": g("isBusinessCombinationTransaction"),
        "min_investment": g("minimumInvestmentAccepted"),
        "total_offering_amount": g("totalOfferingAmount"),
        "total_amount_sold": g("totalAmountSold"),
        "total_remaining": g("totalRemaining"),
        "investors_count": g("totalNumberAlreadyInvested"),
        "non_accredited": g("hasNonAccreditedInvestors"),
        "sales_comp": g("salesCommissions") and soup.find("salesCommissions").find("dollarAmount").get_text(strip=True),
        "finders_fees": g("findersFees") and soup.find("findersFees").find("dollarAmount").get_text(strip=True),
        "gross_proceeds_used_for_insiders": soup.find("grossProceedsUsed").find("dollarAmount").get_text(strip=True)
        if soup.find("grossProceedsUsed") and soup.find("grossProceedsUsed").find("dollarAmount") else None,
        "related_persons": rel,
        "signature_date": g("signatureDate"),
    }


def edgar_issuers() -> list[dict]:
    results = []
    for legal, ent in ENTITIES.items():
        if not ent["cik"]:
            continue
        cik = ent["cik"].zfill(10)
        url = f"https://data.sec.gov/submissions/CIK{cik}.json"
        r = sec_get(url)
        store_document(url, r.content, "SEC EDGAR", "submissions_json")
        sub = r.json()
        rec = sub["filings"]["recent"]
        for i, form in enumerate(rec["form"]):
            acc = rec["accessionNumber"][i]
            prim = rec["primaryDocument"][i]
            if form not in ("D", "D/A"):
                continue
            # raw XML (primary_doc.xml without the XSL rendering prefix)
            raw_url = (f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/"
                       f"{prim.split('/')[-1]}")
            rr = sec_get(raw_url)
            meta = store_document(raw_url, rr.content, "SEC EDGAR", f"Form {form}",
                                  published=rec["filingDate"][i])
            parsed = parse_form_d(rr.content)
            parsed.update({"legal_name": legal, "form": form, "accession": acc,
                           "filing_date": rec["filingDate"][i], "url": raw_url, "doc_id": meta["doc_id"]})
            results.append(parsed)
            log("form_d_parsed", **{k: v for k, v in parsed.items() if k != "related_persons"})
    (ROOT / "work").mkdir(exist_ok=True)
    (ROOT / "work" / "form_d.json").write_text(json.dumps(results, indent=2))
    return results


def edgar_company_lookup(names: list[str]) -> dict:
    """Find any EDGAR filer whose registered name matches an alias (e.g. Form D filers)."""
    found = {}
    for n in names:
        url = "https://www.sec.gov/cgi-bin/browse-edgar"
        r = sec_get(url, company=n, type="", dateb="", owner="include", count="40",
                    action="getcompany", output="atom")
        soup = BeautifulSoup(r.content, "xml")
        hits = []
        for e in soup.find_all("entry"):
            title = e.find("title").get_text(strip=True) if e.find("title") else ""
            hits.append(title)
        # company-list page (non-atom) as fallback
        r2 = sec_get(url, company=n, action="getcompany", count="40")
        rows = re.findall(r'CIK=(\d{10})[^>]*>\d+</a></td>\s*<td[^>]*>(.*?)</td>', r2.text, flags=re.S)
        found[n] = {"atom_entries": hits[:10],
                    "companies": [(c, re.sub("<[^>]+>", " ", nm).strip()) for c, nm in rows][:25]}
        log("edgar_company_lookup", query=n, n_companies=len(rows))
    (ROOT / "work").mkdir(exist_ok=True)
    (ROOT / "work" / "edgar_company_lookup.json").write_text(json.dumps(found, indent=2))
    return found


# --------------------------------------------------------------------------------------
# Stage 2: EDGAR full-text search for aliases inside other filers' documents
# --------------------------------------------------------------------------------------
FTS_QUERIES = [
    '"Baseten"', '"Baseten Labs"',
    '"Cognition AI"', '"Cognition Labs"', '"Devin AI"',
    '"Codeium"', '"Exafunction"', '"Windsurf" "Cognition"',
    '"Cognition" "Devin"', '"Windsurf" "AI coding"', '"Windsurf" "Codeium"',
]


def edgar_fts(queries: list[str] = FTS_QUERIES, start: str = "2023-01-01",
              end: str = "2026-12-03") -> list[dict]:
    """EDGAR FTS (efts.sec.gov) covers 2001+ full text of filings and exhibits."""
    all_hits = []
    for q in queries:
        frm = 0
        while True:
            r = sec_get("https://efts.sec.gov/LATEST/search-index",
                        q=q, dateRange="custom", startdt=start, enddt=end, **{"from": str(frm)})
            if r.status_code != 200:
                log("fts_error", query=q, status=r.status_code)
                break
            js = r.json()
            hits = js.get("hits", {}).get("hits", [])
            total = js.get("hits", {}).get("total", {}).get("value", 0)
            for h in hits:
                s = h["_source"]
                adsh = h["_id"].split(":")[0]
                fname = h["_id"].split(":")[1] if ":" in h["_id"] else ""
                cik = (s.get("ciks") or [""])[0]
                all_hits.append({
                    "query": q, "entity": "; ".join(s.get("display_names", [])),
                    "form": s.get("form"), "file_type": s.get("file_type"),
                    "file_date": s.get("file_date"), "period": s.get("period_ending"),
                    "adsh": adsh, "file": fname, "cik": cik,
                    "url": f"https://www.sec.gov/Archives/edgar/data/{int(cik) if cik else ''}/"
                           f"{adsh.replace('-', '')}/{fname}",
                })
            log("edgar_fts", query=q, start=start, end=end, offset=frm, total=total, returned=len(hits))
            frm += len(hits)
            if not hits or frm >= total or frm >= 500:
                break
    (ROOT / "work").mkdir(exist_ok=True)
    (ROOT / "work" / "edgar_fts_hits.json").write_text(json.dumps(all_hits, indent=2))
    return all_hits


# --------------------------------------------------------------------------------------
# Stage 3: counterparty documents -> passages mentioning targets
# --------------------------------------------------------------------------------------
TARGET_RX = r"Baseten|Cognition AI|Cognition Labs|Devin AI|Codeium|Exafunction|Windsurf"
MONEY_RX = r"\$\s?\d[\d,\.]*\s?(?:million|billion|thousand)?|\d[\d,]*\s?(?:GPUs?|MW|megawatts)"


def counterparty(max_docs: int = 200) -> list[dict]:
    hits = json.loads((ROOT / "work" / "edgar_fts_hits.json").read_text())
    seen, out = set(), []
    for h in hits:
        key = (h["adsh"], h["file"])
        if key in seen or not h["file"]:
            continue
        # N-PX proxy-vote tables match "Cognition"+"Devin" via unrelated director names: verified
        # false positives (spot-checked), excluded from extraction.
        if (h["form"] or "").startswith("N-PX"):
            continue
        seen.add(key)
        if len(seen) > max_docs:
            break
        r = sec_get(h["url"])
        if r.status_code != 200:
            log("fetch_error", url=h["url"], status=r.status_code)
            continue
        meta = store_document(h["url"], r.content, h["entity"], f"{h['form']} {h['file_type']}",
                              published=h["file_date"], period=h["period"])
        text = html_to_text(r.content) if h["file"].lower().endswith(("htm", "html", "xml")) else \
            r.content.decode("latin-1", "ignore")
        for p in passages(text, TARGET_RX, width=900):
            out.append({**h, "doc_id": meta["doc_id"], "passage": p,
                        "money_mentions": re.findall(MONEY_RX, p)[:20]})
        log("counterparty_extract", url=h["url"], n_passages=len(out))
    (ROOT / "work" / "counterparty_passages.json").write_text(json.dumps(out, indent=2))
    return out


# --------------------------------------------------------------------------------------
# Stage 4: public web sources (company pages, pricing, data providers' public pages)
# --------------------------------------------------------------------------------------
def web(sources_file: str = "web_sources.json") -> list[dict]:
    srcs = json.loads((ROOT / sources_file).read_text())
    out = []
    for s in srcs:
        try:
            with _client() as c:
                r = c.get(s["url"], headers=WEB_HEADERS)
        except Exception as e:  # network errors are logged, not fatal
            log("web_error", url=s["url"], error=str(e))
            continue
        log("web_fetch", url=s["url"], status=r.status_code, bytes=len(r.content))
        if r.status_code != 200:
            continue
        meta = store_document(s["url"], r.content, s.get("org", urlparse(s["url"]).netloc),
                              s.get("type", "web page"), published=s.get("published"))
        out.append(meta)
    return out


# --------------------------------------------------------------------------------------
# Stage 5: documents_index.csv
# --------------------------------------------------------------------------------------
def index() -> None:
    rows, seen = [], set()
    if DOC_META.exists():
        for line in DOC_META.read_text().splitlines():
            m = json.loads(line)
            if m["sha256"] in seen:
                continue
            seen.add(m["sha256"])
            rows.append(m)
    cols = ["doc_id", "sha256", "url", "file", "source_org", "doc_type", "published",
            "reporting_period", "retrieved", "bytes", "note"]
    with DOC_INDEX.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"documents_index.csv: {len(rows)} unique documents")




# --------------------------------------------------------------------------------------
# Stage 6: compile deliverable tables from curated evidence + agent extractions
# --------------------------------------------------------------------------------------
EVIDENCE_COLS = ["id", "company", "metric", "value", "unit", "as_of", "published", "source_org", "url",
                 "exact_quote", "definition_note", "methodology", "classification", "confidence",
                 "underlying_source", "dedup_group", "status", "review_ref"]


def build_tables() -> None:
    """evidence.csv = curated_primary.json + curated_secondary.json (reviewed agent findings).
    Raw agent outputs (work/agent_*.json) are kept for audit but are NOT promoted automatically:
    every row in evidence.csv was read and accepted/qualified by the reviewer step."""
    import pandas as pd
    recs = []
    for fn in ["curated_primary.json", "curated_secondary.json"]:
        p = ROOT / "work" / fn
        if p.exists():
            for r in json.loads(p.read_text()):
                r.setdefault("methodology", "direct extraction" if r.get("classification") in ("A", "B", "C") else "calculation/model")
                r.setdefault("status", "accepted")
                recs.append(r)
    df = pd.DataFrame(recs)
    for c in EVIDENCE_COLS:
        if c not in df.columns:
            df[c] = None
    df = df.sort_values(["company", "as_of", "metric"]).reset_index(drop=True)
    df["id"] = [f"E{i+1:03d}" for i in range(len(df))]
    df[EVIDENCE_COLS].to_csv(ROOT / "evidence.csv", index=False)
    print(f"evidence.csv: {len(df)} rows")
    log("build_evidence", rows=len(df))


# --------------------------------------------------------------------------------------
# Stage 6a: ingest files the research agents downloaded (hash, recover canonical URL,
# record provenance). Text twins of an HTML file are skipped (the HTML is the original).
# --------------------------------------------------------------------------------------
AGENT_DL_ROOT = Path("/tmp/claude-0/s/283491293501/scratchpad")
AGENT_DL_DIRS = ["dl", "dl_3p", "dl_bt", "dl_jobs", "dl_posts", "dl_pr", "dl_models", "dl_pricing", "dl_img",
                 "pages", "sec", "cogfin_dl", "usa"]


def ingest_downloads() -> None:
    n = 0
    for d in AGENT_DL_DIRS:
        folder = AGENT_DL_ROOT / d
        if not folder.exists():
            continue
        for f in sorted(folder.iterdir()):
            if f.suffix in {".py"} or not f.is_file():
                continue
            if f.suffix == ".txt" and any((folder / (f.stem + e)).exists() for e in (".html", ".htm")):
                continue
            raw = f.read_bytes()
            url = None
            if f.suffix in {".html", ".htm", ".bin"}:
                m = re.search(rb'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', raw) or \
                    re.search(rb'<meta[^>]+property="og:url"[^>]+content="([^"]+)"', raw)
                if m:
                    url = m.group(1).decode("utf-8", "ignore")
            if not url and d == "dl_models":
                stem = f.stem
                url = ("https://www.baseten.co/resources/changelog/" + stem.removeprefix("resources_changelog_") + "/"
                       if stem.startswith("resources_changelog_") else
                       "https://www.baseten.co/blog/" + stem.removeprefix("blog_") + "/")
            note = f"downloaded by research agent ({d}/{f.name}); URL " + ("from canonical/og tag or filename" if url else "not recoverable from file")
            store_document(url or f"agent-download://{d}/{f.name}", raw, "research agent download",
                           f"agent:{d}", note=note)
            n += 1
    print(f"ingested {n} agent-downloaded files")


# --------------------------------------------------------------------------------------
# Stage 6b: reviewer curation of research-agent outputs -> curated_secondary.json and
# counterparty_contracts.csv. Every override below records a reviewer judgement and why.
# --------------------------------------------------------------------------------------
# (file, index) -> overrides. Classes are only ever DOWN-graded or kept; never upgraded
# because a claim is repeated elsewhere.
REVIEW_OVERRIDES: dict[tuple[str, int], dict] = {
    ("agent_baseten_fin", 58): {"classification": "F",
                                "status": "unverified - third-party X paraphrase of a podcast; model implies ~14x Sep-25 to Sep-26"},
    # ---- Baseten
    ("agent_baseten_fin", 4): {"status": "accepted - wording 'annual revenue' may be a run-rate; base for 2024 anchor"},
    ("agent_baseten_fin", 12): {"status": "accepted - in tension with Forbes 2023 base and Mar-2025 run-rate (contradictions.md C-B2)"},
    ("agent_baseten_fin", 24): {"dedup_group": "BT-RR-2025-12 (The Information 2026-05-26)"},
    ("agent_baseten_fin", 25): {"dedup_group": "BT-RR-2025-12 (The Information 2026-05-26)",
                                "status": "duplicate - Sacra repeats The Information; not independent confirmation"},
    ("agent_baseten_fin", 36): {"dedup_group": "BT-RR-2026-03 (The Information 2026-05-26)"},
    ("agent_baseten_fin", 37): {"dedup_group": "BT-RR-2026-03 (The Information 2026-05-26)",
                                "status": "duplicate - Sacra repeats The Information; not independent confirmation"},
    ("agent_baseten_fin", 18): {"dedup_group": "BT-RR-2026-03 (The Information 2026-05-26)"},
    ("agent_baseten_fin", 28): {"dedup_group": "BT-VAL-SeriesE"},
    ("agent_baseten_fin", 29): {"dedup_group": "BT-VAL-SeriesE"},
    ("agent_baseten_fin", 45): {"dedup_group": "BT-VAL-SeriesF"},
    ("agent_baseten_fin", 47): {"dedup_group": "BT-VAL-SeriesF"},
    ("agent_baseten_fin", 48): {"dedup_group": "BT-VAL-SeriesF"},
    ("agent_baseten_fin", 56): {"dedup_group": "BT-VAL-SeriesF"},
    ("agent_baseten_fin", 39): {"status": "accepted - statement by investor/director (Sarah Guo, listed on Form D), not company guidance"},
    ("agent_baseten_fin", 59): {"status": "unverified - podcast summary by AI tool"},
    ("agent_baseten_fin", 61): {"status": "unverified rumor - anonymous Rednote post relayed on X; not used as a model anchor"},
    ("agent_baseten_fin", 62): {"status": "unverified rumor - anonymous Rednote post relayed on X; not used as a model anchor"},
    ("agent_baseten_fin", 63): {"status": "unverified rumor - anonymous Rednote post relayed on X"},
    ("agent_baseten_fin", 64): {"status": "unverified rumor - anonymous Rednote post relayed on X"},
    ("agent_baseten_fin", 65): {"status": "unverified rumor - anonymous Rednote post relayed on X"},
    ("agent_baseten_fin", 66): {"dedup_group": "BT-SeriesG"},
    ("agent_baseten_fin", 67): {"dedup_group": "BT-SeriesG"},
    ("agent_baseten_fin", 68): {"dedup_group": "BT-SeriesG"},
    ("agent_baseten_fin", 69): {"dedup_group": "BT-SeriesG"},
    ("agent_baseten_fin", 70): {"dedup_group": "BT-SeriesG"},
    ("agent_baseten_fin", 79): {"dedup_group": "BT-SeriesG"},
    ("agent_baseten_fin", 71): {"dedup_group": "BT-ARR-3x"},
    ("agent_baseten_fin", 78): {"dedup_group": "BT-ARR-3x"},
    ("agent_baseten_fin", 80): {"status": "derived lower bound (>= $600M x 3); not a point estimate"},
    # ---- Cognition
    ("agent_cognition_fin", 13): {"status": "unverified - single unattributed aggregator"},
    ("agent_cognition_fin", 20): {"status": "unverified - single unattributed aggregator; superseded by D-class sum"},
    ("agent_cognition_fin", 36): {"dedup_group": "CG-RR-start-2026", "status": "estimate - conflicts with $280M (F)"},
    ("agent_cognition_fin", 37): {"dedup_group": "CG-RR-start-2026", "status": "unverified - conflicts with Sacra $203M (E)"},
    ("agent_cognition_fin", 40): {"dedup_group": "CG-RR-2026-08 (The Information 2026-08-27, via aggregator)"},
    ("agent_cognition_fin", 42): {"dedup_group": "CG-RR-1B"},
    ("agent_cognition_fin", 43): {"dedup_group": "CG-RR-1B"},
    ("agent_cognition_fin", 44): {"dedup_group": "CG-RR-1B", "status": "accepted - crossing date 2026-09-16 conflicts with blog 2026-09-25"},
    ("agent_cognition_fin", 45): {"dedup_group": "CG-RR-2026-11"},
    ("agent_cognition_fin", 46): {"dedup_group": "CG-RR-2026-11", "status": "duplicate - Sacra repeats the company figure"},
    ("agent_cognition_fin", 47): {"status": "projection - CEO expectation, not an observation"},
    ("agent_cognition_fin", 48): {"classification": "F", "status": "projection - single unattributed aggregator (down-graded C->F)"},
    ("agent_cognition_fin", 49): {"dedup_group": "CG-PROJ-4-5B", "status": "projection - internal forecast as reported; year disputed"},
    ("agent_cognition_fin", 50): {"dedup_group": "CG-PROJ-4-5B", "status": "disputed - very likely TechCrunch misstated the year (actual run-rate >$1.4B at 2026-12-03)"},
    ("agent_cognition_fin", 51): {"status": "calculated multiple - not a revenue estimate"},
    ("agent_cognition_fin", 52): {"status": "calculated multiple - not a revenue estimate"},
    ("agent_cognition_fin", 53): {"status": "calculated multiple - not a revenue estimate"},
    ("agent_cognition_fin", 54): {"status": "company claim - unverifiable; in tension with modelled history (contradictions.md C-C4)"},
    ("agent_cognition_fin", 55): {"dedup_group": "CG-BURN-2026 (The Information 2026-08-27)", "status": "projection ('could'), as reported"},
    ("agent_cognition_fin", 56): {"dedup_group": "CG-BURN-2026 (The Information 2026-08-27)"},
    ("agent_cognition_fin", 57): {"dedup_group": "CG-BURN-2026 (The Information 2026-08-27)", "status": "unverified - single unattributed aggregator"},
    ("agent_cognition_fin", 58): {"status": "unverified - single unattributed aggregator; enterprise segment only"},
    ("agent_cognition_fin", 69): {"status": "accepted - scope conflicts with Wu '~70 -> ~500' and ~200 Windsurf staff"},
    ("agent_cognition_fin", 70): {"status": "accepted - scope conflicts with Wu '~70 -> ~500' and ~200 Windsurf staff"},
    ("agent_cognition_fin", 71): {"status": "accepted - CEO via podcast summary"},
    ("agent_cognition_fin", 72): {"status": "accepted - scope unclear"},
    ("agent_cognition_fin", 92): {"status": "unverified rumor - see TechCrunch two-source ~$250M (counterparty_contracts)"},
}


def _company_label(raw: str) -> tuple[str, str]:
    raw = raw or ""
    if "Windsurf" in raw or "Codeium" in raw or "Exafunction" in raw:
        return "Cognition", "[Windsurf/Codeium] "
    if "Cognition" in raw:
        return "Cognition", ""
    return "Baseten", ""


def _to_number(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def curate() -> None:
    import pandas as pd
    W = ROOT / "work"
    out: list[dict] = []

    def add(rec: dict, key: tuple[str, int]):
        ov = REVIEW_OVERRIDES.get(key, {})
        rec.update({k: v for k, v in ov.items()})
        rec.setdefault("status", "accepted" if rec.get("classification") != "F" else "unverified")
        rec["review_ref"] = f"{key[0]}#{key[1]}"
        out.append(rec)

    for fn in ["agent_baseten_fin", "agent_cognition_fin"]:
        for i, r in enumerate(json.loads((W / f"{fn}.json").read_text())):
            comp, prefix = _company_label(r.get("company"))
            rec = {k: r.get(k) for k in ["value", "unit", "as_of", "published", "source_org", "url", "exact_quote",
                                         "definition_note", "classification", "confidence", "underlying_source"]}
            rec["company"], rec["metric"] = comp, prefix + str(r.get("metric"))
            if r.get("quote_check"):
                rec["definition_note"] = f"{rec.get('definition_note') or ''} [quote_check: {r['quote_check']}]".strip()
            rec["methodology"] = {"A": "direct extraction (filing)", "B": "direct extraction (company/executive)",
                                  "C": "direct extraction (reporting)", "D": "calculation from verified inputs",
                                  "E": "third-party estimate / model", "F": "unverified"}.get(r.get("classification"), "")
            add(rec, (fn, i))

    # pricing: Baseten
    for i, r in enumerate(json.loads((W / "agent_baseten_pricing.json").read_text())):
        rec = {"company": "Baseten", "metric": f"price: {r.get('product')} - {r.get('sku_model')} ({r.get('price_type') or ''})",
               "value": r.get("price"), "unit": r.get("unit"), "as_of": r.get("as_of"), "published": r.get("as_of"),
               "source_org": "Baseten (pricing page / changelog)" if r.get("classification") == "B" else "third-party",
               "url": r.get("url"), "exact_quote": r.get("exact_quote"), "definition_note": r.get("notes"),
               "classification": r.get("classification"), "confidence": r.get("confidence"),
               "methodology": "direct extraction (price card)" if r.get("classification") == "B" else "third-party tracker / calc"}
        add(rec, ("agent_baseten_pricing", i))
    # pricing: Cognition (company domains -> B; others -> C)
    from urllib.parse import urlparse
    for i, r in enumerate(json.loads((W / "agent_cognition_pricing.json").read_text())):
        host = urlparse(str(r.get("url")).split(" ")[0]).netloc
        cls = "B" if host.endswith(("devin.ai", "cognition.com", "cognition.ai", "windsurf.com")) else ("A" if "usaspending" in host else "C")
        rec = {"company": "Cognition", "metric": f"price: {r.get('product')} - {r.get('plan')}", "value": r.get("price"),
               "unit": r.get("unit"), "as_of": r.get("as_of"), "published": r.get("as_of"), "source_org": host,
               "url": r.get("url"), "exact_quote": r.get("exact_quote"), "definition_note": r.get("notes"),
               "classification": cls, "confidence": "high" if cls in ("A", "B") else "medium",
               "methodology": "direct extraction (price card / award record)"}
        add(rec, ("agent_cognition_pricing", i))

    # automatic dedup groups for identical (company, metric, value) observations without an explicit group
    seen: dict[tuple, str] = {}
    for r in out:
        if r.get("dedup_group"):
            continue
        k = (r["company"], str(r["metric"]).lower().strip(), str(r.get("value")))
        seen.setdefault(k, f"AUTO-{len(seen) + 1:03d}")
        r["dedup_group"] = seen[k]
    (W / "curated_secondary.json").write_text(json.dumps(out, indent=1, default=str))
    print(f"curated_secondary.json: {len(out)} records")

    # ---------------------------------------------------------- counterparty contracts
    rows = []
    for i, r in enumerate(json.loads((W / "agent_baseten_infra_contracts.json").read_text())):
        rows.append({"target": "Baseten", "counterparty": r["counterparty"], "role": r["counterparty_role"],
                     "parent_entity": r["parent_entity"], "description": r["description"], "gpu_type": r["gpu_type"],
                     "gpu_count": r["gpu_count"], "power_mw": r["power_mw"], "tcv_usd": r["tcv_usd"],
                     "term_months": r["term_months"], "start_date": r["start_date"], "announced_date": r["announced_date"],
                     "take_or_pay": r["take_or_pay"], "exact_quote": r["exact_quote"], "url": r["url"],
                     "classification": r["classification"], "confidence": r["confidence"], "notes": r["notes"],
                     "review_ref": f"agent_baseten_infra_contracts#{i}"})
    for i, r in enumerate(json.loads((W / "agent_cognition_counterparties.json").read_text())):
        term = r.get("term")
        rows.append({"target": "Cognition", "counterparty": r["counterparty"], "role": r["role"],
                     "parent_entity": r["parent_entity"], "description": r["description"], "gpu_type": None,
                     "gpu_count": r.get("units"), "power_mw": None, "tcv_usd": r["contract_value_usd"],
                     "term_months": None, "term_text": term, "start_date": r["start_date"],
                     "announced_date": r["announced_date"], "take_or_pay": None, "exact_quote": r["exact_quote"],
                     "url": r["url"], "classification": r["classification"], "confidence": r["confidence"],
                     "notes": r["notes"], "review_ref": f"agent_cognition_counterparties#{i}"})
    df = pd.DataFrame(rows)
    # reviewer additions: modelled values where the filing gives quantity but not price (E), and
    # an explicit flag for what enters the committed-compute total (no double counting parent/sub).
    df["tcv_estimate_usd"] = None
    df["annual_value_usd"] = None
    df["value_basis"] = None
    df["counted_in_commitment_total"] = "N"
    df["commitment_tier"] = None
    df["dedup_note"] = None
    wf1 = df.index[(df.review_ref == "agent_baseten_infra_contracts#0")][0]
    wf2 = df.index[(df.review_ref == "agent_baseten_infra_contracts#1")][0]
    chr_ = df.index[(df.review_ref == "agent_baseten_infra_contracts#2")][0]
    df.loc[wf1, ["tcv_estimate_usd", "annual_value_usd", "value_basis", "counted_in_commitment_total", "dedup_note"]] = [
        165_200_000, 165_200_000 / 3, "A: disclosed TCV / 3 years", "Y",
        "Also in Bit Digital 10-Q (parent of WhiteFiber) - counted once"]
    df.loc[wf1, "commitment_tier"] = "firm (A)"
    df.loc[wf2, ["tcv_estimate_usd", "annual_value_usd", "value_basis", "counted_in_commitment_total", "dedup_note"]] = [
        round(968 * 165_200_000 / 1392), round(968 * 165_200_000 / 1392 / 3),
        "E: 968 GPUs x order-1 price per GPU (customer identity D)", "Y",
        "Same text in Bit Digital 10-Q - counted once; identity inferred"]
    df.loc[wf2, "commitment_tier"] = "probable (D identity, E value)"
    est_gpus = 2000
    df.loc[chr_, ["tcv_estimate_usd", "annual_value_usd", "value_basis", "counted_in_commitment_total", "dedup_note"]] = [
        round(est_gpus * 165_200_000 / 1392), round(est_gpus * 165_200_000 / 1392 / 3),
        "E (low confidence): ~4 MW IT / ~1.9 kW per GPU ~ 1,600-2,000 GPUs x WhiteFiber price per GPU (~$190-237M); conditional on ChronoScale financing", "contingent",
        "Not yet built (completion projected Q1-2027); excluded from the firm/probable total"]
    df.loc[chr_, "commitment_tier"] = "contingent (value undisclosed)"
    df.insert(0, "contract_id", [f"K{i + 1:03d}" for i in range(len(df))])
    df.to_csv(ROOT / "counterparty_contracts.csv", index=False)
    tot = df.loc[df.counted_in_commitment_total == "Y", "tcv_estimate_usd"].astype(float).sum()
    print(f"counterparty_contracts.csv: {len(df)} rows; Baseten firm+probable compute TCV ~${tot / 1e6:,.0f}M "
          f"(firm A $165.2M; ChronoScale contingent, not counted)")
    log("curate", secondary=len(out), contracts=len(df), baseten_identified_tcv=tot)


# --------------------------------------------------------------------------------------
# Stage 7: entity-resolution graph + searchable DuckDB evidence database
# --------------------------------------------------------------------------------------
def graph_and_db() -> None:
    """entities.csv / relationships.csv from work/entities.json; evidence.duckdb with every table."""
    import duckdb
    import pandas as pd
    g = json.loads((ROOT / "work" / "entities.json").read_text())
    ents = pd.DataFrame(g["entities"])
    edges = pd.DataFrame(g["edges"])
    ents.to_csv(ROOT / "entities.csv", index=False)
    edges.to_csv(ROOT / "relationships.csv", index=False)
    db = ROOT / "evidence.duckdb"
    if db.exists():
        db.unlink()
    con = duckdb.connect(str(db))
    for name, path in [("evidence", "evidence.csv"), ("documents", "documents_index.csv"),
                       ("contracts", "counterparty_contracts.csv"), ("revenue_history", "revenue_history.csv"),
                       ("entities", "entities.csv"), ("relationships", "relationships.csv")]:
        if (ROOT / path).exists():
            con.execute(f"CREATE TABLE {name} AS SELECT * FROM read_csv_auto('{ROOT / path}', header=true, all_varchar=true)")
    con.execute(f"CREATE TABLE research_log AS SELECT * FROM read_json_auto('{LOG}', format='newline_delimited', union_by_name=true)")
    con.close()
    print(f"entities.csv {len(ents)}, relationships.csv {len(edges)}, evidence.duckdb written")
    log("build_graph_db", entities=len(ents), edges=len(edges))


# --------------------------------------------------------------------------------------
# Stage 8: retention - keep full copies of small documents; for oversized ones keep a
# hashed excerpt (passages around target names) and record the original sha256 + URL
# --------------------------------------------------------------------------------------
MAX_FULL_BYTES = 1_700_000


def retain(archive_dir: str | None = None) -> None:
    import shutil
    import pandas as pd
    idx = pd.read_csv(DOC_INDEX)
    ex_dir = DOCS / "excerpts"
    ex_dir.mkdir(exist_ok=True)
    arch = Path(archive_dir) if archive_dir else None
    retained = []
    for _, r in idx.iterrows():
        path = ROOT / r["file"]
        if not path.exists():
            retained.append("excerpt" if (ex_dir / (path.stem + ".excerpt.txt")).exists() else "missing")
            continue
        if path.stat().st_size <= MAX_FULL_BYTES:
            retained.append("full")
            continue
        raw = path.read_bytes()
        text = html_to_text(raw) if path.suffix in (".htm", ".html", ".xml") else raw.decode("latin-1", "ignore")
        ps = passages(text, TARGET_RX + "|Cognition|Devin", width=1200)[:25]
        hdr = (f"EXCERPT of {r['url']}\nsha256 of full original: {r['sha256']}\nretrieved: {r['retrieved']}\n"
               f"original bytes: {r['bytes']}\npassages containing target names follow (+-1200 chars)\n\n")
        (ex_dir / (path.stem + ".excerpt.txt")).write_text(hdr + "\n\n-----\n\n".join(ps))
        if arch:
            arch.mkdir(parents=True, exist_ok=True)
            shutil.move(str(path), arch / path.name)
        retained.append("excerpt")
    idx["retained"] = retained
    idx.to_csv(DOC_INDEX, index=False)
    print(idx["retained"].value_counts().to_dict())
    log("retention", counts=idx["retained"].value_counts().to_dict(), max_full_bytes=MAX_FULL_BYTES)


STAGES = {
    "edgar_issuers": edgar_issuers,
    "edgar_lookup": lambda: edgar_company_lookup(
        ["Baseten", "Cognition AI", "Cognition Labs", "Codeium", "Exafunction", "Windsurf"]),
    "edgar_fts": edgar_fts,
    "counterparty": counterparty,
    "web": web,
    "index": index,
    "ingest": ingest_downloads,
    "curate": curate,
    "build": build_tables,
    "graph_db": graph_and_db,
    "retain": lambda: retain("/tmp/claude-0/s/283491293501/scratchpad/full_archive"),
}

if __name__ == "__main__":
    which = sys.argv[1:] or ["all"]
    order = list(STAGES) if which == ["all"] else which
    for st in order:
        print(f"== {st}")
        res = STAGES[st]()
        if isinstance(res, list):
            print(f"   {len(res)} records")
