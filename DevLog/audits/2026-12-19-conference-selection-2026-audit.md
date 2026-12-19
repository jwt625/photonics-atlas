# Audit: 2026 conference-paper selection (DevLog-043)

Date: 2026-12-19. Fresh-context audit, read-only except this file. Inputs: `cache/literature/conf_scoring/2026/` (batch, out_batch, selection, rejects), `data/_staging/literature/conferences/selection_2026.md`, `config/literature/scoring_prompt_conferences.md`, `scripts/conf_prefilter.py` (`cmd_select`, `_rank_key`). Judgments are the auditor's own, from title and abstract, for the purpose stated in the brief (integrated-photonics components, optical interconnects, photonic packaging). Samples drawn with `random.Random(2026)`; analysis scripts kept in the session scratchpad only.

## Summary

| Check | Result |
|---|---|
| Precision, 60 selected papers | 3 clear misses, 5 borderline, 52 keep (95 % clear-keep, 87 % if borderline counted as misses) |
| Recall, 40 eligible-unselected (score 7-8) | 3 clear misses (E05, E15, E28), 1 probable (E07) |
| Recall, 40 scored 4-6 with abstract | 0 clear misses, 4 borderline |
| Recall, term grep + core-topic sweep | 22 strong eligible-unselected papers (score 7-8) and 14 strong papers scored below 7 (tables R3, R4) |
| Prefilter rejects (1,082 off-topic, ECTC / ISSCC / IEDM / VLSI) | no photonic paper lost (optics-term grep: only laser processing, glass-core substrates, RF) |

Main finding: individual selected papers are mostly sound, but the ranking cannot tell an interconnect result from an off-mission one. 423 papers sit at score 8; 410 of them share the same tie-break key (no record, no industrial, conditions, numbers), so the cut inside score 8 is made by the SHA-256 hash of the uid. 61 papers at 8 were dropped at random, including 13 core interconnect papers (800G coherent CFP2, 224G MRM WDM transmitter, CWDM III-V/Si engine, 300G membrane EAM, 224G InP PD), while off-mission 8s (all-optical XNOR gate, distributed fiber parametric amplification, Brillouin gratings) were kept.

## 1. Precision (60 of 500, seed 2026)

