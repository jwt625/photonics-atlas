# Batch lit_659 report

Papers: lit:koos2007a, lit:claps2003, lit:bradley2009, lit:chen2019a. All four cached texts match their source rows
(page-1 titles checked); none is garbled; chen2019a is a 2-page Optica Memorandum (complete). verified_on 2026-12-19.
Validation: `merge_component_staging.py data/_staging/components/lit_659 --dry-run` -> +58 components, +133 metrics,
+0 attributes, 0 errors (the 5 WARN lines concern merged rows of other papers). No modulator rows, so no
component_attributes.csv.

| paper | components | metric rows | notes |
|---|---|---|---|
| koos2007a | 50 (all `row_kind: design`) | 86 | simulation-only design study |
| claps2003 | 3 | 10 | Raman amplifier + its waveguide + separate TPA waveguide |
| bradley2009 | 2 | 16 | EDWA + its waveguide |
| chen2019a | 3 | 21 | PPLN racetrack resonator + SHG + facet coupling |
| total | 58 | 133 | |

## koos2007a (Optics Express 2007, Kerr-nonlinear SOI strip / slot waveguide design)

Rows: 2 core-nonlinearity designs (TM / TE strip, air cover; Table 1) with A_eff, optimal width / height and five
Re{gamma} each (one per published silicon n2); 45 cover-nonlinearity designs (15 Table 2 material entries x TM strip,
TE strip, TE slot 100 nm), one Re{gamma} each (`ge`), slot width on the 15 slot rows, A_eff on the six slot rows whose
n0 is printed as exactly 1.5 or 2.81; 3 generic-cover-index design points named in the text (TM strip n about 1.7,
A_eff 0.33; TE strip n about 1.3, A_eff about 0.24; slot n 1.2, A_eff 0.086). Platform soi_strip / soi_slot. Fab empty
(no device made).

Not entered:
- n0, n2, FOM_TPA of every material (Tables 1-2): cited material data (in conditions / notes only).
- Optimal width / height of the cover-nonlinearity designs: given only as curves vs n_cover (Figs. 4-6, p.7-8); not read
  per material (45 rows x 2-3 dimensions, small plots). The two core rows have them (curve end points at n_cover 1.0).
- A_eff of Figs. 2(b)-6(c) other than the printed values; PDA slot A_eff (n0 printed as "about 1.5").
- Application estimates (p.12-13): pi phase-shift lengths 4.5 / 2.3 / 8.2 / 4.1 mm, 100 % FWM lengths 1.4 / 2.6 mm at
  100 mW (computed device lengths, not component results).
- Highly nonlinear fiber value 1.86 /(W m) (cited, ref. [16]); w = 400 nm x h = 200 nm strip "previously used" (cited,
  refs. [4, 21]).

Judgment calls (coordinator):
1. Row granularity: each cover material gets its own design rows because the cover is part of the design and the
   geometry is re-optimized for its index (one row per design). This makes 50 rows for one theory paper; if the
   coordinator prefers, the 45 Table 2 rows could be collapsed, but then cover material would sit in conditions.
2. Re{gamma} basis `simulated` (own A_eff with cited n2), following merged kittlaus2016 / epping2015a / saynatjoki2011
   rows (karunakaran2024 and lamont2008 used `author_estimate` for the same pattern, so precedent is mixed).
3. Table 2 gammas carry `qualifier: ge` because the paper calls them lower bounds (Si-core contribution excluded, p.11-12).
4. `wavelength_nm` of each gamma = the material-data wavelength printed in the table (813-1907 nm); the geometry is
   optimized at 1550 nm (stated in each condition). The si_nc_1500 entry uses n0 / n2 values the paper says were
   assumed by other authors (ref. [7]); kept `simulated` with that in notes.
5. A_eff for the slot at n_cover 1.5 is printed 0.105 um2 (p.9) and 0.104 um2 (p.12); 0.105 entered, conflict in notes.

## claps2003 (Optics Express 2003, first stimulated Raman amplification in SOI waveguides)

Rows: `amplifier.other` 1.8 cm SOI rib Raman amplifier (0.25 dB peak and 0.13 dB at 0.64 W, 1542.3 nm TM0, length);
`waveguide_platform.straight` same 1.8 cm rib waveguide (1.5 dB/cm, 7 dB total insertion loss, measured TM0 modal area
5.4 um2, length); `waveguide_platform.straight` the different 2.4 cm SOI waveguide of the TPA test (2.0 dB/cm from
0.46 cm^-1, modal area 8.1 um2, length). Fab empty everywhere (no fabrication statement; all authors UCLA).

Not entered:
- Gain spectrum FWHM 310 GHz (p.5, Fig. 2(a)) and gain peak 1542.3 nm as a centre wavelength: no amplifier GHz-width or
  centre-wavelength parameter (registry gap below).
