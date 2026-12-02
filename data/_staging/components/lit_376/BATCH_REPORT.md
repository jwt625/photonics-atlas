# Batch lit_376 report

Distilled 2026-12-02. Papers: lit:kikuchi2015, lit:zhang2019h, lit:kazarinov1987. Validation:
`merge_component_staging.py data/_staging/components/lit_376 --dry-run` -> +4 components, +49 metrics, 0 errors
(the two warnings are on merged rows of other papers).

Page-1 titles match the source rows for all three papers. zhang2019h is the APL Photonics published version (CC BY).

## lit:kikuchi2015 (JLT tutorial review, coherent optical fiber communications)

- Components 0 / metrics 0.
- Why: a tutorial on coherent detection theory, quantum noise and receiver DSP. Every device value is either cited
  history (e.g. GaAlAs linewidths about 10 MHz, DFB linewidths 100 kHz range, refs. [9]-[12]), textbook theory
  (3 dB heterodyne penalty, 3 dB amplifier NF limit) or a system simulation (BER curves Figs. 25, 27, 33, 34;
  Fig. 22 is a simulated clock-tone spectrum, p.15). The IQ modulator section (Sec. V) is EO-atlas scope (rule 2) and
  has no device values. 90-degree hybrid, balanced PDs and 3 dB couplers appear only as schematic blocks.
- Missing orgs: none (no fabrication).

## lit:zhang2019h (APL Photonics invited review, III-V-on-Si PICs by micro-transfer printing)

- Components 4 / metrics 49:
  - `cmp_lit_zhang2019h_dbr_laser` (laser.heterogeneous, 18 metrics): > 5 mW waveguide-coupled at 20 C
    (author_estimate), Fig. 16(a) peak powers and thresholds at 20 / 30 / 40 C (extracted), SMSR up to 40 dB at
    290 mA, lasing peak about 1565.2 nm (Fig. 16(b)), series resistance about 6 ohm, DBR period 247 nm, cavity
    1800 um, SOA 1360 um, 4.5 um III-V / 2.5 um Si widths, 400 nm Si / 180 nm etch / 2 um BOX.
  - `cmp_lit_zhang2019h_iiiv_si_taper` (waveguide_platform.transition, 12 metrics): simulated coupling efficiency
    at 180 um and 1 um lateral misalignment for BCB 20 / 40 / 60 nm (Fig. 11 reads 98.5 / 98 / 92 %), taper 180 um,
    tip 400 nm design and 400 nm FIB-measured, 4.5 um / 2.5 um section widths, 20 nm BCB gap, Si stack.
  - `cmp_lit_zhang2019h_tunable_laser` (laser.tunable, 8 metrics): threshold 70 mA, > 2 mW at 110 mA
    (author_estimate), tuning > 48 nm, SOA series resistance 15 ohm, mode spacing about 60 pm, cavity about 3.2 mm,
    SOA 1160 um, 2 um Si waveguide under the amplifier.
  - `cmp_lit_zhang2019h_vernier_rings` (resonator.ring, 11 metrics): R 25 / 27.5 um, 650 nm ring and bus,
    400 nm gap, loaded Q 34.5e3 and drop loss 1.3 dB (author_estimate), combined Vernier FSR about 40 nm (Fig. 18),
    Si stack.
- Values not entered and why:
  - Sec. III photodiodes: O-band responsivity 0.39-0.46 A/W and 10 Gb/s (p.5; device of ref. 24, Fig. 4 reproduced
    from it), C-band receiver 25 Gb/s (ref. 25), parallel printing yield 98.8 % (83 / 84) and 0.553 A/W
    (std 0.033 A/W) at 1570 nm (the PIC of ref. 26, p.5): the authors' earlier papers (D259 / D408). GaAs MSM and
    Ge PDs: refs. 27, 28.
  - Sec. IV etched-facet FP lasers: 17 / 20 printed, alignment within 1 um, milliwatt power (p.6-7; ref. 29, Fig. 9
    reproduced from it).
  - Earlier die-to-wafer-bonded tunable laser, 40 nm L-band tuning (p.9; ref. 37).
  - Printing accuracy +/- 1.5 um (3 sigma) in large arrays (p.4): a process capability of the printing tool, not tied
    to a component of this paper; > 300 000 stamp cycles (ref. 18); 30-45 s per printing cycle (p.3): process facts.
  - Confinement 1.43 % vs 0.75 % per QW (p.8): per-QW values are excluded by the `confinement_factor_pct` definition.
  - FIB labels 0.56 um active region, 0.8 um InGaAs, about 3 um mesa height (Fig. 13(a)): in component notes only
    (`width_nm` on the transition row holds the 4.5 um hybrid-section width; a second width role would be ambiguous).
  - DBR period counts (rear 900, front 600): `n_periods` is not allowed on laser (in notes).
  - BCB 20 nm / 40 nm on the laser rows: `gap_nm` is not allowed on laser (20 nm entered on the taper row; 40 nm in
    the tunable-laser notes).
  - Fig. 21 OSA peak levels (about 0-5 dBm) and side-mode levels: no SMSR or per-channel power printed; not read.
  - Microheater tuning powers: not printed.