| # | Id | Conf | Score | Topic | Title | Verdict |
|---|---|---|---|---|---|---|
| P01 | 10.1364/iprsn.2026.itu2b.3 | APC | 9 | modulator | Heterogeneously Integrated InP MQW Mach-Zehnder Modulators on Silicon Photonics Pl... | keep |
| P02 | 10.1364/cleo_si.2026.sm1f.3 | CLEO | 8 | laser_source | Self-Starting Passively Mode-Locked laser in Nanophotonic Lithium Niobate using a ... | keep |
| P03 | 10.1364/cleo_at.2026.atu2e.5 | CLEO | 8 | laser_source | On-chip narrow-linewidth optical parametric oscillators | keep |
| P04 | 10.1364/cleo_fs.2026.fm4b.4 | CLEO | 8 | platform | Octave-Spanning Supercontinuum Generation in a Wafer-Scale, Low Loss Deuterated Si... | borderline: nonlinear generation; platform loss not stated |
| P05 | 10.1109/siphotonics68911.2026.11520778 | SiPh | 8 | photodetector | Ge-on-Si Photodetector with Double Reflector for High-Speed Data Links | keep |
| P06 | 10.1364/cleo_si.2026.sw3a.5 | CLEO | 8 | laser_source | Integrated Femtosecond Pulse Amplifier for Visible Supercontinuum Generation | borderline: ultrafast amplifier aimed at supercontinuum |
| P07 | 10.1364/iprsn.2026.iw3b.3 | APC | 8 | eic_for_optics | A High-Swing Monolithic Distributed MZM Driver for High-Linearity Optical Transmit... | keep |
| P08 | 10.1109/acp70761.2026.11823161 | ACP | 9 | passive | Ultra-Compact Silicon Reflective Arrayed Waveguide Gratings Enabled by Inverse Design | keep |
| P09 | 10.1364/ofc.2026.m1h.5 | OFC | 8 | passive | Silicon Vector Optical Phased Array with Polarization Multiplexing and Wavelength ... | keep |
| P10 | 10.1364/cleo_at.2026.jtu.211 | CLEO | 9 | passive | Evaluation of Silicon Photonics Wafer-Scale Manufacturing Variability using DBR Fi... | keep |
| P11 | 10.1109/cleo-pr70283.2026.11765477 | CLEO-PR | 8 | laser_source | Ultrafast and Widely-Tunable Hybrid External-Cavity Laser Based on Lead Zirconate ... | keep |
| P12 | 10.1109/acp70761.2026.11823682 | ACP | 8 | modulator | High-Extinction-Ratio Thin-Film Lithium-Niobate Electro-Optic Modulator Enabled by... | keep |
| P13 | 10.1109/siphotonics68911.2026.11520750 | SiPh | 8 | passive | Compact Anisotropic Insensitive O-Band TFLN Waveguide Crossing | keep |
| P14 | 10.1364/cleo_si.2026.sw1a.2 | CLEO | 8 | platform | Low-Loss Crystalline AlN-on-Sapphire Photonic Platform Using a Sputtered AlN Buffe... | keep |
| P15 | 10.1109/siphotonics68911.2026.11520776 | SiPh | 8 | other | Thermally Stabilized Three-Axis Silicon Photonic Interferometric Fiber-Optic Gyros... | borderline: gyroscope sensor system; bias instability is an application metric |
| P16 | 10.1364/eceoc.2026.we4_p20 | ECOC | 8 | passive | Inverse-Designed Silicon Six-Mode Multiplexer for 1.6T/λ Mode-Division Multiplexin... | keep |
| P17 | 10.1364/eceoc.2026.mo5_c4 | ECOC | 8 | switch_ocs | Reconfigurable Optical Routing Using Microring Resonators with Interferometric Arms | keep |
| P18 | 10.1364/eceoc.2026.tu3_a2 | ECOC | 8 | transceiver_link | 24×432-Gbps/λ All-Optical Equalization for DSP-Free Optical Interconnects | keep |
| P19 | 10.1364/ofc.2026.th1g.3 | OFC | 8 | laser_source | Low-power and Short-distance Wireless Optical Interconnection System Based on 1.6 ... | keep |
| P20 | 10.1109/cleo-pr70283.2026.11764491 | CLEO-PR | 8 | laser_source | A High-Power, Low-α-Factor RSOA for Narrow-Linewidth Lasers | keep |
| P21 | 10.1109/acp70761.2026.11823566 | ACP | 8 | laser_source | 4 Channel Directly Modulated DFB Laser Array for 400Gb/s DR4 Optical Communications | keep |
| P22 | 10.1109/acp70761.2026.11823392 | ACP | 8 | laser_source | Heterogeneously Integrated III-V-on-Silicon Directly Modulated DFB Laser on a Stan... | keep |
| P23 | 10.1364/cleo_si.2026.sth2b.4 | CLEO | 8 | switch_ocs | Integrated Focal-Plane Switching Arrays with On-Chip Optical Frequency Combs for S... | borderline: LiDAR beam steering; only switching speed is a component metric |
| P24 | 10.1364/cleo_si.2026.sm4k.7 | CLEO | 8 | photodetector | Heterogeneous Integration of Single and Balanced Photodiodes on Thin-Film Lithium ... | keep |
| P25 | 10.1109/acp70761.2026.11823155 | ACP | 8 | passive | Ultra-Low-Loss Silicon Nitride Tunable Photonic Delay Line with Nanosecond-Scale D... | keep |
| P26 | 10.1109/acp70761.2026.11823714 | ACP | 8 | laser_source | Performance Uniformity Enhancement of III-V/Si 3 N 4 Hybrid Laser Based on Broadba... | keep |
| P27 | 10.1364/eceoc.2026.mo4_p_22 | ECOC | 8 | photodetector | 80 GHz C+L Band Germanium Photodetector via Microheater | keep |
| P28 | 10.1109/ectc51846.2026.00109 | ECTC | 9 | packaging | Development of a High-Efficiency, Wide-Temperature-Range Optical Coupling Structur... | keep |
| P29 | 10.1364/eceoc.2026.we5_b3 | ECOC | 10 | transceiver_link | Industry’s First 12.8T 8×DR8 High-Density Liquid-Cooled 64-Channel Pluggable XPO O... | keep |
| P30 | 10.1364/eceoc.2026.we4_p12 | ECOC | 8 | packaging | High Δ Single-Mode Polymer Waveguides with Athermal Mode-Field Diameter for Co-Pac... | keep |
| P31 | 10.1364/cleo_at.2026.aw3a.6 | CLEO | 9 | passive | Sub-picometer-resolution on-chip spectrometer based on thin-film lithium niobate p... | keep |
| P32 | 10.1364/ofc.2026.th2a.13 | OFC | 9 | laser_source | High-Efficiency Silicon Nitride Microcombs for Co-Packaged Optics | keep |
| P33 | 10.1364/eceoc.2026.mo5_e5 | ECOC | 8 | packaging | Double-Layer Metasurface-based Interface for Dense PIC-to-MCF Polarization-Multipl... | keep |
| P34 | 10.1364/eceoc.2026.mo4_p_55 | ECOC | 8 | passive | Self-Adaptive Silicon Photonic Equalizer for Polarization- Insensitive and Multi-W... | keep |
| P35 | 10.1364/cleo_si.2026.sm3g.1 | CLEO | 9 | laser_source | Thin-Film Lithium-Niobate Electro-Optic Frequency-Comb Source for Optical Arbitrar... | keep |
| P36 | 10.1109/cleo-pr70283.2026.11764704 | CLEO-PR | 8 | passive | An On-Chip 4th-Order FIR Optical Pre-Equalization Filter Enabling Transmitter Band... | keep |
| P37 | 10.1109/siphotonics68911.2026.11520772 | SiPh | 10 | passive | Topology Optimized TE-Pass Polarizer on a Commercial Foundry | keep |
| P38 | 10.1364/cleo_at.2026.atu1d.1 | CLEO | 8 | transceiver_link | Monolithic Silicon Photonics for Scalable 200 G/λ Optical Links and Beyond | keep |
| P39 | 10.1364/cleo_si.2026.sm3a.4 | CLEO | 8 | laser_source | Raman-Induced High-Efficiency Dark Comb in Silicon Nitride Microresonators in the ... | keep |
| P40 | 10.1109/acp70761.2026.11823807 | ACP | 8 | passive | Broadband and Compact Silicon Mode Exchanger Enabling Simultaneous Even- and Odd-M... | keep |
| P41 | 10.1109/acp70761.2026.11823307 | ACP | 8 | photodetector | A High-Speed On-Chip Graphene Bolometer with the Folded Waveguide Structure | keep |
| P42 | 10.1109/acp70761.2026.11823595 | ACP | 8 | laser_source | Overlap-Free High-Speed Wavelength-Swept Laser Based on On-Chip Switching-SOA-Gate... | keep |
| P43 | 10.1364/cleo_fs.2026.fm2a.1 | CLEO | 9 | platform | Scalable Diamond Quantum Microchiplets Fabricated Using Foundry Silicon Hard Masks... | borderline: diamond quantum-emitter cavities, Q 3-4e3; scored 9 |
| P44 | 10.1364/cleo_si.2026.sm2a.2 | CLEO | 8 | laser_source | Net-Gain Brillouin Amplifier and Dynamic Gratings in a Scalable Silicon Nitride Pl... | keep |
| P45 | program:iedm2026:39-4 | IEDM | 9 | transceiver_link | Photonic Interconnect for Scalable Memory in Accelerated Computing | keep |
| P46 | 10.1364/eceoc.2026.mo4_p_37 | ECOC | 8 | transceiver_link | A 4-λ × 32-Gb/s Silicon Micro-Ring-Resonator-Based DWDM Receiver with On-Chip Temp... | keep |
| P47 | 10.1109/cleo-pr70283.2026.11765764 | CLEO-PR | 8 | laser_source | High-Speed 850-nm Oxide-Confined VCSEL with a Power-Bandwidth Product of 315.3 mW·GHz | keep |
| P48 | 10.1109/cleo-pr70283.2026.11764734 | CLEO-PR | 8 | other | All-Optical XNOR Logic Gate Based on Topological Waveguide Arrays | miss: all-optical logic gate (photonic computing), no link or component use |
| P49 | 10.1364/cleo_fs.2026.fm3f.6 | CLEO | 8 | passive | Brillouin Dynamic Gratings in Low-loss Heterogeneous Chalcogenide-Germanosilicate ... | miss: Brillouin dynamic-grating physics in 3-40 cm chalcogenide waveguides |
| P50 | 10.1109/cleo-pr70283.2026.11765647 | CLEO-PR | 8 | laser_source | Silicon-Based Hybrid Integrated Narrow Linewidth Lasers and Optical Frequency Combs | keep |
| P51 | 10.1364/eceoc.2026.mo4_p_64 | ECOC | 8 | modulator | Driverless Net 3.2 Tbps (8×448 Gbps) PAM4 Transmission at 500m Using a Chirped Dif... | keep |
| P52 | 10.1364/eceoc.2026.we4_p89 | ECOC | 8 | switch_ocs | Experimental Assessments of O-band 32x32x8λ Wavelength Cross-connect Switch at 100... | keep |
| P53 | 10.1364/cleo_si.2026.sw2b.1 | CLEO | 9 | modulator | Enhanced acousto-optic modulation through a heterogeneously integrated acoustoelec... | keep |
| P54 | 10.1364/eceoc.2026.th1_c6 | ECOC | 8 | photodetector | Heterogeneous Integration of Low Loss Si3N4 Waveguides and High-Speed Si-Ge Photod... | keep |
| P55 | 10.1364/ofc.2026.w2a.22 | OFC | 8 | other | Experimental demonstration of L-band discrete Raman amplifier using germanium dope... | miss: discrete Raman amplifier in photonic-crystal fiber; not integrated, scored as component under the D1763 fiber-amplifier rule |
| P56 | 10.1364/cleo_at.2026.atu2d.5 | CLEO | 9 | modulator | Energy-Efficient Near-Visible Electro-Optic Tuning in Liquid-Crystal–Integrated Si... | keep |
| P57 | 10.1109/acp70761.2026.11823677 | ACP | 8 | laser_source | A Self-Injection-Locked Laser with Synchronous Electro-Optic Tuning for FMCW Ranging | keep |
| P58 | 10.1364/cleo_at.2026.jtu.59 | CLEO | 8 | packaging | Passive Alignment Platform for Sub-Micron Precision in Packaging Electro-Optic Dev... | keep |
| P59 | 10.1109/siphotonics68911.2026.11520710 | SiPh | 8 | laser_source | DFB Laser Linewidth Improvement Using Integrated Thermal Shunts | keep |
| P60 | 10.1364/eceoc.2026.we4_p21 | ECOC | 8 | modulator | Frequency Response Engineering of EO-Equalized Thin-Film Lithium Niobate Modulator... | keep |

