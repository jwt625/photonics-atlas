# Batch lit_534 report (distill, 2026-12-09)

Papers: lit:bao2019, lit:bian2023, lit:fang2008b. Totals: 7 components, 43 metric rows, 0 attributes.
Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_534 --dry-run`
-> +7 components, +43 metrics, errors 0 (the warnings printed are pre-existing rows of other papers).
Page-1 titles match the source rows (bao2019: preprint title "Laser Cavity-Soliton Micro-Combs" = listed work).
No cached file is a correction / erratum or another paper.

## lit:bao2019 (arXiv 1902.09930v2 preprint of the Nature Photonics 2019 paper)

- 1 component / 4 metrics: `cmp_lit_bao2019_sion_ring_49ghz` (resonator.ring, platform sion): FSR ~48.97 GHz
  (measured, p.10; 48.9 GHz in Supp. Table 1 p.27), linewidth < 140 MHz (measured, p.10), Q ~1.3 million (derived,
  the authors' conversion of the linewidth, unqualified -> q_loaded), beta_a ~ -20 ps2/km (author_estimate, model value
  "within our experimental constrains", p.11 / p.27). All component notes say values are from the preprint.
- Not entered:
  - The micro-comb laser itself (no laser.comb row): the laser cavity and gain are a PM Er-Yb co-doped fibre amplifier
    loop with delay line, 10 nm BPF, isolator, half-wave plate, PBS and collimators (p.10, p.23 Fig. S5); the ring is
    nested inside. Treated as a fibre laser (out of scope, as the boyraz2004 Raman fibre-ring laser and the
    fibre-laser exclusion). Its values went to the ring notes: comb span up to 50 nm (abstract, p.3, Fig. 3 p.7) at
    20 / 30 mW intra-cavity power, two solitons per round trip, strongest line < 25 % of energy, 5 % / 6 % of the
    calculated LL threshold (p.3, p.25), 150 mW at the amplifier output (p.10), 1.9 / 3.2 MHz rep-rate change (Fig. 5).
  - Supp. Table 1 linewidth 150 MHz and filter width 650 MHz: model inputs (the 650 MHz is the fibre filter, setup).
  - All Fig. 2 / Fig. 4 / Figs. S2-S4, S7 values: simulations of the laser, not ring properties.
- Fab / facility: none stated (no fabrication sentence, acknowledgment lists grants only). No missing orgs.
- Judgment calls for the auditor:
  1. Laser.comb row withheld as a fibre laser (alternative: a laser.comb row on the ring with comb_span_nm 50,
     channel_spacing / repetition rate about 2 x 48.97 GHz; the comb is generated in the ring, but gain, cavity and
     pulse formation depend on the bulk fibre loop).
  2. Platform `sion` from the preprint's "silicon oxynitride integrated resonator" (p.10); merged rows for the same
     group's doped-silica rings use `glass`. The preprint does not use the word Hydex.
  3. FSR basis `measured` (stated as the resonator property, 4 significant digits; method of the FSR value itself not
     printed; alternative `author_estimate`).

## lit:bian2023 (JSTQE 2023, invited, GlobalFoundries / Lumentum / Ranovus)

- 4 components / 9 metrics:
  - `cmp_lit_bian2023_dfb_flipchip_si_ssc` (laser.dfb, platform empty): > 14 mW into the Si WG at 100 mA, 1310 nm
    (author_estimate: "estimated through assigning various known losses", p.11; Fig. 11 about 14.2 mW); SMSR > 50 dB
    over the operating range (measured, p.11-12) and about 58 dB at 100 mA (Fig. 14); RIN <= about -150 dB/Hz
    0.1-20 GHz at -52.23 dB reflection, 25 C (Fig. 12); peak wavelength 1309.38-1309.66 nm over 10-100 mA (Fig. 13).
  - `cmp_lit_bian2023_dfb_flipchip_sisin_ssc` (laser.dfb): > 20 mW (13 dBm) into the WG with the stacked Si-SiN SSC
    (author_estimate, p.12; abstract "up to 20 mW").
  - `cmp_lit_bian2023_si_ssc` (chip_chip_coupler.butt, soi): simulated misalignment excess loss < 1.2 dB (low-power
    laser) and < 0.8 dB (high-power laser) within x +/- 1.0 um, y +/- 0.5 um (p.10, Figs. 6(a), 7(a)).
  - `cmp_lit_bian2023_si_sin_stacked_ssc` (chip_chip_coupler.butt, si_sin_multilayer): simulated overlap loss
    < 0.8 dB for both laser modes (p.12, Figs. 19(a), 20(a)), one row for the shared statement.
- Not entered: SSC conversion loss (cut-back structure Fig. 9 described, no value); angled SSC "comparable" (no value);
  "more than 1.5 dB improvement" (ratio of the two waveguide powers, notes); Si tip +/- 10 nm "comparable coupling"
  (no criterion; also no allowed parameter, see gaps); HTOL ~6000 h at 325 mA / 110 C on Si submounts (Fig. 15),
  Table I criteria (< 10 % degradation, 3000+ h, 500 h 85/85, 500 cycles -40/85 C) and Fig. 16 (no registry
  parameter; lifetime rejected earlier); laser threshold (not printed; Fig. 11 starts at 2 mW near 19 mA); Fig. 19(b)
  / 20(b) maps (no value at the window); pure-SiN SSC (Fig. 21) and 8-lambda array (Fig. 22) are concepts; the
  V-groove IOSMF and platform components (cited, no values here).
- Fab / facility:
  - SSC rows: `org_globalfoundries`, borderline (no sentence names the foundry as fabricator; "our monolithic CMOS SiPh
    platform", first-person cavity-etch description p.8, GF inline test systems p.11, acknowledgment thanks the GF team
    for development engineering support for CMS90WG and 45SPCLO, p.13; staff-thanks precedent). process_name empty:
    two technologies acknowledged, neither tied to this chip.
  - Laser rows: `org_lumentum` as vendor of the DFB laser (ref. [96] = lumentum.com; five Lumentum authors). The attach
    org is not named, so GF is not put on the laser rows. ASMPT (Amicra pick-and-place tool) is equipment, not entered.
  - No missing orgs (org_globalfoundries, org_lumentum, org_ranovus all registered; Ranovus has no stated role).
- Judgment calls for the auditor:
  1. Values kept although the paper "reviews our recent advancements" (earlier conference papers refs. [97]-[99]):
     no value sentence or figure credits them (journal-extension rule).
  2. GF fab on the SSC rows is borderline (see above); Lumentum fab on the laser rows rests on the ref. [96] citation.
  3. The 20 mW value basis `author_estimate` although the text says "measured from the WG": the only described method
     for waveguide power is loss assignment (p.11). Alternative: `measured` as printed.
  4. Two laser rows (one per SSC design) rather than one laser row with the SSC in condition.
  5. Laser platform empty: only "InGaAsP-based" is printed (no InP substrate statement).
  6. RIN row: qualifier `le` with value -150 (upper envelope of the lowest-reflection curve, figure read).

## lit:fang2008b (PTL 2008, UCSB / Intel)

- 2 components / 30 metrics:
  - `cmp_lit_fang2008b_dbr_sel` (laser.heterogeneous, platform other; same class / platform as the merged fang2008a
    DFB-SEL): threshold 65 mA, 11 mW front mirror (15 C), 11.5 mW total (author_estimate, p.1), differential efficiency
    15 % (derived, front mirror), 45 C max stage temperature (derived to K), turn-on 2.6 V, 11.5 ohm, 1597.5 nm at
    200 mA, mode spacing 0.47 nm, SMSR 50 dB, ~2.5 GHz 3-dB bandwidth at 105 mA (18 C), 2 pF -> 2000 fF (derived),
    2.5 and 4 Gb/s open eyes (ER 8.7 / ~5.5 dB in condition), 0.7 mW fiber-coupled under modulation, grating kappa
    80 /cm (measured on test structures), mirror reflectivities 97 % / 44 % (derived from tanh^2(kappa L)), geometry
    (rib 2 um / 0.7 um / 0.5 um etch derived from um, grating 25 nm etch, duty cycle 0.75 derived, lengths 600 / 300 /
    100 / 440 um), confinement 66 % Si / 4.4 % QW (simulated, method not stated).
  - `cmp_lit_fang2008b_output_facet_fiber` (fiber_chip_coupler.edge, soi): ~5 dB fiber coupling loss of the front
    output (derived: fiber-coupled L-I vs integrating sphere, p.2), per_facet, method direct.
- Not entered: hybrid-passive taper loss ~1.2 dB (cited to ref. [5], authors' platform paper; rule on cited values),
  threshold factor 2 / 1.2 (calculation with estimated properties), group index 3.86 (no laser parameter, see gaps),
  RC-limited 7 GHz (calculated), Fig. 5 inset resonance frequencies (no current labels; a D-factor would need a figure
  slope), Fig. 7 ER vs bias, Fig. 4 fiber L-I (no printed values), mirror penetration depths 61 / 42 um (calculated,
  no parameter), SU-8 "low index of 2.11" (wording unclear, no parameter), 1596 nm abstract wavelength (in notes).
- Fab / facility: empty. "fabricated on the hybrid silicon evanescent waveguide platform as described in [5]" is
  passive with no org; acknowledgment thanks individuals for discussions only. No missing orgs.
- Judgment calls for the auditor:
  1. Mirrors kept on the laser row (reflectivity_pct / kappa_per_cm with the mirror in condition, fang2008a precedent)
     instead of separate reflector.bragg rows.
  2. The facet-to-fiber row (~5 dB, approximate comparison across 15 C and 18 C measurements; includes the passive
     waveguide after the front mirror); could be dropped as too indirect.
  3. Differential efficiency 15 % as `derived` (authors' computation "leading to") rather than `measured`.
  4. Confinement factors `simulated` (calculated, method not stated); merged fang2008a used `author_estimate`,
     fang2007 `simulated`.

## Registry gaps (skipped values)

1. `group_index` for class laser: fang2008b 3.86 (p.2 Sec. III, from FSR 0.47 nm and cavity + penetration lengths).
   Proposed: allow group_index on laser ("group index of the laser cavity mode from the longitudinal-mode spacing,
   lengths used in condition").
2. Eye extinction ratio of a directly modulated laser: fang2008b 8.7 dB at 2.5 Gb/s and ~5.5 dB at 4 Gb/s (p.3); now
   only in the data-rate condition. Proposed: allow `dynamic_extinction_db` on laser (same definition as modulator).
3. `width_tolerance_nm` for chip_chip_coupler: bian2023 Si tip +/- 10 nm with "comparable coupling performances"
   (p.12-13); no loss criterion printed, so it would stay out even if allowed. Low priority.
