# Batch lit_562 report

Distilled 2026-12-11 (contract v7). Papers: lit:kharel2016, lit:puttnam2022, lit:dutt2015, lit:yamada1998, lit:karim2000.
Result: 7 components, 33 metric rows. Dry run `merge_component_staging.py data/_staging/components/lit_562 --dry-run`:
+7 components, +33 metrics, errors 0 (the WARN lines concern merged daldosso2004a / guo2024a / ni2025b / yang2018c rows,
not this batch).

Page-1 title check: all five cached texts are their source rows' papers; none is a correction or erratum.
`garbled_text_layer` false on all five; karim2000 superscripts and subscripts (lambda_g 1300 nm, doping 1 x 10^18,
Al0.9Ga0.1As, 1.7 kA/cm2) and yamada1998 Fig. 2 were read from PyMuPDF renders of the cached PDFs.

## lit:kharel2016 (Noise and dynamics in forward Brillouin interactions, PRA 2016) - 0 rows

- Theory paper (Hamiltonian treatment of spontaneous / stimulated forward Brillouin scattering). No device is made or
  measured.
- Not entered: the worked example of a 1 um diameter tapered silica fiber (p.8 Fig. 2 and text): acoustic mode
  2 pi x 2.81 GHz, Brillouin gain coefficient 25.9 1/(W m), assumed acoustic Q 1000, pump 194 THz, forward scattering
  efficiency 3.2e-8 1/m, 3.2 nW scattered Stokes power for 100 mW over 1 m. Reasons: illustrative calculation with an
  assumed Q, no design proposed; a fiber taper used as a nonlinear medium, not a chip-scale or fiber-coupled passive part
  of a device; and no registry parameter for a Brillouin gain coefficient (`mech_frequency_mhz` is not allowed for
  `waveguide_platform`).
- Registry gap (proposal only): `brillouin_gain_per_w_m` (1/W/m, peak forward or backward Brillouin gain coefficient G_B
  of a waveguide mode; forward / backward and intra- / inter-modal in condition; classes waveguide_platform, resonator,
  amplifier). Skipped value: 25.9 1/(W m), simulated, p.8.

## lit:puttnam2022 (S-, C- and L-band transmission over 157 nm, OE 2022) - 0 rows

- Fiber transmission system experiment: 793 x 24.5 GBd PDM-256QAM over 54 km SSMF with EDFAs, TDFAs and distributed
  Raman amplification. Fiber amplifiers are out of scope; all other parts (comb source, IQ / DP-IQ modulators, optical
  processors, HNLF wavelength converter, WDM couplers, tunable band-pass filters, coherent receiver) are setup equipment,
  none characterized as a subject.
- Not entered: EDFA NF < 5.5 / < 6.5 dB, TDFA > 19 dBm / NF < 7 dB (TDFA characteristics cited to ref. [18]), Raman
  gain > 9 dB / about 4 dB, span loss 11-13 dB (fiber link), required OSNR and penalties (transceiver system metrics),
  GMI 256.4 Tb/s and decoded 244.3 Tb/s throughput (system metrics).
- Orgs: the loaned waveshaper (II-VI) and tunable laser (Keysight) are setup equipment; no fab or facility statement.

## lit:dutt2015 (On-chip optical squeezing, PR Applied 2015) - 2 components, 13 metric rows

- `resonator.ring` Si3N4 ring (1.8 mm circumference, 1700 x 820 nm): q_loaded 200,000 and q_intrinsic about 2 million
  (both `author_estimate`: stated as design values, no resonance fit shown; Qi also an intrinsic-Q value), FSR 80 GHz
  (`author_estimate`, "corresponding to" the circumference), circumference 1800 um (`length_um`), width 1700 nm, core
  820 nm, BOX 4 um (`design_target`), upper cladding 2.25 um (`derived`, 0.25 um HTO + 2 um PECVD), propagation loss
  < 0.5 dB/cm (`author_estimate`, a stated platform property with no measurement; C band inferred).
- `frequency_converter.other` Kerr OPO in the same ring (one row per class, cross-noted): threshold about 90 mW
  (`measured`, ref_plane unspecified), signal 1540.2 nm and idler 1559.2 nm (`measured`, Fig. 1(b)), signal / idler power
  45 uW at 93 mW pump (0.045 mW, `derived` unit conversion; per beam or combined not stated).
- Not entered: squeezing 1.7 +/- 0.4 dB (5 dB corrected) and > 30 % sub-shot-noise correlations (no parameter; same
  handling as arrazola2021); intracavity threshold power about 7 W (estimate, no parameter); linewidth "of the order of
  1 GHz" (order of magnitude only); n2 2.5e-15 cm2/W (cited material constant); bus waveguide length 1.5 mm (no field
  besides `length_um`, which holds the circumference; in notes); setup items (EDFA, 9 nm BPF, NA 0.25 objective < 1 dB,
  85 % grating, balanced detector, CMRR > 27 dB); "Qi of 7 million" demonstrated in ref. [34] (cited).
- Orgs: fab empty (first-person "We fabricate" but authors at Cornell, Intel and Universidade de Sao Paulo, not one org;
  ji2017 / dutt2018 precedent). Facilities `org_cornell_nanoscale_facility` ("performed in part at", p.6) and
  `org_cornell_center_for_materials_research` ("made use of ... Shared Facilities", p.6; dutt2018 precedent, alias exists).
- Judgment calls: (a) the 90 mW threshold is entered `measured` although it is printed in the design section; Fig. 1(b)
  shows the oscillation just above threshold and Fig. 5 data were taken at 93 mW. (b) The < 0.5 dB/cm loss is entered as
  `author_estimate` on the ring row; an auditor may prefer it in notes only (it describes the nitride platform in general).
