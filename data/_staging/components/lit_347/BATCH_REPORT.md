# lit_347 batch report

Distilled 2026-11-29. Papers: lit:agrell2016, lit:karpov2016. Dry run
`merge_component_staging.py data/_staging/components/lit_347 --dry-run`: +2 components, +10 metrics, 0 errors (the
two warnings it prints are on merged rows of other papers: guo2024a, ni2025b).

| paper | components | metric rows |
|---|---|---|
| agrell2016 | 0 | 0 |
| karpov2016 | 2 | 10 |

## lit:agrell2016 (roadmap review, no own device)

Title check: page 1 and page 2 print "Roadmap of optical communications" (Agrell et al., J. Opt. 18 (2016) 063002),
which matches the source row title and DOI. The batch brief called it a "Roadmap on silicon photonics". That is a
brief wording slip, not a wrong file: the cached PDF is the source row's paper, so this is not a D397 stop. It is not
a correction or erratum. `garbled_text_layer` flags page 4 only (the acronym table). No values come from that page.
Pages 38-41 are references.

No rows. The paper is a 17-section roadmap of optical communications: fiber, amplifiers, SDM, coherent transceivers,
modulation, DSP, optical signal processing, nonlinear channel, FEC (forward error correction), long-haul, access,
datacenter, silicon photonics, optical wireless and quantum. None of its sections reports a device of its own.
Precedents: lit_231 fontaine2022, lit_304 shekhar2024, lit_311 winzer2018 (D818). Items checked:

- p.6-7 Sec. 2 (history): fiber loss < 20 dB/km in 1970 [3], dispersion values of the fiber types: cited or historical.
- p.8-9 Sec. 3 (fibers): SSMF loss ~0.2 dB/km [14] and < 0.15 dB/km, the 12-core / 7-core MCF, 19-core x 6-mode
  FM-MCF and 12-core x 3-mode records [18]-[24], and hollow-core < 0.1 dB/km (a prospect): all cited or generic.
  Fig. 4 is adapted from [18]. Transmission fibers are also not integrated or chip-scale parts (D411).
- p.10-11 Sec. 4 (amplifiers): the C-band EDFA (erbium-doped fiber amplifier) window 1530-1565 nm and band widths of
  ~35 nm are generic. Fiber amplifiers are out of scope (D80f).
- p.12-15 Secs. 5-6: the CAGR table (compound annual growth rate), DAC / ADC (digital-to-analog / analog-to-digital
  converter) records 92 / 90 GSa/s [46], [47], and the Ciena 28 nm CMOS DSP ASIC (Fig. 8, an electronic chip). None
  is a photonic component.
- p.16-25 Secs. 7-11: line-rate records [50], [54], DSP, the Fig. 13 chalcogenide-chip Mamyshev regenerator
  ("adapted from [86]", with no value printed), nonlinear capacity bounds and FEC gaps. These are cited or theoretical.
- p.26-31 Secs. 12-14: network architecture, PON (passive optical network) budgets (28 dB, 50 dB, 6.25 GHz spacing,
  cited [126]-[128]) and the Table 2 datacenter energy / cost targets. All are system-level or targets.
- p.32-33 Sec. 15 (Bowers / Srinivasan, silicon photonics): the narrow-linewidth laser value (1 kHz), the 2 um
  heterogeneous laser [144], modulators > 25 Gb/s, sensors < 1 cm3 [146], [147], Fig. 21 InP dies on Si [142] and the
  Fig. 22 chip-complexity trend [143]. All are cited or generic; no device of the authors is characterized here.
- p.34-37 Secs. 16-17: the FSO (free-space optics), VLC (visible light communication) and LLCD (Lunar Laser
  Communication Demonstration) rates, fiber 0.16 dB/km [163], SNSPD (superconducting nanowire single-photon detector)
  efficiencies of 80-90 % and jitter < 100 ps [168], and the quantum-memory targets. All are cited or targets.

Missing orgs: none (no fab or facility statement). Registry gaps: none.

## lit:karpov2016 (arXiv preprint of the PRL paper, D433)

Title check: the cached text is arXiv 1506.08767 v1 (dated 2015-06-29). Its title is "Raman induced soliton
self-frequency shift in microresonator Kerr frequency combs"; the source row prints the PRL title "Raman
Self-Frequency Shift of Dissipative Kerr Solitons in an Optical Microresonator". It has the same authors, the same
EPFL work and the same DOI target, so it is kept as the preprint of the listed journal work (D433, as with lit_321
guo2016b). Values come from the preprint only; the journal version was not read. Not a correction.
`garbled_text_layer` is false. The Fig. 3 caption values were checked on the page_04 render.

Components:

- `cmp_lit_karpov2016_sin_ring_damascene` (resonator.ring, sin, 6 metrics): the first sample set of
  photonic-Damascene microrings (FSR 75-100 GHz; Fig. 1(b) "SiN u-ring", whose 100 GHz device gives the Fig. 2
  solitons).
  - fsr_ghz 75-100 TE00 (author_estimate, D82a).
  - linewidth_mhz ~200 at around 1550 nm (measured, stated directly; herr2012 precedent).
  - q_loaded ~1e6 (derived: the authors compute it from the width).
  - d2_khz 1000-2000 (derived MHz -> kHz; guo2016b precedent).
  - Nominal core 900 x 1650 nm (derived um -> nm, D157).
