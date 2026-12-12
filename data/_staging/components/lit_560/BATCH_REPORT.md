# lit_560 batch report

Batch: lit:jankowski2021a. Distilled 2026-12-11. Validation: `merge_component_staging.py data/_staging/components/lit_560 --dry-run` -> +4 components, +30 metrics, 0 errors (the 5 duplicate-value warnings belong to other, already merged batches).

## lit:jankowski2021a

Cached text: arXiv 2103.02296v3 (5 Jun 2021, dated December 2020 on p.1), "Dispersion-engineered chi(2) nanophotonics: a flexible tool for nonclassical light", Jankowski, Mishra, Fejer; page-1 title matches the source row (J. Phys. Photonics 2021). Review article, 56 pages (pages 50-56 are references). Locators are pages of `text.md`.

**Components: 4 (all `row_kind: design`). Metric rows: 30 (15 geometry design_target, 8 derived geometry, 7 simulated performance).**

| component | class | metrics |
|---|---|---|
| cmp_lit_jankowski2021a_shg_2060nm_design | frequency_converter.shg | 8: film 700 nm, top width 1650 nm, etch 364 nm, slab 336 nm (derived), length 5 mm (derived), poling period ~5 um (App. B), fundamental GVD ~-20 fs2/mm at 2060 nm (simulated), peak normalized efficiency ~1180 %/W-cm2 near 1980 nm (simulated, read off Fig. 7(c)) |
| cmp_lit_jankowski2021a_opa_1560nm_design | amplifier.parametric | 7: film 600 nm, top width 784 nm, etch 390 nm, slab 210 nm, length 1 cm, gain 27.7 dB at 250 mW (Fig. 12(c) plateau; text "nearly 30 dB"), 340 nm flat-gain bandwidth (within 1 %) |
| cmp_lit_jankowski2021a_spdc_symmetric_design | frequency_converter.other | 8: film 550 nm, top width 500 nm, etch 525 nm, slab 25 nm, length 1 cm, poling period 2.34 um, signal 1234 nm, idler 1550 nm (687 nm pump) |
| cmp_lit_jankowski2021a_spdc_asymmetric_design | frequency_converter.other | 7: film 900 nm, top width 1200 nm, etch 400 nm, slab 500 nm, length 1 cm, poling period 3.85 um, signal / idler 1550 nm (775 nm TM pump, type II) |

Fab / facility / process: empty on all four rows (design examples, nothing fabricated). Platform `lnoi_rib` on all four (every design leaves a slab: 336 / 210 / 25 / 500 nm).

### Values not entered and why

- Sec. 1 (p.3-4) fabrication description (poling with 580 V / 5 ms pulses, ~7.6 kV/mm, ~50 % duty cycle, poled region 10-25 um x 4-6 mm, ~0.03 dB/cm ridge loss, < 10 nm facet roughness, Fig. 2 adapted from Jankowski et al., Optica 7, 40 (2020)): describes the devices of the authors' earlier refs. [19, 30, 43] and the etch process of ref. [46]; reproduced earlier work.
- Sec. 2.2 (p.6-8, Fig. 4 adapted from Wang et al., Optica 5, 1438 (2018) = lit:wang2018, already merged): 2600 %/W-cm2, 1.8 nm/nm tuning, 53 % conversion, the SiNx-on-PPLN 160 / 1600 %/W-cm2 values of ref. [20], > 4000 %/W-cm2 of refs. [44, 45], and the authors' re-estimate of the theoretical efficiency of the ref. [19] device (d33 21.7 pm/V, 3000 and 2600 %/W-cm2): all values of cited devices.
- Sec. 4.4 (p.19-21, Figs. 9-10 adapted / reproduced from Jankowski et al., Optica 7, 40 (2020) = lit:jankowski2020, already merged): 1850 nm top width, 340 nm etch, 700 nm film, 5 fs/mm, -15 fs2/mm, 6 mm, poling periods 5.01-5.15 um, > 220 nm SHG bandwidth, fitted 1000 vs theoretical 1100 %/W-cm2, 50 % conversion at 60 fJ. The section is first person ("We fabricated") but presents the authors' published ref. [30] with its figures credited to that paper: reproduced own earlier work, not entered. Refs. [65, 66] OPA (120 dB/cm, 4 pJ) cited.
- Sec. 7.1 (p.32-33, Fig. 16 adapted from Lu et al., Optica 7, 1654 (2020)): 5,000,000 %/W, 184.6 MHz loss rate, 1.2 MHz coupling rate, ~23 dB/m; 250,000 %/W of refs. [119, 120, 43]: cited work.
- Sec. 7.2 (p.34) synchronously pumped OPO thresholds (32 aJ / ~170 photons; 59 zJ / 0.23 photons): a heuristic estimate for a hypothetical resonator defined only by assumed FSR, eta0, length, pulse width and an assumed 10 % / 1 % round-trip loss; no component geometry, rests on assumed inputs. Not entered.
- Sec. 7.3 Fig. 17 / Table 1 (p.35-38): maximum normalized efficiency per material for an idealized (lambda/n) x (lambda/n) suspended ridge with cited material constants: a material comparison, not a component.
- Sec. 3.1 (p.12) bulk-LN illustration (100 fs/mm, 10 / 34 THz): bulk numbers, no device.
- Sec. 5 (p.24, Fig. 13): 20 dB squeezing estimate rests on a cited loss (3 dB/m, ref. [46]) and has no registry parameter.
- Sec. 6.2 (p.29): JSI purity (70-90 % / > 95 % / > 98 %), pulse energies for 0.1 pairs per pulse (1 fJ, 300 fJ), the 1 GHz pair rate at 10 uW (p.25, p.29); no registry parameter (kept in component notes).
- Sec. 3.2 SHG bandwidths 270 nm (5 mm), 220 nm (1 cm) and bulk comparisons 30 / 14 nm: full width between the first zeros of the sinc2 transfer function; `bw_3db_nm` is not allowed on frequency_converter and the width is not a 3-dB width (kept in component notes).
- Appendix B (p.47-49): generic gradients (2, -2, 5 nm/nm), run-to-run variations (+/-50, +/-10, +/-3 nm), +/-140 nm poling-period bounds, 0.2-0.3 nm/C, 30 nm per nm of poling period: typical / process-level values or no matching parameter (the 30 nm/nm and the conflicting 300 nm bandwidth are in the SHG design notes).
- Side-wall angle "23 degrees" of the symmetric SPDC design (p.29): reference axis not stated; registry convention is the angle to the film plane. In core_material text only.

