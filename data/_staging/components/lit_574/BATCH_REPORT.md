# lit_574 batch report

Papers: lit:shainline2017, lit:chen2020d, lit:heismann1992. verified_on 2026-12-11. Dry run
(`merge_component_staging.py data/_staging/components/lit_574 --dry-run`): +4 components, +26 metrics, 0 errors (the
warnings are on rows of other batches).

Page-1 titles match the source rows for all three papers. heismann1992 text.md page 3 also carries the start of the
next letter in the issue (Noe and Drogemuller, optical frequency stabilization); it was ignored.

## lit:chen2020d (1 component, 15 metric rows)

`cmp_lit_chen2020d_counter_tapered_dc_pbs` (polarization.pbs, soi, fabricated, fab `org_imec`, process "IMEC silicon
photonics multi-project wafer service (ISIPP50G)").

- Measured (Fig. 7, p.6-7): PER TE 16.68-31.87 dB, TM 17.78-31.13 dB; IL TE 0.003-0.498 dB, TM 0.001-0.462 dB, all over
  1525-1600 nm, ranges (statistic range). IL scope per_component, method reference_structure: normalized to a straight
  waveguide with the same grating-coupler type on the same chip.
- Simulated (same row, the fabricated design): Table 1 G0 = 270 nm IL TE 0.063 / TM 0.10 dB, PER TE 26.57 / TM 26.48 dB
  (wavelength 1550 nm inferred, Table 1 prints none); Fig. 4 PER > 20.05 dB and IL < 0.17 dB over 1521-1565 nm; width
  tolerance -20..20 nm for PER >= 18.67 dB and IL <= 0.17 dB (Fig. 5(a)-(b)).
- Geometry (design_target): coupling length 5 um, gap 270 nm, Si height 220 nm, widths 450 nm (W0 / Wt) and 200 nm (Wa).
  Segment widths W1-W10 and Ls = 0.5 um in notes.

Not entered: gap tolerance G0 250-310 nm (TE PER 25.04-26.57 dB, IL < 0.073 dB; TM PER 16.08-26.63 dB, IL < 0.23 dB; p.4
Fig. 5(c)-(d)): no parameter for a gap window (registry gap below); the other ten Table 1 gap designs (not fabricated,
alternative optimizations); Table 2 values (other works).

Judgment calls: Table 1 values entered at 1550 nm with wavelength_inferred (design wavelength of Figs. 3 and 5). Fig. 4
values entered with polarization `both` (the sentence covers both curves). No facility acknowledged.

## lit:heismann1992 (1 component, 4 metric rows)

`cmp_lit_heismann1992_ti_linbo3_pol_controller` (polarization.compensator, platform other, fabricated, fab empty).
Class and platform follow the merged precedents for Ti:LiNbO3 endless controllers (heismann1994, noe1988, walker1990).

- tracking_time_us < 500 (measured, p.2 Sec. III, Fig. 3): time for the loop to move a fully cross-polarized output to
  the desired state.
- per_db 15.9 approx (derived, Fig. 3): 10 log10(97.5 / 2.5) from the printed "about 2.5 %" residual cross power.
- pdl_db 0.18 (measured, Fig. 4): power in the desired state "-0.18 dB of the total output" while stabilizing an input
  varying at up to 4900 rad/s (4 % in the cross state); parameter choice follows the noe1988 precedent (residual
  polarization-matching loss after control).
- length_um 52000 (derived from 5.2 cm).
- Wavelength 1520 nm: the light source is a 1.52 um DFB laser (p.2); stated for "the above experiments".

Not entered: retardation rate 6300 rad/s and tracking of input changes at 4900 rad/s (no parameter); V0 = 19 V
(complete TE-TM conversion), V_pi = 26 V (TE-TM phase shift of pi), VB = 54 V bias (v_pi_v not allowed for the
polarization class); tuning over > 100 nm (tuning_range_nm not allowed for polarization); "optical bandwidth of about
50 nm" (criterion not stated); 300 rad/s fiber-handling fluctuations (fiber property); dither / step settings of the
feedback electronics (88 kHz, 5.6 deg, 4300 rad/s step-rate limit of the circuit). The controller is "similar to the
device reported in [4]" (the authors' 1991 Electron. Lett.); the values above are printed as results of this letter,
not cited, so they were kept.

Fab: "is fabricated on low-birefringent x-cut, z-propagation LiNbO3" names no org; both authors at AT&T Bell
Laboratories (affiliation alone not used). No facility.

## lit:shainline2017 (2 components, 7 metric rows)

Proposal / theory paper: no device of the authors is fabricated or measured anywhere in the 35 pages. The only
measurement wording is Appendix D ("our measurements inform us that in the degenerate doping regime, behavior is
relatively constant", p.29), with no value. Entered: two design rows from the authors' own 2D FDTD (p.15 Sec. III A,
Fig. 11):

- `cmp_lit_shainline2017_stingray_receiver_100in` (photodetector.snspd, design): IL < 0.2 dB from any of 100 ports,
  n_channels 100, footprint 900 um2 (30 x 30 um, derived).
- `cmp_lit_shainline2017_stingray_receiver_204in` (photodetector.snspd, design): IL < 1 dB, n_channels 204, footprint
  3600 um2 (60 x 60 um, derived).
- Wavelength 1220 nm with wavelength_inferred: the paper states 1.22 um for all its calculations (p.13) but not with the
  FDTD value. Platform empty: only an index model (3.52 core, 1.46 cladding, 200 nm layer) is set; Si, a-Si or SiN are
  discussed.

Not entered, and why:
- Proposals / system estimates: 20 MHz neuron rate (from a 50 ns WSi reset time cited from ref. [132]), 20 aJ per
  synapse event, 1 mW/cm2 power density, 1 kW/W cooling overhead, neuron densities and MLP sizes (Figs. 14-15), 11-bit
  input dynamic range, 1 us / 1 MHz weight reconfiguration (from ref. [98]); LED efficiency 1 % and 10 % are assumptions.
- Model inputs, not results: SND critical currents 4 / 8 uA, sheet inductance 400 pH/sq, carrier lifetimes 40 ns,
  mobility 100 cm2/Vs (cited ref. [134]), junction capacitance geometry.
- Cited values: MEMS couplers > 60 dB extinction at 40 V for 4096 switches (ref. [98]), hotspot relaxation 200 ps NbN /
  1 ns WSi (ref. [52]), SNSPD efficiency > 90 % (ref. [39]), 26 pJ/synapse CMOS (ref. [10]).
- Simulated but not tied to one design value: waveguide-SNSPD attenuation and single-pass absorption vs spacer height
  (Fig. 17, curve families, no printed value); supermode splitting vs gap (Fig. 22) and the 600 nm gap choice (design
  rule, no performance number); 2 um multimode spine in 200 nm Si supporting "several tens of modes" with "tolerably
  small" bend loss at 10 um radius (p.14-15, no number); spiderweb detector size 10 x 10 um to 35 x 35 um (size
  estimate, no performance metric, so no row).

## Missing fab / facility orgs

None. chen2020d fab `org_imec` is in the registry; the other two papers state no fab org and no facility.

## Registry gaps (proposals)

1. Polarization tracking rate (heismann1992 p.1-2, Figs. 3-4: 6300 rad/s produced, 4900 rad/s input changes
   stabilized). Proposed `tracking_rate_rad_per_s` (rad/s, polarization and switch_fabric): highest rate of
   state-of-polarization change on the Poincare sphere produced or tracked in closed loop, criterion and residual
   cross power in condition.
2. `v_pi_v` for the polarization class (heismann1992 p.1: V_pi = 26 V TE-TM phase shift; mode-conversion voltage V0 =
   19 V would need a sibling `v_conversion_v` or a condition text).
3. `tuning_range_nm` for polarization (heismann1992 p.1: > 100 nm by voltage adjustment).
4. Gap tolerance window (chen2020d p.4 Fig. 5(c)-(d): G0 250-310 nm with PER > 16.08 dB and IL < 0.23 dB). Proposed
   `gap_tolerance_nm`, the coupling-gap analogue of `width_tolerance_nm`.