Clear misses: P48, P49, P55. Borderline: P04, P06, P15, P23, P43 (medium-tier subjects that reached 8-9 because the score has no topical-fit term). P13 states a simulated insertion loss next to "measure"; acceptable as a fabricated device.

## 2. Recall

### R1. Eligible but not selected, score 7-8 (40 sampled of 197 with abstract)

| # | Id | Score | Title | Verdict |
|---|---|---|---|---|
| E05 | 10.1364/eceoc.2026.we5_b2 | 8 | 19.1-THz Tunable Wideband TFLN/SiPh Hybrid Integrated 800G CFP2 Transceiver for AIDC Scale-Across Clusters | miss: product-class coherent module, dropped by hash tie-break |
| E15 | 10.1364/eceoc.2026.we1_c2 | 8 | Low-polarization-dependent Membrane InP-based Electro-absorption Modulator on Si Photonics Platform | miss: 256 / 300 Gb/s PAM4 EAM on Si, dropped by hash |
| E28 | 10.1109/ectc51846.2026.00112 | 7 | Integrated Assembly Process For Pluggable Fiber Connector For Co-Packaged Optics | miss: detachable fiber connector for an optical I/O chiplet |
| E07 | 10.1109/ectc51846.2026.00296 | 7 | Laser Assisted Transfer (LAT) of Coupon of III-V Epitaxial Layer on Silicon Photonics devices | probable miss: III-V laser coupon transfer onto SiPh |

