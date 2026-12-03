# eo_gf_05 batch report (2026-12-02)

Distiller patch: `patch.yaml` (13 component edits, 78 metric edits, 66 metrics added; 0 deleted; no components or
attributes added or deleted). Check: `eo_gf_check.py ... --papers aimone2026,chaudhury2024,liu2021,luan2026,niels2025a,niels2026,shen2024,taghavi2022a,ummethala2021,yamaguchi2026`
-> run 1: 222 changes, run 2: 0 changes, errors 0 for the batch papers.

## Per paper

| paper | comp edits | metrics changed | metrics added | main content |
|---|---|---|---|---|
| aimone2026 | 1 | 6 | 3 | assembly bw3db 60 GHz, PAM-8 140 GBd, Z0 50 ohm design; net rate basis -> measured; film -> design_target; FEC conditions; energy note fixed (printed in pJ/bit) |
| chaudhury2024 | 0 | 0 | 0 | nothing entered: MRMs only simulated (GF45SPCLO); fabricated passive racetracks (Applied Nanotools) report INL only, no device-level modulation result |
| liu2021 | 1 | 7 | 4 | pending slab 300; PECVD buffer 0.1 um; T-rail period 50 um; predicted bw3db > 110 GHz (author_estimate); TE / 1550 nm stated on 6 rows |
| luan2026 | 3 | 13 | 12 | fab DTU (a/b/c); slot 50, Si 220, ring radius 40 / gap 130 (a), gap 100-150 range (c); OMA a/b/c; c means with n_samples 10; length printed in um -> design_target; BOX -> design_target |
| niels2025a | 0 | 2 | 4 | simulated VpiL 3.2; EO roll-off about 6.5 dB at 35 GHz (figure); SiN 1500 x 300 nm |
| niels2026 | 1 | 9 | 7 | fab imec + Ghent University, process iSiPP200 + LiTaO3 printing; VpiL 2.3 (push-pull); simulated Vpi 3.6; bw about 90 GHz (author_estimate); ER > 25 dB on 4 MZMs; FSR 4 nm; SiN 900 x 300 nm; data-rate basis -> measured |
| shen2024 | 5 | 32 | 23 | fab Yale (a-e); wafer / process geometry -> design_target (20 rows); bw3db at 4.8 / 6.4 / 6.8 K; d-m1 -> measured; Z0 about 50 ohm simulated; 300 K Vpi of e; AWG swings with SNR / BER; footprints; HSQ cladding; Nb width / thickness ranges |
| taghavi2022a | 1 | 3 | 5 | fab Georgia Tech, facility Georgia Tech IEN; tuning 120 pm/V; FSR 1.15 nm; slot 40, Si 250, pedestal 50; ER wavelength from Fig. 11 axis |
| ummethala2021 | 1 | 3 | 8 | fab KIT; pending VpiL 0.13, prop loss 60, RF loss 45; phase-section IL 6 dB; OOK 100 Gb/s; slot 100, rails 200, Si 220 |
| yamaguchi2026 | 0 | 3 | 0 | gap and electrode thickness -> design_target; length note basis (see Q1) |

## Pending values

- liu2021 slab_thickness_nm 300: entered (derived, 600 nm film minus 300 nm etch, p.4 main text).
- ummethala2021 vpil 0.13: entered as vpi_l_v_cm (derived unit conversion of printed 1.3 V mm, p.1 abstract; p.3).
- ummethala2021 prop_loss 60: entered (approx 6 dB/mm printed on p.5 and p.9 Supp.).
- ummethala2021 rf_loss 45: entered at 50 GHz (4.5 dB/mm, p.5); note records that the supplement (p.15) attributes the number to the CPW test structures (Q3).

## Basis conflicts

- niels2026 m2 (v_pi_v 3.5, evidence derived vs row measured): kept derived; it is the halving of the measured per-arm 7.0 V (p.4).

## Fab / facility / process (Contract v7)