- `cmp_lit_karpov2016_sin_resonator_w2000` (resonator.other, sin, 4 metrics): the Fig. 3(c) sample with a 2.0 um core
  width.
  - fsr_ghz ~190 (author_estimate).
  - d2_khz 3200 (simulated, used in the LLE (Lugiato-Lefever equation) simulation; COMSOL Dint).
  - Nominal thickness 800 nm and width 2000 nm (derived).
- Fab `org_epfl` + facility `org_center_of_micronanotechnology` on both rows. Source: "All samples were fabricated at
  the center for MicroNanotechnology CMi at EPFL" (p.5 Acknowledgements; D448 stated place; huang2019d / guo2016b /
  herr2012 precedent). Process name "Photonic Damascene process (ref. 33)" on row 1 only: ref. 33 is the authors' own
  CLEO 2015 paper, and the second set's process is not stated.

Values not entered, and why:

- Single-soliton comb 3-dB bandwidths of ~5.5 THz (p.2, 100 GHz device), ~8 THz (Fig. 3(c)) and ~10 THz (Fig. 3(b)),
  plus the overall comb bandwidth of ~75 THz with the dispersive wave (p.5). They are printed only in THz.
  `comb_span_nm` excludes 3-dB widths and THz-only spans, and THz -> nm needs a wavelength, which is not a pure unit
  conversion. Registry gap (below).
- The Raman soliton self-frequency (red) shift of 0.5 THz (~5 x FSR) to 1.75 THz (~17.5 x FSR), which varies with
  detuning over the single-soliton step (p.2, Fig. 2(e), pump 1.9 / 2.3 / 2.7 W). This is the headline result, but no
  parameter exists. Registry gap (below).
- Raman shock time 2 pi tau_R ~20 fs (p.4): a SiN material constant extracted from the LLE fit, not a component
  metric (it is also stated to agree across geometries). Raman fraction fR = 20 %: a model setting.
- D3/2pi = O(1 kHz) (p.2), D3 O(10) kHz on TM00 and the zero-dispersion wavelength ca. 1700 nm (p.5), and the
  simulated D3 / D4 of Fig. 3 have no registry parameter (D81). The measured D2 of the Fig. 3 samples "showing close
  agreement" is not printed.
- The soliton step length is "several GHz" (p.2); the simulated soliton existence range is 2 pi delta = 6-11 kappa
  (p.4). Neither has a parameter.
- The Fig. 2 simulation inputs (D2/2pi 2 MHz, D3/2pi 4 kHz, kappa/2pi 350 MHz, delta_i 2.1 GHz) are model settings.
  The kappa used differs from the ~200 MHz measured width.
- Finesse "O(100-1000)" is an order of magnitude only; the intracavity peak power of ca. 3 kW at a 2 W pump comes from
  the Fig. 1(c) simulation.
- The 1.8 um core-width sample of Fig. 3(b) (~10 THz, simulated D2/2pi 2.2 MHz, D3 18 kHz, D4 -350 Hz, 1560 nm, 1 W):
  the caption says "sample taken from [12]" (Brasch et al., the authors' own earlier work), and p.5 attributes its
  missing blue recoil to [12] (D259 / D408). No row.
- No laser.comb row. Apart from the nominal ~100 GHz mode spacing, every printed comb value is THz-only or has no
  parameter (guo2016b precedent, D822). The pump power of 1-3 W on chip and the pump wavelength are in notes.

Judgment calls:

1. The Fig. 3(b) sample is excluded under D259 / D408 ("sample taken from [12]"). The spectrum is labelled "Exp" and
   could be a new measurement of an old sample. Its only enterable value would be the simulated D2 plus geometry.
2. The 1-2 MHz D2, the ~200 MHz width and the 75-100 GHz FSR are stated for the first sample set. They sit on one
   population row (D165), not on a separate 100 GHz-device row.
3. The 190 GHz mode spacing and 0.8 um thickness are printed once for "both" Fig. 3 geometries. They are entered on
   the 2.0 um row only, because the sibling is excluded (judgment call 1). D254 does not apply: the caption gives the
   value for each sample, not as a family "typical".
4. The pump wavelength conflicts: p.5 text says "pumped at 1550 nm" for both Fig. 3 samples, while the caption says
   1554 nm (c) / 1560 nm (b). Both are kept in notes (D417); no metric depends on it.
5. The second-set resonator shape is not stated, so the row is resonator.other (herr2014a precedent).

Missing orgs: none (`org_epfl` and `org_center_of_micronanotechnology` exist).

Registry gaps:

- `comb_bw_3db_thz` (or allow `bw_3db_ghz` for `laser`): the 3-dB width of a soliton / Kerr comb spectral envelope in
  frequency, as printed. Skipped: karpov2016 5.5 THz (p.2), 8 THz (p.4 Fig. 3 caption). Proposed definition: "full
  width at -3 dB of the comb spectral envelope (sech2 fit or direct reading as stated), in THz / GHz as printed;
  nm-printed values stay bw_3db_nm".
- `soliton_spectral_shift_thz`: the spectral shift of a soliton comb's envelope centre from the pump line (Raman
  self-frequency shift, dispersive-wave recoil), sign as printed. Skipped: karpov2016 0.5-1.75 THz (p.2, Fig. 2(e)).
  Proposed definition: "offset of the soliton spectral centre from the CW pump frequency, THz, red = positive unless
  printed otherwise; detuning range and pump power in condition".
- `d3_khz` (already reported in earlier batches, D81 deferred): karpov2016 O(1 kHz) (p.2) and simulated 26 kHz
  (p.4 Fig. 3 caption).
