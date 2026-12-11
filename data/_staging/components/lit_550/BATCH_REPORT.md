# lit_550 batch report (parrain2015, shao2016, hu2009, hsu2018)

Validation: `merge_component_staging.py data/_staging/components/lit_550 --dry-run` -> +18 components, +83 metrics,
+0 attributes, 0 errors, no warnings on this batch. No modulators (no `component_attributes.csv`).

Page-1 titles match the source rows for all four papers; none is a correction or another paper. All four were selected
as benchmark-table citations; only what each paper reports for itself is entered.

## parrain2015 (Optics Express 23, 19656, 2015): 7 components / 25 metrics

Text layer clean except the equations (garbled, not needed). Fig. 8 values and the Fig. 9 / 10 wavelengths read from
the page renders (page_12, page_13, page_14).

| component | class | kind | metrics |
|---|---|---|---|
| disk1_r2p457 | resonator.disk | fabricated | 10: radius 2.457 um (TEM fit), 200 nm, sidewall roughness sigma 1.05 nm (Table 1), simulated Qrad for TE p = 1-4 (9.12e9 / 4.06e7 / 4.71e4 / 82), Qscatt for p = 1-3 read off Fig. 8 (about 2e6 / 6e5 / 2e4) |
| disk_r2p5_fig9 | resonator.disk | fabricated | 3: Qabs 1e5-1e6 (author_estimate, model fit), R 2.5 um, 200 nm |
| disk_fig10 | resonator.disk | fabricated | 1: loaded Q 2.3e4 at 333 uW (under-coupled) |
| disk_liquid_fig11 | resonator.disk | fabricated | 2: loaded Q 6e4 in water / ammonia at 1530 nm, simulated 15.2 % WGM energy in the liquid |
| disk_r5_design / disk_r2p5_design / disk_r1_design | resonator.disk | design | 3 each: Qrad > 1e8 (R 5 um, TE p <= 5), > 1e10 (R 2.5 um, TE p = 1), > 1e10 (R 1 um, 300 nm, author_estimate); radius and thickness |

Not entered:
- "Best measured Qs saturate at half a million" (p.4, p.12): cited earlier work (refs. 13-16).
- kappa_abs "in the 1-10 GHz range" (p.14): Qabs = omega_cav / kappa_abs makes it an angular rate; the per-2pi value
  `kappa_absorption_mhz` needs is not printed (Qabs entered instead).
- Liquid-absorption Q limit 6e4 and effective absorption 2 /cm (p.16): computed from the cited water absorption
  (13.3 /cm, ref. 42).
- Resonance shifts in liquids (about 15 nm red shift in water, a few nm blue shift in ammonia): no registry parameter.
  The Fig. 11 axes suggest about 9.5 nm between air (1523.1 nm) and water (1532.6 nm); noted on the row.
- Disks 2-5 of Table 1 (R, sigma, Lc only): geometry-only, no rows. Correlation length Lc (68 nm for disk 1): no
  parameter (registry def of `sidewall_roughness_rms_nm` excludes it).
- TM Qrad "at best a few thousands" (p.4): no number. Fig. 2 per-mode Qrad curves and Fig. 8 left-panel waviness sweep
  (artificial 50 nm waviness): not entered beyond the text values. TPA estimate (50 uW for R 1 um, Q 1e5): no parameter.
  Bulk TPA beta 10-30 cm/GW: cited.

Fab / facility: fab empty (passive "are fabricated", no org named; authors at Universite Paris Diderot MPQ and CNRS LPN,
two orgs). Acknowledgments list only funding (ANR, ERC). No missing orgs.

## shao2016 (Optics Express 24, 1865, 2016): 5 components / 21 metrics

Text clean; Fig. 4 and Fig. 6 read from page_06 / page_08.