- Set: luan2026 a/b/c DTU (p.8 author contribution); niels2026 imec + Ghent University with process (p.3, p.5); shen2024 a-e Yale (p.8); taghavi2022a Georgia Tech + facility Georgia Tech IEN (p.14, p.15); ummethala2021 KIT (p.3, p.9 Supp.).
- Left empty: aimone2026 (commercial foundry MPW, foundry not named); liu2021 (NanoLN wafer supplier only); niels2025a (no fabrication org stated); yamaguchi2026 (review, Q1); chaudhury2024 (no rows).
- Not set by judgment: DTU Nanolab (equipment training only); Yale staff thanks; CMC Microsystems "access to tools" (taghavi2022a); KNMF (funding list, ummethala2021).

## Registry gaps

- luan2026-b phase shift 0.46 pi at 20 V / 4 V (p.4 Fig. 3(e)): proposed `phase_shift_pi` for modulators (phase reached at a stated swing).
- liu2021 electrode microwave S21 roll-off < 2 dB to 67 GHz and 6 dB electrical bandwidth > 110 GHz (p.5, Fig. 5): proposed `rf_s21_rolloff_db` / `rf_bw6db_ghz` (electrode line, electrical).
- yamaguchi2026-b 1 dB EO bandwidth 100 GHz (p.2 Sec. 3): proposed `bw1db_ghz`.
- shen2024-e transduction efficiency 1.4e-4 (p.7): proposed `transduction_efficiency` (microwave-to-optical photon conversion of an EO transducer / modulator).
- aimone2026 termination resistance 35 ohm (p.2): proposed `termination_ohm`.

## Missing orgs

- None. All org ids used exist in `data/registry/organizations.csv`.

## Judgment calls

- aimone2026: authors' VpiL 1.1 V cm not entered (not reproducible from 3.26 V and 7.5 mm; different convention, already in notes). Simulated driver swing 2.8 V and estimated coupling loss > 15 dB not entered.
- liu2021: 0.1 um PECVD SiO2 entered as buffer_oxide_um (the paper calls it the silica buffer layer between waveguide and electrodes, p.5); the 2 um bonding layer (m15) got a distinguishing condition.
- luan2026: radius / gap entered on row a only (stated for the 1.5 um device of Fig. 1(d)); row b is the same chip design per its notes but the paper does not restate the geometry. OMA rows author_estimate (Fig. 3(d) caption: calculated). Photon-lifetime limit about 60 GHz and RC limit > 100 GHz not entered.
- niels2025a: EO roll-off read from Fig. 8(b) (about -6.5 dB at 35 GHz vs the lowest frequency; most of the drop below 3 GHz).
- niels2026: PAM4 symbol rate of the 320 Gb/s point not entered (not printed in the text; Fig. 6(b) axis labels not legible in the cached copy). The standard-Si-substrate sibling (figure only, no number) gets no row.
- shen2024: 0.2 m room-temperature eye at 5 / 10 Mb/s not entered (device identity ambiguous, D159). Footprints entered as derived areas of the stated chip dimensions.
- taghavi2022a: rail width 250 nm of Table 1 not entered (model table; its arm length differs from the measured device). VpiL contradiction stays unentered (existing note).
- ummethala2021: KIT set as fab from first-person fabrication with all non-chemistry authors at KIT; the UW co-authors supplied the EO polymer.

## Coordinator questions

1. yamaguchi2026 is a review: Fig. 1 cites [5] (OFC 2024 M3K.4) and Fig. 2 cites [6] (OFC 2025 Th4D.4); the original papers are not in the EO corpus. Recommendation: delete the three rows under rule 3 / D259 / D408 and queue the two OFC papers for caching; this patch only fixes geometry basis and does not add the 8.2 dB per facet grating-coupler side component.
2. liu2021 4 um T-rail gap sibling: only a fiber-to-fiber loss curve in Fig. 4(b) (about 18 dB, figure only, no EO result). Recommendation: no component row.
3. ummethala2021 RF loss 45 dB/cm at 50 GHz: the main text (p.5) presents it as the overall RF propagation loss; the supplement (p.15) places it on the CPW test structures. Recommendation: keep the row with the note, or move it to a CPW side component if the audit reads the supplement as decisive.
4. aimone2026 VpiL 1.1 V cm (single-ended reference under differential drive): recommendation: keep it unentered (convention not reproducible), as in the existing notes.
