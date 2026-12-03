"""Queue lit / OFC papers for modulator back-fill (DevLog-021 U21-3, P6) and report the EO candidate index status.

Until 2026-12-02 the distill rule kept modulator results out of the lit and OFC corpora. This scan ranks the cached
texts of those corpora (read-only) by modulator-result signals; nothing is distilled here.

Per paper, regex windows around modulator terms (V_pi, V_pi L, EO / 3-dB bandwidth, extinction ratio, insertion loss,
data rate) are classified:
- own: number + unit within the window, no citation marker or comparison-table context nearby;
- cited: number + unit, but a citation marker ([12], Ref. 3, <sup>12</sup>) within 60 characters or >= 3 citation
  markers within 300 characters (intro text, comparison tables);
- setup: commercial / external / acousto-optic test-bench modulators (weight 0);
- reference-list entries (et al., journal abbreviations, (2019)) are dropped.
Type terms (MZM, ring modulator, EAM, IQ modulator, ...) without numbers only set the suggested subtypes and a small
mention score. Counts are candidate signals, not values.

Outputs (data/_staging/literature/modulator_backfill/): queue.csv (queued papers), scan_all.csv (every scanned paper,
incl. not queued and OFC rows covered by EO papers), eo_candidates_status.csv (EO candidate index minus papers.csv).

The lit text cache (references/<paper_id>/text.md) is local-only; pass --lit-dir when this checkout has no texts.

Usage: uv run python scripts/scan_modulator_candidates.py [--dry-run] [--lit-dir DIR] [--ofc-dir DIR]
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from bisect import bisect_right
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from photonics_atlas.csvio import read_csv, write_csv
from photonics_atlas.paths import REGISTRY, ROOT, STAGING, eo_data, eo_references, input_path
from photonics_atlas.runlog import RunLog

OUT = STAGING / "literature" / "modulator_backfill"

# --- regexes ---------------------------------------------------------------------------------------------------
NUM = r"(?<![\w.])\d+(?:\.\d+)?"
VPI = r"V\s*_?\s*\{?\s*(?:π|\\pi|pi)\b\}?|Vπ|V_π|V\s*π|[Hh]alf[- ]wave voltage"
# result terms: (term regex, value regex searched in a window after / before the term, context regex or None)
MODCTX = r"modulator|\bMZMs?\b|\bEAMs?\b|\bMRMs?\b|\bEMLs?\b|\bIQM\b"
RESULT_TERMS: dict[str, tuple[str, str, str | None]] = {
    "vpil": (
        rf"(?:{VPI})\s*[·⋅×x*.]?\s*L\b|V\s*π\s*·?\s*L",
        rf"{NUM}-?\s*V\s*[·⋅×x*.\-]?\s*(?:cm|mm)\b",
        None,
    ),
    "vpi": (VPI, rf"{NUM}-?\s*V(?:pp)?\b(?!\s*[·⋅×x*.\-]?\s*(?:cm|mm)\b)", None),
    "eo_bw": (
        r"electro-?optic(?:al)? (?:\(EO\) )?(?:3[- ]dB )?bandwidth|\bE-?O\b (?:3[- ]dB )?bandwidth|E/O (?:3[- ]dB )?bandwidth"
        r"|3[- ]dB (?:EO |E/O |electro-?optic(?:al)? )?(?:modulation )?bandwidth|modulation bandwidth|\bS21\b|\bbandwidth",
        rf"{NUM}-?\s*GHz\b",
        MODCTX,
    ),
    "er": (r"[Ee]xtinction ratio|\bER\b", rf"{NUM}-?\s*dB\b", MODCTX),
    "il": (r"insertion loss|on-chip loss", rf"{NUM}-?\s*dB\b", MODCTX),
    "mod_eff": (
        r"modulation depth|modulation efficiency|(?:EO |electro-?optic )?tuning (?:rate|efficiency|coefficient)"
        r"|(?:%|dB\)?)\s+(?:intensity )?modulation\b",
        rf"{NUM}-?\s*(?:dB\b|%|GHz/V|MHz/V|pm/V)",
        r"modulat|electro-?optic",
    ),
    "datarate": (
        rf"{NUM}-?\s*(?:GBd|GBaud|Gbaud|Gbd|Gb/s|Gbps|Gbit/s|Gb(?:it)?\s*s(?:-1|−1|21)?)\b",
        r"PAM-?\d|\bOOK\b|\bNRZ\b|\bQAM\b|\bQPSK\b|\bBPSK\b|eye diagram|\bBER\b|bit error",
        MODCTX,
    ),
}
VPIL_UNIT = rf"{NUM}-?\s*V\s*[·⋅×x*]\s*(?:cm|mm)\b|{NUM}-?\s*V\s?(?:cm|mm)\b"
WEIGHT = {"vpil": 3.0, "vpi": 3.0, "eo_bw": 3.0, "er": 1.5, "il": 1.0, "datarate": 1.5, "mod_eff": 1.5}
CTX_SPAN = {"eo_bw": 150}  # characters each side of the term that must hold the context regex (default 250)
# bandwidth of a photodiode / receiver measured with a modulator in the setup is not a modulator result
PD_NEAR = re.compile(r"photo-?dio\w*|photo-?detector|\bPDs?\b|\bO/E\b|receiver|\bTIA\b", re.IGNORECASE)
STRONG = {"vpil", "vpi", "eo_bw"}
SUBTYPES: dict[str, str] = {
    "iq_mzm": r"\bI/?Q[- ]modulators?|in-phase[/ ]quadrature modulator|\bIQMs?\b|nested Mach",
    "mzm": r"Mach[- ]Zehnder (?:interferometer )?(?:type |based )?modulators?|\bMZMs?\b|\bMZI(?:-based)? modulators?"
    r"|intensity modulators?|travel?ling[- ]wave (?:electrode )?modulator|\bTWE?-?MZM",
    "ring": r"(?:micro-?)?ring(?:[- ]resonator)?(?:[- ]based)? modulators?|\bMRMs?\b|micro-?disk modulators?|resonant modulators?",
    "cavity": r"photonic[- ]crystal (?:\w+ )?modulators?|(?:nano)?cavity modulators?|Fabry[- ]P[eé]rot modulators?",
    "eam": r"[Ee]lectro-?absorption|\bEAMs?\b|\bEMLs?\b|EA-DFB|quantum[- ]confined Stark|Franz[- ]Keldysh",
    "phase": r"(?<!I/Q )(?<!IQ )phase modulators?",
    "free_space": r"spatial light modulators?|free[- ]space (?:electro-?optic )?modulators?|metasurface modulators?",
    "other": r"plasmonic modulators?|graphene modulators?|polarization modulators?|amplitude modulators?",
}
MENTION = r"modulators?\b"
# mechanism evidence: field-effect EO / EA / carrier modulation versus thermal, mechanical and liquid-crystal tuners
EO_MECH = re.compile(
    r"electro-?optic|Pockels|carrier[- ](?:depletion|injection|accumulation)|plasma[- ]dispersion|electro-?absorption"
    r"|quantum[- ]confined Stark|Franz[- ]Keldysh|\bQCSE\b|\br33\b|\bp-?i-?n\b|\bPN junction|MOS capacitor|\bEAMs?\b",
    re.IGNORECASE,
)
TUNER = re.compile(
    r"thermo-?optic|heaters?\b|piezo\w*|\bPZT\b|\bMEMS\b|\bNEMS\b|liquid[- ]crystal|nematic|opto-?mechanical"
    r"|stress-optic|electro-?static actuat|phase[- ]change",
    re.IGNORECASE,
)
REVIEW_TITLE = re.compile(
    r"review|advances|progress|roadmap|tutorial|perspective|overview|introduction to|challenges|status|outlook"
    r"|prospects|\bsurvey",
    re.IGNORECASE,
)
REVIEW_TEXT = re.compile(r"Review Article|REVIEW ARTICLE|Invited Review|Tutorial Review|Review Paper|\bROADMAP\b")
FAB = re.compile(
    r"fabricat\w*|foundry|wafer|micrograph|\bSEM\b|lithograph\w*|etch\w*|tape-?out|deposit\w*|bond\w*", re.IGNORECASE
)
TITLE_MOD = re.compile(
    r"modulators?\b|(?:electro-?optic(?:al)?|optical|intensity|high-speed|\bEO) modulation|\bMZMs?\b|\bEAMs?\b|\bEMLs?\b"
    r"|EA-DFB|electro-?absorption|transmitter",
    re.IGNORECASE,
)
TITLE_MOD_STRICT = re.compile(TITLE_MOD.pattern.replace("|transmitter", ""), re.IGNORECASE)
TITLE_NONMOD = re.compile(
    r"photo-?detector|photo-?diode|receiver|\bA?PDs?\b|directly[- ]modulated|\bDMLs?\b|-DML\b", re.IGNORECASE
)
CITE_NEAR = re.compile(
    r"\[\s*\d{1,3}(?:\s*[,–\-]\s*\d{1,3})*\s*\]|\bRefs?\.\s*\[?\d|<sup>\s*\d{1,3}(?:[,–\-]\d{1,3})*\s*</sup>"
)
REFLIKE = re.compile(
    r"et al\.|\bvol\.\s*\d|\bpp\.\s*\d|\bdoi:|Opt\. (?:Express|Lett)|Phys\. Rev|J\. Lightwave|IEEE (?:J\.|Photon\.|Trans)"
    r"|Nat\. (?:Photon|Commun)|Appl\. Phys\. Lett|\(\s*(?:19|20)\d\d\s*\)\.?\s*$",
    re.MULTILINE,
)
SETUP = re.compile(
    r"commercial|off-the-shelf|external (?:LiNbO3 |LN |lithium niobate )?modulator|acousto-?optic|\bAOMs?\b|Thorlabs"
    r"|iXblue|Exail|EOSPACE|Eospace|Covega|Fujitsu|Sumitomo|JDSU|Keysight|Agilent|\bAWG\b.{0,40}\bDAC\b",
    re.IGNORECASE,
)
REF_HEAD = re.compile(r"^\s*(?:#+\s*|\*\*)?(?:References(?: and links)?|REFERENCES|Bibliography)\b", re.MULTILINE)
LIT_PAGE = re.compile(r"<!-- page (\d+) -->")
OFC_PAGE = re.compile(r"_page_(\d+)_")


@dataclass
class Scan:
    own: Counter[str] = field(default_factory=Counter)
    cited: Counter[str] = field(default_factory=Counter)
    setup: Counter[str] = field(default_factory=Counter)
    subtypes: Counter[str] = field(default_factory=Counter)
    mentions: int = 0
    eo_mech: int = 0
    tuner: int = 0
    n_cites: int = 0
    abstract_mod: bool = False
    review_text: bool = False
    fab: int = 0
    locs: dict[str, list[str]] = field(default_factory=dict)


def body_of(text: str) -> str:
    """Cut the last reference-list heading when it sits in the second half of the text."""
    heads = [m.start() for m in REF_HEAD.finditer(text)]
    if heads and heads[-1] > 0.5 * len(text):
        return text[: heads[-1]]
    return text


def page_index(text: str, corpus: str) -> tuple[list[int], list[int]]:
    pat, off = (LIT_PAGE, 0) if corpus == "lit" else (OFC_PAGE, 1)  # OFC image markers are 0-indexed
    pos, num = [], []
    for m in pat.finditer(text):
        pos.append(m.start())
        num.append(int(m.group(1)) + off)
    return pos, num


def page_at(idx: tuple[list[int], list[int]], p: int, corpus: str) -> str:
    pos, num = idx
    i = bisect_right(pos, p) - 1
    n = num[i] if i >= 0 else 1
    return f"p.{n}" if corpus == "lit" else f"p.~{n}"


def classify(body: str, a: int, b: int) -> str:
    """own / cited / ref / setup for a value match spanning body[a:b]."""
    near = body[max(0, a - 60) : b + 60]
    line_s = body.rfind("\n", 0, a) + 1
    line_e = body.find("\n", b)
    line = body[line_s : line_e if line_e >= 0 else len(body)]
    if REFLIKE.search(line) or REFLIKE.search(body[max(0, a - 120) : b + 120].replace("\n", " ")):
        return "ref"
    if SETUP.search(body[max(0, a - 150) : b + 150]):
        return "setup"
    if CITE_NEAR.search(near) or len(CITE_NEAR.findall(body[max(0, a - 300) : b + 300])) >= 3:
        return "cited"
    return "own"


def scan_text(text: str, corpus: str, title: str = "") -> Scan:
    """Scan one paper; when the title names a modulator, the paper itself is the modulator context."""
    title_mod = bool(TITLE_MOD.search(title)) and not (
        TITLE_NONMOD.search(title) and not TITLE_MOD_STRICT.search(title)
    )
    body = body_of(text)
    idx = page_index(body, corpus)
    s = Scan()
    seen: set[tuple[str, int]] = set()
    for term, (tpat, vpat, ctx) in RESULT_TERMS.items():
        vre = re.compile(vpat, re.IGNORECASE if term != "vpi" else 0)
        for m in re.finditer(tpat, body, re.IGNORECASE if term not in ("vpi", "vpil", "er") else 0):
            w0, w1 = max(0, m.start() - 80), m.end() + 120
            if term == "vpi" and re.match(r"\s*[·⋅×x*]?\s*L\b", body[m.end() : m.end() + 4]):
                continue
            v = vre.search(body, w0, w1)
            if not v:
                continue
            span = CTX_SPAN.get(term, 250)
            if (
                ctx
                and not title_mod
                and not re.search(ctx, body[max(0, m.start() - span) : m.end() + span], re.IGNORECASE)
            ):
                continue
            if term == "eo_bw":
                near = body[max(0, m.start() - 100) : m.end() + 100]
                if PD_NEAR.search(near) and not re.search(MODCTX, near, re.IGNORECASE):
                    continue
            key = (term, v.start())
            if key in seen:
                continue
            seen.add(key)
            kind = classify(body, min(m.start(), v.start()), max(m.end(), v.end()))
            if kind == "own":
                s.own[term] += 1
                s.locs.setdefault(term, [])
                pg = page_at(idx, m.start(), corpus)
                if pg not in s.locs[term]:
                    s.locs[term].append(pg)
            elif kind == "cited":
                s.cited[term] += 1
            elif kind == "setup":
                s.setup[term] += 1
    # bare V.cm / V.mm values count as VpiL even without the V_pi symbol nearby (unit is modulator-specific)
    for v in re.finditer(VPIL_UNIT, body):
        if ("vpil", v.start()) in seen:
            continue
        seen.add(("vpil", v.start()))
        kind = classify(body, v.start(), v.end())
        if kind == "own":
            s.own["vpil"] += 1
            pg = page_at(idx, v.start(), corpus)
            s.locs.setdefault("vpil", [])
            if pg not in s.locs["vpil"]:
                s.locs["vpil"].append(pg)
        elif kind == "cited":
            s.cited["vpil"] += 1
    for st, pat in SUBTYPES.items():
        s.subtypes[st] = len(re.findall(pat, body, re.IGNORECASE if st != "eam" else 0))
    s.mentions = len(re.findall(MENTION, body, re.IGNORECASE))
    s.eo_mech = len(EO_MECH.findall(body))
    s.tuner = len(TUNER.findall(body))
    # distinct bracket citation numbers; crystal directions such as [110] add only a few
    s.n_cites = len({int(x) for x in re.findall(r"\[\s*(\d{1,3})\s*[\],–\-]", text)})
    head = re.sub(r"\A---\n.*?\n---\n", "", body, count=1, flags=re.DOTALL)[:3000]
    s.review_text = bool(REVIEW_TEXT.search(head))
    s.fab = len(FAB.findall(body))
    s.abstract_mod = bool(re.search(MENTION + "|" + "|".join(SUBTYPES.values()), head, re.IGNORECASE))
    return s


CAP_MEDIUM = {"no_modulator_in_title_or_abstract"}  # every other flag caps at low


def flags_of(s: Scan, title: str) -> list[str]:
    """Reasons that cap the priority (CAP_MEDIUM: at medium; others: at low)."""
    out = []
    if REVIEW_TITLE.search(title) or s.review_text or s.n_cites >= 90:
        out.append("review")
    if s.tuner >= 2 * max(s.eo_mech, 1):
        out.append("tuner_not_eo")
    if TITLE_NONMOD.search(title) and not TITLE_MOD_STRICT.search(title):
        out.append("title_pd_or_laser")
    if s.fab < 2:
        out.append("no_fabrication_terms")
    if s.eo_mech < 2 and not TITLE_MOD.search(title):
        out.append("no_eo_mechanism")
    if not TITLE_MOD.search(title) and not s.abstract_mod:
        out.append("no_modulator_in_title_or_abstract")
    return out


def score_of(s: Scan, title: str) -> float:
    sc = sum(WEIGHT[t] * min(n, 4) for t, n in s.own.items())
    sc += 0.3 * min(sum(s.cited.values()), 10)
    sc += 0.1 * min(s.mentions, 30)
    if re.search(r"modulat", title, re.IGNORECASE):
        sc += 4.0
    return round(sc, 1)


def priority_of(s: Scan, score: float, title: str, th: argparse.Namespace) -> tuple[str, str]:
    strong = sum(n for t, n in s.own.items() if t in STRONG)
    own = sum(s.own.values())
    kinds = sum(1 for t in STRONG if s.own[t])
    tmod = bool(TITLE_MOD.search(title))
    flags = flags_of(s, title)
    if set(flags) - CAP_MEDIUM:
        if own >= th.low_own and score >= th.low_score:
            return "low", "capped at low: " + "+".join(flags)
        return "", "below thresholds"
    if flags and strong >= th.capped_med_strong and score >= th.med_score:
        return (
            "medium",
            f"capped at medium: {flags[0]}; own strong hits >= {th.capped_med_strong}; score >= {th.med_score}",
        )
    if flags:
        if own >= th.low_own and score >= th.low_score:
            return "low", f"capped at low: {flags[0]} with own strong hits < {th.capped_med_strong}"
        return "", "below thresholds"
    if tmod and strong >= th.high_strong and score >= th.high_score:
        return "high", f"title names a modulator; own strong hits >= {th.high_strong}; score >= {th.high_score}"
    if kinds >= 2 and strong >= th.high_strong + 2 and score >= th.high_score:
        return "high", f"own hits of >= 2 strong terms (>= {th.high_strong + 2}); score >= {th.high_score}"
    if strong >= th.med_strong and score >= th.med_score:
        return "medium", f"own strong hits >= {th.med_strong}; score >= {th.med_score}"
    if own >= th.low_own and score >= th.low_score:
        return "low", f"own hits >= {th.low_own}; score >= {th.low_score}"
    return "", "below thresholds"


def subtypes_of(s: Scan) -> list[str]:
    st = [k for k, n in s.subtypes.most_common() if n >= 2]
    if "iq_mzm" in st and "mzm" in st:
        st.remove("mzm")
    return st[:3] or ["other"]


def norm_title(t: str) -> str:
    t = unicodedata.normalize("NFKD", t).lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def ofc_texts(d: Path) -> dict[str, Path]:
    out: dict[str, Path] = {}
    for p in sorted(d.glob("*.md")):
        out.setdefault(p.name.split("-", 1)[0], p)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--lit-dir", type=Path, default=ROOT / "references", help="lit text cache root (read-only)")
    ap.add_argument(
        "--ofc-dir", type=Path, default=None, help="OFC extracted texts (default: inputs.yaml ofc_text_dir)"
    )
    ap.add_argument("--high-strong", type=int, default=2)
    ap.add_argument("--high-score", type=float, default=12.0)
    ap.add_argument("--med-strong", type=int, default=1)
    ap.add_argument("--med-score", type=float, default=6.0)
    ap.add_argument(
        "--capped-med-strong", type=int, default=3, help="own strong hits for medium when a medium cap flag is set"
    )
    ap.add_argument("--low-own", type=int, default=1)
    ap.add_argument("--low-score", type=float, default=3.0)
    ap.add_argument("--limit", type=int, default=0, help="scan only the first N papers per corpus (pilot)")
    args = ap.parse_args()
    ofc_dir: Path = args.ofc_dir or input_path("ofc_text_dir")
    with RunLog("scan_modulator_candidates", args.dry_run) as log:
        log.info(f"lit_dir={args.lit_dir} ofc_dir={ofc_dir}")
        sources = read_csv(REGISTRY / "sources.csv")
        comps = read_csv(ROOT / "data" / "components" / "components.csv")
        n_comp: Counter[str] = Counter(c["source_id"] for c in comps)
        n_modrow: Counter[str] = Counter(
            c["source_id"]
            for c in comps
            if c["class"].startswith("modulator") or re.search(r"modulat", c["label"] + " " + c["notes"], re.IGNORECASE)
        )
        ofc_files = ofc_texts(ofc_dir)
        rows: list[dict[str, object]] = []
        skipped: Counter[str] = Counter()
        per_corpus: Counter[str] = Counter()
        for src in sources:
            corpus = src["corpus"]
            if corpus not in ("lit", "ofc2026"):
                continue
            if args.limit and per_corpus[corpus] >= args.limit:
                continue
            sid, nid = src["source_id"], src["native_id"]
            base: dict[str, object] = {
                "corpus": corpus,
                "source_id": sid,
                "title": src["title"],
                "year": src["year"],
                "existing_components": n_comp[sid],
                "existing_modulator_rows": n_modrow[sid],
            }
            if corpus == "ofc2026" and src["same_as"].startswith("eo:"):
                rows.append({**base, "status": "covered_eo", "same_as": src["same_as"], "priority_rule": "same_as eo"})
                skipped["ofc_covered_eo"] += 1
                continue
            path = args.lit_dir / nid / "text.md" if corpus == "lit" else ofc_files.get(nid)
            if path is None or not path.exists():
                skipped[f"{corpus}_no_text"] += 1
                log.event("paper", "no_text", source_id=sid)
                continue
            per_corpus[corpus] += 1
            s = scan_text(path.read_text(errors="ignore"), "lit" if corpus == "lit" else "ofc", src["title"])
            score = score_of(s, src["title"])
            pr, rule = priority_of(s, score, src["title"], args)
            locs = []
            for t, _ in s.own.most_common():
                locs.append(f"{t} {','.join(s.locs.get(t, [])[:3])}")
            terms = [f"{t}:{n}" for t, n in s.own.most_common()]
            terms += [f"cited_{t}:{n}" for t, n in s.cited.most_common(2)]
            rows.append(
                {
                    **base,
                    "status": "queued" if pr else "not_queued",
                    "score": score,
                    "own_result_hits": sum(s.own.values()),
                    "own_strong_hits": sum(n for t, n in s.own.items() if t in STRONG),
                    "cited_hits": sum(s.cited.values()),
                    "setup_hits": sum(s.setup.values()),
                    "modulator_mentions": s.mentions,
                    "top_terms": ";".join(terms),
                    "example_locators": "; ".join(locs[:4]),
                    "suggested_subtypes": ";".join(subtypes_of(s)),
                    "flags": ";".join(flags_of(s, src["title"])),
                    "eo_mech_terms": s.eo_mech,
                    "tuner_terms": s.tuner,
                    "fab_terms": s.fab,
                    "priority": pr,
                    "priority_rule": rule,
                }
            )
            log.event("paper", "scanned", source_id=sid, score=score, priority=pr)
        rows.sort(key=lambda r: (str(r["corpus"]), -float(str(r.get("score") or 0))))
        queue = [r for r in rows if r["status"] == "queued"]
        order = {"high": 0, "medium": 1, "low": 2}
        queue.sort(key=lambda r: (order[str(r["priority"])], -float(str(r["score"]))))
        cnt = Counter((str(r["corpus"]), str(r["priority"])) for r in queue)
        log.info(
            f"scanned {dict(per_corpus)}; skipped {dict(skipped)}; queued {len(queue)}: {dict(sorted(cnt.items()))}"
        )

        # EO candidate index minus distilled papers
        papers = {p["paper_id"] for p in read_csv(eo_data() / "papers.csv")}
        cands = [c for c in read_csv(eo_data() / "candidates.csv") if c["paper_id"] not in papers]
        by_doi: dict[str, list[str]] = {}
        by_arx: dict[str, list[str]] = {}
        by_title: dict[str, list[str]] = {}
        for src in sources:
            if src["doi"]:
                by_doi.setdefault(src["doi"].lower().strip(), []).append(src["source_id"])
            if src["arxiv_id"]:
                by_arx.setdefault(re.sub(r"v\d+$", "", src["arxiv_id"].strip()), []).append(src["source_id"])
            nt = norm_title(src["title"])
            if len(nt) >= 20:
                by_title.setdefault(nt, []).append(src["source_id"])
        qinfo = {str(r["source_id"]): r for r in rows}
        src_by_id = {x["source_id"]: x for x in sources}

        def text_cached(sid: str) -> bool:
            corpus, _, nid = sid.partition(":")
            if corpus == "lit":
                return (Path(args.lit_dir) / nid / "text.md").exists()
            if corpus == "ofc2026":
                return nid in ofc_files
            if corpus == "eo":
                return (eo_references() / nid / "text.md").exists()
            return bool(src_by_id[sid]["text_cached"] == "true")

        eo_rows: list[dict[str, object]] = []
        for c in cands:
            hits: dict[str, str] = {}
            for sid in by_doi.get(c["doi"].lower().strip(), []) if c["doi"] else []:
                hits.setdefault(sid, "doi")
            for sid in by_arx.get(re.sub(r"v\d+$", "", c["arxiv_id"].strip()), []) if c["arxiv_id"] else []:
                hits.setdefault(sid, "arxiv")
            for sid in by_title.get(norm_title(c["title"]), []):
                hits.setdefault(sid, "title")
            lit = [sid for sid in hits if sid.startswith("lit:")]
            lit_text = any((args.lit_dir / sid.removeprefix("lit:") / "text.md").exists() for sid in lit)
            cached = [sid for sid in sorted(hits) if text_cached(sid)]
            q = [qinfo[sid] for sid in hits if sid in qinfo]
            eo_rows.append(
                {
                    "paper_id": c["paper_id"],
                    "title": c["title"],
                    "year": c["year"],
                    "doi": c["doi"],
                    "arxiv_id": c["arxiv_id"],
                    "device_class_guess": c["device_class_guess"],
                    "eo_priority": c["priority"],
                    "access_guess": c["access_guess"],
                    "cached_in_repo": bool(hits),
                    "matched_source_ids": ";".join(sorted(hits)),
                    "match_method": ";".join(sorted(set(hits.values()))),
                    "lit_text_cached": lit_text,
                    "text_cached_sources": ";".join(cached),
                    "backfill_status": ";".join(f"{x['source_id']}={x['status']}:{x.get('priority', '')}" for x in q),
                }
            )
            log.event("eo_candidate", "matched" if hits else "absent", paper_id=c["paper_id"], hits=sorted(hits))
        n_cached = sum(1 for r in eo_rows if r["cached_in_repo"])
        n_lit = sum(1 for r in eo_rows if r["lit_text_cached"])
        log.info(f"EO candidates not distilled {len(eo_rows)}; cached in repo {n_cached}; lit text {n_lit}")
        if args.dry_run:
            return 0
        qcols = [
            "corpus", "source_id", "title", "year", "score", "own_result_hits", "own_strong_hits", "cited_hits",
            "setup_hits", "modulator_mentions", "top_terms", "example_locators", "existing_components",
            "existing_modulator_rows", "suggested_subtypes", "flags", "eo_mech_terms", "tuner_terms", "fab_terms", "priority",
            "priority_rule",
        ]  # fmt: skip
        write_csv(OUT / "queue.csv", qcols, queue)
        write_csv(OUT / "scan_all.csv", ["status", "same_as", *qcols], rows)
        ecols = [
            "paper_id", "title", "year", "doi", "arxiv_id", "device_class_guess", "eo_priority", "access_guess",
            "cached_in_repo", "matched_source_ids", "match_method", "lit_text_cached", "text_cached_sources",
            "backfill_status",
        ]  # fmt: skip
        write_csv(OUT / "eo_candidates_status.csv", ecols, eo_rows)
        log.info(
            f"wrote queue.csv ({len(queue)}), scan_all.csv ({len(rows)}), eo_candidates_status.csv ({len(eo_rows)})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