### Missing fab / facility orgs

None needed: the acknowledgment (p.40-41) names Stanford Nanofabrication Facility, Stanford Nano Shared Facilities, Cell Sciences Imaging Facility and Harvard CNS for the results of refs. [19, 30, 43, 64] only, none of which is entered here. NTT Research: financial and technical support, not a facility.

### Judgment calls

1. Design examples of a review entered as `design` rows: the brief allows only the authors' own new results. Secs. 3.2, 5 and 6.2 present uncredited design calculations by the authors (no figure credit, no citation on the value sentences; p.39 "Many of the devices proposed here have not yet been realized"; no matching design found in the cached lit:jankowski2020 / lit:jankowski2021 / lit:mishra2022 texts). Precedent: theory-paper design rows (lit:lin2006, lit:lamont2007, lit:lin2016a). If the coordinator prefers the zero-row treatment of review illustrations (zhu2021-style), delete all four components; nothing else depends on them.
2. Figure readings of simulated curves stay `simulated` with reading uncertainty in notes: SHG peak ~1180 %/W-cm2 near 1980 nm (Fig. 7(c)); OPA plateau 27.7 dB at 250 mW (Fig. 12(c)) entered instead of the text's looser "nearly 30-dB" (quoted in notes).
3. GVD printed as -20 fs2/mm entered as -20 ps2/km (identical number, unit equivalence noted), basis `simulated`.
4. x-cut / TE mode: Secs. 3.2 and 5 do not restate the cut or mode; the core_material says so and points to p.3 (examples mostly x-cut TE). Polarization left empty on those rows; SPDC rows carry the modes printed on p.29.
5. OPA computed eta0 4000 %/W-cm2 and poling period 3.3182 um kept in core_material / notes (no amplifier parameter); no separate frequency_converter row created for the same design since the paper uses the waveguide only as an OPA.
6. Fig. 12 caption prints Pin = 200 mW while the curves are labelled 50-250 mW: noted on the OPA row. Appendix B prints 300 nm SHG bandwidth for the 5 mm Sec. 3.2 device vs 270 nm on p.13: noted.

### Registry gaps (skipped value + locator + proposed definition)

- First-zero (sinc2) phase-matching bandwidth for frequency_converter: SHG design 270 nm at 5 mm (p.13), 220 nm at 1 cm (p.14). Proposal `pm_bw_first_zero_nm`: full width between the first zeros of the computed or measured transfer function, wavelength of the fundamental, length in condition; or allow `bw_3db_nm` / a new `pm_bw_fwhm_nm` on frequency_converter for half-maximum widths.
- `conversion_efficiency_pct_per_w_cm2` on amplifier.parametric: OPA design eta0 4000 %/W-cm2 (p.23). Proposal: allow on amplifier.parametric (normalized SHG efficiency of the OPA waveguide).
- `poling_period_um` on amplifier: OPA design 3.3182 um (p.23). Proposal: allow on amplifier.parametric.
- Heralded-photon purity for frequency_converter: SPDC designs 70-90 %, > 95 %, > 98 % (p.29). Proposal `spectral_purity_pct`: heralded single-photon spectral purity (JSI / Schmidt), method and apodization in condition.
- Squeezing level for amplifier.parametric: 20 dB (p.24, Fig. 13, rests on cited loss; would be author_estimate). Proposal `squeezing_db`: detectable quadrature squeezing, loss and detection efficiency in condition.
- Phase-matching wavelength tuning per poling period: 30 nm/nm (p.47). Proposal `pm_tuning_nm_per_nm_period` on frequency_converter.
