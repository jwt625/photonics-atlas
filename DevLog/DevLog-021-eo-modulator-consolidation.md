# DevLog-021: EO modulator atlas consolidation (modulator family)

Started 2026-12-02. Owner request: consolidate eo-modulator-atlas into this repo as one class of components;
re-ingest its papers where items or specs (e.g. extinction ratio) are missing; papers not local -> NAS backup notes.

## Owner decisions (2026-12-02)

| id | question | answer |
|---|---|---|
| U21-1 | Sim engine (engine/, sims/, /sim, validation/) | data only; the sim stays in eo-modulator-atlas |
| U21-2 | EO repo and site afterwards | freeze its data tables, README note + app banner pointing to this atlas; nothing deleted |
| U21-3 | lit / OFC papers whose modulators were skipped (old hard rule 2) | EO papers converted and re-ingested now; lit + OFC corpora scanned and queued as back-fill batches, run later |

## State found (2026-12-02)

- eo-modulator-atlas: 235 papers, 521 device rows (mzm 321, ring 66, eam 35, phase_shifter 31, resonator 28,
  iq_mzm 24, free_space 10, other 6), wide schema (85 columns) plus per-field evidence YAML (6,022 entries with
  basis / locator / note, 165 `derived` entries with formula and inputs); ER filled on 190 rows. 463 candidates.
  People, affiliations and orgs were already read through `adapters/eo.py`; 308 non-modulator side components from
  EO papers are already in `data/components` (`eo:` sources, `host_device_ids` = EO device ids).
- This repo had no modulator class: D31 and distill hard rule 2 kept modulator metrics in the EO atlas, so lit / OFC
  batches skipped every modulator.
- PDFs: 233 of 235 EO papers cached locally (`references/<paper_id>/source.pdf|html`). Missing: `li2026a` (OFC 2026
  W1A.5) and `qiu2026` (OFC 2026 Th4B.3). NAS backup of 2026-11-12 (`atlas_local_data_2026-11-12/
  eo-modulator-atlas__references.tar`, per-file hash list) holds only `crossref.json` for both, so no PDF there;
  the OFC 2026 corpus has both as extracted text (`PlayGround/20260320_OFC/extracted_text/W1A.5-*.md`, `Th4B.3`),
  which the EO rows were distilled from. The OFC PDF archive (2026-07-09 tar on the NAS) is not mounted; not needed.
- 48 EO paper ids equal existing lit reference folder names (different papers), so EO references get their own
  folder: `references/eo/<paper_id>/`.
- Disk: 1.3-1.5 GiB free. EO references (3.4 GB) are copied with APFS clones (`cp -c`, no extra space).
- A day-219 caching session runs in the main checkout; this work runs in a git worktree (branch
  `eo-consolidation`) and merges after the day-219 commit.

## Decisions