- SRS gain coefficient 2 x 10^-8 cm/W (p.6, Eq. (4) fit with a pump-linewidth slope assumed from the maker's
  specification): no parameter; 3.7 x 10^-8 cm/W rests on the spontaneous efficiency cited from ref. [9].
- TPA coefficient beta = (4.4 +/- 1.0) x 10^-10 cm/W (p.8): no parameter.
- Fabry-Perot fringe FSR about 2.5 GHz / 15 % depth (p.4; uncoated-facet artefact); expected 350 GHz effective
  bandwidth (p.4); nonlinear-absorption onset about 50 W peak (p.7, Fig. 5).

Judgment calls:
1. The paper's "signal gain" / "SRS net gain" is the pump-on / pump-off ratio (lock-in amplitude over average
   throughput), not net of the 7 dB insertion loss, so it is entered as `signal_enhancement_db`. Merged Si Raman rows
   (boyraz2004, espinola2004) store on-off Raman gain as `gain_db` with "on-off" in condition; coordinator may prefer
   that for consistency.
2. 3 % amplification entered as 0.13 dB `derived` (10 log10 1.03). Pump reference for 0.64 W is inconsistent in the
   paper (text "measured before the waveguide", Fig. 2 caption "at the front facet"); both quoted.
3. 1.5 dB/cm and the TPA waveguide's 0.46 cm^-1 / 8.1 um2: origin not stated -> `author_estimate`. 7 dB total insertion
   loss scope `device_total` (free-space coupling optics, both facets + propagation), band unspecified (pump 1427 nm,
   signal 1542.3 nm).
4. TPA waveguide platform `soi` (rib or strip not stated for this waveguide).

## bradley2009 (Optics Express 2009, 170 Gbit/s in an Al2O3:Er3+ EDWA)

Rows: `amplifier.rare_earth` 5.7 cm Al2O3:Er3+ amplifier (internal net gain 11 dB at 1532 nm, 6.6 dB at 1550 nm co-pumped,
6.3 dB counter-pumped at 110 mW, 5.4 dB read off Fig. 1 at about 64 mW counter-pumped; pump thresholds 4 / 3 mW;
input saturation > 0 dBm; about 10 dB fiber-to-fiber loss pumped; 85 % calculated confinement; length);
`waveguide_platform.straight` same waveguide (DGD about 2 ps pumped and unpumped, background loss 0.13 dB/cm, width,
thickness, etch depth, length). Platform al2o3. Fab empty: "was fabricated" (passive), procedure "reported elsewhere"
(refs. [12, 13]); authors at two institutions.

Not entered:
- 170 Gbit/s RZ transmission with no BER penalty (p.5-8): no amplifier data-rate parameter (registry gap).
- TE / TM similar signal enhancement "(+/- 0.2 dB)" (p.3): whether this is the TE-TM difference or the spread around the
  average is not stated; kept in component notes, no `pdg_db` row.
- Waveguide birefringence about 7 x 10^-3 (p.5): no parameter.
- Er concentration 2.1 x 10^20 cm^-3 (printed with a citation of ref. [7]); 80 nm / 2 dB/cm results of ref. [7] (cited);
  predicted 1 dB/facet coupling and > 20 dB longer-amplifier gain (projections).
- Microlensed-fiber MFD 2.9 um: setup fiber (in conditions).

