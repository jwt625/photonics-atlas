# lit_407 batch report

Distilled 2026-12-02. Papers: lit:hsu2020, lit:miller2015a, lit:li2012c, lit:duprez2015. All four cached texts match
their source rows (page-1 titles checked); none is a correction or another paper. None had component rows before.
Values checked against the page renders (duprez2015 p.3, 8, 9; li2012c p.5, 6, 8; miller2015a p.7, 9, 10, 12;
hsu2020 p.10) and a zoomed render of miller2015a Fig. 5(b)-(e).

Validation: `merge_component_staging.py data/_staging/components/lit_407 --dry-run` -> +12 components, +65 metrics,
0 errors (the three warnings are on unrelated merged rows: guo2024a, ni2025b, yang2018c).

| paper | components | metric rows |
|---|---|---|
| hsu2020 | 0 | 0 |
| miller2015a | 7 | 23 |
| li2012c | 2 | 11 |
| duprez2015 | 3 | 31 |
| total | 12 | 65 |

## lit:hsu2020 (invited review, OPA LiDAR, University of Warwick WMG)

0 rows. Every device value is cited (Table II compiles published SiPh OPAs; Table III modified from ref. [57]; Sec. V
SiN / Si statements cite refs. [137]-[139]); Fig. 4 is a qualitative sensor comparison. Fig. 9 (SEM of a
side-modulated grating waveguide, layout of a 70 nm partial etch in 220 nm Si, p.10) carries geometry only, no
performance, and is not stated to be the authors' device: no row (rule 9). Same outcome as the earlier reviews
(D781, D793-D795).

## lit:duprez2015 (CEA-LETI / ST / INL)

Rows: hybrid InP/InGaAsP-on-Si quarter-wave-shifted DFB laser (`laser.heterogeneous`, platform `other` per the
bonded-laser precedents davenport2016 / duan2014 / dong2025); adiabatic III-V-to-Si taper
(`waveguide_platform.transition`, simulated only); Si surface grating coupler at the laser output (6 dB measured).

Laser metrics: threshold 36 mA (25 C), 1.03 kA/cm2, output power 2.8 mW fiber / 11 mW on-chip one output (derived) /
22 mW both outputs (author_estimate), 0.24 W/A, 25 % DQE (derived), turn-on 1.23 V, 10.5 ohm, SMSR 56.6 dB (Fig. 8(b)
label), lasing peak about 1305.3 nm (figure read), CW up to 55 C, T0 44 K, 0.08 nm/K, 3.72 pm/mW self-heating, 44.1
K/W, kappa 25.5 /cm (simulated), confinement 35 % (simulated), period / etch / width / Si / BOX / length / ridge.

Not entered: kappa_r Lg 1.28 and the 20-30 /cm design window; odd-mode kappa < 0.2 /cm; single-mode over 170 mA at
25-55 C (no parameter); grating length 500 um (no laser geometry parameter); Fig. 1(b) Si-rib labels 200 nm / 300 nm
/ 10 um (text says "the silicon rib is 200-nm-thick" without tying it to slab or rib height, so no slab / etch row);
Table 1 epi doping / bandgaps.

Judgment calls:
1. 2.8 mW: the text says "2.8 mW in the waveguide" (p.8) but adds the 6 dB fiber loss to reach 11 mW in the
   waveguide, and the Fig. 7 left axis is "Fiber coupled output power (one side)" peaking near 2.8 mW; entered
   `ref_plane fiber` with a D417 note.
2. Slope 0.24 W/A `ref_plane unspecified` (Fig. 8(a) axis is the waveguide both-output scale; the text does not say).
3. 22 mW both outputs `author_estimate` (assumes equal outputs; only one side measured); 11 mW `derived`.
4. SMSR entered as the printed Fig. 8(b) label 56.6 dB (`measured`, D702) rather than the text bound "more than 56 dB".
5. Thermal impedance 44.1 K/W kept as printed although 3.72 / 0.08 = 46.5 (rounded slope noted). Text and caption
   swap Fig. 9(b) / 9(c); noted.
