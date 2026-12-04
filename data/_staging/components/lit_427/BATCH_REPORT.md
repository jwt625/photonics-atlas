# lit_427 batch report

Distilled 2026-12-04. Papers: lit:mashayekh2021, lit:baba2008, lit:hulme2017, lit:mercante2016, lit:kim2019b.
Totals: 36 components, 211 metric rows, 18 attribute rows (2 modulator rows). Validation:
`merge_component_staging.py data/_staging/components/lit_427 --dry-run` -> 0 errors, no warnings for this batch.
Page-1 titles checked against the source rows: all five match. None of the five papers had component rows before.

## lit:mashayekh2021 (Optics Express 2021, SiN visible multi-color laser engine PIC)

27 components / 150 metrics.

- `mle_pic` (wdm.other): Table 1 measured path losses (8 rows, one per output fiber per color), 3-dB passbands of the
  488 / 561 / 640 nm paths (Fig. 6), n_channels 4, n_outputs 2.
- `wg` (straight): 0.3-0.4 dB/cm at 405 nm (author_estimate), film 22 nm design / 26 nm fitted, BOX 8 um, clad 8 um,
  routing widths per color.
- `bend_405/488/561/640` (simulated about 0.01 dB per 90 deg bend at R = 1.3 / 1.7 / 5 / 7 mm).
- `crossing` (simulated 0.2 / 0.15 / 0.1 / 0.07 dB at 90 deg, crosstalk > 47 dB).
- Edge couplers: `ec_1um` (Table 1 per-facet IL 8 / 1.65 / 1.2 / 0.85 dB; Table 2 measured and simulated far-field
  half angles at 488 / 561 nm), `ec_1p1um` (640 nm input, Table 2), `ec_4p25um` (405 nm input, simulated angles only),
  `ec_3p5um` (test structure, ~4 dB at 405 nm, 2-4 dB over 405-640 nm).
- 8 MMI rows (`mmi1x2_*`, `mmi2x2_*`): excess loss < 1.5 dB (stated for all), 3-dB passbands (229 / 446 / 642 / 673 nm
  and ~70 / ~160 / ~180 / ~185 nm), 2x2 imbalance ~20 % -> 0.79 dB derived, Table 3 geometry.
- 4 switch rows (`switch_*`, switch_fabric.other): extinction > 10 dB ("for all devices", Fig. 5).
- `tops` (thermo-optic): P2pi 270 / 307 / 375 / 450 mW (measured) + Ppi halved (derived), 400 +/- 50 ohm, 100 us 1/e
  response, 1.6 kHz cutoff (derived by the authors), heater 1500 x 20 um, 8 um above the core.
- `wlc488/561/640` (wdm.other): add-port 3-dB bandwidth ~52 / ~55 / ~60 nm, test-structure IL < 2 dB, Table 1 budget
  IL 1.0 / 1.5 / 3.0 dB (author_estimate), simulated 4 % cross-coupling -> 14 dB crosstalk, Table 4 geometry.

