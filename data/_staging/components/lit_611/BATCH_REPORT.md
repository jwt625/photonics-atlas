# lit_611 batch report

Distilled 2026-12-13. Papers: lit:dong2026, lit:konoike2018, lit:zou2013. Totals: 5 components, 58 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_611 --dry-run`: +5 components, +58 metrics, +0 attributes, 0 errors (the 5 warnings are about rows already merged from other batches).
Page-1 titles checked: all three cached texts are the listed papers (dong2026 arXiv 2612.10301 v1, 24 p incl. supplementary information; konoike2018 JLT vol. 37 no. 1 publisher PDF, marked Post-Deadline Paper; zou2013 JLT vol. 31 no. 12 publisher PDF). No erratum or wrong-paper cache. No existing rows for any of the three in `data/components/`.

## lit:dong2026 (arXiv 2026, systems perspective on MoE traffic and optical reconfiguration timing): 0 rows

- No device of its own. The paper builds no switch, receiver or link and models none with device parameters: its own results are MoE traffic reconstructions and schedule arithmetic (interruption budgets per charged circuit state, e.g. 38-139 ns decode and 23-221 us prefill / training at 400 Gb/s and 90 % payload duty; 58.05 ns per charge for the fixed 128-token window; Tables S1-S3), plus packet-level / fluid replays with assumed ports (six optical and two electrical 800 Gb/s ports per node, a 100 ns optical guard; Supp. Note 4). These are system / workload results and assumptions, not component values.
- Supp. Note 3 recomputes cited values (7.59 ps sampling shift from 16.5 ps/nm/km x 4.6 nm x 0.1 km for the link of ref. [25]; 104.86 us 400GBASE-R alignment-marker period from IEEE 802.3; 17.9 ps/s drift and 0.81 Hz refresh from ref. [18] coefficients). Computed from cited inputs: not entered.
- Component works cited (reference numbers and titles as printed, and what is cited). None matched an exact-title search of `data/registry/sources.csv` (refs. [18] and [59] were checked as well); the coordinator should confirm against the corpus:
  - [1] Xue & Calabretta, "Nanosecond optical switching and control system for data center networks" (Nat. Commun. 2022): SOA-switched 10.3125 Gb/s link recovery about 970 ns / <= 6.206 ns / 3.1 ns in three timing modes; 43.4 ns switching and control (Table I, Fig. 2, Table S4).
  - [2] Ballani et al., "Sirius: a flat datacenter network with nanosecond optical switching" (SIGCOMM 2020): 3.84 ns guard-and-preamble interval at 50 Gb/s PAM4; worst-case SOA wavelength-selector turn-on / turn-off 527 / 912 ps of the custom tunable laser (Table S4).
  - [18] Clark et al., "Synchronous subnanosecond clock and data recovery for optically switched data centres using clock phase caching" (Nat. Electron. 2020): clock phase caching, measured 16 ps/s drift, refresh slope 27 Hz per K/s, 1 Hz update rate (Sec. 2.2, Supp. Note 3).
  - [19] Hu et al., "Equalizer state caching for fast data recovery in optically-switched data center networks" (JLT 2021): 112 Gb/s PAM4, 20 extra training symbols (about 0.36 ns).
  - [20] Yang et al., "Acceleration of optical link recovery for optical-switched data center networks via clock and protocol co-optimization" (JLT 2026): 25 Gb/s recovery from about 2.7 us to about 440 ns.
  - [23] Cai et al., "A 100-Gb/s burst-mode optical receiver with 9-tap pipelined FFE and amplitude/phase adaptation in 28-nm CMOS" (CICC 2026): 25.6 ns reset, 6.4 ns amplitude settling, 9.6 ns phase lock.
  - [24] Coudyzer et al., "100 Gbit/s PAM-4 linear burst-mode transimpedance amplifier for upstream flexible passive optical networks" (JLT 2023): burst settling, per-source state reuse (no number used).
  - [25] Zhou et al., "Low-latency wavelength-switched clock-synchronized intra-data center interconnects enabled by hollow core fiber" (Opt. Express 2023): about 0.9 ps sampling shift in hollow-core fiber for a 4.6 nm step over 100 m; +/-3.7 ps sampling tolerance at 51.2 GBd.
  - [26] Clark et al., "Low thermal sensitivity hollow core fiber for optically-switched data centers" (JLT 2020): 25.6 Gb/s link kept sub-625 ps CDR locking across a 4 K change.
  - [27] Mellette et al., "Realizing RotorNet: toward practical microsecond scale optical networking" (SIGCOMM 2024): rotor reconfiguration best < 0.5 us, worst 7 us; module locking < 20 us / 30-40 us at 10 / 25 Gb/s.
  - [28] Shi et al., "System demonstration of nanosecond wavelength switching with burst-mode PAM4 transceiver" (ECOC 2019): offline receiver processing behind the Sirius 50 Gb/s evaluation.
  - [30] Forencich et al., "A dynamically-reconfigurable burst-mode link using a nanosecond photonic switch" (JLT 2020): 2 x 2 silicon-photonic switch link, < 90 / < 60 ns scheduled interval at 12.5 / 20 Gb/s; 31 ns burst-receiver lock at 25 Gb/s.
  - [31] Farrington et al., "A multiport microsecond optical circuit switch for data center networking" (PTL 2013, Mordia, WSS-based): 11.55 +/- 2.36 us frame delivery gap, 89 % duty, 67.2 ns resolution.
  - [32] Li et al., "A 100-Gb/s real-time burst-mode coherent PDM-DQPSK receiver" (ECOC 2013): 120 ns tested guard, 10-20 ns inferred DSP convergence.
  - [33] Maher et al., "Widely tunable burst mode digital coherent receiver with fast reconfiguration time for 112 Gb/s DP-QPSK WDM networks" (JLT 2012): < 410 ns LO switching plus CMA convergence.
  - [34] Matsumoto et al., "7424 x 7424 optical circuit switch with 1.4 us switching time enabled by silicon-photonic 64-port space switches and burst-mode coherent receivers" (JLT 2024): 1.4 us control-to-Q recovery.
  - [35] Zheng et al., "Transmitter-aware fast FFE coefficients distribution for PAM4 links in sub-microsecond optical switching networks" (ECOC 2025): < 4.5 ns FFE convergence (64-95 ns without supplied coefficients).
  - [36] Matsumoto et al., "Fast and high-port-count optical switch using electro-optic silicon-photonic switch and filter circuit" (ECOC 2023): about 55 ns Q-factor response at 128 Gb/s.
  - [37] Verolet et al., "Ultra-fast tunable laser enabling 4 ns coherent slot switching beyond 100 Gbit/s" (ECOC 2020): pre-FEC BER above threshold < 3 ns; 3.5 ns header.
  - [38], [39] Huang et al., LUT-assisted / fast-convergent burst-mode CDR and equalization for 50-100 Gbit/s flexible PON (OFC 2025, OFC 2026): per-source state reuse (no number used).
  - [40] Yang et al., "The demonstration of 100 Gb/s per lane optical switching network enhanced with an adaptive time-slot allocation mechanism" (ACP/IPOC 2024): 2 x 2 SOA switch rise < 4 ns, fall 5.86 ns (separate 25 Gb/s test).
  - [41] Qiu et al., "An adaptive scheduling mechanism for optical switching networks" (OECC/PSC 2025) and [42] Liu et al., "Demonstration of nanosecond optical switching network with real-time contention resolution scheduling" (JLT 2026): 100 Gb/s-per-lane demonstrations (no number used).
  - [43] Zeng et al., "Real-time 100G burst-mode coherent receiver with convergence-free DSP" (ECOC 2026): 16 ns configured training header.
  - [44] OIF, "Interoperability with optical protection switch" (white paper 2025): frame-loss durations 11.9-16.6 ms (100G) and 8.5-12.8 ms (800G).
  - [59] Lu et al., "Silicon non-blocking 4 x 4 optical switch chip integrated with both thermal and electro-optic tuners" (IEEE Photonics J. 2019): mean on-chip IL 1.74 / 3.79 dB and worst-case accumulated crosstalk -29.1 / -19.4 dB (thermo-optic / electro-optic modes, 1550 nm) (Sec. 4.4).
  - [67] Dilip et al., "Path divertibility in a spatial- and wavelength-selective switching fabric" (CLEO 2025): make-before-break path diversion in a silicon-photonic fabric (no number used).
  - [68] Gerard et al., "Fast and uniform optically-switched data centre networks enabled by amplitude caching" (OFC 2021): amplitude caching (no number used).
  - [70] George et al., "RADICAL: reconfiguration-aware direct-connect AI cluster using spatial-and-wavelength selective switching" (JOCN, in press; arXiv 2610.31941): optical path 10-90 % rise time about 0.33 ms, host-observed reconfiguration 0.32-0.38 s.
  - [71] Rao & Addanki, "What is reconfiguration delay, really? An end-to-end view of photonic switching" (HotNets 2026): optical rise / fall about 7 % of 1.6 us request-to-light.
  - System works without device values (not component papers): [3] MixNet (41-47 ms OCS reconfiguration, about 5.7 s to NIC activation), [13] TPU v4, [14] TopoOpt, [15] Opus, [16] InfiniteHBD, [17] xSwitch, [56] Jupiter, [7]-[12], [60]-[66].
- Fab / facility: none (no device). Acknowledgment lists grants only (EPSRC QUDOS, Horizon Europe PUNCH).

## lit:konoike2018 (JLT 2019 issue, published 2018-08-31; SOA-integrated Si 4 x 4 switch): 4 components, 14 metrics

- `cmp_lit_konoike2018_si_switch_4x4` switch_fabric.mzi_mesh (4 metrics): n_inputs / n_outputs 4; crosstalk > 34 dB over 1510-1575 nm (measured backwards through the chip so SOA ASE does not mask the leakage; worst path setting; 35 mA, 20 C); on-chip routing loss ~1 dB `author_estimate` (loss-model term, origin not stated).
- `cmp_lit_konoike2018_soa_array_4ch` amplifier.soa, inp (8 metrics): n_channels 4; fiber-to-fiber gain > 5 dB at about 1530 nm (measured, ref_plane fiber, whole chip path); lossless span > 50 nm (`gain_bandwidth_nm`, criterion fiber-to-fiber gain >= 0 dB); 3-dB-compression input power about -2 dBm at the input fiber (Fig. 4); fiber-to-fiber NF 16.6 dB (source-subtraction from own OSNRs, `measured`); NF_SOA 10.0 dB, G_SOA ~12.2 dB and ~17 dB SOA gain `author_estimate` (loss terms of unstated origin).
- `cmp_lit_konoike2018_soa_si_ssc_butt` chip_chip_coupler.butt, platform other (1 metric): ~4 dB/facet Si-to-SOA coupling, `author_estimate`, per_interface.
- `cmp_lit_konoike2018_fiber_edge_dsf` fiber_chip_coupler.edge, platform empty (1 metric): ~1.6 dB/facet fiber-to-chip, `author_estimate`, per_facet.
- Not entered:
  - Q factors, BERs, constellations and received OSNRs (Figs. 6-9): link / system results after ASE loading and a preamplifier, not the device's own output OSNR.
  - Gain ripple < 1 dB around 1530 nm (Fig. 3(b) inset): no key; in the SOA notes.
  - "Broad operation wavelength range of more than 50 nm" (p.3): a conclusion drawn from the gain and crosstalk spectra; the crosstalk span is already in the crosstalk row and the lossless span in `gain_bandwidth_nm`. `xt_bandwidth_nm` was not used because 1510-1575 nm is the measured span, not a stated edge.
  - Injection current about 16.5 mA for 0 dB fiber-to-fiber gain at -10 dBm (p.4): no drive-current key; in notes and conditions.
  - Path sums L1 ~6.6 dB and L2 ~5.6 dB: sums of the entered loss terms.
  - Cited values: 32 x 32 switch fiber-to-fiber ~9.2 dB [6], < 2.2 dB/facet Si-SOA coupling [17], NF_SOA < 4.5 dB [24], ~13.6 dB projected 32 x 32 IL, EDFA preamp Gp 25 dB / NFp 5 dB (typ.), and the projected 3.7 dB OSNR gain, ~1.9 / ~3.8 Tb/s and > 14 stages (projections resting on the assumed 4.5 dB NF_SOA).
  - The transmission setup (TLDs, IQ modulator, BPFs, EDFAs, coherent receiver): equipment.
- Fab / facility: acknowledgment "The device fabrication was supported by TIA SCR of AIST" (p.7) -> facility `org_tia_super_clean_room` on all four rows (lit:matsumoto2018 precedent). No fabrication sentence names an org; authors at AIST, Fujitsu Laboratories, Fujitsu Optical Components and Fujitsu Advanced Technologies, so fab is empty. The SOA maker is not stated. No missing orgs.

## lit:zou2013 (JLT 2013; Si-nanowire AWG triplexer): 1 component, 44 metrics

- `cmp_lit_zou2013_awg_triplexer` wdm.awg, fabricated, soi_strip ("etch through the top Si layer", p.3), fab empty.
  - Measured (spectra normalized to a same-length straight waveguide, `de_embedded`, reference_structure): excess loss < 3 dB at Ch2 1490 / Ch1' 1519 / Ch3 1546.5 nm (TM, one row per channel) and about 4 dB at Ch1 1302.5 nm (TM, Fig. 8); crosstalk > 18 dB over the 1490-1550 nm window (TM; type not stated -> `crosstalk_db`); PDL < 2.5 dB for Ch2 and Ch3 (one row each).
  - Table II: TM / TE central wavelengths for Ch1, Ch2, Ch1', Ch3 (8 rows) and PD-lambda 18.5 / 2 / 0.6 / 2.5 nm (printed signs 18.5, 2, -0.6, -2.5 as TM minus TE; stored as magnitudes, signs in notes).
  - Design (Table I and Sec. II): 12 arms; orders TM 8 (Ch2, Ch3), TM 11 (Ch1), TE 10; design center 1520.8 nm (Ch1'); FPR 14 um; Delta L 4.89 um; d_a 1.2 um and the two output-waveguide spacings 2.63 / 2.51 um as `pitch_um` (end-separation precedent, a2011 / chen2015a); min bend 15 um; tapers 4 um (450 -> 700 nm) and 8 um (450 nm -> 1.45 um) with port widths 0.7 / 1.45 um; Si 250 nm, BOX 3 um, PECVD cladding 2 um; width 450 nm design and 446.1 nm SEM-measured (Fig. 5(c) label); footprint 21,600 um2 `derived` from 0.18 x 0.12 mm2.
  - Simulated (FDM): arrayed-waveguide effective indices TM / TE 2.3689 / 2.7386 at 1310 nm and 2.0005 / 2.4932 at 1520 nm.
- Not entered:
  - Grating angle theta_0 25 deg and slab path-length difference Delta L_s0 0.51 um (Table I): no key (in component notes).
  - Slab TE-TM index differences 0.4438 / 0.6157 (p.2): differences, not effective indices.
  - Calculated PD-lambda of about 200 nm (1310 nm) and 370 nm (1520 nm) of an uncompensated design: a hypothetical device, not this one.
  - Simulated maximal phase errors 2.5 / 0.8 deg from the bend effective-index assumption (Fig. 3): no key.
  - Channel spacing: not printed. Setup polarization rejection > 15 dB: equipment.
  - Footprint comparison with silica AWG triplexers [6] and the other cited triplexers [7], [8]: cited.
- Fab / facility: passive fabrication description, no org named; authors at Zhejiang University (State Key Laboratory of Modern Optical Instrumentation) and China Jiliang University, so fab is empty (no first-person statement either). SOITEC named only as wafer supplier (notes). No facility. No missing orgs.

## Judgment calls for the auditor

1. konoike2018 fiber-to-fiber gain, lossless span, input saturation power and fiber-to-fiber NF are placed on the SOA row with ref_plane fiber and "whole SOA-integrated switch path" in the condition, since `insertion_loss_db` cannot hold a gain and switch_fabric has no gain key (lit:matsumoto2018 kept its +4.5 dB fiber-to-fiber gain only in notes). Alternative: keep them in notes only.
2. konoike2018 NF 16.6 dB `measured`: the paper computes it from its own OSNR measurements with the standard source-subtraction formula (G = 1 set by the experiment). Could be argued `derived`.
3. konoike2018 platform left empty on the switch row (no waveguide stack stated; "silicon photonics" only) and on the fiber coupler; the Si-SOA interface takes `other` as in lit:matsumoto2018.
4. konoike2018 crosstalk kept as printed (> 34 dB) with the Fig. 3(c) 1525 nm point (about -33 dB) noted as a conflict.
5. konoike2018 overlaps lit:matsumoto2018 (same group, same flip-chip 4-channel SOA on a Si 4 x 4 double-MZI switch, 35 mA, ~1530 nm; matsumoto2018 reports +4.5 dB fiber-to-fiber, konoike2018 > 5 dB). Konoike does not say its chip or loss terms come from matsumoto2018 (its 1.6 dB/facet and ~1 dB switch loss match matsumoto2018's values but carry no citation), so they are entered as this paper's own `author_estimate` terms. If the coordinator rules them reproduced from the authors' own earlier work, delete the ~1.6 / ~1 / ~4 dB rows and the NF_SOA / G_SOA / 17 dB rows that rest on them.
6. zou2013 PDL rows: the paper states PDL < 2.5 dB in the measurement section without the method; entered `measured` per channel at the TM center wavelength.
7. dong2026: 0 rows, as allowed by the brief.

## Registry gaps

- None required. Candidates only (no new key proposed): AWG grating angle (theta_0) and slab path-length difference (zou2013 p.3 Table I: 25 deg, 0.51 um); amplifier gain ripple (konoike2018 p.2, < 1 dB around 1530 nm).