- Missing fab / facility orgs: none entered and none missing. No sentence names a fabricator (passive "were
  fabricated", p.9; "follows the standard processing steps", p.8; D80b). Authors are at Ghent University - imec,
  imec, Tyndall National Institute and X-Celeprint Limited (p.2), so the authors' org is not unambiguous. The
  acknowledgments list funding only (Methusalem, H2020 projects, ECSEL, INTERREG, Irish Photonic Integration Centre),
  no facility.
- Judgment calls for the auditor:
  1. Review scope (D259 / D408): Sec. V.B-V.D (SOA prefabrication, DBR laser, tunable laser) carry no attribution to
     an earlier paper (only the DBR grating design, ref. 36, and the InAlAs release layer, ref. 35, are cited), so
     their values are entered as this paper's results. Sec. III / IV values are excluded as listed above.
  2. Waveguide-coupled powers (> 5 mW, > 2 mW) `author_estimate` because the coupler calibration is not described
     (roelkens2022 precedent); the Fig. 16(a) peak reads are `extracted_from_figure` with that caveat in notes.
  3. Ring Q 34.5e3 and drop loss 1.3 dB: "results in" with no shown measurement -> `author_estimate`; wavelength
     1560 nm inferred from the Vernier-FSR sentence.
  4. Vernier rings as one `resonator.ring` row for the pair (one printed gap / Q / drop loss for both rings), two
     radius rows with ring 1 / ring 2 conditions (fan2020 / xu2022a pair precedent) rather than two rows with
     duplicated values.
  5. Mode spacing "around 60 pm" entered as `fsr_nm` 0.06 `derived` (pm -> nm, D256) although the value is a stated
     consequence of the cavity length rather than a measurement (noted); `author_estimate` would also be defensible.
  6. Combined Vernier FSR: text "over 40 nm", caption "about 40 nm" -> qualifier `approx`, `measured` (Fig. 18 is a
     measured transmission spectrum).
  7. The DBR laser uses the alignment-tolerant SOA design of Sec. V.A ("using the proposed tapered III-V SOA
     structure", p.9), so the 4.5 um / 2.5 um widths are also entered on the laser row; the tunable laser uses a 2 um
     Si waveguide and 40 nm BCB (a sibling taper, no own metrics, notes only).
  8. Platform `other` for the heterogeneous laser and taper rows (merged III-V-on-Si practice); the rings are
     `soi_rib` (180 nm etch into 400 nm Si).
- Registry gaps (proposals, not blocking):
  - `n_periods` on laser: DBR period counts of an integrated DBR laser (rear 900 / front 600, p.9). Proposed: allow
    `n_periods` for laser with the mirror (front / rear) in condition.
  - `gap_nm` on laser: III-V-to-Si bonding-layer thickness (BCB 20 nm, p.9; 40 nm, p.10); already raised for
    zhang2018. Proposed: allow `gap_nm` for laser with the layer in condition.

## lit:kazarinov1987 (IEEE JQE, theory of chirp reduction and line narrowing with a passive resonator)

- Components 0 / metrics 0.
- Why: a theory paper with no fabricated or measured device. The worked examples (distant reflector, distant Bragg
  reflector, high-Q Bragg modes, weakly coupled 0.5 cm Bragg reflector; Figs. 2-9) use assumed inputs (alpha = 6,
  2 dB/cm waveguide loss, facet r0 = 0.1, 100 MHz free-running linewidth) and cited values (300 MHz/mA chirp, ref. [4];
  tens-of-kHz external-grating lasers, refs. [1], [2]); predicted F = 15-20 / line narrowing 225-400 (p.8) are model
  outputs, not a component design with performance. Precedent yariv2000 (D781: theory letter, no device).
- Missing orgs: none (no fabrication; author affiliation AT&T Bell Laboratories, p.1).

## Stops

None. No cached file was another paper or an erratum.