6. Taper widths from the Fig. 3(b) caption (Win 0.685 um, Wout 2.165 um) as `lower_tip_width_nm` /
   `lower_width_nm`; the text prints 0.68 um.

Fab / facility: fab empty on all three rows. The fabrication section (p.6-7) is passive and names no org; authors are
at CEA-LETI, ST Microelectronics and INL (D80b, D154). No facility statement; acknowledgments name only people and
the IRT Nanoelec program (not a facility, D80c). Missing orgs: none needed.

## lit:li2012c (Caltech, Brillouin laser characterization)

Rows: stimulated Brillouin laser (`laser.other`, platform `silica`, chauhan2021 / gundavarapu2018 precedent) and its
silica wedge disk (`resonator.disk`), same device (D396).

Laser metrics: threshold 40 uW (cascaded operation, Fig. 3(a), derived unit conversion); lowest Fig. 4 threshold
about 0.07 mW at about 1545 nm (figure read); differential efficiency about 95 % (critical coupling maintained, Fig.
2(c)); 1st-Stokes output about 1.35 mW (figure read); single-line emission about 1554.25 nm (figure read).
Disk metrics: radius about 3010 um (diameter 6.02 mm), oxide 8-10 um, Q_i 300 million (author_estimate, D403),
gamma / 2 pi 1.29 MHz at assumed critical coupling (author_estimate), cold-cavity FSR 10.8982-10.8990 GHz over
1530-1560 nm (figure read), mechanical frequency about 10.8 GHz.