The other 36 are correctly below the cut or interchangeable with selected 8s: fiber items capped at 7 (E01, E06, E10, E13, E20, E31, E32, E36, E38, E39, E40), THz / 2 um / visible / mid-IR sources (E02, E14, E18, E26, E27, E34), and lab-scale passives and lasers.

### R2. Scored 4-6 with abstract (40 sampled of 594)

No clear miss. Borderline: L02 10.1364/eceoc.2026.pdp_a_5 (450-GBaud single-wavelength coherent with a TFLN IQ modulator, scored 4 as system-level), L09 10.1364/eceoc.2026.th1_d3 (InP PIC one year in orbit, module reliability, 6), L18 10.1364/eceoc.2026.we4_p110 (monolithic InP coherent LiDAR transceiver PIC, 5), L27 10.1364/sppcom.2026.spw1h.1 (review of own O-band silicon IQ modulators, 220 GBaud, 4). Quantum, computing, metasurface, fiber-laser and RF items in this band are correctly low.

### R3. Strong eligible-unselected papers in core topics (full sweep, score 7-8)

| Id | Score | Topic | Title |
|---|---|---|---|
| 10.1364/ofc.2026.m4b.4 | 8 | transceiver_link | A 224-Gb/s Si-Photonic WDM Transmitter with Code-Based Calibration for Simultaneous OMA Locking and RLM Optimization |
| 10.1364/eceoc.2026.we4_p37 | 8 | transceiver_link | Fully integrated CWDM Optical Engine with III-V/Si DFB Laser Arrays and Silicon Mach-Zehnder Modulators |
| 10.1364/eceoc.2026.we5_b2 | 8 | transceiver_link | 19.1-THz Tunable Wideband TFLN/SiPh Hybrid Integrated 800G CFP2 Transceiver (E05) |
| 10.1109/acp70761.2026.11823375 | 8 | transceiver_link | A 4x128 Gbps 7.8pJ/b Compact Integrated Transmitter with Silicon Slow-Light Modulator |
| 10.1364/eceoc.2026.we5_d1 | 8 | transceiver_link | In-Orbit Demonstration of Dual-ITLA Silicon Photonics Coherent Optical Module Supporting 100/200 Gbps |
| 10.1364/eceoc.2026.mo4_p_12 | 8 | modulator | Monolithically Integrated 2 x 226 Gbps Dual-Wavelength EML with a Passive MZI-based Optical Multiplexer |
| 10.1364/eceoc.2026.we4_p32 | 8 | modulator | A 1.2 Vpp Driver-free Differential Ge Electro-absorption Modulator Enabling 150 Gbps NRZ and 360 Gbps PAM-8 |
| 10.1364/eceoc.2026.we1_c2 | 8 | modulator | Low-polarization-dependent Membrane InP-based EAM on Si Photonics Platform (E15) |
| 10.1364/eceoc.2026.pdp_b_6 | 8 | modulator | 180-GBaud OOK Modulation Using a KNN Crystal-Based Electro-Optic Waveguide Modulator (postdeadline) |
| 10.1364/cleo_at.2026.atu2d.6 | 8 | modulator | High-Speed Operation of Trimmable Adiabatic Microring Modulators |
| 10.1364/cleo_si.2026.sth1e.1 | 8 | modulator | Ultralow Capacitance Silicon Photonic Crystal Cavity Modulators Compatible with Foundry Constraints |
| 10.1109/acp70761.2026.11823269 | 8 | photodetector | A Backside-Illuminated 224-Gb/s InGaAs/InP Photodetector Chip for Short-Reach Optical Interconnects |
| 10.1364/eceoc.2026.th1_c2 | 8 | photodetector | 100-GHz and >0.5-A/W Balanced Photodiodes with Interference-Enhanced Absorption in O- and C-Bands |
| 10.1364/eceoc.2026.we1_c4 | 7 | modulator | Demonstration of 310 Gb/s PAM4 Operation for a Dual-modulator Differential Electro-Absorption Integrated Laser Diode |
| 10.1364/eceoc.2026.th2_e2 | 7 | photodetector | Neural Inverse Design of Electrodes Enables UTC Photodiodes with 220 GHz Bandwidth and 2.7 dBm Output |
| 10.1364/ofc.2026.m3f.3 | 7 | switch_ocs | A 4,096x4,096 Strictly Non-Blocking Optical Circuit Switch Delivering 819.2 Tb/s via Space-and-Wavelength Routing |
| 10.1364/ofc.2026.th3j.2 | 7 | transceiver_link | A Linear MRM-based Coherent Optical Link Architecture with Integrated Closed-loop Carrier Phase Recovery |
| 10.1109/vlsitechnologyandcir65830.2026.11577598 | 7 | transceiver_link | A Monolithic Optical IQ Coherent Receiver in Unmodified Bulk CMOS |
| 10.1109/ectc51846.2026.00112 | 7 | packaging | Integrated Assembly Process For Pluggable Fiber Connector For Co-Packaged Optics (E28) |
| 10.1109/ectc51846.2026.00304 | 7 | packaging | Multi-channel and multi-scale Optical Performance for a Detachable Edge-Coupling Connector with a Glass Coupler |
| 10.1109/ectc51846.2026.00178 | 7 | packaging | V-groove Based Edge Coupling Enabled by Optical Glass Coupler Attach for Co-packaged Optics |
| 10.1109/ectc51846.2026.00311 | 7 | packaging | Optical Multi-Chip Interconnect Bridge (OMIB) Interposer Demonstration for High-density Photonic Interconnects |

