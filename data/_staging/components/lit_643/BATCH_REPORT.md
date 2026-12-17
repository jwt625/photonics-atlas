# lit_643 batch report

Date 2026-12-16. Papers: london2019, liu2018e. Total 12 components, 47 metric rows, 0 attribute rows. Page-1 title checked for both papers. Dry-run merge: 0 errors.

## lit:london2019: 3 components, 20 metrics

- `innolume_comb` (laser.comb): purchased comb laser measured by the authors; operating point 261 mA.
- `st_injection_ring` (resonator.ring): STMicroelectronics wafer-level test ring, static resonance shift against injection current only.
- `bent_ridge_design` (waveguide_platform.bend, design): calculated bend loss, Fig. 3(a).
- Not entered:
  - Effective wall-plug efficiency 2.21-3.32 % (p.3 Fig. 2 legend): counts only lines above 0 dBm, and is inconsistent with the rest of the operating point (3.32 % of 0.476 W = 15.8 mW, while 24 lines of at least 0 dBm need 24 mW). In the component note.
  - Other Fig. 2 points (power per line for 10-22 lines): the 24-line optimum is the stated result.
  - Grating coupler (refs. [22], [23]), photodetector sensitivities ([31]-[33]), heater efficiencies ([40]-[50]), TIA library ([51]), ring loss 11.6 dB/cm, group index 4.12, A and b0 ([22]): cited. FSR 13.26 nm is computed from the cited group index.
  - Ring round-trip loss (Fig. 3(b)), filter design space (Figs. 5-6), received power, link data rate (528 / 660 Gb/s) and link energy (3.28 / 2.64 pJ/bit): link-model results resting on cited inputs.
  - Driver (15 mW, 65 x 120 um2): electronic circuit, estimate.

## lit:liu2018e: 9 components, 27 metrics

- Review. Only Table V first appears here: simulated thermal impedance of one InP laser stack on SOI, native InP and Si, for mesa widths 26 / 10 / 3 um. Nine design rows.
- Not entered: all device results of Sec. III (lasers [18]-[24], [31]-[34], [37]-[42], detectors [43]-[46], modulators [47], [48]), each cited, several the authors' own; aging data of Fig. 5 (captions cite [31]-[34]); Table IV (cited, or calculated from cited values); passive and coupling losses ([3], [6], [53]); substrate sizes and cost (Table II, adapted from [16]).

## Judgment calls for the auditor

1. london2019 ring class `resonator.ring`, not `modulator.ring`: no modulation result is reported, and `tuning_efficiency_pm_per_ma` is allowed for resonators (carrier injection named in its definition) but not for modulators.
2. london2019 tuning efficiency is an average slope of a sublinear curve (0-0.1 mA and 0-1 mA), `derived` from the printed fit; both agree with the plotted points.
3. london2019 bend loss `author_estimate`, not `simulated`: the curve appears to include the assumed 2 dB/cm straight loss. This is inferred, the paper does not say so.
4. london2019 comb power 0.476 W taken as laser plus cooler (Eq. (1) definition); p.8 calls it the power of the laser. Ref. [20] (the authors' earlier conference paper) is credited for the stable operating regions, not for the entered values.
5. liu2018e nine rows, one per substrate and mesa width, following the sibling-design rule; alternative is three rows with the width in the condition.

## Missing orgs

None. Innolume and STMicroelectronics are in the registry.

## Registry gaps

- Excess waveguide loss of a ring under carrier injection: 13.298 per cm per nm of shift (p.5 Sec. II-C), about 17 per cm at 1 mA (Fig. 4(b)). Proposal: `free_carrier_loss_db_per_cm`, added loss at a stated current or shift.
- Effective wall-plug efficiency of a comb (usable lines only), p.3 Eq. (1): no separate parameter; not proposed until the inconsistency above is resolved.
