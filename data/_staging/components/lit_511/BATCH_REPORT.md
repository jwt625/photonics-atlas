# Batch lit_511 report (2026-12-08)

Papers: lit:kondratiev2023, lit:ishii2009. Totals: 3 components, 16 metric rows. Dry run: 0 errors, no warnings for this batch.

## lit:kondratiev2023 (0 components / 0 metrics)

- Cached file is the arXiv v1 copy (2212.05730, 37 pages) of the listed Frontiers of Physics review "Recent advances in laser self-injection locking to high-Q microresonators"; page-1 title matches. Kept as the source with this note.
- Tutorial and review: every experimental value is credited to cited work, including the authors' own (e.g. MgF2 multi-frequency locking 50 mW / < 1 kHz, ref. [68], p.8; compensated MgF2 < 25 Hz, ref. [123], p.15; miniature FP Q 7.7e8, ref. [135], p.16). All 23 figures are marked "taken from Ref. [N]" except Fig. 1 (artwork). Sections II-III are theory and simulations. No rows (cited-value rule; own earlier work reproduced). Bulk WGM / FP cavities would be out of scope anyway.
- No fab / facility orgs; no registry gaps.

## lit:ishii2009 (3 components / 16 metrics)

Components:
- `cmp_lit_ishii2009_tla_900um` (laser.tunable, inp): 13 rows: tuning range ~40 nm, SMSR > 50 dB, linewidth < 580 kHz (Hz, derived), fiber output 20 mW over 97 channels and > 20 mW at 50 C, threshold 13-24 mA (12 LDs, 25 C), 97 channels, 50 GHz grid, 400 GHz design spacing (author_estimate), 12 LDs, L_DFB 900 um, SOA ~1200 um, SOA end-facet reflectivity ~2e-5 = 0.002 % (author_estimate).
- `cmp_lit_ishii2009_tla_450um` (laser.tunable, inp): earlier short-cavity design re-measured here: linewidth 0.9-1.5 MHz at 200 mA (Fig. 9(a), extracted_from_figure), L_DFB 450 um.
- `cmp_lit_ishii2009_module_fiber_coupling` (fiber_chip_coupler.other, inp): typical ~2 dB chip-to-fiber loss incl. isolator and wavelength locker, per_coupler, measured (stated directly; kobayashi2014 precedent).

Values not entered and why:
- Linewidth temperature coefficients 4.6 kHz/C (long) and 18.5 kHz/C (short), linewidth variation 280 kHz / 1.4 MHz (p.4, p.6): no parameter (registry gap below).
- Short-cavity Fig. 8 points and the 1.4 MHz variation: the paper does not say whether these were re-measured or carried over from its earlier report (ref. [19]); left out, only the clearly new Fig. 9(a) measurement entered.
- Designed kappa*L = 1.4 (p.3): a kappa_per_cm value would be computed from design numbers; not entered.
- MMI coupler 47.2 x 390 um, S-bend minimum radius 250 um (p.3): geometry only, no performance value, no MMI row.
- Chip 3078 x 620 um, module 12.7 x 20.8 x 8.2 mm: notes only.
- Module isolator > 50 dB isolation and the 50 GHz-FSR etalon (p.3): bulk package parts, out of scope.
- Hakki-Paoli facet reflectivity < 1e-5 (p.6): measured on a discrete SOA, a different device; note only.
- Simulated curves (Fig. 3, Fig. 11), ~22 GHz feedback period (p.5), Fig. 10 power dependence: no parameter / simulation.
- Fig. 5 output at 300 mA SOA (~40 mW at 25 C) not printed; not read off.

Fab / facility orgs: fab empty on all rows: "The TLA chips were fabricated using MOVPE ..." (p.3 Sec. III-A) is passive with no org named; all authors at NTT Photonics Laboratories, NTT Corporation (`org_ntt` exists if the auditor reads the sentence differently). No facility. No missing orgs.

Judgment calls for the auditor:
1. Subtype `laser.tunable` for a temperature-tuned selectable DFB array + MMI + SOA (title: widely tunable); `laser.soa_dfb` is the alternative (zhang2026a / nie2024 arrays use it).
2. Short-cavity row kept with only the Fig. 9(a) reading (new measurement, "To confirm ... we measured", p.4-5) on the earlier design; Fig. 8 short-cavity data left out as possibly reproduced from ref. [19].
3. 50 GHz channel grid entered as `measured` channel_spacing_ghz (operating grid set by the locker), alongside the 400 GHz design LD spacing.
4. Facet reflectivity ~2e-5 entered on the long-cavity laser row (the estimate uses both cavity lengths' Fig. 11 points; same SOA structure), `author_estimate`, band L inferred.
5. Coupling row platform `inp` (chip at the fiber-facing side); kobayashi2014 left its platform empty because the substrate was not stated there.

Registry gaps:
- `linewidth_temp_coeff_hz_per_k` (laser): change of laser linewidth per kelvin of chip temperature; skipped values 4.6 kHz/C (900 um) and 18.5 kHz/C (450 um), p.6 Sec. IV-B, Fig. 12.