Not entered (D259 / D408): Fig. 5 frequency-noise data (caption: "Original data appeared in the supplemental
information of [12]") with the 0.06 Hz2/Hz minimum, and Q_T 140 million / Q_E 390 million / n_T about 600 of that
device (p.10); Q up to 875 million and 400 uW / 0.06 Hz2/Hz (p.3, ref. [12]). Not entered (no parameter / not a
device value): Brillouin gain width 2 pi x 51 MHz (from the threshold fit with a cited dOmega/dlambda), pulling slopes
-2 pi x 0.19 and -0.02 MHz/nm, 9th-order cascade, diameter control 1:20,000.

Judgment calls:
1. Q_T / Q_E (p.10) excluded with the reproduced Fig. 5 data: they describe "the device in the measurement" of [12]'s
   data. A looser reading would keep them as this paper's statements.
2. `mech_frequency_mhz` 10800 approx from the p.10 text ("near 10.8 GHz") while the Fig. 4 beat is 10.895-10.902 GHz
   and p.11 says "about 11 GHz"; conflict noted (D417). Alternative: enter the Fig. 4 beat range instead.
3. Fig. 2-4 pump wavelengths: C band inferred for Fig. 2(c) / Fig. 3 rows from the 1554 nm spectra.

Fab / facility: fab empty (fabrication passive, details in ref. [12], D80b). The Kavli Nanoscience Institute appears
only in the financial-support sentence (p.11): program acknowledgement, no facility (D80c; D815 li2012 precedent).

## lit:miller2015a (Cornell, tunable dual-microring Kerr combs)

Rows: 200 GHz dual ring (R 115 um, `resonator.coupled_rings`) and its Kerr comb (`laser.comb`, D396); 500 GHz dual
ring (R 75 um); family row for the Fig. 3(c)-(e) devices; Vernier dual ring (Fig. 4); Si3N4 950 x 1400 nm waveguide
(GVD -180 ps2/km); lensed-fiber edge coupling (about 5 dB per facet).

Metrics: 200 GHz ring extinction 0.7 / 2.5 / 6 dB at three heater states (Fig. 7 labels), 10 pm/mW (0.4 nm / 40 mW,
derived), nominal FSR 200 GHz, Q_i about 2e6, radius and Pt heater thickness / width; comb efficiency 0.018 / 0.7 / 2 %
(derived, D80a / D166 analogue); 500 GHz ring loaded Q about 2.0e6 (left, 1560 nm) and 3.4e6 (right, 1540 nm), FSR
about 492.3 / 493.2 GHz (figure reads), Q_i about 2e6, radius; extinction tuning 0.7-14 dB (family row); modal GVD
+4.5 / -4.5 ps2/km (author_estimate); waveguide GVD -180 ps2/km (author_estimate); 5 dB lensed-fiber coupling.

Not entered: cross-section 950 x 1400 nm as geometry rows (order of height / width not printed; kept in
`core_material`); heater 1.9 um above the waveguide (`heater_gap_um` not allowed for resonator: registry gap); heater
efficiency 1.35e-5 RIU/mW and 7 uW / 7 MHz control resolution (no parameter); mode-crossing shift > 3 nm per 0.4 nm
(no parameter); Fig. 2 simulated coupling values and the Q = 2e6 / 1 to 11 dB / about 1 mW design example (design
calculations for a generic cavity, not a fabricated design); 500 GHz comb (1.5 W pump), Fig. 8 RF spectra and the
10 Gb/s eye of an externally modulated filtered comb line (not the device's own modulation, data_rate_gbps does not
apply); "upwards of +/- 1000 ps2/km" (projection).

Judgment calls:
1. Q_i "approximately 2 x 10^6" is stated once for "our fabricated devices" (both radii); entered on both the 200 and
   500 GHz rows (lin2023 / D254-not-applicable reading). A strict D254 / D541 reading (chen2019) would move it to notes.
   The 500 GHz Fig. 5(e) loaded-Q read (about 3.4e6) exceeds it (D417 note).
2. Fig. 3(e) 0.7-14 dB extinction tuning: the device is not identified (Fig. 3(a) is the 200 GHz device, but Fig.
   3(c)-(d) name "a critically-coupled device" and "an over-coupled device"), so a family row (D159 / D165) instead of
   the 200 GHz row. Fig. 7(a) also shows 0.7 dB on the 200 GHz device.
3. Modal GVD +/- 4.5 ps2/km `author_estimate`: the Fig. 4(d) curves are theory built on a fit "with experimental
   parameters estimated independently" (method not printed); alternatively `derived` (D80a model extraction).
4. Comb efficiencies `derived` (input minus measured facet loss minus left-over pump); alternative `measured`.
5. Waveguide GVD -180 ps2/km `author_estimate` (origin not stated) on its own `waveguide_platform.straight` row rather
   than repeated on every ring row.
6. Lensed-fiber coupling 5 dB as `fiber_chip_coupler.edge` `per_facet` ("the facet coupling loss", p.12); the facet
   structure is not described.
7. Nominal 200 GHz FSR `author_estimate` (D82a); the 500 GHz row carries only the Fig. 5 reads.

Fab / facility: fab `org_cornell_university` on all seven rows ("We fabricate a dual coupled microresonator", p.6; all
authors list a Cornell affiliation, D72 / D80b). Facilities `org_cornell_nanoscale_facility` ("performed in part at the
Cornell Nanoscale Facility", p.13) and `org_cornell_center_for_materials_research` ("made use of the Cornell Center for
Materials Research Shared Facilities", p.14). Process only "similar to the one described in [23]": `process_name`
empty. Missing orgs: none.

## Registry gaps

- `heater_gap_um` for `resonator` (and `wdm`): miller2015a heater 1.9 um above the Si3N4 ring (p.6). Proposed: widen
  `heater_gap_um` ("heater-to-waveguide gap as stated") to resonator / wdm, as `heater_thickness_nm` /
  `heater_width_um` / `heater_offset_um` already are.
- Laser grating length: duprez2015 DFB grating 500 um (p.5). Proposed: allow `grating_length_um` for `laser`
  (grating region length along propagation of a DFB / DBR section).
- Heater index-tuning efficiency in RIU/mW: miller2015a 1.35e-5 RIU/mW (p.6). Single value; no proposal unless more
  rows appear.
