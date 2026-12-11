# DevLog-023: full-PIC micrograph candidates for layout reconstruction

| | |
|---|---|
| Date | 2026-12-06 |
| Status | Survey done, top 10 reported; waiting for owner choice and answers before any reconstruction |
| Scope | Survey the cached literature for papers with a complex, complete PIC shown as a top-view microscope picture; inspect the actual pictures; rank candidates to reverse into a hierarchical layout the way the Infinera PIC was rebuilt, for the gdsjam example gallery |
| Related | PlayGround `20261205_infinera_pic_layout` (method, harness), gdsjam `src/lib/examples/examples.ts` (gallery, entry `infinera-pic` live on prod), DevLog-022 (montage crops reused), `references/README.md` (license fields) |
| Decisions | D1250-D1269 reserved for this DevLog |

## Request (2026-12-06, Wentao)

1. Look at `PlayGround/20261205_infinera_pic_layout` and this repo.
2. Survey the repo for papers that likely contain a complex full-PIC microscope picture; inspect the actual pictures.
3. Report the top 10 candidates to put through the same procedure as the Infinera PIC (reverse the picture into a
   layout) and add to the gdsjam gallery (work in progress, already on prod).
4. Educational purpose; prioritize open-access papers. Reuse extracted figures and pictures where they exist.
5. (mid-turn) Record the request, context and candidates in DevLog-023.

## Context

- Infinera reference project: gdsfactory 9.23 hierarchical rebuild (576 cells, unit cells -> subsystems -> chip,
  optical + electrical connectivity, checker with negative tests) from one siliconpr0n micrograph of 19091 x 20000 px
  at ~0.29 um/px [estimate]. Components identified first, then built from gdsfactory cells with measured parameters;
  no pixel-traced polygons.
- gdsjam gallery: `src/lib/examples/examples.ts`, entries with id, name, category, source, attribution, sourceUrl,
  license, url, fileSizeMB, isCompressed; the Infinera entry carries license "derived reconstruction, educational use".
- Main difference from Infinera: paper figures are 0.3-3.4k px on a side (~1-10 um/px), not 19k px. Reconstruction from
  a paper is topology from the picture plus schematic, block placement from the picture, and device dimensions from the
  paper text/tables or PDK defaults (tagged assumed), at block level rather than 1:1 pixel fidelity.

## Method

1. Caption scan (`cache/pic_layout_survey/scan.py`): 2750 cached papers (`references/`, `references/eo/`) with
   `text.md`; captions with a micrograph/photo term and a chip/die/PIC term: 564 papers. Scored by system-level keywords
   (transceiver, switch matrix, phased array, processor/mesh, coherent, WDM, channel counts); paywalled without a CC
   license dropped.
2. Title sweep for system-level papers the caption scan missed (switch matrices, InP PICs, transceivers, meshes).
3. Montage crops of whole chips from DevLog-022 listed for reuse (`montage_chip_picks.tsv`, 140 picks).
4. Visual inspection: 8 read-only subagents x 9-10 papers, 72 papers (+1 duplicate line), one brief
   (`cache/pic_layout_survey/brief.md`): find the whole-die figure, view it, record kind, whole-die, native px, scale,
   die size, platform, component inventory, waveguide legibility, topology aids, scores 1-5 (complexity, legibility,
   fit), license. Coordinator viewed the top candidates' pictures before ranking.
5. Outputs (local, gitignored): `cache/pic_layout_survey/all_results.jsonl` (73 lines), `results/<group>.jsonl`,
   `crops/<paper_id>/` (high-res clips), `cands.jsonl` (caption scan).

## Top 10 candidates

um/px values are estimates from stated die size or scale bar over image px unless marked. License = license of the
cached copy per `source.json`; "restricted_local_only" means the cached copy is not redistributed, which does not stop a
derived layout being made for education (same footing as the Infinera entry).