Not entered:
- 6 +/- 1 dB / 12 +/- 1 dB system IL summaries (p.6, p.17): the Table 1 per-port values cover them (note on the row).
- Table 1 power-budget column (estimate) and the "~1 dB" per-MMI average over all MMI types (family value).
- Module-level ~1.5 dB free-space input-coupling loss (p.6): attributed to the authors' earlier article (ref. 35).
- 5 dB IL and ~16 dB extinction of the single-output chip (ref. 27, authors' earlier paper).
- Endcap power levels (a couple of 100 mW at 405 nm, 3 W at 532 nm, p.4): not clearly this paper's measurement.
- Back-reflection ~-14 dB at the chip edges (p.5): stated for all facets, origin not stated; in coupler notes.
- Simulated single-mode cutoff widths, alternative bend radii (0.5-3 mm for < 0.1 dB), WLC test-structure lengths for
  >= 80 % cross-coupling (no parameter, see registry gaps), passband shifts (12 / 23 / 35 nm; ~20 nm for the WLCs).
- Y-junction terminations, fiber-array attach, laser diodes / FDDL (purchased sources, setup): no own values.

Fab / facility: none set. The paper names "the TriPleX SiN platform ... adapted by LioniX International" (p.2) but no
fabrication statement; `process_name` "TriPleX SiN platform, visible-range adaptation, single strip geometry", fab
empty (roeloffzen2018 precedent). LioniX International is in the registry (`org_lionix_international`) if the auditor
rules the platform sentence a fab statement. Funding Horizon 2020 only; no facility.

## lit:baba2008 (Nature Photonics 2008 review, slow light in photonic crystals)

0 components / 0 metrics. Review: every experimental value and figure is credited to cited work (Figs. 1(c), 3, 4, 5,
6 "adapted with permission from ref. 44 / 45 / 50 / 61", including the author's own earlier papers); the remaining
numbers are textbook examples (DBP worked example, typical PCW hole size 240 nm / lattice 450 nm, GVD order of
100 ps/nm/mm). Nothing entered (cited values; values reproduced from the author's earlier work).

## lit:hulme2017 (Optics Express 2017, heterogeneous Si-InP microwave synthesizer)

4 components / 29 metrics.

- `pd_a` (photodetector.iii_v_on_platform, 4 x 30 um): responsivity ~0.4 A/W (author_estimate: de-embeds a ~10 dB
  facet loss of unstated origin), bandwidth 65 GHz at -5 V for 1 and 3 mA (measured), 57 / 46 GHz at -3 V for 1 / 3 mA
  (read off Fig. 4 dashed markers), dark 10 nA at -2 V, C_J 17.53 fF and R_C 24.92 ohm from the S11 fit (measured),
  saturation 9 mA at -5 V / 70 GHz, RF power -8.22 / -13.52 dBm (Fig. 7(a) labels), absorber geometry.
- `pd_b` (3 x 15 um): responsivity ~0.25 A/W, bandwidth 67 GHz at 1 mA (bias not stated), saturation 6.5 mA,
  RF power -10.08 dBm at -5 V, absorber geometry.
- `laser_rbr` (laser.tunable): 42 nm tuning, 7.7 mW max (integrating sphere), 148 kHz best linewidth, 148-280 kHz
  across tuning.
- `laser_crrx1` (laser.tunable): 21 nm tuning, 10.5 mW max, 148 kHz best, < 200 kHz across tuning.

Not entered:
- RC-limited 133 GHz (S11 model extraction) and transit-limited ~74 GHz (calculated with a cited drift velocity).
- One sentence's "67 GHz" for PD A (p.5) against 65 GHz in abstract, results and conclusion: 65 GHz kept.
- PD B dark current (log-scale curve, no printed value); PD B -3 V label "-13.52 dBm" in Fig. 7(b) disagrees with its
  curve (peak near -17 dBm): not entered.
- 4-5 dB PD roll-off at 70 GHz (no photodetector parameter for a roll-off at a frequency).
- Ring circumferences (256 / 271, 337 / 368 um; no radius stated, rings not stated circular), CRR coupling
  coefficients 2.25 / 2.25 / 36 % (laser design, no laser parameter), calculated mirror spectra (Fig. 9).
- Microwave generator system result (beat tones 1-112 GHz, Fig. 16): system level, no class / parameter.
- Si waveguide / SOI (500 nm, 1 um BOX): no loss value; III-V modulator stack named but no modulator result.
- "~0.25 vs ~2 MHz" linewidth comparison (p.9) carries a citation to other work.

Fab / facility: none. Fabrication in the passive voice with the bonding process of ref. 6; no org named, no facility
acknowledged (funding Keysight). Platform `other` (heterogeneous III-V on SOI) with the stack in core_material.

## lit:mercante2016 (Optics Express 2016, 110 GHz LiNbO3-on-Si modulator)

3 components / 15 metrics / 18 attributes.

- `mod_tuned` (modulator.phase): DC Vpi ~9.4 V (sideband), VpiL 9.4 V cm (derived), 3-dB bandwidth ~40 GHz as the
  paper's "3 dB Vpi(f)" point, 7.85 dB roll-off at 110 GHz, ~15 dB fiber-to-fiber IL, electrode length / width / gap /
  thickness, LN 3.3 um and ridge 1.3 um (SEM labels), UV15 ~7 um as box_thickness_um.
- `mod_untuned` (modulator.phase): DC Vpi ~9.4 V, length.
- `wg` (straight): ~1 dB/cm by cutback (TE, 1550 nm inferred).
- Attributes on both modulator rows: lithium_niobate, pockels, monolithic, tw_cpw, single_ended,
  per_arm_phase_shifter, x-cut, substrate, electrode metal.

Not entered:
- n_rf 2.54 -> 2.33 and Z0 39.85 -> 44.95 ohm after a 1.5 um etch in "one of the tested devices" (p.4): sample
  identity not tied to either modulator row (in notes).
- Vpi(f) curves of Fig. 3(b) (not read off), S-parameters of Fig. 3(a), simulated single-mode slab window.
- Facet coupling loss alone (no number; fiber mode ~10.5 um vs ~5 um).

Fab / facility: none. Passive fabrication with no org named; authors at University of Delaware and Phase Sensitive
Innovations (both in the registry). Acknowledgment names program managers only.

## lit:kim2019b (ISSCC 2019, 3D-integrated SiPh / 65 nm CMOS OPA)

2 components / 17 metrics.

- `opa_32` (free_space_emitter.other): 32 elements, SLSR 8.5 dB, beam FWHM 0.15 / 0.6 deg (Phi / Theta), steering
  16 deg (phase, 1530 nm) and 18.5 deg (wavelength 1490-1610 nm), antenna length 500 um, period 702-754 nm and pitch
  4 um (figure labels), aperture 0.065 mm2 and die ~0.5 mm2 (derived).
- `tops` (thermo-optic): 270 ohm design (author_estimate), 268-298 ohm over 60 heaters (Fig. 29.5.4 histogram),
  2 pi at 3.3 V (author_estimate), 20 mW/pi (table, origin not stated, author_estimate), ~50 kHz thermal bandwidth,
  30 um heater.

Not entered: comparison-table columns of other works; ~300 uW per DAC CMOS overhead (electronics); TOV pitch 7 um;
directional couplers and inverse-taper edge coupler (no values; ">>100 nm" bandwidth is a generic statement);
lateral resolution at 100 m (derived system figure); perturbation depths 7 / 40 nm (no free_space_emitter parameter;
in the period note).

Fab / facility: none. Photonics "fabricated with 193 nm immersion lithography on a 300 mm SOI wafer", no org named;
`process_name` kept as printed (3D-integrated silicon photonics / 65 nm bulk CMOS). Authors at UC Berkeley, MIT and
Colleges of Nanoscale Science and Engineering (Albany). Berkeley Wireless Research Center thanked "for continued
support" (p.1): not a fabrication or facility statement, not entered.

## Missing fab / facility orgs

None needed: no fab or facility statement in any paper of this batch.

## Judgment calls for the auditor

1. mashayekh2021 system PIC classed `wdm.other` (4-color combiner with per-color switches); the paper calls it a
   wavelength-selective switch in function. `switch_fabric.wss` would not allow `bw_3db_nm`.
2. mashayekh2021 fab left empty although LioniX International is named as the adapter of the TriPleX platform (p.2).
3. mashayekh2021 "excess loss below 1.5 dB for all targeted wavelengths" and "extinction above 10 dB for all devices"
   entered as bounds on each MMI / switch row (stated for each device, not a typical value).
4. mashayekh2021 0.3-0.4 dB/cm at 405 nm (introduction, next to citations) entered as author_estimate.
5. mashayekh2021 WLC Table 1 IL (1.0 / 1.5 / 3.0 dB) entered as author_estimate power-budget terms beside the
   measured test-structure bound < 2 dB.
6. mashayekh2021 WLC 4 % cross-coupling (simulated, Fig. 15(b)) converted to crosstalk_db 14 (simulated).
7. hulme2017 internal responsivities author_estimate (facet loss ~10 dB of unstated origin subtracted).
8. hulme2017 PD B saturation 6.5 mA given bias -5 V from the sentence structure.
9. mercante2016 classed `modulator.phase` (one waveguide in one CPW gap, sideband Vpi; no interferometer described);
   platform `lnoi_rib` for thinned bulk LN on UV15 adhesive on Si; integration `monolithic` (LN the only guiding
   material). Both `bw3db_ghz` 40 (the paper's 3-dB Vpi(f) point) and `eo_rolloff_db` 7.85 at 110 GHz are entered.
10. mercante2016 IL ~15 dB placed on the tuned modulator row only (stated for "the modulator"; untuned row notes it).
11. kim2019b 2 pi at 3.3 V and 20 mW/pi entered as author_estimate (stated with the design resistance; measurement
    not described).

## Registry gaps

- Combiner / directional-coupler cross-coupling fraction for `wdm` (mashayekh2021 p.15, >= 80 % at 1535 / 3020 /
  6114 um straight sections, Fig. 14): proposed `cross_coupling_pct` (wdm: power fraction coupled to the cross
  waveguide at the stated wavelength and length). Not entered.
- Photodetector RF roll-off at a stated frequency (hulme2017 p.6, 4-5 dB at 70 GHz): proposed widening of
  `eo_rolloff_db` (or a `rolloff_db`) to photodetector. Not entered.
- Grating-emitter perturbation depth (kim2019b Fig. 29.5.3, 7 nm to 40 nm apodized): `sidewall_corrugation_depth_nm`
  does not list free_space_emitter. Not entered.
