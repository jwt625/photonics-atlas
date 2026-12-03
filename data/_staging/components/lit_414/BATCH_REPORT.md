# lit_414 batch report

Papers: lit:li2016, lit:huang2015, lit:li2011, lit:dong2012. Distilled 2026-12-02 (verified_on). Validation:
`merge_component_staging.py data/_staging/components/lit_414 --dry-run` -> +8 components, +71 metrics, 0 errors
(the three WARN lines belong to merged batches, not to lit_414).

Page-1 titles match the source rows for all four papers. li2016 is the arXiv v1 preprint (1510.02527, dated
2015-10-12) of the Nature Photonics 2016 article; locators are preprint pages, the supplement is inside the same
text (p.11-21).

## lit:li2016 (Si3N4 microring FWM Bragg-scattering frequency converter) - 3 components / 30 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_li2016_sin_ring_r40 | resonator.ring | 18: Q_L / Q_i / Q_c and loaded linewidth in the 1550 nm and 980 nm bands, linewidth 4 pm (signal resonance), FSR 572.39 / 572.25 GHz, D2/2pi -31.04 / -3.43 MHz, R 40 um, 1400 x 480 nm, 3 um BOX, footprint < 5000 um2 |
| cmp_lit_li2016_fwmbs_converter | frequency_converter.other | 10: on-chip photon-flux conversion efficiency (980 nm intraband 24 % OSA / about 25 % single-photon level / about 25 % at 5 FSR; LLE simulation 20.9 %; upconversion 60.3 %; downconversion 52.5 % at mu = 7, maximum about 60 %, > 10 % at 13 THz), Kerr gamma 2.07 / 3.32 W^-1 m^-1 |
| cmp_lit_li2016_lensed_fiber_facet | fiber_chip_coupler.edge | 2: per-facet coupling loss about 5.5 dB (1550 nm band) and 6.5 dB (980 nm band) |

Not entered and why:
- Signal tuning range within 3 dB of the maximum downconversion efficiency, "estimated to be nearly 8.2 THz" (p.7):
  no registry parameter for a signal-acceptance span in THz (tuning_range_nm would need an assumed centre wavelength).
  Registry gap: `signal_acceptance_bw_thz` (frequency_converter; span of input-signal frequency over which the
  conversion efficiency stays within the stated level of its maximum, level and pump configuration in condition).
- Background noise powers (few fW on resonance, about 120 GHz detection bandwidth, p.6 Fig. 4(e); about 8 pW
  resonant noise for the mu = 7 idler at 1528 nm, 80 GHz bandwidth, p.8 Fig. 6(c)) and SNR > 80:1 (p.6): no
  registry parameter. Registry gap: `noise_power_fw` (frequency_converter; added noise in the idler band with the
  signal off and pumps on, detection bandwidth and pump powers in condition).
- Signal conversion bandwidth > 1 GHz (abstract): it is the cavity linewidth, entered as linewidth rows on the ring.
- D3/2pi (0.71 / -0.30 MHz): no parameter. Fig. 2(b) simulation parameters (820 nm access waveguide, 250 nm gap,
  25 um pulley length): simulation inputs; the fabricated device was picked from a gap / coupling-length series and
  its own values are not stated. Supp. Fig. S2 coupled-mode simulation limit about -5 dB: not tied to the device data.
- Projected SNR > 1000:1 with 5 % gating and the interband translation "> 560 nm": estimates / ranges without a
  parameter.

Missing fab / facility orgs: none entered. Methods fabrication is passive with no org (p.9, D80b); all authors at
NIST CNST (one also Maryland NanoCenter); the UMD / NIST-CNST cooperative agreement is funding (p.10, D80c), as in
the lu2019b precedent.

## lit:huang2015 (all-fiber mode-group-selective photonic lanterns from GI-MMFs) - 2 components / 20 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_huang2015_mgs_pl_2group | mode_converter.mdm_mux | 8: IL < 0.6 dB, mode selectivity 20 dB (groups 1 and 2), 1-1 39 dB (Fig. 8 label), 2-2 40 dB / about 18 dB rejections, inter-group crosstalk about 18 dB, 3 inputs / 1 output |
| cmp_lit_huang2015_mgs_pl_3group | mode_converter.mdm_mux | 12: IL < 0.6 dB, mode selectivity 20 / 10 / 7 dB (groups 1-3), cell rejections 31, 40, 16, 35, 13, 15 dB, 6 inputs / 1 output |

Not entered: taper ratios (8.5 / 11.2) and final diameters (27 / 29 um) (Table 1; no registry parameter, in
core_material); Fig. 3-4 simulations (no performance numbers); the 1 % index contrast (simulation value).
Fab / facility: none stated (authors at Bell Labs / Alcatel-Lucent, CREOL, University of Sydney, OFS; no
fabrication statement naming an org; acknowledgments are grants).

## lit:li2011 (25 Gb/s carrier-depletion CMOS ring modulator with integrated Si-resistor heater) - 2 components / 16 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_li2011_ring_r7p5_pn | resonator.ring | 13: Q about 8000 at 0 V, notch depth about 27 dB (Fig. 5(a) read), 26 pm/V chord (+0.5 to -0.5 V), FSR 12.6 nm (origin not stated) and 12.8 nm (design), thermal tuning range 5.3 nm, R 7.5 um, 380 nm ring / 300 nm bus, 220 nm etch, 80 nm slab, 300 nm Si (derived), footprint 400 um2 |
| cmp_lit_li2011_si_resistor_heater | phase_shifter.thermo_optic | 3: 190 pm/mW, 750 ohm, 66 mW per 12.6 nm FSR |

