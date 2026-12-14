# talk_p1_chambers extraction report (2026-12-13)
Talk: IEEE REPP 2026 keynote, James Chambers (NVIDIA), "Failure Analysis in the AI Era: Ensuring Reliability at Scale". Route mixed, 46 slides, 2-up handout (23 pages). Dry-run: 20 findings, 6 citations, 0 errors.

## Counts
kind: roadmap 11, lesson 4, test_method 3, performance_value 2 (total 20).
basis: speaker_statement 18, relayed 2, speaker_data 0, standard 0.
Citations 6 (unresolved, none in registry): 1 route none (Hammersley, Kinetic 2026), 5 route packaging_atlas. Component rows: none.

## Slides skipped and why
- 1-3 organizer slides; 4 title; 45 call to action (generic); 46 closing logo.
- 5, 6, 8, 9, 10, 21: AI demand, industrial revolution and CUDA software context; no optics, no reliability numbers.
- 7: chart area blank in the PDF (likely embedded video).
- 15: gigawatt data-center sites (1.2 GW Abilene, 2 GW Cartersville, 1.1 GW Las Vegas); power context, neither optics nor packaging.
- 24, 27, 32, 37, 40: repeats of slide 23 (section divider).

## For the advanced-packaging-atlas (17)
- 12-14: reticle-limit GPU area; advanced packaging extends transistor count; thousands of GPUs run as one workload.
- 18 (bullets): AI workloads expose subtle silicon defects; process and packaging advances need new FA techniques.
- 22: reliability-by-design cycle.
- 23: four shifts in FA; backside power and die stacking remove optical fault-isolation access.
- 25: optical FI today (PEM with LN2-cooled InGaAs, 1064 nm DLS at 1.5 mW, LVP/LVI, 3.3 NA broadband SIL).
- 26: backside metal and stacking block emission and SIL/laser paths; LIT, TLS, e-beam probing, XADA as replacements.
- 28-29: DFT-guided FIB access (Acharya et al., ISTFA 2026).
- 30-31: netlist correlation from I/O failure to emission site (~300 GB, 4 h ingest, ~90 s to path; Bhattacherjee et al., ISTFA 2026).
- 33: FA challenges (heterogeneous integration, trillions of transistors, buried defects).
- 34: ML-predicted EOTPR waveforms from CAD-derived features (Bhattacherjee et al.).
- 35: autoencoder defect detection on CAFM/SEM (Solovey et al., ISTFA 2024/2025/2026).
- 36: GenAI-written SEM voltage-contrast anomaly app.
- 38: LVx/PEM thinning to ~35 um, thickness variation, FIB trenches for eBP (Schlangen et al., CAM 2026).
- 39: extracting a 2500 mm2 CoW from an organic-substrate package; adaptive milling cuts thickness variation from >200 um to <50 um over ~50 mm, 9 layers exposed (Yuan et al., ISTFA 2026).
- 41: backside-power FA flow, about 2-6 days (flip chip today) vs at least 6-8 days (Schlangen et al.).
- 42: fast single-die packaging for FA; CoWoS packaging takes several weeks; wafer-level FA limited (Schlangen et al.).
- 44 (design and product/package columns): design for diagnosability, reuse of DFT/layout/netlist data, loop-surviving test modes, warpage-aware design, FA-friendly test vehicles, tool-dockable power and cooling.

## Values not entered and why
- 17: racks (Oberon NVL72/NVL576/ETL256), HBM, LP30/35/40, CPUs, BlueField are not optics. CX10 has no printed speed.
- 18: intermediate chart points (such as 500 dppm/year) have no printed value.
- 9 "$100T" and 10 demand multipliers: not optics or reliability.

## Missing standards / orgs
- Standards: none cited.
- Orgs: Siemens EDA appears only in a citation (slide 28); not checked against the organizations registry.

## Judgment calls
1. Slide 17: non-CPO rows (NVLink 5/6/7, Spectrum5, CX8, CX9) entered as the baseline the three CPO rows extend (NVLink 8 CPO with Feynman, Spectrum6 102T, Spectrum7 204T). "51T/102T/204T" as Tb/s and "800G/1600G" as Gb/s, printed form in notes; NVLink GB/s per GPU or per switch not printed; years not on slide 17 (notes point to the slide 16 timeline).
2. Slide 18 MTBF: only points on a printed marker or gridline, approx: 1 year at 10 dppm/year and 1 day at 1 dppm/year for the whole system; performance_value, speaker_statement (model output, not fleet data).
3. Slide 19 relayed (Hammersley); slide 20 repeats its "about 8x more failure modes per nine" model without a Source line: speaker_statement with a note.
4. Slide 38 is a finding (its package cross-section includes a CPO die among parts blocking backside access); slide 42 went to the packaging list.
5. Slides 25-26: optical fault isolation shines light on silicon dies, not on optical parts: packaging list.
6. "DVS" expanded as dynamic voltage stress (not expanded on the slide).
7. Kinetic 2026 venue not identified offline; typed other, route none.

## Text-layer issues
Ligature damage (RevoluƟon, detecƟon, Signiﬁcant); slide 17 text layer loses the generation panels (panel membership from the PNG); slide 18-19 chart values read from the PNGs.