| id | decision |
|---|---|
| D1000 | New family `modulator` (subtypes `mzm`, `iq_mzm`, `ring`, `cavity`, `eam`, `phase`, `free_space`, `other`). EO `resonator` (photonic-crystal, FP and coupled-ring cavities driven electro-optically) -> `cavity`; EO `phase_shifter` -> `phase` (the `phase_shifter` family stays non-EO). Supersedes D31 and distill hard rule 2. |
| D1001 | One EO device row -> one component row `cmp_<paper_id>_mod_<suffix>` (suffix = device id after `<paper_id>-`, `-` -> `_`). EO rows are split by drive configuration and Vpi convention, so the row stays the unit (exception to c1, documented). `host_device_ids` of the modulator row = its own EO device id (provenance; not served). |
| D1002 | New table `component_attributes.csv` (component_id, attribute, value, basis, locator, notes) for categorical / text facts that are not numbers; attribute registry in `component_parameters.yaml` (`attributes:` with kind enum or text, classes, values). Modulator attributes: eo_material, eo_effect, integration, electrode_type, drive, vpi_convention, temperature_class, crystal_cut, waveguide_orientation, electrode_metal, substrate, modulation_format, driver, physical_device. |
| D1003 | Numeric EO columns -> metric rows (parameter map in `scripts/eo_convert_devices.py`). Basis, locator and note per value from the evidence YAML; `derived` entries -> basis derived, locator of the first input, formula in notes; a value whose evidence locator names no main-text page (supplement, figure-only, OFC text) is not entered and goes to `pending.csv` for the re-ingestion pass. `eo:` locators may be `p.~N` for the two EO OFC papers without a cached PDF (located in the OFC extracted text). EO basis `predicted` -> `simulated`. |
| D1004 | Vpi: `v_pi_v` (EO dc, <= 1 GHz) and new `v_pi_rf_v` (> 1 GHz, frequency in condition); `vpi_l_v_cm`, `vpi_l_rf_v_cm`; `vpi_mzm_pushpull_dc_v` -> `v_pi_v` with condition "push-pull MZM equivalent". `bias_for_vpi_v` -> `bias_v`. Convention is the `vpi_convention` attribute. |
| D1005 | ER: static and resonance-dip ER -> `extinction_db` (er_type in condition); dynamic (eye) ER -> new `dynamic_extinction_db`; er_type unspecified -> `extinction_db` + condition "type not stated". |
| D1006 | Bandwidth: `bw3db_ghz` (reference frequency in condition, `bw_measured_to_ghz` in condition), new `bw6db_ghz`, `eo_rolloff_db` (frequency in condition). `bw_method` -> metric `method`; enum extended with eo_s21, sideband, link_eoe, photon_lifetime_estimate, optical_linewidth, indirect. |
| D1007 | Loss: `il_onchip_db` -> `insertion_loss_db` with scope device_total (device_total), per_component (phase_section_only, note), on_chip_excess (excess_over_reference), device_total + note (free_space), unspecified (undefined); includes / excludes copied. `il_fiber_to_fiber_db` -> `insertion_loss_db` scope fiber_to_fiber. |
| D1008 | Unit conversions (length mm -> `length_um`, energy fJ/bit -> `energy_pj_per_bit`, tuning nm/V -> `tuning_efficiency_pm_per_v`) follow D157 / D256: basis `derived`, the EO value and its basis in notes; the re-ingestion pass restores the basis where the paper prints the stored unit. |
| D1009 | Row wavelength / band / temperature are copied to each performance metric; `wavelength_inferred` true with the note "device operating wavelength" unless the evidence entry of the value states it. Row `statistic` applies to the headline performance metrics. Row qualifiers (`field:op`) -> metric qualifier. |
| D1010 | EO data moves in as a frozen snapshot `data/eo/` (papers, devices, candidates, organizations, org_sites, author_affiliations, paper_authors, people, evidence/); `adapters/eo.py` and the benchmark read it there. `devices.csv` stays as the import record behind `host_device_ids`; modulator values are edited only in `data/components`. Source ids `eo:<paper_id>` are kept. |
| D1011 | Re-ingestion: every EO paper gets a gap-fill pass (agent reads text + figures + its converted rows; adds missing metrics and operating points, values the EO row held only in notes, missing side components; corrects mismatches) as `patch.yaml` per batch, then a fresh-context audit, as for the lit batches. |
| D1012 | Pilot rulings (eo_gf_01 / 02): fab stays empty without a naming fabrication sentence even when all authors are at a foundry (gong2026, D80b; the benchmark affiliation rule may place it); a single passive MZI fringe extinction is not entered (tobing2026); measurement support is not a facility (zhang2023); material-only papers and EO transducers without a device modulation result get no modulator row (chelladurai2025, holzgrafe2020); no second fab for first-person poling without a named org (kieninger2020); population statistics as mean + n_samples + std row (kieninger2020, added in its audit); tiberi2026 40 Gb/s rows kept unless the audit shows the eye is from tiberi2025 (D259). |
| D1013 | Registry after the pilot: modulator allowed for radius_um, gap_nm, slot_width_nm, period_nm, crosstalk_db, delta_neff, photon_lifetime_ns, linewidth_pm, q_intrinsic, tuning_power_mw; new tdecq_db, oma_dbm, vpi_l_alpha_v_db. `eo:` locators may also be `pNA` (OFC abstract, D4). Coordinator sweep after the merge: device-layer thickness of Si / GeSi / InP / GaAs modulators moves from eo_film_thickness_nm to core_thickness_nm. |
| D1014 | Brief after the pilot: geometry basis rule (design_target unless measured, D402), restore-basis follows rule 4, population statistics, papers with no converted row, basis_conflicts.csv as an input; `patch_component_staging.py` parses the schema once (a check went from minutes to about 1 s). |
| D1015 | Rulings on batch reports 02-08: accepted as patched: lee2020 bandwidth basis measured (D80a), liu2026d VpiL `author_estimate` (D435), levy2026 pJ/bit deleted, li2020 ring -> `modulator.cavity`, hulyal2026 array line rate kept off the channel rows (EO (z)), zhang2026a and aimone2026 VpiL left out, liu2021 and gaier2025 without a modulator row, ummethala2021 RF loss kept with its note, tiberi2026 deletion and hu2023 kept (02 audit); a modulation depth m is entered as ER = -10 log10(1 - m), basis derived (gaier2025: 43 % -> 2.44 dB). yamaguchi2026 is a review: its rows are deleted (EO (dd)) and the two OFC papers it cites for the data (OFC 2024 M3K.4, OFC 2025 Th4D.4) go to the back-fill queue. Open until the apply step (read in the reports): kohli2025 side-component fab, soma2025 facility alias. |
| D1016 | Notes keep this atlas's vocabulary: after all patches, `scripts/eo_scrub_notes.py` rewrites EO column names in notes to this atlas's parameter names (same unit) or plain words (unit differs), and removes references to the EO schema's lettered conventions ("convention (y)"); 141 converted notes before re-ingestion. Registry `electrode_type` def in plain words (no value codes). |
| D1017 | Audit rulings 01 / 06: field-amplitude decay times are not `photon_lifetime_ns` (lin2026, left out); a calculated RC limit is not `bw3db_ghz` (zhang2023 > 1.1 THz, notes only); no new parameter for an electrode period (valdez2022, notes); valdez2022 numbers come from arXiv v1 while the source is the journal article: tag `numbers_from_arxiv_v1` as for the earlier EO rows (coordinator patch); tobing2026 side components get the batch's PHI process name (coordinator patch); a free-space cavity IL read from peak transmission is kept with its normalization note (liu2025c); the facility as both fab and facility (D448) stands. Attribute basis sweep: converted attribute rows of crystal_cut, electrode_metal, substrate, waveguide_orientation, electrode_type with basis measured go to design_target unless the note names a measurement or a batch patch set the row (`scripts/eo_sweep_attr_basis.py`; dry run 395 rows, 11 kept). `modulation_depth_pct` waits for the next registry round (ER derived meanwhile, D1015). Audit 03: gupta2023 fab and process Fraunhofer HHI kept ("generic InP foundry platform at Fraunhofer HHI", D455 / D470); bhasker2026 fab Broadcom kept as borderline with its note (fab support acknowledged, D84b / D463); D435 (a 3 dB point from a fit inside the measured range is measured) supersedes the EO audit's earlier derived ruling (lee2020). |
| D1018 | Rulings on distill 04 / 09: no values the paper does not state (valdez2023 per-device VpiL = Vpi x design length is dropped; unit conversions only, D1008); a small-signal dT/T or modulation index is not an extinction ratio (prountzou2026 0.0035 / 0.0052 dB dropped; only a full-swing modulation depth m becomes ER, D1015); a caption-vs-text contradiction leaves the value empty with both readings in the notes unless a figure settles it (mao2024 1310 vs 1330 nm, auditor checks); valdez2023 fab empty (fabrication assistance only); lee2026 40 GHz roll-off kept simulated; lee2026-e platform active-loss rows on the phase modulator kept only if the paper attributes the loss to the modulator section (auditor checks); xu2026a fab University of Michigan from 'in-house fabricated' with all authors there (auditor checks); arabjuneghani2022 centred-waveguide design row kept; mohl2025 tuning magnitudes kept with the sign reading in notes; qi2024 ER / IL / data results stay in notes (device length not stated, D159). Post-merge fix: shamsansari2021 and wang2018 side components (already merged) get fab Harvard University next to the CNS facility (D448). Registry gaps collected for a later round: phase_shift_pi for modulators, modulation depth, full-swing voltage, switching time, RF loss slope, waveguide-electrode gap, g0 / transduction efficiency. |
| D1019 | Rulings on distill 11 / 12: a VpiL, product or average the paper prints as its own measured result is `measured` (eo_gf_02 audit precedent; each batch applies it to its papers); an energy per bit that counts driver plus DC power is kept with the condition saying what is counted (kawahara2025); fab stays empty when staff are only thanked for fabrication assistance (valdez2023, valdez2023a); a stated '>110 GHz' bound is kept with qualifier gt when the trace only dips to -3 dB in ripple below it, the dip in notes (xu2026b, auditor checks); a loss-only modulator test row with a measured IL is a component (boynton2020); authors' energy estimates with a literature capacitance are `author_estimate` (kholeif2026). Registry gaps added: switching voltage (V_pi/2), SFDR, S11, RF loss per sqrt(GHz), bias drift, rise time, fsr_ghz, GHz/V tuning. |
| D1020 | Rulings on distill 13: a source conflict where one reading is repeated (abstract / caption / summary) against a single other mention keeps the repeated reading with the conflict in notes (schwarzenberger2026 PAM6 180 vs 184 GBd; refines D1018); a PDK foundry used only for the Si side of a heterogeneous device is not the modulator's fab (wu2025 CUMEC, fab empty); a Vpi the paper prints as its estimate from its own VpiL / L stays `derived` with 'estimated' quoted (yue2025 54 V); TRANSVERSE is a pilot-line programme, not an organization: no facility org, fab imec and Ghent University (zheng2026, D448); guo2026 mod_b deleted (only SSR and comb-line count, no registry parameter; restore if those are added); coupler-subtracted IL scopes kept as entered (de_embedded vs device_total with reference structure), no sweep. |
| D1021 | A `symbol_rate_gbd` row that restates an OOK / NRZ line rate as a baud (converted `derived` rows, EO rule cc) is deleted when the paper never prints that symbol rate; the component's `data_rate_gbps` row carries the result (no arithmetic of ours, D1018). A symbol rate the paper prints stays, basis measured, printed page as locator. Pending max-baud values that are OOK line rates are entered as `data_rate_gbps` (eo_gf_14). Sweep `scripts/eo_sweep_symbol_rate.py` (dry run on the unpatched batch: 1 kept, han2023 112 GBd p.6; 14 deleted; 8 left to their batch patches). |
| D1022 | The EO column `buffer_oxide_um` held both the buried oxide below the film and the buffer between waveguide and electrodes. Rows that describe the buried / lower oxide move to `box_thickness_um` (same unit); rows about the layer under the electrodes stay `buffer_oxide_um`, whose def now excludes the BOX. In `scripts/eo_sweep_geometry.py` with the D1013 core-thickness rule (dry run: 54 core, 193 BOX, 6 kept as electrode buffer, each checked by its note). Rulings on distill 10 / 14: page-less docx supplement locators `p.1 Supp. Section N` accepted; murai2025 deletions of axis readings from a simulated plot kept (Contract v5); rahman2025 fab LIGENTEC (SiN layers) kept, main-text IL statistics with the supplement values in notes; chen2022 reference-normalized IL kept device_total; lu2020 two fab orgs kept (D395); churaev2023: CMi made the SiN substrates (p.8), so CMi is fab and facility (D448, auditor applies to the modulator rows); wu2023 fab empty (Graphenea supplied material only); lotkov2024 14.6 dB on-chip IL without stated scope kept with scope undefined beside the cutback value. Post-merge fix list adds: li2026aa side components fab HUST; lotkov2024 side components fab FMN; churaev2023 side components fab CMi. |
| D1023 | Audit rulings 05 / 07: any calculated device limit (RC, velocity mismatch) stays in notes, never `bw3db_ghz` (mao2022 79.7 GHz, zhang2023 RC; generalizes D1017); a number the paper never prints is dropped (ummethala2021 '6 dB phase-section loss' = 6 dB/mm x 1 mm, D1018); yu2024 r_eff = 101 pm/V (abstract p.2, Fig. 4(d) S3) as `author_estimate`, the p.11 69 pm/V reading and the arithmetic in notes; axline2026 fab empty (no naming sentence; authors split Miraex / EPFL; acknowledgment names only a platform; D1012); ummethala2021 fab KIT ('we fabricate', 11 of 13 authors) as on its merged side row; luan2026 b radius / gap not restated: left out; niels2026 push-pull-equivalent Vpi rows on a per-arm row kept with the condition text; yamaguchi2026 rows deleted in the 05 audit patch (D1015). Decision ids in notes: the served-text scrub of `scripts/build_views.py` now removes D-ids of 2-4 digits (was 2-3), so D1000+ ids never reach the app. |
| D1024 | Correction of D1018 / D1021 / D1023 (coordinator error): SKILL.md rule 4 and Contract v4 (D80) allow `derived` for arithmetic on the source's own stated values (Vpi x length, loss per length x length, film minus etch depth, period minus bar width, an OOK / NRZ line rate as a baud), formula in notes. The rule 'no values the paper does not print, unit conversions only' is withdrawn: valdez2023 per-device VpiL and ummethala2021 6 dB phase-section loss stay (derived); D1021 no longer deletes derived symbol rates, it only sets a printed one to measured (han2023). Reverted deletions made under the withdrawn rule: eo_gf_17 fukui2025 a-m10 (gap = period - bar width), eo_gf_19 pan2021 a-m17, li2025b a-m8, b-m10 (slab = film - etch), eo_gf_05 audit ummethala2021 a-m17. Running distillers (16, 20-24) and audits (04, 15) told by message. Still standing: calculated model limits (RC, velocity mismatch) are not bw3db_ghz; small-signal dT/T is not ER; a printed value is never replaced by a recomputation (valdez2026 1.36 V cm stays unless 1.4 is printed). |
| D1025 | Rulings on distill 17 / 19 and orgs: printed aliases 'Takeda Cleanroom' (soma2025) and 'Takeda Clean Room, the University of Tokyo' (karakida2026) map to the Takeda Sentanchi Super Cleanroom (config/registry_corrections.yaml add_aliases); fukui2025 small-signal dR/R and dT/T not ER; dong2026 effective Vpi with frequency not stated kept in v_pi_v; li2025b 5.5 dB/cm deleted (main text contradicts Appendix C and Fig. 14(b), 3.71 dB/cm). Post-merge fix list adds li2025b side components fab University of Bristol; xie2024 ring fab check (City University of Hong Kong vs NFF, verify the Methods sentence); hu2026a side components process PLACE. |
| D1026 | Audit 15 rulings: bandwidths estimated from the photon lifetime / optical linewidth stay as `bw3db_ghz` with method `photon_lifetime_estimate` (the registry names that method; liu2023); calculated electrical limits (RC, velocity mismatch) stay in notes (D1023). A first-person fabrication statement ('we fabricate', first-person etch steps) with all or nearly all authors at one org sets that org as fab (celik2022 Stanford, yang2022 Peking University; as li2020, ummethala2021). luan2026a static ER = printed dB/um x 6 um kept as derived (D1024). A layer the electrodes reach through trenches is cladding (`cladding_thickness_um`), not `buffer_oxide_um` (celik2022). Post-merge fix list adds celik2022 side components (dc_5050, gc_780, ring_r120um) fab Stanford University. |
| D1027 | Audit 09 / 10 rulings: electrical rows (rf_loss_db_per_cm, z0_ohm, n_rf, capacitance_ff) lose the optical wavelength the converter copied (wavelength_inferred true): wavelength, band and the converter note cleared (`eo_sweep_geometry.py`; trial: 86 rows). An oxide between the core and a bonded EO film is neither BOX nor electrode buffer: no parameter, notes and core_material keep it (valdez2023 8 rows deleted in eo_gf_09/coordinator_fix.yaml; churaev2023 in its audit; registry gap). mao2024 keeps 1310 nm (repeated five times vs 1330 once, D1020). Notes scrub also removes internal review / batch ids ('audit F17', '(eo_gf_03, ...)'). ogiso2020 mod_a fab NTT (eo_gf_10/coordinator_fix.yaml). |
| D1028 | Audit 08 / 11 / 13 rulings: lin2025 c power handling 1.17 W deleted (sample identity not stated, D159; eo_gf_08/coordinator_fix.yaml); cai2025 fab adds CMi (acknowledgment 'The PICs were fabricated in the EPFL CMi', D448; eo_gf_04/coordinator_fix.yaml); kohli2025 side fab LIGENTEC only on the two rows with LIGENTEC SiN; chen2026 '>67 GHz' kept with gt (ripple dip as xu2026b); taghavi2026 2.1 GHz caption bandwidth deleted (not an experimental result); zheng2026 metallisation loss increment stays in notes (no parameter). ohata2026 sources (OFC 2025 Tu2J.7, ECOC 2025 W.01.02.3) queued for back-fill. The binding rulings D1015-D1028 are copied into eo-gapfill.md for later modulator batches. |
| D1029 | Audits 12 / 14 / 16 / 17 / 18 rulings. Net data rate: a net rate the paper prints as its own result is `measured` (the FEC code rate behind it is part of the stated condition, cited or not); 63 of 72 rows already were; the 5 author_estimate rows of eo_gf_12 (wang2024a, xu2026b) and the derived hillier2025 / kieninger2020 rows set measured (coordinator_fix.yaml in 02, 12, 15). A result the paper prints with 'calculated' / 'deduced' from its own measurements (li2026aa VpiL, on-chip IL) is measured, the verb quoted in notes. Fab 'nearly all authors' (D1026) applied to huang2026 b (first-person integration, 6 of 7 at SJTU); xu2026b (passive voice only), chiang2025 (6 of 8, in-house FNLC loading only) and witmer2020 (6 of 9) stay empty; tan2024 (first-person release-layer patterning, all authors at imec and Ghent) set. Accepted: kari2025 29 GHz measured (printed four times), ghavami2023 VpiL 4.5 V cm (repeated reading), valdez2026 VpiL 1.36 (printed three times), taghavi2024 AC Vpi left out (frequency unclear), li2026aa 80 GHz velocity-mismatch limit deleted. Notes scrub also removes 'rule N' and remaining decision ids at the source. Core-to-film interlayer oxide stays a registry gap (boynton2020, valdez2023a rows deleted, value in core_material). |
| D1030 | Audit 20 rulings: rakowski2026 fab org_globalfoundries on mod_a / mod_b (eo_gf_20/coordinator_fix.yaml) and the merged nisi_heater side row (fix_eo_sides): the conclusion names the maker of the device ('GlobalFoundries' second-generation micro ring modulators'), all 15 authors there; supersedes the earlier empty fab. khalil2026 side racetrack q_intrinsic stays measured (printed by the authors; the ~30 dB dip fixes near-critical coupling from the data, as ye2019 under D418); dropped from the side fix list. li2022b '>66 GHz' calculated traveling-wave response deleted (as li2026aa); li2022b 315 nm SiO2 under the electrodes is buffer_oxide_um; li2026ba width read off an SEM scale bar deleted. |
| D1031 | Audit 22 rulings: zhang2026b fab org_nstic on mod_a-c (eo_gf_22/coordinator_fix.yaml) and the three merged side rows (fix_eo_sides): 'we design and fabricate' on 8-inch wafers in a back-end-of-line CMOS foundry, all 12 authors at NSTIC. navarro2026 (theory-only paper) RC-model bandwidths on its design rows stay basis simulated: the calculated-limit rule separates limits from a measured bandwidth, and these designs have none. zhang2024 145 / 310 GHz set measured (the sweep runs 10-500 GHz; not extrapolated). he2019 side row fab confirmed. |
| D1032 | Audit 24 rulings: `bias_v` sign rule written into SKILL.md (step 4) and eo-gapfill.md: reverse bias negative, source wording in notes (the atlas already stores 350 of 355 reverse-bias rows negative); han2023 -3.5 / -4 V accepted. han2023 phase-shifter loss 5.4 dB (main text) and 3.7 dB (device B minus A, printed) are two rows with different includes, 3.7 measured; capacitance 18.6 fF basis simulated (the authors' own junction model). tran2026 VpiL 0.62 stays author_estimate (printed once, no length or method; the benchmark keeps it as author_estimate). deng2026 fab Tsinghua + IOP CAS (author contributions name who prepared the devices). Side items to fix_eo_sides: wang2024b (8 rows), zhu2022, han2023 gc process_name. |
| D1033 | Audit 23 rulings: on-chip losses that subtract a grating-coupler loss of unstated origin (hess2026 m2 / m8, wang2022 a-m4 / a-m19) are author_estimate; wang2022 a-m25 0.65 um over-cladding under the gold electrodes stays buffer_oxide_um, a-m18 2 um is the BOX (sweep). hess2026 Setup A net rates (400 / 396 Gb/s, each printed once, Fig. 2(a) shows about 378 / 385) stay out under the conflict rule; Setup B rates measured. johnson2025 family ER 'typically >= 25 dB' kept on the three 200G rows (statistic typical, ge, condition says family statement). Energy per bit from the authors' C Vpp^2/4 with an unstated capacitance: the notes' underlying basis is author_estimate (chen2025, tiberi2025 a / b; eo_gf_23/coordinator_fix.yaml); the row basis stays derived (unit conversion, D1008). wang2022 merged gc_soi fab CUMEC, si_taper_tfln stays empty (fix_eo_sides). lin2025a fab empty (only film growth first-person). |
| D1034 | Audit 21 rulings and the geometry-sweep review. Tuning efficiency: signed when the paper prints both the bias sign and the shift direction, basis measured (the sign is a stated fact, not arithmetic); otherwise the magnitude with 'sign not stated' (bao2026a -37, zhong2026 -80 pm/V; eltes2020 4.3 magnitude). eltes2020 c IL 1.6 / 0.5 dB author_estimate (coupler subtraction, called an estimate); mod_c Vpi 100 V derived from the +-50 V swing settled by Fig. 4b; feng2022 mod_b stays deleted (SFDR only; restore if an SFDR parameter is added); bao2026a platform soi kept. Side items: eltes2020 waveguide rows (already in fix_eo_sides), wolf2018a gc / mmi / strip_slot_converter process_name 'standard 248 nm DUV optical lithography process at A*Star IME' (p.4) added to fix_eo_sides after its audit. Composed 'AMF 220 nm SOI MPW' process names on 10 other atlas rows: follow-up outside this consolidation. Geometry sweep fixed after reading every BOX move <= 1 um: the classifier read 'not the BOX' as BOX and moved gate oxides; now the note's first clause naming the electrode / metal / gate oxide keeps the row as buffer, negated BOX phrases are ignored (arabjuneghani2022, gui2022, heidari2022, meng2023, wang2022 a-m25, liu2025b a-m20 kept as buffer; 0 BOX moves <= 1 um left). thiele2022 400 nm SiO2 is the buffer sputtered under the Cr / Au electrodes (p.6; note fixed in eo_gf_12/coordinator_fix.yaml); valdez2022 40 nm CMP oxide between Si and LN deleted (interlayer, D1027; eo_gf_01/coordinator_fix.yaml). |
| D1035 | Real apply and merge. eo_gf_03 added two gupta2023 butt-joint transitions as missing that data/components already holds (cmp_gupta2023_bj_passive_mod_mqw 1.5 dB, cmp_gupta2023_bj_gain_mod_mqw 0.2 dB, same locator and fab): deleted from the batch (eo_gf_03/coordinator_fix.yaml); a scan of all 17 added components found no other duplicate. yamaguchi2026 mod_a-c (review, D1015) removed from data/components with patch_component_staging on data/components (gf/delete_merged_reviews.yaml), as merge --replace cannot delete. |
| D1036 | fix_eo_sides audit ([audit](audits/2026-12-02-fix_eo_sides-audit.md); 0 wrong, 3 imprecise notes, 6 misses, audit_patch accepted). tobing2026 fab org_nstic on mod_a and its 4 side rows (p.2 'fabricated using our in-house 200 mm BEOL fabrication facilities', 20 of 24 authors at NSTIC; same line as zhang2026b, D1031). cai2025 edge_coupler / taper_sin_lt fab adds CMi (p.8), kari2025 gc process_name 'Luxtelligence open-source PDK' (p.4): copied into the batch with tobing2026 mod_a (fix_eo_sides/coordinator_fix.yaml). Open, not changed: the atlas records a named facility's parent (Harvard, CNS as facility; D848) for some papers and the facility org itself as fab for others (D448); each side row matches its own modulator rows. Process wording differences between side and modulator rows of gupta2023, larocque2024, li2026b and wu2022 left for a later process-name pass. |
| D1037 | Benchmark check after the merge (cells diffed against main 4efe4a2). Modulator bandwidth rows (`mzm_bw`, `ring_mod_bw`, `eam_bw`) get `exclude_methods: [photon_lifetime_estimate]` (new row key in build_benchmark.py): the re-ingestion added photon-lifetime limits as bw3db_ghz (D1026) and hsu2024's 50 GHz limit had replaced its measured 11 GHz. gupta2023 VpiL 0.7 V cm set measured (printed by the authors, D1029; gf/post_merge_fixes.yaml on eo_mod and data/components). Cell changes vs main, all from re-ingested values or stated fab: rakowski2026 ring bandwidth 70 (derived) -> 55 GHz (measured; 70 is author_estimate, D1030); wang2026a VpiL derived -> measured; hillier2025 0.31 V cm fills SMART InP; kohli2025 GC 2.8 dB fills LIGENTEC SiN (side fab, D1015); zhang2026b (MZM bandwidth, VpiL, ring Q_i, TFLN loss) and tobing2026 (SiN loss) leave the AMF / IME columns: their stated fab is now NSTIC (D1031 / D1036), which maps to no benchmark foundry, while main placed them through the author-affiliation fallback (D925) that applies only when no fab is stated. Two leftover 'Contract vN' references in EO modulator notes removed (gf/notes_contract_refs.yaml); the scrub now drops them. |
| D1038 | Owner 2026-12-02: (1) extraction-guide rule numbers and contract versions in notes: SKILL.md hard rule 15 (notes give the reason in plain words; no rule numbers, contract versions, decision / batch / audit ids, component ids) and an audit grep step; build_views strips 'rule N', 'skill rule N' and 'Contract vN' from served text like decision ids (served JSON: 0 left; stored notes unchanged). Cause: SKILL.md writes its own rules with '(rule 12, D80b)' citations and asks distillers to justify calls in notes; nothing forbade citing them and the served-text scrub covered decision ids only. (2) NSTIC stays in the AMF / IME benchmark column (`org_nstic` added to its orgs, config/benchmark.yaml), with the column footnote extended: NSTIC is an A*STAR national platform whose work is led by IME (A*STAR semiconductor page; NSTIC fact sheet 2024); its own 12-inch cleanroom opens in 2027, so the papers' 'in-house 200 mm BEOL facilities' are most likely IME's Fusionopolis fab (inference, not stated in the papers). zhang2026b / tobing2026 cells are back in the column. |

## Plan / TODO

- [ ] P1 Vendor `data/eo/`, clone references into `references/eo/` (at merge time, main checkout), switch adapters,
      `config/inputs.yaml`, benchmark, bench scripts, skill and batch-instruction paths.
- [ ] P2 Registry: `modulator` family, new parameters, extended classes, `attributes:` registry, attribute table in
      `components.schema.yaml`, validator rules, method enum.
- [ ] P3 Converter `scripts/eo_convert_devices.py` -> `data/_staging/components/eo_mod/`; report of unmapped
      fields and values without evidence; merge.
- [ ] P4 App: attributes in `components.json`, attribute columns and detail rows, explore modulator panels
      (VpiL vs 3-dB bandwidth, on-chip IL vs VpiL, bandwidth vs year, ER vs Vpi), tests.
- [ ] P5 Re-ingestion batches `eo_gf_NN` over the 235 EO papers (distill + audit), patches applied and merged.
- [ ] P6 Scan lit + OFC corpora (and the EO candidate list) for modulator papers -> back-fill queue file.
- [ ] P7 Skill: replace hard rule 2 with modulator rules; batch instructions; README.
- [ ] P8 EO repo: README freeze note + app banner (commit, push).
- [ ] P9 Merge to main after day 219, validate, build views, tests, fresh-context audit, commit, push.

## Progress

- 2026-12-02 21:20: survey done, owner answers U21-1..3, worktree `../photonics-atlas-eo-wt` created.
- 2026-12-02 21:25: P1 done in the worktree: `data/eo/` (8 tables, 226 evidence files, devices schema), references
  cloned to `references/eo/` (240 folders, APFS clones; only `source.json` tracked, gitignore rules added),
  `config/inputs.yaml` keys `eo_data` / `eo_references`, `paths.eo_data()` / `eo_references()`; adapters, people,
  supply scan, benchmark, bench / lit / refgraph scripts switched. The people parity test still reads the EO repo's
  `scripts/build_people.py` (the sibling repo stays as the sim repo).
- 2026-12-02 21:30: P2 done: `modulator` family (8 subtypes), 18 new parameters, 13 extended to `modulator`
  (`vpi_l_v_cm` existed for non-EO phase shifters: extended, not duplicated), `attributes:` registry (13),
  `component_attributes.csv` table + `_attribute_rules`, method enum + 6 EO bandwidth methods; `eo:` locators may be
  `p.~N`. Patch script: `add_attributes` / `delete_attributes`; merge script: optional attribute table.
- 2026-12-02 21:35: P3: `scripts/eo_convert_devices.py` -> `eo_mod/`: 521 components, 4120 metrics, 4096 attributes,
  140 pending values (80 evidence locators without a main-text page, 60 derived from such inputs); every EO column
  mapped (the script fails on an unmapped one). 15 rows have no performance metric yet (their values are pending or
  only in notes): held back. The other 506 merged into the worktree `data/components` (0 errors) for app work; the
  final merge replaces them from `eo_mod` after the re-ingestion patches. `scripts/eo_gf_check.py`: batch-only check
  (same 15 errors as the full validator, < 1 s).
- 2026-12-02 21:40: `eo_mod/basis_conflicts.csv`: 43 converted rows whose evidence basis differs from the EO
  row-level basis of the same quantity (evidence kept, per the EO schema); added to the re-ingestion tasks.
- 2026-12-02 21:45: benchmark: the four modulator rows read `source: modulator` (component rows + attributes, EO
  rules D903 kept, paper-level EO foundry as fab fallback). Before / after on the merged rows: identical cells except
  MZM VpiL hhi.inp (0.70 gupta2023 -> 0.62 tran2026), from the evidence basis of tran2026 (`derived`; row level
  `author_estimate`), which is in basis_conflicts.csv.
- 2026-12-02 21:45: re-ingestion batches: 24 batches `eo_gf_01..24` of 9-10 papers balanced by text size, EO rows and
  side components (`eo_mod/gf/batches.csv`); brief `.claude/skills/pic-component-distill/eo-gapfill.md`; SKILL.md hard
  rule 2 replaced. Pilot eo_gf_01 / eo_gf_02 dispatched with the app stream (P4) and the lit / OFC scan (P6).
- 2026-12-02 21:50: P8 edits in eo-modulator-atlas (README freeze note, header link "Data moved to Photonics Atlas",
  distill skill frozen note); committed and pushed after this repo is live.
- 2026-12-02 22:20: pilot eo_gf_01 (9 papers: +64 metrics, 91 changed, 12 components changed, 18 / 20 pending
  resolved) and eo_gf_02 (9 papers: +34 metrics, 84 changed, +1 side component, 27 fab / process changes, 1 / 1 pending
  resolved, 17 basis conflicts kept measured); both 0 errors. Rulings D1012-D1014. Next wave: audits of 01 / 02 and
  distill 03-08.
- 2026-12-02 22:15: wave 2 running (distill 04 rerun, 09-14; audits 01 rerun, 03, 06); 05, 07, 08 reports in.
  Rulings D1015; notes scrub D1016 (dry run: 125 component, 15 metric, 1 attribute notes; nothing left that names a
  lettered convention). Disk: uv cache prune and the old scratchpad freed space (owner-approved); about 5 GiB free.
- 2026-12-02 22:20: apply-step tools ready: `scripts/eo_sweep_geometry.py` writes the D1013 coordinator patch
  from the patched batch (dry run on the unpatched batch: 54 metrics, check adds no errors beyond the 15 known
  no-performance rows); `scripts/eo_scrub_notes.py` (D1016). Apply order: per batch `patch.yaml` then
  `audit_patch.yaml` (01..24), coordinator patches, sweep patch, scrub `--write`, `eo_gf_check.py` (0 errors), merge
  `--replace`.
- 2026-12-02 22:22: audits 01 (rerun) and 06 in, both 0 errors (01: +14 misses, 6 imprecise of 155; 06: +2 misses,
  2 imprecise of 115, six attribute basis fixes). Rulings D1017. Dispatched distill 15 and audit 05.
- 2026-12-02 22:23: audit 03 in (0 errors; 159 metric ops ok but 1 imprecise, 3 notes fixed, no misses; group index
  design -> author_estimate, ogiso2024 typical-value statistic). Dispatched audit 07.
- 2026-12-02 22:24: distill 04 (rerun: +49 metrics, 104 changed, +1 component) and 09 (+94, 107 changed, 8 deleted)
  in, both 0 errors. Rulings D1018. Dispatched distill 16, 17.
- 2026-12-02 22:25: distill 11 in (0 errors; +53 metrics, 116 changed, +1 component). Accepted: liu2025b fab
  empty (no naming sentence), taghavi2026 fab AMF only (coating org ambiguous), kholeif2026 energies author_estimate
  (authors' estimate with a literature capacitance), sia2022 8 V VpiL on the 7 V row with bias -8 V, didier2026
  per-film etch depths with the Methods conflict noted; taghavi2026 2.1 GHz caption bandwidth for the auditor.
  Post-merge fix list: shamsansari2021 / wang2018 side components fab Harvard University (D1018); didier2026
  side components `cmp_didier2026_tops`, `cmp_didier2026_wg_lnos_1p5um` fab ETH Zurich. Dispatched distill 18.
- 2026-12-02 22:25: distill 12 in (0 errors; +66 metrics, 92 changed, +1 component; huang2026a review gets
  nothing). Rulings D1019. Dispatched distill 19.
- 2026-12-02 22:27: distill 13 in (0 errors; +73 metrics, 88 changed, +2 side components, 1 deleted, 14 / 14
  pending resolved; ohata2026 review gets nothing). Rulings D1020. Dispatched distill 20.
- 2026-12-02 22:29: distill 10 (+85 metrics, 72 changed; 3 / 3 pending) and 14 (+123, 192 changed, 6 deleted; 29 / 29
  pending) in, both 0 errors. Rulings D1021, D1022; `eo_sweep_core_thickness.py` renamed `eo_sweep_geometry.py`;
  `buffer_oxide_um` def narrowed. Dispatched distill 21, 22.
- 2026-12-02 22:33: audits 05 (0 errors; 2 wrong fixed, 3 misses) and 07 (0 errors; 1 wrong fixed, misses:
  hu2026 TDECQ / energy / radius, yu2024 r_eff S1 / S2, li2020 CNF facility) in. Rulings D1023; build_views D-id
  scrub widened to 4 digits. Found pre-existing in main's served data (not from this work): 'rule N' (about 1,700)
  and 'Contract v7' (252) in notes; reported to the owner, not changed here. Dispatched distill 23, 24.
- 2026-12-02 22:34: distill 15 in (0 errors; +64 metrics, 91 changed, 17 component ops; chen2024 SSB-only, no row).
  Distilled before D1018: hillier2025 Vpi x L rows, ulrich2025 'as-measured' VpiL, weckenmann2026 per-subcarrier
  bauds, meng2023 VpiL, yang2022 slab subtraction sent to the audit for D1018 / D1021 enforcement (keep only if
  printed). Audits of 04 and 08-14 get the same enforcement items (valdez2023 VpiL products and prountzou2026
  dT/T ER in 09). Dispatched audit 15.
- 2026-12-02 22:35: distill 18 in (0 errors; +35 metrics, 61 changed, 11 component ops; tian2026 material-only, no row).
  For its audit: valdez2026 VpiL 1.36 -> 1.4 recomputed from a figure-label Vpi (D1018: the printed VpiL wins unless
  the paper prints 1.4). Accepted: taghavi2024 AC Vpi left out (MHz text vs GHz figure). Post-merge fix list adds
  taghavi2024 side component fab University of British Columbia. Dispatched audit 04.
- 2026-12-02 22:38: distill 17 (+63 metrics, 73 changed) and 19 (+72, 80 changed, +2 components) in, both 0
  errors. Coordinator error found: D1018's 'unit conversions only' contradicts SKILL.md rule 4; corrected as D1024,
  5 deletions reverted (checks still 0 new errors), running agents messaged, symbol-rate sweep made non-deleting.
  Takeda aliases added (D1025; apply_registry_corrections dry run: 2 changes). Coordinator scripts ruff / mypy clean.
- 2026-12-02 22:39: distill 16 in (0 errors; +50 metrics, 55 changed, +1 component, 2 deleted: kari2025 c / d isolation-only;
  yeh2026 drift study, no row; nothing to restore under D1024). Post-merge fix list adds berman2026 and xu2020 side
  components fab (see eo_gf_16 report). Dispatched audits 08, 09, 10 (briefs carry D1024).
- 2026-12-02 22:40: distill 20 in (0 errors; +73 metrics, 76 changed, +1 side component; restored its own two derived
  line-rate deletions under D1024; multani2025 transducer: side ring only; rakowski2026 fab empty). Post-merge fix
  list adds cmp_khalil2026_racetrack-m1 q_intrinsic measured -> author_estimate. Dispatched audit 11.
- 2026-12-02 22:42: audit 15 in (0 errors; 1 wrong of 177 ops fixed: meng2023 VpiL back to measured; D1024
  applied mid-audit; misses: 2 fab, luan2026a ER and energy). Rulings D1026. Dispatched audit 12.
- 2026-12-02 22:43: distill 22 in (0 errors; +86 metrics, 95 changed, +1 component THz DFG; patel2026 review and
  thureja2025 material-only: no rows). Rulings: navarro2026 model bandwidths kept as simulated; zhang2024 printed RF Vpi
  8 V kept over the Fig. 3(c) reading (about 10.5 V, notes); sun2026a / zhang2026b BOX rows via the D1022 sweep.
  Post-merge fix list adds cmp_he2019_vac_si_ln fab (Sun Yat-sen University, South China Normal University).
  Dispatched audit 13.
- 2026-12-02 22:43: distill 24 in (0 errors; +53 metrics, 47 changed, 9 component ops; wang2024b mod_c deleted, only
  a MHz/V tuning result without a parameter; han2023 11 / 11 pending). tran2026 VpiL 0.62 now author_estimate: check
  the benchmark MZM VpiL HHI cell at rebuild. han2023 5.4 vs 3.7 dB phase-shifter loss to its audit (conflict rule).
  Post-merge fix list adds wang2024b side components fab CMi / IPHYS, zhu2022 side components fab Harvard CNS (D448).
  Dispatched audit 14.
- 2026-12-02 22:44: distill 21 in (0 errors; +100 metrics, 104 changed, 19 component ops; feng2022 mod_b deleted, SFDR
  only; eltes2020 8 / 8 pending, two contradicted values empty). Ruling: tuning efficiency is signed (reverse bias
  negative) when the paper fixes the direction, else the magnitude with 'sign not stated' (mohl2025 and this batch
  are both consistent). Post-merge fix list adds eltes2020 side components fab IBM Research Zurich. Dispatched audit 16.
- 2026-12-02 22:44: audit 04 in (0 errors; 0 wrong of 175 ops; 15 printed VpiL / net rates -> measured; cai2025 IQ-row
  geometry copied from another device deleted; +1 miss mohl2025 q_intrinsic; xu2026a fab confirmed). Accepted: metal-
  induced loss kept as prop_loss_db_per_cm with the condition saying what is counted (registry gap: metal absorption).
  Scrub verified on the chen2023 vpi_convention attribute note. Dispatched audit 17.
- 2026-12-02 22:46: distill 23 in (0 errors; +90 metrics, 59 changed, 6 deleted, +3 components; sobu2026 simulation
  only, no row). All 24 distill batches done. Ruling: an on-chip loss that subtracts a coupler loss of unstated origin
  is author_estimate (rule 4; hess2026, wang2022, as xu2020). Geometry sweep keeps wang2022 a-m25 (0.65 um
  over-cladding under the electrodes) as buffer_oxide_um (checked). Post-merge fix list adds cmp_wang2022_gc_soi
  fab CUMEC (Supp. p.4). Dispatched audit 18.
- 2026-12-02 22:47: `scripts/eo_apply_all.py` (per batch patch -> audit_patch -> coordinator_fix, then the three sweeps and
  the notes scrub, then the batch check; every patch applied twice, second run must be 0). Trial on a scratch copy with
  24 patches and 7 audit patches: 0 errors (the 15 no-performance rows are all resolved), all idempotent; sweeps: 54
  core, 221 BOX, 22 kept as electrode buffer / gate oxide (each read), 390 attribute basis, 0 symbol rates (han2023
  already set by its batch); scrub leaves no lettered convention.
- 2026-12-02 22:48: audit 10 in (0 errors; 8 wrong added rows deleted: RC-model bandwidths lotkov2024 / wu2023, churaev2023
  core-to-film oxide entered as buffer; churaev2023 CMi fab added; wu2023 gate-oxide notes reworded so the sweep keeps
  them). Coordinator fix eo_gf_10/coordinator_fix.yaml: ogiso2020 mod_a fab NTT (p.2 first-person ridge fabrication,
  all authors NTT). Accepted: zhang2022 crossings measured; at the real apply every BOX move below 1 um is read.
  Post-merge list adds churaev2023 7 side components fab CMi, lotkov2024 3 side components fab FMN (confirmed ids).
- 2026-12-02 22:52: audits 08 (3 wrong), 09 (6 wrong), 11 (2 wrong), 13 (0 wrong) in, all 0 errors. Rulings D1027,
  D1028; coordinator fixes for 04, 08, 09, 10; scrub and geometry sweep extended; fix_eo_sides/ITEMS.md 24 items.
- 2026-12-02 22:56: audits 12 (3 wrong), 14 (1), 16 (0), 17 (0), 18 (1) in, all 0 errors. D1029; coordinator fixes 02 / 12 / 15;
  scrub extended (rule N, D-ids); full trial apply of 24 patches + 16 audit patches: 0 errors. Dispatching audits 20-24 and the side fix batch.
- 2026-12-02 22:58: audit 19 in (1 + 8 wrong: li2025b b-m4 coupling regime assumed -> author_estimate per D403; hu2026a
  array-level ER copied to 8 channels deleted, sentence kept in component notes), 0 errors. Side items from it sent to the
  fix_eo_sides agent: xie2024 ring fab -> HKUST NFF (CityU rests on staff thanks), hu2026a PLACE not on dfb_butt, lee2020a
  Columbia. D403 (loss / Q_i from an assumed coupling regime = author_estimate) confirmed for the EO rows.
- 2026-12-02 23:06: audit 20 in (2 wrong), 0 errors. D1030; coordinator fix for 20; side-fix agent told (item 13 dropped, rakowski heater added).
- 2026-12-02 23:07: audit 22 in (2 wrong converted rows fixed), 0 errors. D1031; coordinator fix for 22; side items sent.
- 2026-12-02 23:07: audit 24 in (0 wrong distiller ops; converted-row fixes), 0 errors. D1032.
- 2026-12-02 23:08: audit 23 in (2 wrong), 0 errors. D1033; coordinator fix for 23. Waiting: audit 21, fix_eo_sides.
- 2026-12-02 23:12: all 24 audits in. Audit 21: 1 wrong, 0 errors. D1034. Full fresh trial apply (24 patches, 24 audit patches,
  10 coordinator fixes, 3 sweeps, scrub): 0 errors; 54 core, 196 BOX, 37 kept buffer, 86 electrical wavelength, 390 attribute basis.
  fix_eo_sides built (181 components, 33 of 34 items applied incl. later additions) and under fresh-context audit.
- 2026-12-02 23:15: eo_mod backed up (session scratchpad zip), `eo_apply_all.py --in-place` 0 errors (logs/eo_apply_all_*.log);
  data/components backed up, `merge_component_staging.py eo_mod --replace`: 528 components, 5806 metrics, 4104 attributes, 0 errors
  (logs/eo_mod_merge_*.log); yamaguchi2026 a-c deleted (logs/delete_merged_reviews_*.log); Takeda aliases applied
  (logs/registry_corrections_*.log). data/components now 9423 components / 63671 metrics / 4104 attributes. Next: fix_eo_sides audit -> merge.
- 2026-12-02 23:20: fix_eo_sides merged with --replace (185 components, 727 metrics, 6 attributes, 0 errors; logs/fix_eo_sides_merge_*.log; backup zip in the session scratchpad). Totals unchanged: 9423 / 63671 / 4104.
- 2026-12-02 23:22: validate_db 0 errors (96 warnings); build_views, build_benchmark rebuilt; served JSON has 0 D-ids, batch / audit ids or EO conventions (the pre-existing 'rule N' 1769 / 'Contract vN' 274 in non-EO notes are the open owner question). D1037.

- 2026-12-02 23:25: privacy scan of all changed / new files (local paths, e-mail, personal names, street / postal patterns): three street
  addresses in vendored data/eo/organizations.csv notes (HyperLight, NLM Photonics, NSTIC) cut to city; data/eo/org_sites.csv keeps the
  OpenStreetMap geocode labels of the snapshot (public map data, not read by the adapter, not served). Targeted pytest 46 passed;
  pnpm check 0 errors, pnpm test 723 passed, pnpm build ok (build output removed afterwards).
- 2026-12-02 23:40: D1038 done; build_views / benchmark / standalone page rebuilt; pytest views + benchmark 25 passed, vitest 723 passed, pnpm check 0 errors. Disk filled to 0 during the run (other session's full pytest in the main checkout); 7.7 GiB free again.

