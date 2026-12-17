# lit_648 batch report

Date 2026-12-16. Papers: li2013h, aalto2006, doerr2011d. Total 22 components, 133 metric rows, 0 attribute rows (no modulators). Page-1 title checked for each paper. Dry-run merge: 0 errors.

## lit:li2013h: 11 components, 80 metrics

- Four tilted focusing couplers with a-Si overlay (azimuth 45 deg, design index 2.6 / 2.65 / 2.7 / 2.75), four untilted ones (azimuth 0 deg, same indices), the standard reference coupler, two simulated 1D designs (with and without overlay).
- Not entered:
  - Center-wavelength slope -0.4 um per unit of design index (p.3): no parameter, in notes.
  - Output angle deviations of Fig. 3: no parameter.
  - Simulated upward power at zenith 5 / 15 / 20 deg and of the focusing coupler at azimuth 15 / 75 deg (Fig. 2(b)): other design points of one calculation; only the fabricated design point and the zenith 10 deg 1D designs entered.
  - Tilted couplers without overlay (p.3): cited from ref. [3].
  - Grating periods of the tilted couplers: not printed, not computed from Eq. (2).

## lit:aalto2006: 4 components, 30 metrics

- Vertical taper, rib-strip converter, reference rib waveguide, polished facet.
- Not entered:
  - PDL of the vertical taper: only "below the measurement accuracy", no number.
  - TM loss of the rib-strip converter, -0.005 +/- 0.02 dB: negative within accuracy, in notes; the printed bound < 0.07 dB covers it.
  - Total losses of the test chips and reference guides: in notes.
  - Taper tip width and intermediate cross-sections of Fig. 2: assumed cross-sections along the taper, no single device dimension.

## lit:doerr2011d: 7 components, 23 metrics

- Waveguide, MZI polarization splitter, thermo-optic phase shifter, 2x4 MMI hybrid, test photodiode, full receiver, tapered-fiber facet.
- Not entered:
  - "< 2 dB" coupling per facet (p.1): printed with ref. [17]. The 2 dB entry of the paper's own loss breakdown is entered instead (`author_estimate`).
  - 1 dB propagation and 3 dB photodiode entries of the loss breakdown: the first is a path loss, the second repeats the 0.6 A/W responsivity; second one in notes.
  - Required OSNR 17.3 dB: receiver result, in the data-rate condition.
  - Fig. 4 transmissivities per hybrid output: circuit paths, not one component.

## Judgment calls for the auditor

1. li2013h: one row per design index (each index gives its own period and line shape). The untilted couplers at 2.6 / 2.65 / 2.7 carry only the back reflection.
2. li2013h: Fig. 5 / Fig. 6 values `extracted_from_figure`; 1-dB widths only where both edges lie in the plot.
3. li2013h: abstract "around -40 dB" vs about -37 dB in Fig. 6 for the 2.75 design that has the 2.2 dB loss: figure value entered, conflict in the note.
4. li2013h: `directionality_pct` from the simulated "fraction of upward coupled power" (dB to %, stays `simulated`), denominator not stated.
5. li2013h: fab `org_epixfab` on the focusing couplers only; reference coupler fab empty.
6. aalto2006: both converters are in one Si layer, so `waveguide_platform.other` with `insertion_loss_db` (as littlejohns2020 rib-strip tapers); (device - reference) / N is `derived`.
7. aalto2006: waveguide loss 0.21 dB/cm and facet 2.6 dB come from the paper's loss breakdown (about 0.5 dB over 24 mm; 2 x 0.8 dB + 2 x 1.8 dB), `author_estimate`.
8. doerr2011d: fab `org_alcatel_lucent_bell_labs` from the first-person process text.
9. doerr2011d: hybrid phase errors 7 and 12 deg `measured` (from offline processing of the received signal).

## Missing orgs

None to add. aalto2006: passive fabrication, all authors at VTT (`org_vtt_technical_research_centre_of_finland` exists), fab left empty.

## Registry gaps

- Center-wavelength shift per unit of effective / design index of a grating coupler (li2013h p.3, -0.4 um per unit): single case, no proposal.