| # | paper_id | Chip | Figure | Native px, scale | Platform | Why / limits | License |
|---|---|---|---|---|---|---|---|
| 1 | rombouts2025 | 8x8 SOA broadcast-and-select switch, 4 x 4.6 mm | Fig. 2 p2 | 1149 x 1008, ~4 um/px (no bar) | InP, SMART Photonics O-band generic | Closest to Infinera (monolithic InP, actives + passives + metal): 8 boosters, 8 1x8 MMI trees, 64 gate SOAs, shuffle crossings, 8 combiners, ~40 pads; waveguides visible beside gold; Fig. 1 topology. Limits: white block boxes drawn over the photo, dense shuffle region | CC-BY (JLT, OA) |
| 2 | hu2025a | 64x64 MEMS Benes switch, 10 x 5.3 mm | Fig. 4a p25 (+4b-d close-ups) | ~1440 x 770, ~7 um/px (500 um bar) | SiPh MEMS (SOI, EBL) | 352 switch cells, 10 shuffles with hundreds of MMI crossings, no metal over optics, every route traceable; ideal for a parametric generator. Limits: cell interior ~10 px (use 4b, SEM) | arXiv copy; published Nature Communications 2025 (license of published version not checked) |
| 3 | catalalahoz2026 | BTO field-programmable photonic gate array, 2 x 10 mm | Fig. 1(e) p3 | 2744 x 690, ~3-3.6 um/px | Si/BTO hybrid (CEA-Leti SOI + Lumiphase BTO) | 58 MMI-MZI cells, 116 BTO shifters, 34 I/O, buses and pads all legible; stitched, blue-tinted | arXiv nonexclusive |
| 4 | rizzo2023 | Kerr-comb DWDM link: Tx 4.15 x 1.1 mm + Rx 3.1 x 1.1 mm | Fig. 3(d) p5 (Tx), Fig. 6(a) p8 (Rx) | Tx 1524 x 420 (~2.7 um/px), Rx 1904 x 644 (~1.65 um/px) | SiPh, AIM Photonics 300 mm | Tx: 32 microdisk modulators in 4 banks, RMZI interleaver/de-interleaver, edge couplers, ~100 pads; Rx: 32 add-drop disks + PDs; dummy fill everywhere (as on Infinera); Fig. 3a schematic. Limits: disks ~10 px | CC-BY (Nature Photonics) |
| 5 | fandino2016 | InP microwave-photonic filter, 6 x 4 mm | Fig. 1(d) p4 | ~780 x 520, ~7.7 um/px | InP generic (PARADIGM MPW) | Mixed functions like Infinera: 2 tunable lasers, RAMZI ring filter, dual-drive MZM, phase modulator, 2x3 MZI, 4 PDs, pads; very clean dark-field image; Fig. 1(b) block schematic + 1(c) 3D layout rendering. Limit: small raster | arXiv copy, license not stated |
| 6 | rombouts2024 | 4x4 Spanke / B&S switch + test circuits, 2 x 4.6 mm | Fig. 2 p3 | 782 x 1452, ~3.2 um/px | InP, SMART Photonics O-band generic | Most legible InP picture: MMI trees, 16 SOAs, crossings, test loops, port labels i1-i4 / o1-o4, die text; schematic beside the photo. Smaller circuit | CC-BY (JLT) |
| 7 | chen2012a | 8x8 switch-and-select, 8 x 8 mm | Fig. 2(a) p4 (+2b-f zooms) | 2546 x 2585, ~3.1 um/px (assumed, no bar) | SiPh 220 nm SOI | Highest native res of the set: 16 1x8 units (112 MZI cells, 224 heaters), passive 64-path crossover network, two large fan-in/out tapers, pad rows; Fig. 1 schematic. Limits: dark photo, waveguides faint inside the crossover | Optica OA (Optics Express) |
| 8 | doerr2015 | Bell Labs DP-DQPSK silicon receiver, 4.2 x 2.0 mm | Fig. 18 p9 | 2523 x 1131, ~1.7 um/px (dimension labels) | SiPh | Clean grayscale whole die, schematic directly above: 2D grating coupler, polarization controller (3 couplers, 4 shifters), 2 MZDIs, 8 PDs, ~32 pads. Simple circuit; waveguides faint under metal | CC-BY, open_license_ok |
| 9 | eo/liu2023 | 4-channel TFLN WDM transmitter, 0.3 x 2.8 mm | Fig. 3a p6 | 3346 x 1379, ~0.96 um/px (200 um bar) | TFLN (X-cut LNOI) | Best resolution per um: 4 FP-cavity modulators, 4-stage multimode-waveguide-grating WDM filter, couplers, 8 pads; schematics with dimensions. Repetitive, 4 channels | CC-BY-4.0, open_license_ok |
| 10 | ikeda2020 | 2x2 16-channel wavelength-selective switch | Fig. 2 p3 | 1560 x 556, scale not stated (calibrate from ~500 um C-DC length, Table 1) | SiPh, 300 mm CMOS R&D line | 16 MZ switches with contra-directional grating couplers in 3 serpentine rows, 4 SSC ports; routes clearly traceable; Fig. 1 + Table 1 | Optica OA (Optics Express) |

