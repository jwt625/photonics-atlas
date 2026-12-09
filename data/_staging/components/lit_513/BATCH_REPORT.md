# lit_513 batch report

Papers: lit:fleming1981, lit:behroozpour2016, lit:satyan2009, lit:kita2014. verified_on 2026-12-08.
Totals: 14 components, 59 metric rows, 0 attribute rows. `merge_component_staging.py lit_513 --dry-run`: 0 errors
(+14 components, +59 metrics; the 5 warnings belong to merged rows of other papers).

Page-1 titles match the source rows for all four papers; no correction or erratum. fleming1981 (IEEE JQE QE-17(1)
1981) is a scan whose page 1 starts with the biography tail of the preceding article; its text layer is readable but
Table I and the equations are garbled, so Table I, Fig. 3, Fig. 11 and Eq. (20)-(21) were read from the page renders
(page_02, page_04, page_09). behroozpour2016 (JSSC 52(1) 2017, DOI 2016) and kita2014 (JSTQE 20(4) 2014) are IEEE
copies with the institutional stamp line (ignored); satyan2009 (OE 17(18) 2009) is clean. Tables and figures of
kita2014 (Table I-II, Figs. 3-14) and behroozpour2016 (Figs. 4, 15, 20, Table I) read from the page renders.

## lit:fleming1981 (1 component / 8 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_fleming1981_dh_laser_diode | laser.other (gaas) | threshold 142 mA, peak wavelength 821 nm, length 210 um (Table I, this work + manufacturer); stripe 13 um (specification); active 300 nm (derived from 0.3 um); solitary output about 6.7 mW both facets at about 200 mA (Fig. 3 read); lateral facet 1/e^2 width about 10 um (Eq. (21) from the 2w = 5.23 mm fit, derived); AR-coated facet reflectivity < 0.2 % (estimate) |

Not entered (scope): the external-cavity laser itself is a bench-top free-space assembly (Littrow 1200 line/mm
grating, 50 mm f/1 and f/1.4 intracavity lenses, partially reflecting output mirror, Invar mounts, 20-50 cm optical
cavity in a Lucite housing on an optical table; p.2-3, Fig. 1-2). Treated like the bench-top grating lasers
excluded earlier (resan2005 / kim2004 precedent), so none of its values are rows:
- practical linewidth 1.5 MHz (FWHM mode jitter), 500 kHz rms jitter, instrument-limited 3.5 MHz FP width (p.6 Fig. 8);
- frequency drift 2 MHz/min, single-mode stability up to 1 h (p.6);
- single-mode tuning > 10 nm at 20 % output coupler (p.4 Fig. 6);
- intensity noise flat 10 Hz-2 GHz, largest component 33 dB below the mode intensity at 120 Hz, relaxation resonance
  25-40 MHz (p.6-7 Fig. 9);
- spectral hole depth < 1 % (gain reduction < 0.5 %) at <= 5 mW emitted mode power (p.13-14);
- external-cavity L-I curves for T_l = 0.6 / 0.9 and R3 = 0.1-0.4 (Fig. 3), lens throughput (95 % / 86 % in 10 um,
  about 60 % intercepted), grating reflectivity about 90 %, output-coupler reflectivity 10-40 % (bulk optics).
Also not entered: calculated cavity bandwidths 1.4e11 / 3.6e8 Hz (Eq. (7)-(8)), confinement factor about 0.8 (cited
ref. [4]), Table I quantum efficiency 0.7, lifetime 1.5 ns, LO phonon 36 meV, index 3.63 and dispersion (cited refs.
56-59), doping and Al fractions (in core_material), Fig. 12 solitary-diode perpendicular profile (manufacturer's data,
no number).

Fab / facility: purchased diodes, manufacturer not named -> fab empty; authors at MIT Lincoln Laboratory, no fabrication
or facility statement (the AR coatings were evaporated by the authors, passive wording); funding by the Department of
the Air Force is a grant.

Judgment calls:
- Row for the solitary diode only (the earlier precedent removed the bench-top lasers because no value of the gain
  element alone was reported; here Table I and Fig. 3 report the diode alone). Auditor: confirm the diode row stays
  and that the bench-top ECL stays out even though citing papers use its 1.5 MHz linewidth.
