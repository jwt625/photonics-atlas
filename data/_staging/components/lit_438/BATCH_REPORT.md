# Batch lit_438 report

Papers: lit:lin2006, lit:peng2014, lit:hamaoka2019, lit:kazama2016. Totals: 6 components, 37 metric rows.
Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_438 --dry-run`
-> +6 components, +37 metrics, 0 errors (the three warnings printed belong to other merged batches).
verified_on 2026-12-04. Page-1 titles checked against the source rows (peng2014: see below).

## lit:lin2006 (Optics Express 2006, theory) - 2 components / 22 metrics

Theory and simulation paper (Rochester): no device fabricated or measured. Both rows are `row_kind: design` for the
Fig. 2 design (SOI, 841 nm wide x 815 nm high, 100 % etched, air on three sides), platform `soi_strip`, fab empty.

- `cmp_lit_lin2006_soi_wg_841x815_opa` amplifier.parametric: 15 rows. Signal gain peaks (15 dB at the
  zero-dispersion-wavelength pump, 4.8 dB normal-dispersion pump, 12.6 dB dual pump, 5 dB TE CARS), time-domain gains
  from printed amplification factors 30 / 20 / 7 (14.8 / 13.0 / 8.5 dB), amplification bandwidths 335 / 60 / 206 / 350 nm,
  A_eff 0.38 um2, width / height (Fig. 2(a) labels), 3 cm length. All `simulated` except geometry
  (`extracted_from_figure`) and the length (`derived`, cm -> um).
- `cmp_lit_lin2006_soi_wg_841x815_wc` frequency_converter.other: 7 rows. Conversion efficiency (idler out / signal in)
  -8 dB (CW, 1 ns), -17.5 dB (10 ns), -8 dB (1 ns, Fig. 4(a)), about +9 dB (TE CARS), stored in % (simulated; arithmetic
  on simulated values stays simulated); geometry and length.

Not entered and why:
- Zero-dispersion wavelengths 1551.3 nm (TM) / 1551.1 nm (TE), beta3, beta4 (p.4): no registry parameter (gap below).
- CW conversion bandwidths 220 nm (1450-1670 nm) and 90 nm (1530-1620 nm) (p.7-8): no bandwidth parameter on
  frequency_converter (gap below).
- Dual-pump 1390-1730 nm with < 2 dB ripple (p.13): no gain-ripple parameter; noted on the 350 nm row as a text vs
  caption difference (caption: gain > 10 dB over 350 nm).
- Fig. 1 50 % etched rib design (ZDWL 1546 nm TM): geometry plus a non-registry quantity only, not a row.
- GVD values the authors compute for the waveguides of refs. [10] and [13] (p.3): cited devices.
- 8.6 ps output pulse width (p.11): no pulse-width parameter on amplifier.
- n2, TPA and Raman coefficients: cited material inputs.

Judgment calls:
1. Theory paper given design rows (precedents with design rows for a specific simulated device: khilo2010,
   komljenovic2017; theory papers without a specific device got 0 rows). Here a fully dimensioned waveguide design
   with simulated gain / efficiency exists, so 2 design rows.
2. One waveguide entered in two classes (amplifier.parametric for signal gain, frequency_converter.other for idler
   conversion), as foster2006; mode area only on the amplifier row.
3. Gain-peak wavelengths of the 15 / 4.8 / 5 dB rows and the +9 dB conversion row were read off Figs. 5-6
   (`wavelength_inferred: true`, reading uncertainty in notes) because the text gives no wavelength with the value.
4. Pulsed-pump simulations do not restate the 3 cm length; noted, not assumed.
5. Platform `soi_strip` from the stated SOI, 100 % etch, air cladding (not left empty).

## lit:peng2014 (Nature Physics 2014; cached arXiv preprint 1308.4564) - 2 components / 5 metrics

The cached text is the arXiv preprint; its title reads "Nonreciprocal light transmission in parity-time-symmetric
whispering-gallery microcavities" vs the journal title "Parity-time-symmetric whispering-gallery microcavities"; same
authors and work, treated as the preprint of the listed paper (noted in component notes; locators are arXiv pages).

- `cmp_lit_peng2014_er_toroid_ur1` resonator.disk (Er3+-doped sol-gel silica toroid), platform silica: q_loaded
  3.3e6 at 1533.8 nm and 2.4e6 at 1417.0 nm (p.3, Fig. 1(D), measured), 2.9e7 passive mode (Fig. 2 caption,
  author_estimate).
- `cmp_lit_peng2014_silica_toroid_ur2` resonator.disk (undoped silica toroid): q_loaded 3e7 at 1533.8 nm (measured),
  2.0e7 second mode (p.6 / Fig. 2 caption, author_estimate).

Not entered and why:
- The PT-symmetric coupled pair as a nonreciprocal device: no isolation, transmission ratio or threshold printed
  (Fig. 5 shows forward at the noise level, backward peak ~20 normalized); computing a ratio from a noise floor would
  be an estimate. No row (no performance value).
- Er gain (Fig. 1E-F), mode splittings, linewidth differences, coupling strengths (Figs. 2-3): plotted only.
- Toroid diameters: only 30 um scale bars (scale-bar measurements are not entered).
- Fiber tapers: setup coupling, no values.

Judgment calls:
6. Unqualified Q entered as q_loaded. Fig. 1(D) values `measured` (spectra shown, extraction not described);
   Fig. 2-caption values (2.9e7, 2.0e7) `author_estimate` (no spectrum or extraction shown for those modes, carmon2004
   precedent). Auditor may prefer `measured` for all.
7. uR1 has two different printed 1550-band Q values (3.3e6 p.3 vs 2.9e7 Fig. 2 caption); both kept on separate rows
   with a conflict note (identity of the device is clear, the mode / conditions are not stated).
8. Fig. 2 values carry `wavelength_nm` 1550 from the printed "1550 nm band" (p.5) as a stated wavelength.

Fab / facility: none. "were fabricated at the edges of two separate chips" (p.3) is passive with no org; authors at
five institutions. No facility acknowledged. No missing orgs.

## lit:hamaoka2019 (JLT 2019) - 0 components / 0 metrics

Fiber transmission-system experiment (150.3 Tb/s over 40 km LWPF, S/C/L bands). Every component is system or setup
equipment or out of scope: TDFAs, EDFAs and backward-pumped distributed Raman amplifiers (fiber amplifiers, out of
scope), the 40 km low-water-peak transmission fiber (chromatic dispersion 17.55 ps/nm/km at 1550 nm, loss profile
Fig. 6 "used in our previous studies [4], [8]"; a transmission fiber span is not a component class), WSS gain
equalizers, comb filter, UWB WDM couplers, PDM-IQM (35 GHz) and coherent receiver (43 GHz PDs) of the setup (no
characterized device values, setup equipment), laser linewidths (setup lasers). Capacity, SE, Q-factors and OSNR
penalties are link-level results. Stopped on nothing.

## lit:kazama2016 (JLT 2016 / vol. 35 2017) - 2 components / 10 metrics

- `cmp_lit_kazama2016_ppln_opa_psa_module` amplifier.parametric (fiber-pigtailed 50 mm PPLN OPA module used as
  non-degenerate PSA): external gain 17 dB (16 channels, -25 dBm/ch, measured, ref_plane fiber), gain bandwidth
  > 12 nm (measured), separate NF -0.9 dB and combined NF 2.1 dB (derived via the cascade formula), output OSNR
  46.2 dB (ratio of amplified signal to the PSA's intrinsic ASE level), calculated OPA phase-matching bandwidth about
  60 nm (simulated, as asobe2012 m6), length 50 mm.
- `cmp_lit_kazama2016_ppln_shg_module` frequency_converter.shg (50 mm PPLN SHG module): generated SH wavelength
  776.67 nm, poling period 18.5 um (design_target; calculation parameter), length 50 mm.

Not entered and why:
- Parametric crosstalk below the -46.2 dB noise floor for input < -22.5 dBm/ch at 17 dB gain (p.4, Fig. 7(b)):
  crosstalk_db is not allowed on amplifier (gap below).
- Gain flatness +/- 0.25 dB (p.4): no gain-ripple parameter (kept in the gain row notes).
- SHG phase-matching bandwidth about 0.1 nm / 12.5 GHz (calculated, p.2): no acceptance-bandwidth parameter on
  frequency_converter (gap below).
- PSA + EDFA cascade NF -0.7 dB, EDFA NFs 4.8 / 5.0 dB: include setup EDFAs.
- 2.5 dB link SNR improvement, about 6 dB SNR advantage, QPSK Q-factors: link-level results.
- Idler generator (a second SHG/OPA pair in the transmitter): no values of its own.
- Poling period not entered on the OPA row: poling_period_um is allowed only on frequency_converter.

Judgment calls:
9. OSNR 46.2 dB: the printed "noise level of -46.2 dB by comparison with the amplified signal level ... from the
   intrinsic ASE of the PSA" entered as osnr_db (positive ratio, `measured`); resolution bandwidth and input power of
   that spectrum are not stated. Auditor may prefer component notes only.
10. SHG module kept as a row with the generated SH wavelength (center_wavelength_nm, a performance parameter for
    frequency_converter) as its only performance value; asobe2012 left its SHG module out because only "0.77 um band"
    was printed. Auditor may drop it.
11. Poling period 18.5 um and 50 C are printed as parameters of the phase-matching calculation; entered as
    design_target (L = 50 mm matches the stated device length); temperature not put on any measured row.
12. Gain row wavelength `band: c_band` (ITU Ch. C31-C46; only C32 1551.72 nm, C39 1546.12 nm and C46 1540.56 nm are
    printed), no inferred numeric range.
13. Platform empty on both rows (direct-bonded PPLN, guiding stack not stated; asobe2012 / abe2025 precedent).
14. The 16-channel PSA was first reported at a conference by the same authors (ref. [16]); this journal extension
    keeps its values.

Fab / facility: none. "two PPLN waveguides based on the direct bonding technique [17]" (p.2) carries no fabrication
statement or org; all authors at NTT. No facility acknowledged. No missing orgs.

## Missing fab / facility orgs

None (no paper in this batch states a fabricating org or a facility).

## Registry gaps (skipped value + locator + proposed definition)

- `zero_dispersion_wavelength_nm` (waveguide_platform, amplifier, frequency_converter, resonator): lin2006 1551.3 nm TM
  / 1551.1 nm TE, simulated (p.4); 1546 nm TM for the Fig. 1 rib (p.4). "Wavelength where beta2 of the stated mode
  crosses zero; mode and method in condition."
- `tod_ps3_per_km` (or beta3 / beta4 pair): lin2006 beta3 3.90e-3 / 3.95e-3 ps3/m, beta4 -1.87e-5 / -4.84e-5 ps4/m (p.4).
  "Third-order dispersion beta3 of the stated mode at the stated wavelength, sign as printed."
- `conversion_bw_nm` on frequency_converter: lin2006 220 nm and 90 nm CW parametric generation bands (p.7-8);
  kazama2016 SHG phase-matching bandwidth about 0.1 nm / 12.5 GHz (p.2, calculated). "Wavelength span of the stated
  wave over which the conversion / phase-matching criterion holds (criterion and level in condition)."
- `crosstalk_db` allowance on amplifier: kazama2016 parametric crosstalk < -46.2 dB at input < -22.5 dBm/ch (p.4,
  Fig. 7(b)). Definition as the existing crosstalk_db, type (inter-channel parametric) in condition.
- `gain_ripple_db` on amplifier (already listed in D706): kazama2016 +/- 0.25 dB over 16 channels (p.4); lin2006
  dual-pump < 2 dB ripple over 1390-1730 nm (p.13, simulated). "Peak-to-peak gain variation across the stated band or
  channel set."