Runners-up (fit 3): catalalahoz2026a (21-MZI non-uniform mesh, 1920 x 1080, CC-BY-NC-ND, scale bar conflicts with
dimension arrow), ashtiani2022 (photonic DNN, AMF, CC-BY, whole die small and metal-heavy, sharp block zooms),
hulme2015 (hybrid Si/III-V 2D beam scanner, most complex die seen, ~11 um/px, metal fill hides waveguides), yu2013
(8x8 AWGR + 64 rings, has a vector mask layout with scale bar), fu2023 (5-layer SiN 32x32 Thin-CLOS, stitched,
overexposed star couplers), tanizawa2015 (32x32 PILOSS, clean cell close-up only), chen2015a (9-ch bidirectional AWG +
polarization circuit), ye2023a (64-ch SiN-Si OPA, no scale).

### Owner add: 1 GHz AWG with long delay lines (2026-12-06)

Request: "a crazy AWG chip from NIST ... multiple channels to resolve 1 GHz hence having huge delay diff with spirals".

- Identified by the owner: Murakowski et al., "Ultra-Wideband RF-Photonics Technology for Microwave Spectrometry",
  IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 17, 16100 (2024), doi 10.1109/JSTARS.2024.3452033, CC-BY 4.0
  (license line on p1). Affiliations: University of Delaware and Phase Sensitive Innovations, Sandia (Michael Gehl,
  same author as gehl2017), JPL; not NIST.
  - Atlas status (before D1252): registry row `blog:murakowski2024_ultra_wideband_rf_photonics_technology_for_microwave_spectrometry`
    only (PDF hosted in the blog repo, `assets/doc/2024/Photonics_history/`); never cached into `references/`, so the
    caption scan (which reads `references/*/text.md`) could not see it. No component rows.
  - Chip (text): silicon-on-insulator AWG PIC "the size of a fingernail" for a 50 GHz band at 1 GHz increments; delay
    difference between longest and shortest arm of 1 ns or more (~8.8 cm of silicon waveguide); measured FSR 81 GHz
    (OBR, Fig. 9). Tested wafer pulled before Ge PDs and metal, so the pictured chip is passive. Channel count, arm
    count and die size not stated in the text.
  - Picture: Fig. 8 p5 "Fabricated passive AWG chip", embedded raster 1700 x 2006 px, local copy
    `cache/pic_layout_survey/crops/murakowski2024/fig8_awg_chip.png`. Color macro photo, top view, no scale bar. The die
    is filled with spiral delay lines on 11 horizontal waveguide rows, about 8 large spirals in the top row growing to
    about 20 small ones in the bottom row, ~130 in all (count by eye); NASA, PSI, Sandia and JPL logos in metal-free
    text at the bottom. Spiral turns are not resolved (diffraction-colored discs); star couplers not identifiable.
  - Fit: complexity 3, legibility 2, reconstruct fit 3; striking gallery piece. Floorplan (rows, spiral pitch and
    diameters) can be measured from the photo; spiral turn count, pitch and waveguide width are not visible and would
    come from the stated delay (~8.8 cm) and assumed SOI strip parameters, tagged assumed. Scale would come from an
    assumed die size; the paper gives none.