- Table I values marked "a,b" (threshold, wavelength) and "a" (length) entered `measured`; "b" (stripe width,
  thickness) `specification` / `derived`. Table I describes "typical" values of the lasers used (population), Fig. 3 one
  diode; kept on one row with a note.
- mfd_chip_um 10 um is the authors' Gaussian-beam back-transform of their own far-field fit (`derived`, approx); it
  describes the AR-coated diode lasing in the external cavity (condition says so).
- Reflectivity < 0.2 % (after AR coating, one diode) is on the same diode row as an operating-state condition; band
  `nir_below_o` inferred from the 815-825 nm tuning spectra.

## lit:behroozpour2016 (2 components / 9 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_behroozpour2016_dbr_laser | laser.dbr (inp) | about 1530 nm; tuning gain about 24 GHz/mA (fm_efficiency_ghz_per_ma); about 0.94 nm tuning (120 GHz converted); 0.06 GHz FM tuning bandwidth; frequency-noise dc level 2.3e6 Hz2/Hz (calculated); about 1 mW (schematic); power breakdown 74 mW bias and 62.5 mW tuning drive |
| cmp_lit_behroozpour2016_aux_mzi | wdm.cascaded_mzi (platform empty) | 330 ps arm delay (design), fab UC Berkeley + facility Marvell Nanofabrication Laboratory, process_name "250nm Si-Ph" |

Not entered:
- Laser tuning nonlinearity, Fig. 7 (normalized slope error up to about 8 % over a ramp) and its drift (65 um range
  error at 5 cm, p.4): a slope-error measure, not the rms chirp nonlinearity of the registry.
- EO-PLL and lidar system values: 22 GHz/us slope, 5.5 us ramp, 7.2 MHz LO, 700 kHz loop bandwidth, 20 ns loop delay,
  8 um rms precision, 1.4 m window, 4.2 mm edge precision, 180k measurements/s, 11 um gear image precision, Fig. 16
  slope precision, Fig. 18 ranging precision; Table I comparison columns of other works (cited).
- On-chip input couplers and MZI photodiode: no performance value (10 uA photocurrent amplitude is an operating point;
  R_PD = 0.8 in Eq. (9) is an assumed receiver responsivity). Not rows.
- CMOS ASIC (0.18 um, TSMC University Shuttle Program) power: electronics, not photonic components.

Missing / org notes: laser maker not stated (co-author Y. Matsui at Finisar; the laser is identified by citing
ref. [19], a Finisar NG-PON2 transceiver paper) -> fab empty, not inferred. Marvell Nanofabrication Laboratory and
UC Berkeley are in the registry. TSMC University Shuttle Program fabricated the CMOS chip only (no photonic row).

Judgment calls:
- The off-chip DBR laser is in scope as the swept source of the system (not setup equipment). All its values are
  `author_estimate`: the 24 GHz/mA and 120 GHz come with a straight-line Fig. 4(b) and the 60 MHz / 2.3e6 Hz2/Hz with
  the model spectrum of Fig. 20; none is described as measured. Unit conversions on these values (MHz -> GHz,
  120 GHz -> 0.94 nm, mW -> W) kept `author_estimate` rather than `derived`, with the arithmetic in notes.
- 24 GHz/mA entered as fm_efficiency_ghz_per_ma (tuning gain of the FM loop; isaac2019 precedent for a GHz/mA tuning
  efficiency in an FMCW laser), not tuning_efficiency_pm_per_ma (which forbids GHz/mA conversion).
- bw3db_ghz 0.06 is the FM (tuning-current to frequency) bandwidth, not an intensity-modulation bandwidth (condition).
- 62.5 mW "laser tuning drive" is supply-side ASIC power for the 12.5 mA tuning current; entered with that condition.
  Auditor may prefer to drop it.
