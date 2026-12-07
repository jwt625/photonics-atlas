# lit_475 batch report (distill, 2026-12-06)

Papers: lit:huang2015a, lit:ochiai1995, lit:kurczveil2018. Page-1 titles match the source rows. huang2015a is the
arXiv preprint (1404.3256, 36 pages incl. supplement on p.16-36) of the PRL paper; locators are preprint pages.
ochiai1995 is a 1995 IEEE scan with a poor text layer: every value was read from 220 dpi renders of
`references/ochiai1995/source.pdf` (all three pages read in full). kurczveil2018 values checked on the page renders.

Validation: `merge_component_staging.py data/_staging/components/lit_475 --dry-run` -> +9 components, +54 metrics,
+0 attributes, 0 errors (the three warnings name rows of other papers already merged).

## Components / metric rows (9 / 54)

| component_id | class | metrics | content |
|---|---|---|---|
| cmp_lit_kurczveil2018_qd_comb_laser | laser.comb | 9 | threshold 36 mA (SA unbiased, 25 C); line spacing 102 GHz (395 mA SOA, -5.9 V SA); cavity FSR 17 GHz and external-cavity 51 GHz (design, author_estimate); MMI mirror reflectivities 50 / 100 % (design); 14 error-free lines (n_channels); cavity 2300 um (derived from 2.3 mm); GaAs mesa 10 um |
| cmp_lit_kurczveil2018_output_gc | fiber_chip_coupler.grating | 1 | back-reflection ~10 dB (from "on the order of 10%", author_estimate) |
| cmp_lit_ochiai1995_bh_2qw_quat | laser.other | 7 | 1940 nm; 14 mW both facets at 200 mA CW RT; T0 50 K (best); 650 pm/K (derived from ~0.65 nm/C); eta_i 24 % (derived from 0.24); alpha_i ~11 cm-1; mesa ~3.5 um |
| cmp_lit_ochiai1995_bh_3qw_tern | laser.other | 3 | 2040 nm; threshold 23 mA (Fig. 3 laser); mesa ~3.5 um |
| cmp_lit_ochiai1995_bh_4qw_tern | laser.other | 4 | 2040 nm; eta_i 14 % (derived); alpha_i ~11 cm-1; mesa ~3.5 um |
| cmp_lit_huang2015a_sin_ring_r200 | resonator.ring | 14 | Q_L 1.1e6 (pump mode, ~1600 nm inferred), Q_L ~1.4e6 max at 1625 nm; FSR 115.56 GHz; D2 -225 kHz measured (mean of 4) / -270 kHz simulated (TE11); D2 2200 kHz measured / 2400 kHz simulated (TE21, derived from MHz); linewidth 180 MHz (author_estimate); R 200 um, w 2000 nm, h 725 nm, 88 deg sidewall (SEM), BOX 3 um, cladding 3 um |
| cmp_lit_huang2015a_sin_ring_w1p55 | resonator.ring | 3 | D2 330 kHz measured / 500 kHz simulated (TE11); width 1550 nm |
| cmp_lit_huang2015a_mode_locked_comb | laser.comb | 6 | span > 200 nm; pulse FWHM 74 fs (FROG, measured), 55 fs transform limit (derived), 110 fs (LLE, simulated), 98 fs (closed form, simulated); repetition rate 115.56 GHz |
| cmp_lit_huang2015a_oxide_ssc | fiber_chip_coupler.edge | 7 | 6 dB fiber-chip-fiber (measured), < 3 dB per facet; taper 600 um, tip 200 nm, end width 1000 nm, SiO2 waveguide 5 x 5 um |

All rows `fabricated`; fab / facility / process_name empty on every row (see below).

## Values not entered and why

kurczveil2018
- Eye extinction ratios 6.7-12.8 dB and BER labels of Fig. 3 (p.2): external modulator, link result, not a laser
  property (liang2022 precedent). The error-free line count (14) is entered as n_channels with the full link in
  `condition` (judgment call (a)).
