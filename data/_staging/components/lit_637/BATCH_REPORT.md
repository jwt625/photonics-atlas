# lit_637 batch report (2026-12-15)

| paper | components | metrics | attributes |
|---|---|---|---|
| nguyen2013 | 14 | 61 | 36 |

Cached text is the source row's paper (page-1 title checked); text layer clean, figure labels read from the PDF render.

## nguyen2013 (slow-light photonic-crystal Si MZMs, invited, 11 p)

Entered: five modulators (two-arm 200 / 90 / 50 um, single-arm 200 / 90 um) and nine side parts (1 x 2 MMI, Si wire,
spot-size converter to lensed fiber, undoped photonic-crystal waveguide, wire junction, four p-n doped waveguides with
p+ / n+ separation 6 / 4 / 3 / 2 um).

### Overlap with nguyen2012 (same group, Optics Express 2012, merged in lit_461)

No other Baba-group `lit` modulator paper is in `data/components` (baba2013 is another author; kawahara2025 / 2026 are
later devices).

| item here | in nguyen2012 | action |
|---|---|---|
| 50 um two-arm MZM | same design (a, 2r, s, doping, length, electrodes), same ng 28 operating point | new row with only the new result: 10 Gb/s, -7 V, 5.5 Vpp, BER 1e-8 (2012: -4 V, 4.5 Vpp, 2e-5) |
| 50 um: ER 1.2 dB, BER about 2e-5 (p.4, Fig. 4) | same ER and BER | not entered (restated) |
| 50 um: ng about 16 (p.5) | 16.5 +/- 10 % | not entered |
| 90 um single-arm MZM | 643 um delay, target ng 30, operated at 1565.4 nm | different design (857 um, target 40, about 1529 nm), own row |
| Fig. 2 stand-alone waveguide, ng about 20 over > 10 nm | Fig. 2(b) shows the same curves (23 +/- 10 % over 16 nm) | not entered |
| MMI about 1 dB each | 2.4 dB for two | own row (1 x 2 stated here), cross-note |

### Not entered

- 16.9 nm optical operating bandwidth, 8.3 nm combined bandwidth, 105 K athermal range as numbers (p.6-7): no parameter.
  The span and the end temperatures are conditions of 10 Gb/s rows. The 8.3 nm also uses a cited 0.082 nm/K.
- Excess modulation loss 1.1 / 1.5 / 1.5 / 2.1 / 1.0 dB and relative eye amplitudes: no parameter; in component notes.
- Loss budget for a 90 um device (p.4): 1.8 dB, 4.6 dB, about 8 dB on chip, about 14 dB fiber to fiber. It assumes loss
  proportional to ng and disagrees with the 4.5 / 3.7 dB of the device (p.5). Projected about 4 / 5 dB: future targets.
- Single-arm 90 um insertion loss: only a 0.8 dB relative statement (p.7).
- Fig. 3(b) peak transmissions: not read off. The printed dB/cm values reproduce them (2 x 1.4 dB + loss x 200 um = 4.4, 5.8,
  8.2, > 20.8 dB), so they carry no extra information.
- BER curves at biases with no stated swing (Fig. 7, Fig. 11(b)); RC remark (p.9) has no number.
- Hole diameter 215 nm, lattice shift, p+ / n+ separation: no modulator parameter; in `core_material` / labels.
- Air-bridge losses (p.4), ring and electroabsorption comparisons (p.9): cited.

## Judgment calls for the auditor

1. On-chip loss 4.5 dB of the 90 um two-arm MZM: printed "measured", entered `author_estimate` because the removal of the
   facet coupling is not described (same treatment as the nguyen2012 9.1 dB). `measured` is the alternative.
2. 4.5 dB with 3.7 dB in the phase shifters leaves 0.8 dB, less than two MMIs at about 1 dB. Both kept as printed, with notes.
3. Wavelength of the single-arm 90 um rows: 1529.2 nm read off the operating-point line of Fig. 10, `wavelength_inferred`.
   Fig. 10 is tied to "the modulation experiments" in general, so it is used for 10, 25 and 40 Gb/s.
4. Platform `soi` although the paper never says silicon-on-insulator (SiO2-clad Si, Si wires, 180 nm CMOS); follows the merged
   nguyen2012 rows. Leave empty if the stricter reading applies.
5. The 50 um row may be the same physical device as nguyen2012's; kept because it adds its own result.
6. `electrode_type` lumped is inferred (unterminated, 10 um longer than the phase shifter); the text says "RF transmission lines".
7. Four doped waveguides as four rows (one per separation); lattice shift of the loss sample is not stated.
8. Si wire, spot-size converter and MMI values are budget terms of unstated origin: `author_estimate`.
9. Three extra drive-voltage rows on the 90 um two-arm MZM (5.1 / 3.7 / 1.7 V) belong to BER curves that miss 1e-9.

## Missing orgs

None. The process is named without a maker (p.2); fab empty. `process_name` holds the printed "180 nm CMOS-compatible process"
with KrF photolithography.

## Registry gaps

- Optical operating bandwidth of a modulator (nm, criterion in condition): 16.9 nm, p.6. Also 12.5 nm in nguyen2012.
- Modulation-induced excess loss (dB, 1-level against full transmission): p.5 Fig. 6, p.8 Fig. 11, p.9.
- `hole_diameter_nm` for class modulator: 215 nm, p.2.
- BER and received power of a modulator data result stay in condition text.