- Registry gap (proposal only): `squeezing_db` (dB, measured quadrature or intensity-difference noise reduction below the
  shot-noise level; raw vs loss-corrected and sideband frequency in condition; classes frequency_converter, resonator,
  amplifier). Skipped values: 1.7 dB raw at 0.5-5 MHz sidebands, 5 dB corrected, p.4 Sec. III-B.

## lit:yamada1998 (Gain-flattened tellurite-based EDFA, PTL 1998) - 2 components, 9 metric rows

- The tellurite EDFA and the 1.45 um Tm-doped fluoride fiber amplifier are fiber amplifiers: out of scope (gain 21 dB,
  76 nm / 113 nm flat bands, NF < 7 / < 7.5 dB, gain excursion < 3 dB, EDF background loss 0.054 dB/m (cited, ref. [6])
  not entered).
- `fiber_interface.other` tellurite EDF to high-NA silica fiber connection (TEC + tilted V-groove): insertion loss
  < 0.5 dB (scope per_interface, EDF to WDM coupler) and reflection < -60 dB (entered as back_reflection_db > 60 dB), both
  `measured`, band unspecified (no wavelength printed). Fab `org_ntt` (first-person "We employed the TEC technique ... and
  the tilted V-groove connection technique to achieve ... splicing"; all authors at NTT Opto-electronics Laboratories,
  alias of org_ntt).
- `wdm.cascaded_mzi` gain equalizer of four split-beam Fourier Mach-Zehnder filters: n_stages 4 (`design_target`), FSR
  32 / 90 / 90 / 120 nm (`author_estimate`, stated per filter), equalizer loss about 28.8 dB at about 1558.5 nm (peak) and
  about 2.5 dB at about 1606 nm (minimum), both `extracted_from_figure` from Fig. 2 (400 dpi render of the cached PDF;
  uncertainty in notes), scope device_total. Platform and fab empty (maker and medium not stated).
- Not entered: bulk-type WDM coupler (0.3 dB pump / 0.25 dB signal, < 0.1 dB fluctuation 1520-1630 nm) and the
  polarization-independent 60 dB isolators (0.5 dB IL): unnamed build parts of the out-of-scope amplifier, not
  characterized as a subject (li2013c precedent); the TDFA's two-filter equalizer (FSR 32 / 120 nm, stated only, no loss
  spectrum shown).
- Judgment calls: (a) the splice and the equalizer are kept as fiber-coupled passive parts the authors built and
  characterized (equalizer spectra in Fig. 2), unlike the unnamed coupler and isolators; an auditor may rule all
  amplifier build parts out (li2013c). (b) The equalizer placement sentence cites the authors' earlier letter (ref. [7]);
  neither Fig. 2 nor the FSRs are assigned to it, so the values are kept (seki1996 precedent). (c) Fab org_ntt on the
  splice rests on "we employed ... technique to achieve ... splicing"; if read as too weak, empty it.

## lit:karim2000 (Superlattice barrier 1528-nm VCSEL with 85 C CW operation, PTL 2000) - 3 components, 11 metric rows

- Rows follow the babic1995 pattern (same UCSB double-fused VCSEL line): one row per aperture size with a stated value
  and a family row for values printed without a device size.
- 7 um aperture: threshold 1.0 mA (`measured`, best), aperture 7 um. 11 um aperture: lowest threshold current density
  1700 A/cm2 (`derived` from 1.7 kA/cm2), aperture 11 um. Apertures `design_target` ("device sizes ... as determined by the
  oxide aperture").
- Family: lasing (cavity-mode) wavelength 1528 nm at room temperature (entered at 20 C, the Fig. 2 room temperature);
  maximum CW operating temperature 85 C = 358.15 K (best) and 65-85 C over 35 devices (range, Fig. 4); highest output
  0.65 mW at 20 C and 62 uW at 70 C; typical device (Fig. 2, 20 C) threshold about 2.0 mA and peak output about 0.5 mW
  (`extracted_from_figure`).
- Not entered: lasing-wavelength shift 0.1 nm/C and gain-peak shift 0.5 nm/C (the sentence ends with ref. [11], so the
  rates count as cited; an auditor who reads the 0.1 nm/C as the authors' own measurement can add it as
  thermal_drift_pm_per_k 100, derived); gain peak 1542 nm (no field); the earlier no-superlattice devices 74 C / 0.5 mW
  (ref. [6]); DBR period counts 25 / 31 (`n_periods` not allowed for laser; in core_material); Fig. 3 per-temperature
  thresholds (device size not stated).
- Orgs: fab empty ("were fabricated", passive, no org named; babic1995 precedent). No facility statement. Funding (DARPA)
  is not a facility.
- Judgment call: the 1.0 mA threshold and 1.7 kA/cm2 carry no stated temperature or CW flag; temperature left empty,
  wording in the condition.

## Missing orgs

None. All org ids used exist (`org_cornell_nanoscale_facility`, `org_cornell_center_for_materials_research`, `org_ntt`
via the alias "NTT Opto-electronics Laboratories").

## Registry gaps (proposals only)

1. `brillouin_gain_per_w_m` (1/W/m): kharel2016 25.9 1/(W m), simulated, p.8.
2. `squeezing_db` (dB): dutt2015 1.7 +/- 0.4 dB raw, 5 dB corrected, p.4 Sec. III-B (also arrazola2021 about 8 dB).
3. `n_periods` for laser (DBR pair counts of VCSEL mirrors): karim2000 25 (top) / 31 (bottom), p.1 Sec. II.