| component | class | kind | metrics |
|---|---|---|---|
| sinx_wg_1p4x0p6 | waveguide_platform.straight | fabricated | 8: loss 0.79 dB/cm mean (1550-1600 nm, rings R > 40 um), > 10 dB/cm (1500-1545 nm), width, 600 nm, BOX 2 um, n_eff > 1.76 and 1.763 (simulated), film index > 1.95 (ellipsometry, 400-2500 nm) |
| bend_r20 | waveguide_platform.bend | fabricated | 1: R 20 um ring loss 2.0-4.6 dB/cm (Fig. 6 reading) |
| ring_r60 | resonator.ring | fabricated | 10: loaded Q 1.28e5 / 1.56e5, 3-dB bandwidth 0.012 / 0.01 nm, FSR 3.26 nm (TE), notch about 11.3 dB (Fig. 4(b) reading), radius, gap, ring and bus width |
| dbr_microcavity | resonator.photonic_crystal | fabricated | 1: cavity resonance 1587 nm |
| dbr_mirrors | reflector.bragg | fabricated | 1: stopband width 260 nm (1470-1730 nm, derived) |

Not entered:
- Table 1 rows of other works (refs. 18, 21-25): cited.
- Earlier 12-period DBRs with reflectivity up to 99 % (ref. 20, the authors' own): cited.
- Film stress versus SiH4/N2 ratio, FTIR hydrogen content, films > 3 um without cracks: no component parameter.
- Per-radius ring losses for R 40 / 60 / 80 um from Fig. 6: covered by the printed average on the waveguide row (no
  separate rows); the R 20 um ring is entered as a bend row.
- Microcavity transmittance peak (about 27 % in Fig. 2(b)) and the calculated stopband: no parameter / simulated curve
  only.
- DBR pair counts 12.5 and 11.5: in core_material (half-integer counts).

Fab / facility: fab `org_sun_yat_sen_university` on all rows: "we further fabricate SiNx microring resonators" (p.5);
for the DBR stack the deposition is described in the first person (p.3); all authors at Sun Yat-sen University. No
facility. No missing orgs.

## hu2009 (IEEE Trans. Appl. Supercond. 19, 336, 2009): 4 components / 23 metrics

The text layer loses most symbols and inline values (ligatures and math dropped); every value was read from the page
renders: page_02 / page_03 in `figures/`, pages 1, 4 and 5 rendered from `source.pdf` into the batch scratch folder.
All rows are `design` (simulation only; the authors say the devices still have to be fabricated, p.5).

| component | class | kind | metrics |
|---|---|---|---|
| antenna_snspd_p200 | photodetector.snspd | design | 5: absorptance 96 % (TM), > 80 % with 30 nm gap, about 8 % (TE, Fig. 1(d) reading), pitch 0.2 um, wire width 0.1 um |
| antenna_snspd_p400 | photodetector.snspd | design | 3: absorptance 73 % (TM, 400 nm pitch, 300 nm antennae), pitch, wire width |
| wg_snspd | photodetector.snspd | design | 7: fiber-referred eta_c x A 76 % (TE, 50 um wire), absorption 3081 dB/cm from Im(n_eff) 0.00875, wire length / width / 4 nm thickness, waveguide 1300 x 300 nm |
| inverse_taper | fiber_chip_coupler.edge | design | 8: coupling loss about 1.2 dB (TE 450 nm tip, TM 500 nm tip), tip widths, taper 500 um, 300 nm, fiber MFD 9.8 um (specification), back-reflection about 10 % -> 10 dB |

Not entered:
- Earlier device efficiency 57 % and the 3 x 3.3 um detector (ref. 4, own group): cited.
- Comparison designs: cavity-only and grating-only curves (Fig. 1(b)), bare nanowire 0.19, cavity-integrated detector
  (absorptance 0.68; coupling 0.15 / 0.85 / 0.5 / 1 and eta_c x A 0.10 / 0.58 / 0.34 / 0.68 for 3 and 10 um detectors):
  reference designs, not the proposed components.
- Extra Si3N4 material loss about 0.2 dB: computed from a cited 5 dB/cm (ref. 14).
- Optimum cavity length 220 nm: no parameter (in core_material). Table I indices: cited inputs.

Fab / facility: none (design). No missing orgs.

## hsu2018 (IEEE PTL 30, 1052, 2018): 2 components / 14 metrics

Text clean; Fig. 2 checked on page_02.

| component | class | kind | metrics |
|---|---|---|---|
| mdm_3mode_link | mode_converter.mdm_mux | fabricated | 10: crosstalk 22 dB at 1550 nm and about 20 dB over 1520-1560 nm, fiber-to-fiber IL 11.9 / 11.8 / 12.5 dB (Ch1-Ch3), MUX/DEMUX IL about 6 dB (author_estimate, de-embedded), gap 200 nm, bus widths 450 / 1006 / 1556 nm |
| gc_10deg | fiber_chip_coupler.grating | fabricated | 4: about 3 dB per coupler, 1-dB bandwidth 27 nm, centre 1555 nm (all author_estimate, origin not stated), 10 deg |

Not entered:
- Data transmission: 64 Gb/s PAM-4 per channel, 192 Gb/s per wavelength, 2.6 Tb/s aggregate, BER curves, about 1 dB
  power penalty, VPI simulation of BER versus crosstalk: system-level, no component parameter.
- Hexagonal grating-coupler array for a 45 um pitch 7-core MCF: stated as possible ("can be used"), not shown.
- The AWGs, EDFAs, MZMs, DFBs and PD of the setup: measurement equipment.

Fab / facility: fab `org_imec` on both rows ("fabricated on 220 nm silicon-on-insulator (SOI) wafer by IMEC", p.2;
the grating couplers are on the same chip). No process / PDK named: `process_name` empty. No facility. No missing orgs.

## Judgment calls

(a) parrain2015 Fig. 10 disk: radius not stated and possibly the Fig. 9 disk (both near 1578-1579 nm); kept as its own
    row with the identity caveat in notes rather than merged or dropped.
(b) parrain2015 disk 1: simulated Qrad (text) and Qscatt (Fig. 8 reading) entered as `q_intrinsic` `simulated` with
    the loss channels in the condition (radiation-limited Q precedent); Table 1 sigma 1.05 nm entered over the text's
    1.02 nm (both noted).
(c) parrain2015 Qabs 1e5-1e6 `author_estimate` (fit with an uncertain pedestal radius as free parameter); kappa_abs not
    converted because the printed GHz figure is an angular rate.
(d) shao2016 DBR microcavity in scope as a chip-scale deposited stack; one stack entered twice (resonator.photonic_crystal
    for the 1587 nm resonance, reflector.bragg for the stopband) with cross-notes; platform `other` (no guided wave).
(e) shao2016 fab on the DBR rows from the first-person deposition description (p.3) plus single-org authorship; the
    ring rows have the explicit "we further fabricate".
(f) shao2016 ring-extracted loss `derived` (authors' formula on own drop / through data); the R 20 um ring as
    `waveguide_platform.bend` with figure-read values.
(g) hu2009 antenna design: the 30 nm-gap and TE values kept as conditions on the 200 nm-pitch design row (tolerance /
    polarization of the same design); the 400 nm-pitch variant (wider antennae) as a sibling design row.
(h) hu2009 eta_c x A 76 % entered as `absorbed_fraction_pct` with ref_plane fiber and the coupling included in the
    condition; absorption 3081 dB/cm computed from the simulated Im(n_eff) kept `simulated` (arithmetic on a simulated
    value), formula in notes.
(i) hsu2018 MUX/DEMUX "~6 dB" as `de_embedded` `author_estimate` (rests on the unexplained ~3 dB GC loss); fiber-to-fiber
    IL rows C band inferred.

## Registry gaps

- Roughness correlation length (parrain2015 Table 1, Lc 22-68 nm, p.9): proposed `roughness_correlation_length_nm`
  (waveguide_platform, resonator; correlation length of the sidewall / contour roughness from the autocorrelation fit,
  fit model in condition).
- Bulk-index resonance shift in a liquid without a per-RIU value (parrain2015, about 15 nm in water, p.15-16): no
  proposal (single value, index change not printed).