Not entered: modulator metrics (rule 2; EO-atlas candidate, no EO atlas row for 10.1364/oe.19.020435): EO 3-dB
bandwidth 16.3 GHz at 0 V, RC limit about 28 GHz, photon-lifetime limit 24 GHz, about 7 fJ/bit, eye ER 7.6 dB at
20 Gb/s and > 5 dB at 25 Gb/s, Fig. 7(a) circuit values. Fig. 3 simulated trade-off and the "typical
alpha_other about 6 dB/cm" assumption (p.4) are design inputs. Built-in voltage about 0.95 V (estimate, no
parameter). "Up to 20 times" efficiency with substrate removal is cited (ref. [20]). Grating couplers: no values.
Fab: org_freescale_semiconductor with process_name "Luxtera/Freescale 130nm CMOS Photonics technology" (p.5,
D866 precedent); the Luxtera tapeout thanks is not fab (D859). No missing orgs.

## lit:dong2012 (112 Gb/s monolithic PDM-QPSK silicon modulator) - 1 component / 5 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_dong2012_pr_pbc | polarization.psr | 5: TM excess loss of PR + PBC about 2 dB (measured, on_chip_excess relative to TE), 0.9 dB average budget term (author_estimate), Si width about 500 nm, 220 nm Si, 3 um BOX |

Not entered: modulator values (Vpi about 10 V, on-chip IL about 4.2 dB, 30 Gb/s; rule 2, EO-atlas candidate, no EO
atlas row for 10.1364/oe.20.00b624); 1.5 dB / > 30 dB / 60 nm of the cited polarization-diversity circuit (ref. [9],
rule 3; the paper says its PR / PBC parameters are those of ref. [9]); "> 95 % TM / < 5 % TE" coupling (generic
design possibility); OSNR penalties 0.9 dB and simulated 0.6 dB (system values); thermal phase shifters and the 2x2
coupler (no values).
Fab: org_astar_ime borderline (D84b, doerr2010 / D625 precedent): acknowledgment thanks two staff of the
"Institute of Microelectronics, Singapore" for fabrication (p.6); the fabrication sentence (p.3) is passive. The
printed string "Institute of Microelectronics, Singapore" is still not an alias of org_astar_ime (only
"Institute of Microelectronics", "Institute of Microelectronics, A*STAR", "Institute of Microelectronics (IME)",
"IME"): alias request for the org round (lit:dong2012 p.6, fab role).

## Judgment calls for the auditor

1. li2016 Q_i rows kept `measured` (not D403 author_estimate): the paper selects the device as overcoupled in both
   bands from a measured gap / coupling-length series (p.2) and shows the pump-induced over -> critical -> under
   coupling change (p.3). Q_c rows `derived` (Table II values equal 1/(1/Q_L - 1/Q_i), arithmetic not shown).
2. li2016 one ring row plus one converter row (D396, ferrera2021 / lu2019b precedent); the photon-flux conversion
   efficiency goes in `power_conversion_efficiency_pct` with the definition in condition (lu2019b m2 precedent),
   basis `derived` (on-chip from measured coupling / filter losses, p.6). The two "about 25 %" rows (1 FSR SPAD and
   5 FSR) and the -6.2 dB OSA row are kept separately (different measurements / pump separations).
3. li2016 linewidth 4 pm entered `author_estimate` (printed only as the normalization of simulation axes).
4. li2016 bands: the paper prints "1550 nm band" / "980 nm band" for Q, coupling loss and gamma; entered as
   `c_band` / `nir_below_o` with `wavelength_inferred` true (scan ranges in notes); FSR / D2 rows carry the
   omega_0 wavelengths 1550.6 / 974.4 nm.
5. li2011 FSR 12.6 nm `author_estimate` (origin not stated, D76) and the dependent 66 mW per FSR also
   `author_estimate`; the 26 pm/V DC shift kept as a resonator tuning value (dong2009 / D643), flagged as an EO-atlas
   candidate.
6. li2011 tuning_range_nm 5.3 nm is the demonstrated operating range (Fig. 6 / Fig. 9), not a maximum.
7. dong2012 one `polarization.psr` row for PR + PBC (values only for the pair), platform `si_sin_multilayer` (PR
   guides in SiN-on-Si; PBC Si only). The 2 dB TM excess is entered as `insertion_loss_db` scope `on_chip_excess`
   (relative to the TE path) rather than `pdl_db` (two separate input paths, not one input with varying
   polarization); the 0.9 dB average term `author_estimate` (budget term; matches -10 log10((1 + 10^-0.2)/2)).
8. huang2015 IL < 0.6 dB entered on both lantern rows (stated as a bound "for both MGS-PLs"), scope
   `device_total` with the splices and butt coupling in `includes`; all selectivity rows are system values (lantern
   used as MUX and DEMUX in reflection with 50 m GI-MMF), in condition. The 39 dB 1-1 value is a Fig. 8 printed
   label (basis measured, D702).

## Registry gaps

- `signal_acceptance_bw_thz` (frequency_converter): li2016 "nearly 8.2 THz" (p.7, downconversion, within 3 dB of the
  maximum efficiency, pumps about 50 mW / 8 mW).
- `noise_power_fw` (frequency_converter): li2016 few fW (p.6, Fig. 4(e), 120 GHz bandwidth) and about 8 pW (p.8,
  Fig. 6(c), mu = 7 idler, 80 GHz bandwidth).
- No parameter for photonic-lantern taper ratio / final diameter (huang2015 Table 1: 8.5 / 27 um and 11.2 / 29 um).

## Missing orgs

- "Institute of Microelectronics, Singapore" (lit:dong2012 p.6 acknowledgment, fab role): alias of org_astar_ime
  missing (row uses org_astar_ime).