- Earlier closest match, cached: gehl2017, Gehl et al., "Active phase correction of high resolution silicon photonic arrayed
  waveguide gratings", Optics Express 25, 6320 (2017), doi 10.1364/oe.25.006320, Sandia National Laboratories (not
  NIST). 11 channels at 1 GHz spacing, 35 arrayed waveguides, each with two switchback (serpentine) delay sections of
  16 180-degree turns (r = 6 um, 400 nm wide in bends, 1 um wide in straights), 35 thermo-optic phase shifters, two
  star couplers, edge couplers; die ~9 x 12 mm, 1.1 cm2 (text p3-4). Delays are switchbacks, not spirals.
  - Picture: Fig. 1(a) p3, `references/gehl2017/figures/img_p03_1.png` (1512 x 1156 composite; whole-chip panel about
    1030 x 820 px, 2 mm bar, ~20 um/px by eye). Packaged chip under red illumination with wire bonds and fibers; the
    triangular delay array, both star couplers and pad rows are visible, individual switchbacks are not. Close-ups 1(b)
    phase shifter, 1(c) star coupler, 1(d) shortest switchback, 1(e) bend dimensions, all with scale bars.
  - Fit: complexity 3, legibility 2, reconstruct fit 3. Topology is simple and fully stated, so a parametric build
    (lengths from the 1 GHz FSR design, bends and widths from 1(d)/(e)) is straightforward; the whole-chip picture
    only fixes the floorplan.
  - License: Optica OA, redistribution restricted_local_only (same footing as the other Optics Express candidates).