Further eligible packaging at 7 worth a look: ectc 00116 (optical-engine integration for CPO), ectc 00296 (E07), eceoc we4_p19 (2,000-hour reliability and reflow), eceoc mo5_e2 (laser-induced forward transfer of PICs), cleo am2d.5 (photonic wire bond to hybrid TFLN, score 8).

### R4. Strong papers scored below 7 (term grep plus core-topic sweep of 263 + 83 hits)

| Id | Score | Title | Why it scored low | Auditor view |
|---|---|---|---|---|
| 10.1364/cleo_si.2026.stu1c.2 | 6 | Error-Free IM-DD Transmission Using a SiN Soliton Crystal and a Si Ring Modulator | no numbers in abstract | comb-fed MRM link, core DWDM topic |
| 10.1109/siphotonics68911.2026.11520740 | 6 | Scalable Error-Free Transmission with Si Ring Modulators Driven by SiN Perfect Soliton Crystal | no numbers | same group, 8 channels; take one of the pair |
| 10.1364/eceoc.2026.we3_e1 | 6 | 2.4 Tb/s OCS-based Intra-to-Inter Datacentre IM/DD Links ... Sub-pJ/bit Membrane DML Arrays | not dedicated (institution unknown) | own membrane DML arrays likely; rule (4) cannot fire without institutions |
| 10.1109/ectc51846.2026.00337 | 6 | ... Inter-Channel Crosstalk in High-Density Optical Interconnects toward Massively Parallel CPO | read as design method | 112G PAM4 measured on 30-um-pitch polymer waveguides |
| 10.1109/ectc51846.2026.00384 | 6 | Assembly Process Development for 88x52mm Fan-Out Interposer ... Photonic Optical Engine Chiplets | adjacent (electrical CPO packaging) | CPO package assembly; ECTC is in scope for the owner |
| 10.1364/cleo_si.2026.sw2e.7 | 6 | Novel 3D-Printed Interfaces for Fiber-to-Chip Integration | no numbers | fiber attach, high tier by the prompt |
| 10.1364/cleo_si.2026.sw2e.8 | 6 | Demonstration of Benchmarking Evaluation of Polymer Optical Waveguides for Co-Packaged Optics | no numbers | CPO waveguide benchmark |
| 10.1364/ofc.2026.w3j.1 | 1 | Real-Time S+C+L-Band 134-Tb/s DCI Bidi Transmission ... Enabled by SiPh Transceiver | system_level | sibling of selected w1e.3 (scored 9); inconsistent |
| 10.1364/eceoc.2026.we4_p77 | 1 | Experimental Demonstration of Fabric Resilience Using a 4x4 Dual-Microring Optical Switch | system_level | own microring OCS; borderline |
| 10.1364/ofc.2026.m2b.1 | 0 | 200G LPO: Design Challenges and Latest Test Data | review | industry test data for linear-drive optics (abstract says review; title promises test data) |
| 10.1364/ofc.2026.m4b.1 | 0 | Integrated Optical I/O Chiplets for Bandwidth Scaling in AI Infrastructure | review | optical I/O chiplet device results; record says full text not available (video only) |
| 10.1364/ofc.2026.tu2d.2 | 0 | 3D Hybrid Bonded EIC-PIC Integration and Packaging Technologies | review | names a first 3D hybrid-bonded EPIC |
| 10.1109/ectc51846.2026.00177 | 0 | Photonic Fabric Chiplets for Co-Packaged Optics in AI Data Centers | review | CPO chiplet architecture from an industrial author |
| 10.1364/ofc.2026.th3b.1 | 2 | Field Operation Data Analysis of Optical Interconnects in AI Computing Networks | no own hardware | field failure data; fits the talk / findings route rather than component rows |