- Asymmetric MZI as `wdm.cascaded_mzi` with group_delay_ps 330 (design, `author_estimate`), wavelength 1530 nm inferred
  from the laser; platform empty ("silicon-photonic chip" only). Marvell Nanolab acknowledgment "for the fabrication of
  the silicon-photonic chips" -> fab UC Berkeley + facility Marvell Nanolab, following the seok2015 / seok2016 rows.
  process_name is the printed Table I technology entry "250nm Si-Ph".

Registry gaps:
- Static tuning range in frequency (GHz): 120 GHz here, 100 GHz in satyan2009; converted to nm with the wavelength.
  Proposed: tuning_range_ghz (laser), "frequency tuning / sweep excursion as printed; nm form tuning_range_nm".
- Chirp slope error: Fig. 7 normalized slope deviation dgamma/gamma (peak, %). Proposed: chirp_slope_error_pct
  (laser), "peak or rms relative deviation of the instantaneous sweep slope over one ramp, open / closed loop in
  condition". Low priority (system-level).

## lit:satyan2009 (1 component / 4 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_satyan2009_dfb_swept_laser | laser.dfb (platform empty) | 40 mW fiber-coupled, < 1 MHz linewidth (-3 dB as printed), 1539 nm (all `specification`); 0.79 nm locked chirp excursion (100 GHz in 1 ms, `derived`) |

Not entered (no registry parameter or system-level): sweep rate 1e14 Hz/s (2.86 MHz beat with the 28.6 ns MZI),
loop bandwidth +/-200 kHz, 1 kHz transform-limited beat peak (Fig. 4(b)), Fig. 3 free-running vs pre-distorted
spectrograms (no number), 1.5 mm range resolution (Fig. 7), quadratic / exponential sweeps 50-150 GHz/ms
(Fig. 8), projected > 1e16 Hz/s and THz sweeps with VCSELs (p.8, projection). Fiber MZI of the loop (35 MHz FSR
"chosen", 28.6 ns delay): assembled from PM fiber components with only a design value, not a row.

Fab / facility: commercial laser, vendor not named -> fab empty (co-author at Telaris Inc., not stated as the
vendor). Acknowledgment lists DARPA MTO and the Caltech Lee Center (funding), no facility.

Judgment calls:
- Free-running laser values `specification` (stated properties of a purchased part).
- 100 GHz excursion converted to 0.79 nm at 1539 nm (`derived`); the paper states the sweep was limited by the DFB
  tuning range, so it is entered as tuning_range_nm with the locked-chirp condition.
- One laser row for the purchased DFB in the loop; the loop itself (electronics + fiber MZI) is not a component.

## lit:kita2014 (10 components / 38 metrics)

| component | class | metrics |
|---|---|---|
| cmp_lit_kita2014_loop_laser | laser.tunable (other) | threshold 23 mA; 42.2 mW best (chip, 300 mA); 61.7 nm tuning; SMSR > 38 dB (L band); 83 kHz linewidth at 300 mA; 416.7 pm/mW (inverted 2.4 mW/nm); front facet 2 % (estimate); cavity 2310 um; footprint 1.3e6 um2 |
| cmp_lit_kita2014_series_laser | laser.tunable (other) | threshold 25 mA; 21.0 mW best (150 mA); 30 kHz best linewidth; cavity 3630 um; footprint 2.34e6 um2 |
| cmp_lit_kita2014_loop_rings | resonator.ring (soi) | FSR 727 / 800 GHz, coupling 15.6 %, finesse 20.5 (all design, `author_estimate`); heater 8 um / 110 nm |
| cmp_lit_kita2014_series_rings | resonator.ring (soi) | FSR 472 / 501 GHz, coupling 15.6 %, finesse 19.4 (design) |
| cmp_lit_kita2014_amzi | wdm.cascaded_mzi (soi) | FSR 1572 GHz measured (control sample, Fig. 5), 1600 GHz design |
| cmp_lit_kita2014_amzi_heater | phase_shifter.thermo_optic (soi) | P_pi 117.2 mW (1576.9-1632.1 nm); heater 8 um / 110 nm |
| cmp_lit_kita2014_loop_mirror | reflector.loop_mirror (soi) | 85 % measured |
| cmp_lit_kita2014_soa | amplifier.soa (platform empty) | gain 13.4 dB (estimate, Eq. (1) input); length 1300 um |
| cmp_lit_kita2014_soa_ssc_butt | chip_chip_coupler.butt (platform empty) | 4.8 dB per_interface measured; back reflection > 30 dB (expected < 0.1 %) |
| cmp_lit_kita2014_si_wire | waveguide_platform.straight (soi) | 3.0 dB/cm and n_g 4.3 (Table II model inputs, `author_estimate`); 400 x 220 nm |

