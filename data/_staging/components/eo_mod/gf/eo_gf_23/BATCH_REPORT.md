# eo_gf_23 batch report (2026-12-02)

Papers: chen2025, hess2026, johnson2025, li2025a, lin2025a, park2026, sobu2026, tanaka2026, tiberi2025, wang2022.
Patch: `patch.yaml` (14 component changes, 59 metric changes, 90 metrics added, 6 metrics deleted, 3 components added,
12 attributes added). Check: `eo_gf_check.py ... --papers <10 papers>` 0 errors, second run 0 changes.
Coordinator correction received mid-run (arithmetic on the paper's own values allowed as `derived`) applied: no
converted derived row was deleted for being arithmetic; li2025a pending slab and baud entered as derived.

## Per paper

| paper | metrics added | changed | deleted | components added / changed | pending |
|---|---|---|---|---|---|
| chen2025 | 22 | 4 | 0 | 0 / 0 | 9 / 9 resolved |
| hess2026 | 4 | 3 | 0 | 0 / 1 | none |
| johnson2025 | 13 | 21 | 0 | 0 / 8 | none |
| li2025a | 7 | 7 | 0 | 0 / 0 | 2 / 2 resolved |
| lin2025a | 0 | 4 | 0 | 0 / 1 | none |
| park2026 | 7 | 5 | 6 | 1 side / 2 | none |
| sobu2026 | 0 | 0 | 0 | 0 / 0 | none |
| tanaka2026 | 0 | 3 | 0 | 0 / 0 | none |
| tiberi2025 | 29 | 11 | 0 | 2 / 0 (+12 attributes) | none |
| wang2022 | 8 | 1 | 0 | 0 / 2 | none |

### chen2025
- Pending resolved: IL of the five N70 gap variants (13.7 / 14.6 / 12.9 / 13.0 / 12.3 dB, p.3 Supp. Fig. S1(a),
  `extracted_from_figure`, scope unspecified: the paper does not say what the IL includes) and tuning of gaps 3.7-4.5 um
  (-20.15 / -17.53 / -15.36 / -11.05 pm/V, p.4 Supp. Fig. S2 labels; 11.05 also p.5 text). Signed as row a (reversed
  voltage axis, blue shift for positive voltage), basis derived because the sign is not printed.
- Added: PAM4 220, PAM6 154, PAM8 150 Gb/s and NRZ 100 Gb/s with BER (p.6-7); period 454 nm on all nine rows.
- Changed: a length 64 um -> `extracted_from_figure` (Fig. 3(b) dimension label); a-m7 note; bandwidth detuning;
  NRZ condition on the 220 Gb/s row. Converted symbol rate 220 GBd (derived from NRZ) kept.
- Not entered: footprint 57.6 um2 and corrugation depth 250 nm (no parameter); calculated >200 GHz bandwidth
  (model limit); fab (no naming sentence; NANOLN wafer is a supplier note).

### hess2026
- Fab `org_polariton`, process "Polariton plasmonic PIC platform" ("fabricated and designed by Polariton", p.1).
- Added: abstract on-chip loss 2.2 dB and fiber-to-fiber 7.8 dB at 1303.3 nm (statistic best); net 400 Gb/s
  (144 GBd PAM8, Setup B) and 338 Gb/s (184 GBd PAM4, Setup B).
- Changed: 224 GBd row is Setup A at 1305.2 nm (was 1317 inferred); 445 Gb/s net rate basis derived -> measured
  (printed own result, NGMI-based code rate); slot length 6 um -> design_target.
- Not entered (text vs Fig. 2(a) conflict, both readings in component notes): Setup A net 400 Gb/s at 160 GBd PAM8
  (figure about 378) and 396 Gb/s at 224 GBd PAM4 (figure about 385 near 216-222 GBd). AIR > 400 Gb/s and the
  normalized resonance temperature coefficient (0.048 / 0.054 per K) have no parameter.

### johnson2025
- Fab `org_amf;org_nlm_photonics` on the six fabricated rows: AMF O-band GP v4.5 dedicated 200 mm run (p.1) plus
  die-level SOH processing (OEO deposition, ALD encapsulation, poling) by NLM Photonics (p.2); process
  "AMF O-band GP v4.5 (dedicated 200 mm run)"; design rows get the process only. VLC Photonics / Keysight
  measurement help is not a facility.
- Added: Table 2 dynamic ER (200G-A Tx0 at 1.8/1.6/1.4/1.2/1.0 Vppd, Tx3; 200G-B Tx2, Tx3) with SER in condition;
  static ER >= 25 dB (typical, family-level p.2 statement) on 200G-A/-B/-C; best-channel SEPP-equivalent VpiL
  0.031 V cm (printed 0.31 V-mm, unit converted); design IL 2.4 dB on the 200G design row.
- Changed: Table 1 Vpi and bandwidth rows statistic mean (the +/- spread kept in notes: its type and channel count
  are not stated, so no std row); link rows wavelength 1310 nm stated; r33 343 pm/V derived -> author_estimate
  (assumed n and confinement); 400 um length rows -> design_target.

### li2025a
- Pending: max baud 100 -> symbol_rate 100 GBd derived (OOK line rate) plus data_rate 100 Gb/s; slab 200 nm derived
  (400 nm film - 200 nm ridge, p.6).
- Added: dynamic ER 3.8 dB (PAM4) and 3.6 dB (PAM8), PAM8 150 Gb/s, alpha VpiL 7.4 dB V (`vpi_l_alpha_v_db`, printed).
- Changed: VpiL 1.23 V cm derived -> measured (printed own result); bandwidth wavelengths 1550.5-1556.1 nm stated;
  film, under-cladding and length bases -> design_target.
- Not entered: FOM ~186 Gb/s (dB/V)/(V cm) (p.1, p.4; composite figure of merit, no parameter); static ER vs voltage
  panel of Fig. 3 (no printed value). Fabrication is in Supplementary Note V, which is not cached: fab empty.

### lin2025a
- r42 1268 pm/V derived -> author_estimate (model-matching extraction), approx qualifier removed (printed exactly);
  TE polarization on FSR and tuning; electrode length 3500 um -> design_target. Converted slab 250 nm (derived) kept.
- Fab empty: first-person film growth ("we grow", p.2) but passive device fabrication with no org named
  (question 3).

### park2026
- Fab `org_korea_institute_of_science_and_technology` on both modulator rows and the new side row: p.18 author
  contributions name four authors who fabricated the devices, all at KIST (p.1).
- Deleted from both modulator rows: ridge top width 2082 nm, etch 240 nm and the derived slab 60 nm, which are the
  PPLN-section design (p.7, Fig. 2(b)); the MZI waveguide geometry is not stated. Moved to the new side row.
- Added side component `cmp_park2026_ppln_shg` (frequency_converter.shg): normalized SHG efficiency ~0.46 %/W
  (p.25 Fig. 2(f) caption, off-chip), off-chip green power > 1 mW (p.8), poling period 2.25 um, width, etch, slab
  (derived), film 300 nm (as `core_thickness_nm`: `eo_film_thickness_nm` is not allowed for this class).
- Wavelengths 1064 / 532 nm of Vpi, IL and ER are stated (inferred flag removed).
- Not entered: rise / fall times 0.612 / 0.669 ns (registry gap).

### sobu2026
- No converted row; nothing entered. Invited OFC talk: Table 1 lists other institutions' and the authors' earlier
  transmitters (refs. 3-7); the only own result is a post-layout circuit simulation (100 Gb/s NRZ, 3.45 pJ/bit,
  SPECTRE), not a device modulation result.

### tanaka2026
- VpiL 0.43 V cm derived -> measured (printed own result, Fig. 5 label, p.2, p.3), bias -8 V and push-pull condition;
  length notes restated as design dimensions. Fab empty: "we fabricated" with authors split over PETRA, Sumitomo
  Electric, Institute of Science Tokyo, 1FINITY and The University of Tokyo; ARIM support is a programme.
- Not entered: VpiL of the 1.0 mm row (5.4 V x 1.0 mm would be 0.54 V cm, but the paper's 0.43 V cm convention on
  row a seems to use the filling-factor length; the length basis is unknown, so no computation).

### tiberi2025
- Added sibling components `cmp_tiberi2025_mod_l80` and `_l100` (Table IV data results of 80 and 100 um devices;
  gate dielectric not stated) with NRZ rates, BER in condition, unfiltered and CTLE-filtered eye ER, length, and
  the five enum attributes of the 40 um row plus format NRZ.
- Row a: data rates 50 and 60 Gb/s; Table IV eye ER at 50 / 60 / 80 Gb/s (unfiltered and filtered); BOX 2 um and
  Si 220 nm on rows a, b, c; row b dynamic ER 1 dB (Table I only, author_estimate as its other Table I rows).
- Changed: 67 GHz bandwidth derived -> measured (envelope fit meets -3 dB near 66 GHz, inside the measured range);
  80 and 40 GBd symbol rates measured -> derived (NRZ line rate, one bit per symbol); static IL / ER wavelength
  1550 nm stated; lengths -> design_target. IL 0.9 dB and ER 4 dB kept: Table I and conclusion repeat them and
  Fig. 8(b),(d) agree; p.12 text (-0.1 dB start, 4.5 dB) in notes.
- Not entered (registry gaps): modulation efficiency 0.037 / 0.01 dB/(V um), static ER slope 0.12 / 0.09 dB/um,
  active-section loss < 0.05 dB/um, gate dielectric thickness 20 / 40 nm, Fermi-level tuning ~0.64 eV (conclusions). Fab empty (SOI process cited to ref. [103]; no naming sentence).

### wang2022
- Basis conflict `cmp_wang2022_mod_a-m5` (10.2 dB fiber-to-fiber): kept measured (printed total chip loss, p.3-4).
- Added: pre-electrode IL 2 dB (couplers normalized out), dynamic ER > 8 dB and drive < 2 V for all eyes, 100 Gb/s
  OOK (BER below KP-4) and 112 Gb/s PAM4, printed 56 GBd (PAM8), over-cladding 0.65 um as `buffer_oxide_um`
  (layer between TFLN and electrodes; the converted 2.0 um buffer row is the BOX), DP-IQ 96 GBd (printed three
  times; supplement says 90 GBd, conflict in notes).
- Changed: VpiL 2.13 V cm derived -> measured (printed own result); component notes: CUMEC made only the Si
  circuits (p.4 Supp.), so the modulator fab stays empty; NanoLN film supplier noted.

## Coordinator questions

1. hess2026 Setup A net rates (400 Gb/s at 160 GBd PAM8, 396 Gb/s at 224 GBd PAM4): text and Fig. 2(a) disagree;
   left out with both readings in notes. Recommendation: keep out.
2. De-embedded on-chip IL that subtracts a grating-coupler loss of unstated origin (hess2026 2.6 / 2.2 dB, wang2022
   3 dB): an assumed input would make these `author_estimate`; left as converted (measured / derived) for consistency with
   earlier batches. Recommendation: decide once for all batches (sweep), not per batch.
3. lin2025a fab: first-person BTO growth, passive device fabrication, all authors at the National University of
   Singapore (`org_national_university_of_singapore`). Recommendation: keep fab empty (no fabrication sentence names
   the authors for the device).
4. johnson2025: family-level static ER (>= 25 dB typical, some > 40 dB) entered as `typical` with `ge` on the three
   200G PIC rows (the EO audit had left it out because the wide schema had one ER cell per row). Recommendation:
   keep, the condition says it is a family statement.
5. Side component already merged: `cmp_wang2022_gc_soi` (Si grating coupler) should get fab
   `org_chongqing_united_microelectronics_center` and a process note: the Si circuits including the grating couplers
   were patterned through the CMOS SOI foundry CUMEC (p.4 Supp. Fabrication process). Recommendation: apply in the
   post-merge fix list.
6. wang2022 now has two `buffer_oxide_um` rows until the geometry sweep: m18 (2.0 um, BOX, note "was 0.65 (top
   buffer), corrected") should move to `box_thickness_um`; the new m25 (0.65 um over-cladding) must stay.
   Recommendation: check the sweep keeps m25 by its note.
7. Converted `buffer_oxide_um` rows that are the buried oxide (chen2025 a-i 4.7 um, p.8; li2025a a-m13 3 um
   under-cladding, p.6) left for the sweep as instructed.

## Registry gaps (value, locator, proposed parameter)

- Achievable information rate: hess2026 > 400 Gb/s at 224 GBd PAM4 (p.1, p.3) -> `air_gbps` (Gb/s, AIR of the
  demonstrated signal, format and DSP in condition).
- Rise / fall time: park2026 0.612 / 0.669 ns (p.9, Fig. 3(f,g)) -> `rise_time_ns` (10-90 %, detector limit in
  condition); already listed as a gap.
- Resonance temperature coefficient normalized to linewidth: hess2026 0.048 and 0.054 per K (p.2, Fig. 1(g)) ->
  `resonance_shift_per_k_fwhm` (1/K).
- EAM modulation efficiency: tiberi2025 0.037 dB/(V um) (row b, p.12) and 0.01 dB/(V um) (row a, p.15) ->
  `er_per_v_um_db` (dB/(V um)); static ER per length 0.12 / 0.09 dB/um (p.12, Fig. 8(d)) -> `er_per_length_db_per_um`.
- Gate dielectric thickness: tiberi2025 20 / 40 nm (Table I, p.9) -> `gate_dielectric_nm`.
- Photonic-crystal corrugation depth: chen2025 250 nm (p.3 Fig. 1 caption) -> `corrugation_depth_nm`.
- Device footprint: chen2025 57.6 um2 (p.1, p.8) -> `footprint_um2`.
- Symbol error rate as a result value: johnson2025 Table 2 SER (p.3) kept in conditions -> `ser` (dimensionless).
- `eo_film_thickness_nm` for `frequency_converter.shg` (park2026 PPLN film 300 nm, entered as `core_thickness_nm`).

## Missing orgs

None needed: AMF, NLM Photonics, Polariton, KIST, CUMEC, National University of Singapore are in the registry.