- Gain bandwidth ~60 nm (~100 nm with dot-size engineering) (p.1): stated as typical of the gain material, not
  measured on this device.
- SA 120 um and SOA 1200 um section lengths, 4 um current channel (p.1): in component notes (no section-length
  parameter; `length_um` holds the cavity length).
- Mode-converter geometry (Si width 0.68 -> 1.8 um, GaAs mesa taper 10 um -> 200 nm tip, p.1): geometry only, no
  performance value, so no transition row.
- Comb span / number of lines within 3 dB: Fig. 2 has a 3-dB dotted line but no printed count or span; not read
  off the plot.
- GC coupling loss: not reported.

ochiai1995
- Family values stated once for all three structures (D254 / D159 style, in component notes): typical threshold
  17-35 mA (p.1), Jth ~500 A/cm2 for 1-mm cavities (p.1 and abstract; the structure is not named), external
  differential efficiency typically < 15 % (p.1), T0 range 25-50 K (only the 50 K top end is tied to a structure).
- Linewidth enhancement factor ~8 (p.2), differential gain 9e-16 cm2 and dn/dN ~ -1e-19 cm3 (p.2, estimated with an
  assumed 1 ns lifetime), transparency ~16 mA (p.2), G0 490 / 370 cm-1 and J0/eta_i 52 / 103 A/cm2 (p.2): no
  registry parameter (see registry gaps).
- Optimum cavity lengths 820 / 400 um (p.2): fit results, not fabricated lengths.
- Fig. 3 modal gain and Fabry-Perot mode wavelength vs current (p.3): figure-only, below-threshold curves.
- ~15 % threshold reduction with an external mirror and the inferred 25 % reflectivity increase (p.2): experiment
  with an external mirror, no matching parameter.
- ~40 MHz linewidth of a 1-mm DFB laser (p.3): calculated for a device that was not made.
- Wavelength shift -0.21 meV/C (p.1): energy form of the entered 0.65 nm/C.

huang2015a
- cw heterodyne beat-note linewidth 800 kHz (p.4): limited by the coherence of the two lasers (instrument-limited).
- Retrieved-pulse phase contrast 1.3 rad, chirp q = 1.5 (FROG) / 1.6 (model), primary comb lines at ~4.85 THz
  (42nd mode), stability > 3 h, AC background 0.85 of the re-annealed ring: no parameter.
- Tc = 0.003 (coupling loss per round trip) and beta2_Sigma = 17.14 fs2 (cavity GVD, not per length) used in the
  analytic model (p.8); 2.3 THz effective filter bandwidth fitted to the Q profile (p.8): no matching parameter.
- Idealized simulation parameters (D2 = 0.03 / 0.003 / 0.002, square pulses, Figs. S14-S16, Fig. 3(c)): not
  parameters of the fabricated ring.
- Fig. S2 (normalized Q, before and after re-annealing), Fig. S3 (simulated GVD / TOD curves), Fig. S1(b)
  ellipsometry index: plots without printed values.
- "Q more than 4x lower" in the C-band (p.3): a ratio bound, no value.
- Setup items (Santec laser 200 kHz, EDFA, HCN cell, 40 m MZI, FROG): setup, not rows (pump power range and stage
  temperature in conditions / notes).

## Fab / facility orgs

- kurczveil2018: "fabricated using the same process flow as outlined in [4]" (p.1): no org named; all authors at
  Hewlett Packard Labs. Fab empty (no fabrication statement naming the authors or an org).
- ochiai1995: "Capped mesa buried heterostructure lasers were fabricated by atmospheric pressure MOVPE" (p.1):
  passive, no org; authors at Colorado State University, Jet Propulsion Laboratory and AT&T Bell Laboratories
  (p.1 footnote). Fab empty.