## 3. Balance

| Conference | Scored | 8+ | Selected | In atlas | Auditor view |
|---|---|---|---|---|---|
| CLEO | 1,572 | 197 | 171 (34 %) | 1 | over-represented for this purpose: CLEO S&I 80, A&T 76, Fundamental Science 15. Keyword tallies over the whole selection (overlapping): quantum / single-photon 47 (CLEO 24), Brillouin / optomechanics / acoustic 17 (CLEO 13), nonlinear generation 21 (CLEO 15) |
| ECOC | 671 | 120 | 106 | 2 | about right; 14 dropped 8s include several core interconnect papers (R3) |
| OFC | 646 | 35 | 36 | 145 | not under-represented in count (181 total). Its loss is qualitative: invited industry talks scored 0 (review) and real-time SiPh transceiver systems scored 1 (system_level) |
| ACP | 650 | 78 | 64 | 0 | about right; 107 title-only records need 8 |
| CLEO-PR | 507 | 45 | 41 | 0 | about right |
| Silicon Photonics | 74 | 31 | 29 | 0 | good yield |
| ECTC | 54 | 17 | 17 | 11 | under-represented: 9 eligible packaging papers at 7 left out (R3), packaging is a named topic of the request |
| APC, IEDM, ISSCC, VLSI | 189 / 30 / 19 / 17 | 13 / 8 / 7 / 7 | 12 / 8 / 8 / 8 | 0 / 0 / 1 / 1 | fine |