Missing orgs:
- Facility: "Platform for tEst and Research on optical telecommunications SYSTems (PERSYST)", p.4 Sec. 3 ("Transmission
  experiments were performed ... on the ... (PERSYST)"; also in the FOTON affiliation line, p.1). Not in
  organizations.csv / org_aliases.csv; facility_org_ids left empty. Role: facility on both bradley2009 rows (the
  transmission work, which belongs to the amplifier row; the waveguide row's DGD was measured in the same setup).
- "Centre Commun Lannionais d'Optique" of CNRS Foton (p.8 acknowledgment) fabricated the microlensed fibers: setup
  equipment, not a component fab; not requested.

Judgment calls:
1. Internal net gain and thresholds `author_estimate`: the gain is the measured enhancement minus a calculated loss that
   uses a "known" background loss of unstated origin and cross-sections credited to ref. [7] (bonneville2020 / ahmadi2022
   precedent). `up to` -> `qualifier: le` (boyraz2004 precedent).
2. Printed cross-section "0.9 um x 4.0 um" entered as thickness 900 nm and width 4000 nm (`design_target`): the order is
   not labelled; this reading is the one consistent with a shallow 50 nm ridge that is single mode at >= 1480 nm. The
   coordinator may prefer to drop the two rows if the order is judged ambiguous.
3. `psat_in_dbm` 0 `gt` `derived` (constant gain from 1 uW to 1 mW launched signal at 65 mW pump; rombouts2024 pattern).
4. DGD and background loss sit on a separate waveguide row because `dgd_ps` and `prop_loss_db_per_cm` are not allowed on
   amplifier rows (same physical device, cross-noted).

## chen2019a (Optica 2019 Memorandum, QPM X-cut PPLN racetrack SHG, 230,000 %/W)

Rows: `resonator.ring` racetrack (Q_L / Q_0 IR and visible, dip depths read off Fig. 1(c), top width 1.8 um, film 500 nm,
BOX 2 um, pulley bus 400 nm); `frequency_converter.shg` same device (230,000 %/W, 1.3 % and about 6 % absolute,
SH powers 72.2 nW on-chip / 10.2 nW in fiber / 2.1 uW, QPM wavelengths 1545.56 / 772.78 nm at 34.5 C, poling period
4 um); `fiber_chip_coupler.edge` tapered-fiber facet coupling (5.5 dB per facet at 1545.6 nm, 8.5 dB at 772.8 nm).
Fab `org_city_university_of_new_york`, facility `org_advanced_science_research_center_nanofabrication_facility`
("Device fabrication was performed at ASRC, CUNY", p.2; same treatment as merged ma2020a). Platform empty on all three
rows (etch depth not stated: rib vs fully etched unknown).

Not entered:
- Pulley coupling "IR (95%) and visible light (50%)" (p.2): equal to the Fig. 1(c) dip depths (about 13.3 / 2.8 dB);
  not a power coupling coefficient (ma2020a precedent).
- Single-photon nonlinearity about 10^-6 (Table 1: 9.7 x 10^-7), SHG temperature tolerance about 2 C (Fig. 2(b)),
  thermal onset above 7 uW pump, simulated mode overlap > 90 %: no parameters (registry gap for the first two, as
  already noted for ma2020a).
- Table 1 rows of other works (cited).

Judgment calls:
1. 230,000 %/W and 1.3 % `measured`: the on-chip powers come from fiber powers and per-facet losses the paper prints as
   measured (ma2020a was `author_estimate` because its facet split was not stated). Note: 20.9 uW less 5.5 dB is about
   5.9 uW, not the printed 5.6 uW (about 208,000 %/W with 5.9 uW); printed values entered, mismatch in notes. If the
   coordinator reads the per-facet split as an assumption, switch these rows (and the on-chip SH power rows) to
   `author_estimate`.
2. Q_0 values `author_estimate` (coupling regime not determined from the data). IR / visible Q wavelengths set to the
   QPM pair with `wavelength_inferred` (Fig. 1(c) prints no wavelength); IR Q_0 at 1545.6 nm from Fig. 2(b).
3. SH output powers in mW are `derived` (nW / uW printed). The 6 % / 2.1 uW point's reference plane is not restated;
   read as bus-waveguide values (`on_chip`, note).
4. Facet coupling as its own `fiber_chip_coupler.edge` row (lensed / tapered-fiber per-facet precedent), method
   unspecified.

## Registry gaps (skipped value + locator + proposed definition)

1. `bw_fwhm_ghz` on amplifier: claps2003 Raman gain FWHM 310 GHz (p.5, Fig. 2(a)); merged ahmadi2022 has 60 GHz in notes.
   Proposed: "full width at half maximum of the gain spectrum in frequency, as stated".
2. `center_wavelength_nm` on amplifier: claps2003 gain peak 1542.3 nm (p.5). Proposed: "peak wavelength of the measured
   gain spectrum".
3. `raman_gain_coefficient_cm_per_gw` (amplifier, waveguide_platform): claps2003 2 x 10^-8 cm/W = 20 cm/GW (p.6, fit
   with an assumed input -> author_estimate). Proposed: "stimulated Raman gain coefficient g_R extracted by the source,
   method and assumed inputs in condition".
4. `tpa_coefficient_cm_per_gw` (waveguide_platform): claps2003 beta = 0.44 +/- 0.10 cm/GW (p.8, own fit).
   Proposed: "two-photon absorption coefficient beta of the guided mode's core material extracted from the source's own
   nonlinear transmission data (pulse width, wavelength in condition)".
5. `data_rate_gbps` on amplifier: bradley2009 170 Gbit/s RZ with no BER penalty (p.7-8). Proposed extension: "line rate
   amplified with an open eye / no BER penalty (format, penalty criterion in condition)".
6. SHG temperature acceptance width (frequency_converter): chen2019a about 2 C (p.2, Fig. 2(b)); also ma2020a 1.3 C.
   Proposed `temperature_bw_c`: "full width (FWHM unless stated) of the conversion efficiency vs device temperature".
7. Single-photon nonlinearity (frequency_converter): chen2019a about 10^-6 (Table 1 9.7 x 10^-7, p.1-2); also ma2020a.
   Proposed `single_photon_nonlinearity`: "eta E_ph / tau as defined by the source".
