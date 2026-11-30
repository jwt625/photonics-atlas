# Batch lit_338 report

Distilled 2026-11-29 (contract v7, D851 registry). Papers: lit:schlieer2012, lit:li2013c, lit:dong2015.
Result: 2 components, 6 metric rows (all from dong2015). Dry run: `merge_component_staging.py
data/_staging/components/lit_338 --dry-run` -> +2 components, +6 metrics, 0 errors (the two warnings it prints
concern merged guo2024a / ni2025b rows, not this batch).

Page-1 title check: all three cached texts are their source rows' papers. No correction / erratum files.

## lit:schlieer2012 (Mid-infrared frequency combs, Nature Photonics 2012) - 0 rows

- Source copy is the arXiv preprint (1205.3395, 21 pages) of the listed Nature Photonics review; kept as the same
  work (D433), values would come from the preprint only.
- Review with no device of its own (D794 / D812 / D837 precedents). Every number is cited from other work (rule 3):
  Cr:ZnSe / Cr:ZnS mode-locked lasers, DFG in GaSe, GaAs OPO, MgF2 microresonator Kerr comb (Fig. 4 panels each tied to
  a reference), the cavity-enhanced FTS enhancement resonator (finesse > 3800, ref. 88) and dual-comb spectra (ref.
  33). Fig. 3 coverage bars and material ranges are compilations. The crystalline CaF2 / MgF2 resonators would also be
  out of scope as bulk crystalline parts (D411).
- Missing orgs: none needed.

## lit:li2013c (Thulium-doped fiber amplifier for optical communications at 2 um, OE 2013) - 0 rows

- The device is a core-pumped Tm-doped fiber amplifier (TDFA-C / TDFA-L) built from purchased fiber (OFS TmDF200):
  fiber amplifiers are out of scope (Contract v4; D830 for fiber lasers). Gain (>= 38 / 41 / 45 dB), NF 5-7 dB,
  1.2 W output, 44 % power conversion and 50 % slope efficiency, OSNR, gain-dynamics power excursion and rise times
  are therefore not entered.
- Judgment call (for the auditor): the amplifier's fiber isolators (about 1 dB IL each at 2 um) and the 1570 / 2000 nm
  WDM coupler (about 0.5 dB at 2 um) (p.5-6) are not entered. They are unnamed purchased parts inside an out-of-scope
  fiber amplifier (build / setup parts, rule 13 analogue), their construction is not stated (isolators are bulk
  Faraday micro-optics; the WDM could be fused or thin-film), and the values are of unstated origin. If the
  coordinator wants such fiber passive parts as rows, they would be `nonreciprocal.isolator` and `wdm.other`,
  `insertion_loss_db` 1 / 0.5 with qualifier approx, scope `device_total`, wavelength 2000 nm, basis
  `author_estimate` (origin not stated), fab empty (vendor not named), locator p.5 Sec. 3.1.
- The 10 dB tap coupler, 2 nm FBG filters and detectors are setup equipment (rule 13); the TDF MFD 6.2 um and
  20 dB/m absorption are fiber datasheet-style values of an out-of-scope gain fiber.
- Missing orgs: none needed.

## lit:dong2015 (Brillouin-scattering-induced transparency and non-reciprocal light storage, Nat. Commun. 2015) - 2 components / 6 metrics

- `cmp_lit_dong2015_silica_microsphere_r98_bsit` (resonator.disk, silica; BSIT sphere): radius 98 um
  (`design_target`, size method not stated; text layer prints 'mm', page render p.2 shows um), acoustic WGM
  42.3 MHz (`measured`, Fig. 1(d)), acoustic Q about 10,600 (`derived` = 42.3 MHz / 4 kHz, D80a), optical mode d
  kappa_d/2pi 3.5 MHz as `linewidth_mhz` (`author_estimate`: a calculation parameter of the Fig. 2 model curves whose
  origin is not stated; wavelength 1562 nm from 'near 1,562 nm', D393).
- `cmp_lit_dong2015_silica_microsphere_nr_storage` (resonator.disk, silica; second sphere, Methods p.5): acoustic
  WGM 152.7 MHz (`measured`), acoustic Q about 10,180 (`derived` = 152.7 MHz / 15 kHz).
- Scope: fiber-coupled amorphous silica microsphere, in scope per D633 (kim2015 forward-SBS precedent; class
  resonator.disk as kim2015 / ilchenko1999 / carmon2004).
- Fab: `org_university_of_science_and_technology_of_china` on both rows. Methods p.5 (spheres made by melting a
  tapered fibre with a CO2 laser) plus the author contributions p.6 (two named authors prepared the microsphere); all
  authors list only USTC affiliations (D395 / D399). Borderline if the auditor reads the author-contribution sentence
  as insufficient under D80b; the passive Methods sentence alone would leave fab empty. No facility (grant
  acknowledgements only).
- Not entered and why:
  - Acoustic linewidths 4 kHz (p.2, Fig. 1(d)) and 15 kHz (p.5): no registry parameter (kim2015 precedent); carried
    in the mech_q conditions / component notes.
  - Cooperativity C = 5.6 / 0.71 / 0.26 at detuning 1.3 / 0 / -1.3 MHz, 300 uW control (p.3), "near 6" (p.4): no
    parameter.
  - Effective coupling g sqrt(Nc)/2pi = 0.14 / 0.05 / 0.03 MHz (Fig. 2 caption): no parameter.
  - Stored-signal decay time 14 us (exponential fit, p.4), storage delay 3 us, abstract "lifetime up to 10 us": no
    parameter (photon_lifetime_ns is the optical photon lifetime; retention_time_s is phase_shifter / switch_fabric
    only). The 10 us (abstract) vs 14 us (p.4) difference is left as printed in the notes.
  - Non-reciprocity: qualitative only (no retrieval for the CCW signal, Fig. 3(b)); no isolation value, so no
    nonreciprocal row (kim2015 precedent).
  - BSIT dip width / depth vs C (Fig. 2(g)): plotted only, no printed values; not read off.
  - Triple-resonance mismatch about 1.3 MHz (p.4), acoustic mode number 6: no parameter.
  - Laser linewidth < 300 kHz, EOM, AOMs, detectors: setup equipment (rule 13).
  - Tapered-fibre coupler: no coupling value printed (gap set by a translation stage), no row.
- Missing orgs: none (USTC is registered).

## Registry gaps (proposed)

| proposed key | unit | classes | definition | skipped values (locator) |
|---|---|---|---|---|
| `mech_linewidth_khz` | kHz | resonator, mode_converter, phase_shifter | full width of the mechanical / acoustic mode the device uses (Lorentzian fit of the beat / thermal spectrum), mode in condition; quality factor stays mech_q | dong2015 4 kHz (p.2 Fig. 1(d)), 15 kHz (p.5); kim2015 16.9 / 17.8 kHz (already reported) |
| `storage_time_us` | us | resonator | 1/e decay time (or stated lifetime) of a signal stored as a mechanical / acoustic excitation and retrieved optically; fit and pulse sequence in condition | dong2015 14 us (p.4 Fig. 3(b)); abstract up to 10 us (p.1) |
| `optomech_cooperativity` | 1 | resonator | optomechanical / Brillouin cooperativity C = 4 g^2 N / (kappa Gamma) as printed, control power and detuning in condition | dong2015 5.6 / 0.71 / 0.26 (p.3) |
