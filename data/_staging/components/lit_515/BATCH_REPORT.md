# lit_515 batch report

Distilled 2026-12-08 (verified_on). Dry run `merge_component_staging.py data/_staging/components/lit_515 --dry-run`:
+6 components, +36 metrics, 0 errors (the 5 duplicate-value warnings are in other, already merged papers).

Both cached texts match their source rows (page-1 titles checked).

## lit:ceccarelli2020 (arXiv v1 of the Adv. Quantum Technol. 2020 Progress Report on SPADs): 0 components / 0 metrics

- A review ("Progress Report"). The garbled pages (27, 31) are reference-list pages; device values were read from the
  clean passages and the page renders.
- Not entered:
  - Every device value in Secs. 3.1-3.2 and Table 1 (p.25) carries a reference to cited work: reach-through, thin,
    RE- and RCE-SPADs, CMOS / BCD SPADs, InGaAs/InP gated and free-running SPADs, NFADs, Ge-on-Si mesa and planar
    SPADs, arrays. Several are the authors' own earlier papers (thin SPAD [37], RE-SPAD [115, 117], RCE-SPAD [118],
    BCD SPAD [162], sinusoidally gated InGaAs/InP [206]); reprinted own work is not entered either.
  - Fig. 1(c)-(e) (p.9): IRF with FWHM = 30 ps, DCR versus temperature for an engineered / non-engineered SPAD, AQC
    waveform with T_hold = 8.5 ns and T_dead = 14 ns. These are illustrations of SPAD fundamentals; the figure does not
    identify the device or say it is a result of this paper (caption credit [76] for the figure), so no component can
    be named.
  - Fig. 7 (p.26): waveguide-SPAD concepts of refs. [239] and [242] (theory of other groups).
  - Sec. 4 outlook values (SiN < 0.1 dB/cm, bend radii < 100 um, thermo-optic shifter tens of mW, cryostat cooling
    power) are cited or generic.
- Missing fab / facility orgs: none (no component).
- Judgment call for the auditor: Fig. 1(c)-(e) left out as unidentified illustrations rather than own results.

## lit:mashanovich2011 (Optics Express 2011, mid-IR SOI and SiPSi waveguides): 6 components / 36 metrics

Components:

| component | class | metrics |
|---|---|---|
| soi_rib_box1um | waveguide_platform.straight | chips A / B / C cut-back 4.6 / 4.5 / 4.5 dB/cm at 3.39 um; simulated 2 dB/cm substrate leakage; rib geometry; BOX 1 um |
| soi_rib_box2um | waveguide_platform.straight | chips 1 / 2 / 3 cut-back 2.4 / 2.0 / 1.9 dB/cm (wavelength inferred 3.39 um); rib geometry; BOX 2 um |
| soi_rib_box2um_oxidised | waveguide_platform.straight | chips 1 / 2 0.6 / 0.7 dB/cm at 3.39 um; Fig. 6 quasi-TM 0.6 / quasi-TE 0.7 dB/cm; rib geometry; BOX 2 um; thermal oxide 20-30 nm |
| soi_rib_bend_r200 | waveguide_platform.bend | 0.006 dB per 90 deg bend (+/- 0.002), R = 200 um; rib geometry |
| sipsi_direct_write | waveguide_platform.straight | 5.6 dB/cm (band unspecified) |
| sipsi_large_area_oxidised | waveguide_platform.straight | best 2.1 dB/cm at 1550 nm, best 3.9 dB/cm at 3390 nm |

Values not entered and why:

- Total on-chip loss "around 23 dB" and modelled coupling "9 dB" per facet (p.4 Sec. 4): sample / waveguide type not
  named (SOI with 10 um tapers or untapered SiPSi), so no coupler row; stated in the notes of the 1 um BOX row.
- 10 um wide input / output tapers of the SOI waveguides: geometry only, no value of their own (in notes).
- "around 6 dB/cm" for direct-write SiPSi waveguides in general (p.6): a family statement; the specific 5.6 dB/cm
  waveguide is entered, the general value is in notes.
- Annealed porous-Si index about 1.4 (Bruggeman fit of reflectance, p.3): stated for the process, wavelength not stated;
  in notes, not a metric.
- SiPSi 1.4-1.6 dB/cm at 1.55 um: cited earlier work (p.7).
- 4 x 2 um SiPSi cross-section: the paper does not define which number is the width, so no width / thickness rows
  (kept in core_material).
- Proton energy 250 keV, fluence about 1e14 cm-2, 0.7 ohm cm resistivity: process conditions, in core_material.
- Fig. 1 SEM (p.3) is credited to ref. [23] (the authors' Group IV Photonics 2010 paper) and has no labelled
  dimensions; nothing taken from it.
- Fabry-Perot temperature-tuning check of the cut-back values: no number printed.

Missing fab / facility orgs: none needed. Fab left empty on all rows: the SOI fabrication is passive with no org
("Standard lithography and RIE were used"); "We have fabricated SiPSi waveguides" and "We therefore fabricated the
second batch" are first person, but the authors are split between the University of Surrey and A*STAR IMRE, so the
fabricating org is not unambiguous. No facility statement (acknowledgments thank two individuals for measurement and
sample-preparation help).

Judgment calls for the auditor:

1. Fig. 6 TE / TM pair (0.7 / 0.6 dB/cm, p.6) put on the oxidised 2 um BOX row: the paper calls it "one typical
   example" without naming the chip; only the oxidised design has losses that low (other SOI rows 1.9-4.6 dB/cm). The
   strict sample-identity reading would drop the two rows.
2. Per-chip rows (single) rather than one range row per batch; the printed +/- uncertainties are in notes.
3. 2 um BOX unoxidised rows, Fig. 6 rows, bend loss and the simulated 2 dB/cm leakage: wavelength 3390 nm with
   `wavelength_inferred: true` (only mid-IR source of the set-up; not printed with these values). The SiPSi
   direct-write 5.6 dB/cm row is `band: unspecified` because SiPSi was measured at both 1.55 and 3.39 um and Fig. 7
   names neither.
4. Simulated 2 dB/cm substrate leakage for 1 um BOX entered as `prop_loss_db_per_cm` simulated with "substrate leakage
   only" in condition (bogaerts2002 / nedeljkovic2013 precedent).
5. Rib geometry from the design sentence (p.3) entered on all four SOI rows as `derived` (um to nm); slab 800 nm
   derived (2.0 - 1.2 um). Dimensions after the 20-30 nm oxidation are not stated.
6. Platform `soi_rib` for the 1.2 um partial etch of the 2 um overlayer; SiPSi rows `other` (Si core on porous Si; no
   platform value for it).
7. Bend row has no BOX thickness: the paper does not say on which batch the bend loss was measured.
8. SiPSi values "as low as" -> `statistic: best`.

Registry gaps: none.