Topic "Other" (25 selected) is mostly off-mission for this atlas: 6 fiber amplifiers (4-core EDFA, two distributed two-pump fiber parametric amplification experiments in SSMF scored 9 and 8, PCF Raman amplifier, C-band fiber parametric pre-amplifier, BiEr amplifier), 8 quantum items (photon triplets, two quantum memories, heralded source, SiC cavity QED, diamond-defect control, CV-QKD chip, mm-wave-optical transducer), 3 photonic-computing items (two activation functions, XNOR gate), 2 sensors (composite-cure temperature sensor, gyroscope), 2 optical phased arrays (belong in switch_ocs / passive), 2 nonlinear items, 2 other. Only the OPAs, the CV-QKD chip (microring IQ modulator, >16 GHz homodyne) and the Si optical-electrical-optical converters carry interconnect-relevant component data.

Link-circuit floor: 25 reserved, 17 eligible, all taken, including two at 7 with no optics stated (VLSI 3-nm PAM-4 retimer `10.1109/vlsitechnologyandcir65830.2026.11577350`; ISSCC 5-nm coherent-lite transceiver `10.1109/isscc49663.2026.11409176`) and a 28-nm optically programmed SRAM receiver array for optical wireless transfer at 8.

## 4. Rule problems and fixes

| # | Problem | Evidence | Fix |
|---|---|---|---|
| 1 | Score saturates at 8 for any measured, dedicated paper with numbers and conditions; relevance tier never enters the rank. The cut falls inside score 8 and is decided by the uid hash | 423 at 8; 410 share key (0,0,1,1); 350 taken, 60 dropped by hash; 13 dropped are core interconnect (R3), while P48 / P49 / distributed fiber amplification are kept | Add a scorer field `fit` 0-3 (3 interconnect / CPO / 100G+ lane / packaging, 2 other integrated components, 1 medium tier, 0 adjacent) and rank by (score, fit, ...) before the hash; or cheaper: rank score ties by a fixed topic priority (transceiver_link, packaging, modulator, photodetector, laser_source, switch_ocs, eic_for_optics, passive, platform, other) |
| 2 | Institutions are empty for 100 % of CLEO (1,572), ECOC (671), OFC (646) and APC (189) records, so `industrial` (+1 and the second tie-break) and consistency rule (4) "own hardware by institution" cannot fire there | industrial flags among score-8 papers: CLEO 0 / 153, ECOC 0 / 93, OFC 1 / 24 vs ACP, SiPh, IEDM with affiliations; ECOC we3_e1 (membrane DML arrays) 6, OFC w3j.1 (SiPh transceiver) 1 | Backfill affiliations for Optica venues (Optica / Crossref metadata) and rescore industrial and system_level for rows at 4-8; until then drop `industrial` from `_rank_key` so venues compete on equal terms |
| 3 | Review / invited penalty (-4) zeroes the industry talks that carry most public CPO, LPO, optical I/O and reliability data | OFC m2b.1, m4b.1, tu2d.2, th3b.1, w3j.5; ECTC 00177; ECOC we3_c2 all at 0-2 | Keep them out of the 500 but route them to a separate list for the talk-ingest workflow (findings, field data, roadmap figures); or reduce the penalty to -2 when an industrial or institute author reports own measured hardware |
| 4 | Fiber-amplifier ruling (D1763) scores transmission-band fiber amplifiers as components with no cap, above the 7 cap on other fiber items | 6 fiber amplifiers selected, two of them distributed parametric amplification in installed-type SSMF (9 and 8) | Cap every fiber amplifier at 7 like fiber designs, and treat distributed amplification in transmission fiber as system_level |
| 5 | Packaging under-filled relative to the request; floor of 25 is below supply and 7s in packaging lose to random 8s elsewhere | packaging 48 eligible, 33 selected (6.6 %); ECTC detachable connector / glass coupler / OMIB at 7 left out | Raise the packaging floor to all eligible packaging at 7+ (48), or 45 |
| 6 | Link-circuit floor larger than supply pulls in electrical-only circuits | 17 / 17 taken, two "optics not stated" at 7 | Floor only rows with `dedicated` = 1 (measured with optics), and set the floor to what that supply is |
| 7 | `numbers` +2 punishes 35-word conference abstracts that name a clear device or link without figures | stu1c.2, 11520740, sw2e.7, sw2e.8 at 6 | Allow +1 for numbers when the title states a hardware metric (as already done for title-only records), or let `fit` 3 rows enter at 6 |

Minor: the senior-author limit removed one score-9 paper (`10.1364/cleo_at.2026.jtu.33`, foundry PDK topology optimization) while random 8s entered; apply the per-author limit only inside the tie band, not above it. Some OFC invited records say full text is not available (video only), so check fetchability before adding them anywhere.