Not entered:
- Calculated transmittance differences 14.8 / 17.7 dB (Fig. 6), calculated cavity powers 39.0 / 39.2 mW (Fig. 7),
  Fig. 3-4 calculated filter spectra, Henry-formula linewidth curves (Fig. 14) and Table II model inputs without a
  parameter on their class (SOA internal loss 20 cm-1, n_SOA 3.4, alpha 4.0, n_sp 2.0).
- SOA-to-lensed-fiber coupling 7.3 dB (p.3): measurement-setup coupling, in the laser notes.
- SMSR <= 30 dB without a-MZI: cited to the authors' SSDM 2013 paper (ref. [19]). Linewidth < 100 kHz of ref. [9]:
  cited. Abstract "narrower than 100 kHz" / "approximately 62 nm": duplicates of the 83 kHz / 61.7 nm rows.
- Fig. 14 individual loop / series linewidth points vs power (not read beyond the printed values); Fig. 11 per-
  wavelength SMSR points (bound row only).
- Ring radii / circumferences and a-MZI arm difference: not stated.

Fab / facility: "Two types of ring resonator filters were fabricated using a CMOS-compatible process" (p.2), no org;
all authors at Tohoku University -> fab empty on all rows; process_name empty (generic wording). Grants (MEXT, JSPS,
JST) only.

Judgment calls:
- Structure follows the merged kita2016 rows of the same group (laser rows, ring rows, loop mirror, butt joint, Si wire,
  separate heater row). kita2014 is the earlier journal paper, so its values stay; kita2016's 38.5 mW loop-laser value
  differs from kita2014's 42.2 mW (different reporting, not deduplicated).
- Output powers `ref_plane chip`: the paper states the plotted power is the total emitted by the SOA front facet.
- Conflicts kept with notes: series laser maximum 21.0 mW (p.4) vs 19.0 mW (p.5); a-MZI pi power 117.2 mW (text) vs
  111.72 mW (Fig. 10 legend); SOA length 1.30 mm (Table I) vs 1.5 mm (Table II).
- 2.4 mW/nm ring-heater consumption inverted to 416.7 pm/mW (`derived`) on the loop-laser row (lasing-wavelength
  tuning); alternative is tuning_power_mw 2.4 with "per nm" in condition.
- Ring FSRs / coupling / finesse `author_estimate` (Table I design values; the paper says control samples agreed within
  3 %). Both rings of a filter on one row because Table I does not tie each FSR to a ring.
- a-MZI FSR 1572 GHz `measured` on a control sample (condition), wavelength span 1603-1666 nm from the Fig. 5 axis
  (inferred). Loop mirror 85 % and butt-joint 4.8 dB at 1590 nm inferred (operating point of the measurements).
- Heater dimensions (8 um / 110 nm) printed for the loop-filter chip only; not copied to the series rings.
- Si wire loss 0.69 cm-1 converted x 10/ln10 = 3.0 dB/cm and kept `author_estimate` (model input, origin not stated).
- Platforms: hybrid lasers `other` (chu2009 / kita2016 style); SOA and butt joint empty (material / SiOx SSC facet not
  in the enum and not stated as a platform value).

Registry gaps: SOA internal loss (20 cm-1) and SOA facet reflectivity (2 %) have no parameter on `amplifier`
(internal_loss_per_cm and reflectivity_pct are laser-only); both are model inputs here, low priority.

## Missing orgs

None needed for entered rows. For the org round only if wanted: laser vendor of satyan2009 and maker of the
behroozpour2016 DBR laser are not printed (no string to add).