- huang2015a: "The fabrication procedure of our microresonator" (p.16) with no org named; co-authors M. Yu and
  D.-L. Kwong are at the Institute of Microelectronics, Singapore (`org_astar_ime` exists), but the paper does not say
  they or IME fabricated it, so fab is empty (judgment call (e)). Acknowledgement (p.9-10): "spectroscopic
  ellipsometer measurement and analysis at Brookhaven National Laboratory" by two named people: a film-index
  measurement credited to individuals, not fabrication and not a facility-use statement; not entered
  (`org_brookhaven_national_laboratory` / `org_center_for_functional_nanomaterials` exist if the coordinator
  disagrees).
- No missing orgs to report.

## Judgment calls (for the auditor)

- (a) kurczveil2018 n_channels = 14 error-free lines: the paper's headline count, but it is a link result
  (Pr-doped fiber amplifier, 130 GHz filter, external modulator); delete if counts of externally modulated lines are
  not wanted on laser rows.
- (b) kurczveil2018 "FSR of 102 GHz" entered as `channel_spacing_ghz` (comb line spacing, no pulse characterization);
  the 17 / 51 GHz design cavity values as `fsr_ghz` (author_estimate). MMI mirror reflectivities kept on the laser
  row; the GC reflection got its own GC row (back_reflection_db 10 dB from "on the order of 10%").
- (c) ochiai1995 T0 = 50 K entered on the two-well quaternary-barrier row as `best`: the text gives T0 = 25-50 K and
  says this structure had the highest values; the abstract misprints the unit as degrees C.
- (d) ochiai1995 alpha_i ~11 cm-1 entered as author_estimate on the two- and four-well rows ("for both laser
  types"): the cavity-length fit needs a mirror loss whose facet reflectivity is not printed (babichev2025 rows with
  a printed assumption are `derived`). eta_i 0.24 / 0.14 -> 24 / 14 % `derived` (fraction -> %).
- (e) huang2015a fab empty despite IME co-authors (no fabrication statement naming them).
- (f) huang2015a Q_L 1.1e6 and linewidth 180 MHz at 1600 nm with `wavelength_inferred`: the caption says "at the
  pump wavelength", the text says Q > 1e6 "at 1600 nm", the pump line in Fig. 1(c) sits near 1600 nm. The 180 MHz
  linewidth is author_estimate (origin not stated; printed as a model input).
- (g) huang2015a D2 sign kept as printed (-225 kHz normal TE11; +2.2 MHz anomalous TE21; +330 kHz for the 1.55 um
  ring, sign as printed); the paper's D2 is the FSR change per mode (Fig. 1(b) FSR vs wavelength), statistic mean
  of four datasets.
- (h) huang2015a edge coupler platform `silica` (facet-side SiO2 5 x 5 um2 waveguide, Si3N4 taper in core_material);
  `sin` is the alternative. Its 6 dB loss is fiber-chip-fiber through the bus waveguide (ring off-resonance not
  stated); band l_band inferred from the L-band pump path.
- (i) huang2015a analytic (98 fs) and LLE (110 fs) pulse widths entered as `simulated` on the comb row; the 55 fs
  transform limit as `derived` (computed by the authors from the measured spectrum).
- (j) huang2015a 1.55-um-wide ring entered as a sibling resonator row (only D2 and width are stated for it).

## Registry gaps

- `linewidth_enhancement_factor` (laser, unitless, method in condition): ochiai1995 alpha ~8 from Hakki-Paoli gain
  and FP-mode shift (p.2, derived from Fig. 3 data); liang2021 "about 0.9" was also skipped.
- `transparency_current_ma` (laser): ochiai1995 ~16 mA for the three-well laser (p.2).
- `gain_coefficient_per_cm` (G0 of the logarithmic gain law, laser): ochiai1995 490 / 370 cm-1 (p.2).
- Cavity GVD per round trip (fs2, not per length) and coupling loss per round trip of a Kerr ring: huang2015a
  beta2_Sigma = 17.14 fs2, Tc = 0.003 (p.8); single paper, not proposed.