- Related but not cached: Okamoto et al., 1-GHz-spaced 16-channel silica AWG whose arrayed waveguides wind across a
  4-inch wafer (NTT, IEEE, 2002; https://ieeexplore.ieee.org/document/1007939/), paywalled.

### Owner add: POET optical-interposer dies, weekly OFS #32 item 1 (2026-12-10)

Request: "find my blog repo and weekly-OFS-32's first item which has three PIC images. Add them to the queue, and
assess what they are". Source: blog post `_posts/2025-02-02-weekly-OFS-32.md` (jwt625.github.io), item "800G/400G
Coherent Transceiver Chip Designs" (the products are IM-DD FR4 / CWDM4, not coherent), pictures from the Super Photonics
Xiamen (SPX, the POET-Sanan joint venture) product pages; `superphotonics-ic.com` did not resolve on 2026-12-10. No
paper: identification rests on the pictures plus POET press coverage (Lightwave 2022-2023, Compound Semiconductor 2021).
All three are vendor marketing composites, 1181 x 464 px JPEG, die pasted over a stock background; license not stated
(treat as restricted, local only). Coordinator read enhanced 3-5x crops.

| Blog image | Product (best identification) | Seen on the picture | Scale |
|---|---|---|---|
| `20250125_163902_0.jpg` | POET 800G 2x400G-FR4 receive optical engine (press: octal TIA, 8 PDs, 2 demux, 15 x 5 mm) | 2 AWG demux (rainbow arm bundles, 2 dark star-coupler pads each) fed from 2 inputs on the right edge, "2XFR4" text; 8 waveguides fanned to a grey flip-chip PD-array bar (one waveguide per gap, 9 dark teardrop features beside the bar, purpose not resolved); large flip-chip die left with laser marking (TIA, backside up); pad rows on the top, bottom and left edges (not counted); a field of white square features (not counted; fill or stand-offs, not resolved); one diagonal gold line; POET logo | die 988 x 333 px, aspect 2.97 = stated 15 x 5 mm, so about 15 um/px [estimate: press die size] |
| `20250125_163902_1.jpg` | 400G FR4 transmit engine, likely POET Infinity (press: 4 x 100G PAM4 flip-chip DMLs, DML drivers, monolithic mux, 11.5 x 4.5 mm) | 4 large bare gold flip-chip sites with pre-placed solder-bump clusters on the left (dies not mounted; laser or driver sites, not resolved); a set of parallel metal buses (not counted) turning around a large dark disc (about 240 px across, about 3 mm if the press 11.5 mm width applies; not identified; the blog's "ring resonator?" is unlikely at that size); one AWG-like rainbow arm bundle at the disc's lower edge; via columns and a dense metal fan-out to pad rows on the right (bias, per the blog note) | die aspect 2.16 vs press 2.56: does not match, product unconfirmed |
| `20250125_164429_0.jpg` | 100G CWDM4 transmit engine (press: 4 flip-chip DFB / DML lasers, monitor PDs, integrated mux) | 4 laser sites at the left edge, labels "TX CH1..CH4", each with a V-shaped gold stray-light trench at the facet; 4 waveguides past a column of 4 small 2 x 2-bump sites (monitor PDs, likely) and looping into one AWG mux (4 in, 1 out) to the right edge; 2 more waveguides with small 2-pad devices at the right edge (not identified); 5 long gold trenches (stray light); bump field of 82 (one row of 7, five rows of 15; IC site, likely); 5 labelled pads on the bottom, 5 rounded pads in a column, 6 white square pads; "CC5" and POET logo | die 838 x 230 px, aspect 3.64; no stated size found |

- Fit: complexity 2 (Rx 3), legibility 2 (waveguides visible only where not under fill; AWG arm counts, star-coupler
  geometry and waveguide widths not resolved), reconstruct fit 2. Block-level only: topology from the picture and the
  press descriptions, AWG and bend parameters `[assumed]`. Lowest evidence tier of the queue (no paper, no license).
- Open: which of the three to build first, whether a vendor product without a paper is acceptable for the public
  gallery, and the license of the pictures.
- Owner review (2026-12-10), supersedes the table where they differ:
  - Pictures: "pictures are fine, they are public and this is for educational purpose, all open access." Publish as for
    the paper figures (credit + locator).
  - 800G Rx: 2xFR4 confirmed. Each AWG has long dummy ports (back-reflection reduction and local symmetry of the real
    output ports). Input side: three waveguides, two of them terminated. An isolation trench between the output ports
    of the two AWGs, apparently metal-filled, against stray-light crosstalk. The second AWG has one extra port routed
    back to the input edge. Two loopbacks with different kinds of edge coupler. Teardrops: possibly PD biasing. The
    thin die just before the TIA is the PD-array die.
  - 400G Tx: the small die at the bottom of each site is the EML die; the big bright square is a wire-bond pad or a
    decoupling capacitor. Left edge: high-speed GSG traces. Laser bias by a dense wire-bond array near the bottom right
    of each EML. A tiny monitor PD left of each laser die. The EML right ends align with the waveguides. Output facet
    tilted (vs the Rx) against back-reflection. A loopback waveguide runs all the way around the disc from the right
    edge; the AWG has two additional input ports.
  - 100G CWDM4 Tx: a tap and PD with traces for each laser; a dummy / alignment waveguide from the left edge to the
    right edge.
  - Build order: the 800G Rx first, plus one chip from the existing queue (DevLog-027).

Rejected patterns: metal or fill hides the optics (testa2018 IRIS, lu2016a, suzuki2020, abediasl2015, perez2017,
zhang2026d, sun2015 / stojanovic2018, atabaki2018); whole-die image too small (suzuki2025, seok2016, wu2023a,
atabaki2018); only packaged / oblique photos (gagino2024, feyisa2022, smit2019, konoike2022, lin2026, lin2024a, chen2025);
renderings or schematics only (qiang2018, taballione2019, santini2017, akiyama2022, roeloffzen2013); single devices
(kwon2020, cheung2022, xu2020). doerr2015 has no whole-die micrograph of a commercial coherent PIC (Luxtera die under
fill; Bell Labs transceiver only as a layout drawing). No OA paper in the corpus approaches the Infinera image resolution.

## Open questions for the owner

1. Resolution: accept block-level reconstruction (topology from picture + schematic, dimensions from text / PDK
   defaults tagged assumed) instead of 1:1 pixel fidelity?
2. License order for the public gallery: CC-BY and arXiv first, then Optica OA, then NC/ND and unknown?
3. Which candidates to run, and in what order (e.g. one InP, one switch fabric, one transceiver)?

## Decisions

| ID | Decision | Source |
|---|---|---|
| D1250 | Survey is read-only on `references/`; survey artifacts kept local in `cache/pic_layout_survey/` (gitignored), not committed | coordinator |
| D1252 | murakowski2024 cached for later ingestion (owner 2026-12-06: "cache it and queue it for ingestion later"): lists zip-backed up (`cache/literature/backup/bench_queue_20261206T085310Z.zip`); cache_list row (paper_id murakowski2024, primary_class wdm, subtype wdm.awg, classes wdm/modulator, selection_reason owner_download) and retrieval_queue row (day 200, route manual, as for zhang2026e D1067); blog PDF copied to `references/_inbox/`, `lit_ingest_inbox.py` (8 p, 45662 chars, 30 figure files, not garbled; `logs/lit_ingest_inbox_murakowski2024_*.log`); validate_db 0 errors; manual list regenerated. Not registered or distilled yet: picked up by the next ingestion of queue day 200 (`lit_register_sources.py`, `plan_batches.py 200 ...`). source.json license empty, redistribution restricted_local_only (manual-route default), although p1 prints CC-BY 4.0; the existing `blog:murakowski2024_...` registry row describes the same paper and should be reconciled at registration | owner + coordinator |
| D1253 | (owner 2026-12-06: "downselect the top 20 ... sort by resolution, and build a simple html viewer") Top 20 = the 19 survey papers with reconstruct fit >= 3 plus murakowski2024 (gehl2017, also fit 3, left out as the 21st). Local static viewer `cache/pic_layout_survey/viewer/index.html` (open from disk, no server; data inline, images in `viewer/img/`, 44 MB, gitignored because most figures are not redistributable), built by `cache/pic_layout_survey/build_viewer.py` from `all_results.jsonl` + curated um/px, chip px and image lists, template `viewer_template.html`. Default sort um/px finest first (unknown scale last); also native chip px, fit, complexity, year; text filter, CC-BY-only toggle; hover tooltip with paper, platform, figure, scale, die size, components, notes; click opens a popup with wheel zoom, drag pan, fit / 1:1, image tabs, prev / next keys and the full record. Checked by headless screenshots (grid, hover, popup, zoom), no console errors | owner + coordinator |
| D1254 | Three POET / SPX optical-interposer dies from weekly OFS #32 item 1 (800G 2xFR4 Rx, 400G FR4 Tx, 100G CWDM4 Tx) added to the queue as owner adds; block-level fit only, no paper, picture license not stated; pending owner review | owner + coordinator |
| D1251 | Ranking criteria: whole die in one real optical top view > component count and variety > native legibility of routes > topology aids (schematic, layout figure) > license tier | coordinator |

## TODO

- [x] Read the Infinera project (README, DevLog-000) and the gdsjam examples registry (2026-12-06)
- [x] Caption scan and title sweep; shortlist of 72 papers (2026-12-06)
- [x] Visual inspection, 8 subagents; results merged (73 lines) (2026-12-06)
- [x] Coordinator check of the top pictures (rombouts2024/2025, hu2025a, rizzo2023, fandino2016, chen2012a, catalalahoz2026, doerr2015) (2026-12-06)
- [ ] Owner answers to the open questions; choice of candidates
- [ ] Ingest murakowski2024 (register, distill + audit; AWG and TFLN modulator rows) with the next day-200 ingestion; reconcile with the blog: source row (D1252)
- [ ] Check the published-version license of hu2025a (Nature Communications) and fandino2016 (Nature Photonics)
- [ ] Per chosen candidate: new PlayGround project folder following the Infinera layout (config, harness, cells, subsystems, checker), then a gdsjam examples entry with attribution and license text

## Progress log

- 2026-12-10: OFS #32 item 1 (3 POET / SPX dies) assessed from enhanced crops and press coverage, queued (D1254).
- 2026-12-06: top-20 local viewer built and checked (D1253).
- 2026-12-06: murakowski2024 cached and queued (day 200, manual) for later ingestion (D1252).
- 2026-12-06: owner identified the paper (Murakowski et al., IEEE JSTARS 2024, CC-BY); found as a blog-only registry source, Fig. 8 inspected and recorded.
- 2026-12-06: owner asked to add a NIST 1 GHz AWG with spiral delays; not found as stated; closest cached match gehl2017 (Sandia, switchback delays) added with its picture assessment.
- 2026-12-06: request received; Infinera project and gdsjam gallery read; 2750 papers scanned, 564 with chip-micrograph captions, 72 inspected by 8 subagents; top 10 ranked; artifacts copied to `cache/pic_layout_survey/`.
