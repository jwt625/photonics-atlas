# Conference selection 2022 (DevLog-043)

Written by `scripts/conf_prefilter.py select --year 2022 --top 500` from the scored batches (git-ignored `cache/literature/conf_scoring/2022/`). Rule: score 7+ eligible (8+ for records without an abstract, 6+ for core interconnect and packaging records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated conditions, stated numbers; floors of 45 packaging and 25 link-circuit papers measured with optics, up to the eligible supply; at most 30 % per topic; 4 per last author per topic below score 9. Papers already in the atlas are not candidates (counted below). Rerunning overwrites this file.

Selected 500 of 5305 scored records; lowest selected score 7.

| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |
|---|---|---|---|---|---|
| CLEO | 1893 | 188 | 258 | 201 | 5 |
| OFC | 525 | 82 | 118 | 96 | 5 |
| IPC | 292 | 41 | 65 | 54 | 1 |
| ACP | 560 | 42 | 65 | 48 | 0 |
| CLEO-PR | 817 | 26 | 46 | 31 | 0 |
| ECOC | 453 | 30 | 30 | 30 | 3 |
| Advanced Photonics Congress | 693 | 22 | 46 | 27 | 0 |
| ECTC | 21 | 3 | 7 | 6 | 1 |
| IEDM | 16 | 3 | 3 | 3 | 0 |
| VLSI Symposia | 15 | 3 | 4 | 3 | 3 |
| ISSCC | 20 | 1 | 1 | 1 | 0 |
| Total | 5305 | 441 | 643 | 500 | 18 |

| Topic | Eligible | Selected |
|---|---|---|
| Lasers and sources | 174 | 127 |
| Passive components | 131 | 115 |
| Modulators | 81 | 77 |
| Photodetectors | 35 | 32 |
| Transceivers and links | 34 | 32 |
| Other | 93 | 29 |
| Platforms and materials | 31 | 28 |
| Packaging | 25 | 25 |
| Switches | 29 | 25 |
| Circuits for optical links | 10 | 10 |

## Selected papers

| # | Conference | Score | Topic | Title | Id |
|---|---|---|---|---|---|
| 1 | OFC | 10 | Passive components | First Demonstration of Crosstalk-Free (< -38.5 dB) 32-ch DWDM Demultiplexer on Standard Si PIC Platform | 10.1364/ofc.2022.th4c.2 |
| 2 | VLSI Symposia | 10 | Transceivers and links | 5.12 Tbps Co-Packaged FPGA and Silicon Photonics Interconnect I/O | 10.1109/vlsitechnologyandcir46769.2022.9830221 |
| 3 | OFC | 9 | Switches | Digitally Controlled Silicon Nitride Optical Switch | 10.1364/ofc.2022.w4b.5 |
| 4 | OFC | 9 | Transceivers and links | 288 Gb/s 850 nm VCSEL-based Interconnect over 100 m MMF based on Feature-enhanced Recurrent Neural Network | 10.1364/ofc.2022.m4h.2 |
| 5 | CLEO | 9 | Lasers and sources | Flat Band Quantum Dot High Order Mode Locked Laser for Tbit/s Transmission | 10.1364/cleo_at.2022.jw3b.18 |
| 6 | OFC | 9 | Transceivers and links | High Electrical Spectral Efficiency Silicon Photonic Receiver with Carrier-Assisted Differential Detection | 10.1364/ofc.2022.th4b.6 |
| 7 | OFC | 9 | Transceivers and links | Silicon Photonics 630-Gb/s Complementary Polarization-Diversity Coherent Receiver with 9-Mrad/s Polarization Tracking Speed for Self-Coherent Homodyne Detection | 10.1364/ofc.2022.th4b.7 |
| 8 | OFC | 9 | Packaging | Coupling NANF to Silicon Photonics circuits | 10.1364/ofc.2022.w4e.2 |
| 9 | CLEO | 9 | Transceivers and links | Integrated Kerr Comb Link with Multi-Channel DWDM Silicon Photonic Receiver | 10.1364/cleo_si.2022.stu5g.3 |
| 10 | OFC | 9 | Photodetectors | 106-Gb/s Waveguide AlInAs/GaInAs Avalanche Photodiode with Butt-joint Coupling Structure | 10.1364/ofc.2022.w3d.2 |
| 11 | OFC | 9 | Modulators | Thin-Film Lithium Niobate DP-IQ Modulator for Driverless 130 Gbaud 64 QAM Transmission | 10.1364/ofc.2022.th1j.2 |
| 12 | CLEO | 9 | Transceivers and links | Concurrent Error-Free Modulation of Adjacent Kerr Comb Lines on a Silicon Chip | 10.1364/cleo_si.2022.sm5g.2 |
| 13 | CLEO | 9 | Transceivers and links | Demonstration of a Heterogeneous III-V/Si DWDM Transmitter based on (De-) Interleaved Frequency Comb | 10.1364/cleo_si.2022.sf4g.6 |
| 14 | ECOC | 9 | Lasers and sources | Superior Lowest TDECQ (3.3 dB at 106 Gb/s, 4.4 dB at 112 Gb/s) Under PAM-4 Operation at Up to 85°C with High Extinction Ratio (4 dB) in 1.3-µm Uncooled Directly Modulated InGaAlAs MQW-BH Lasers | ecoc-toc:2022:p0266 |
| 15 | OFC | 9 | Modulators | Ultra-compact silicon modulator with 110 GHz bandwidth | 10.1364/ofc.2022.th4c.5 |
| 16 | ECOC | 9 | Photodetectors | >500 GHz Bandwidth Graphene Photodetector Enabling Highest-Capacity Plasmonic-to-Plasmonic Links | ecoc-toc:2022:p0473 |
| 17 | CLEO | 9 | Switches | O-Band Microring Resonator Based Switch-and-Select Silicon Photonic Switch Fabric | 10.1364/cleo_si.2022.sf4m.7 |
| 18 | ECTC | 9 | Switches | Lossless High-speed Silicon Photonic MZI switch with a Micro-Transfer-Printed III-V amplifier | 10.1109/ectc51906.2022.00077 |
| 19 | OFC | 9 | Circuits for optical links | A 10-Gb/s, -32.6dBm Receiver with 3.5Gbps APD for XGPON/XGSPON Mass Production | 10.1364/ofc.2022.w2a.3 |
| 20 | IPC | 9 | Passive components | Low Crosstalk InP-Based Arrayed Waveguide Grating PIC | 10.1109/ipc53466.2022.9975503 |
| 21 | CLEO-PR | 9 | Lasers and sources | 256-Gbit/s PAM-4 directly modulated membrane lasers on SiC substrate | 10.1364/cleopr.2022.cmp11b_01 |
| 22 | CLEO | 9 | Modulators | High-Density 100 GHz-Class Mach-Zehnder Modulators integrated in a InP Generic Foundry Platform | 10.1364/cleo_si.2022.sf4m.6 |
| 23 | ECTC | 9 | Packaging | Demonstration of Fan-out Silicon Photonics Module for Next Generation Co-Packaged Optics (CPO) Application | 10.1109/ectc51906.2022.00071 |
| 24 | OFC | 9 | Lasers and sources | Highly Reliable 106 Gb/s PAM-4 850 nm Multi-Mode VCSEL for 800G Ethernet Applications | 10.1364/ofc.2022.tu2d.5 |
| 25 | IPC | 9 | Modulators | A High-Speed EML on Sub-mount for 200G PAM4 | 10.1109/ipc53466.2022.9975611 |
| 26 | CLEO | 9 | Passive components | Fast-Tuning Adiabatic Microrings for CROW Filters and Athermal WDM Receivers in a 45 nm SOI CMOS Process | 10.1364/cleo_si.2022.sf4m.2 |
| 27 | OFC | 9 | Transceivers and links | Integrated optical transmitter with micro-transfer-printed widely tunable III-V-on-Si laser | 10.1364/ofc.2022.tu2d.2 |
| 28 | CLEO | 9 | Lasers and sources | Photonic integrated erbium-doped silicon nitride amplifiers with intense net gain | 10.1364/cleo_si.2022.sm4g.4 |
| 29 | IPC | 9 | Lasers and sources | Extending on-chip silicon Raman lasers to 2.2 μm | 10.1109/ipc53466.2022.9975519 |
| 30 | IPC | 9 | Photodetectors | Bias-Free Operation of Type-II GaInAsSb/InP High Speed Uni-Traveling Carrier Photodiodes | 10.1109/ipc53466.2022.9975445 |
| 31 | CLEO | 9 | Lasers and sources | Soliton microcombs in ytterbium-doped lithium-niobate microrings | 10.1364/cleo_at.2022.jth3b.49 |
| 32 | OFC | 9 | Platforms and materials | Ultralow-loss Silicon Nitride Waveguides for Parametric Amplification | 10.1364/ofc.2022.w4j.3 |
| 33 | CLEO | 9 | Passive components | 100 Gb/s NRZ OOK signal regeneration on a silicon chip | 10.1364/cleo_si.2022.sm5g.4 |
| 34 | OFC | 9 | Passive components | Silica-PLC based mode-dependent-loss equalizer for two LP mode transmission | 10.1364/ofc.2022.m4j.4 |
| 35 | CLEO | 9 | Lasers and sources | Ultra-low frequency noise spiral-cavity hybrid-integrated laser | 10.1364/cleo_si.2022.sth4k.1 |
| 36 | CLEO | 9 | Switches | Nonvolatile electrically controllable broadband switches based on phase-change material GST | 10.1364/cleo_si.2022.sf2n.1 |
| 37 | ACP | 9 | Photodetectors | 150 GHz Bandwidth Modified Uni-traveling-carrier Photodiodes with 2.45 dBm Saturation Output Power | 10.1109/acp55869.2022.10088569 |
| 38 | CLEO | 9 | Lasers and sources | Monolithic InP extended cavity mode-locked laser with a record low 670 MHz repetition rate | 10.1364/cleo_si.2022.sth4k.4 |
| 39 | IEDM | 9 | Passive components | Record-low Loss Non-volatile Mid-infrared PCM Optical Phase Shifter based on Ge2 Sb2 Te3 S2 | 10.1109/iedm45625.2022.10019420 |
| 40 | CLEO | 9 | Modulators | 40 GHz and 1.1-V Vπ InP-Based n-i-n EO Modulator | 10.1364/cleo_si.2022.sm3n.6 |
| 41 | CLEO | 9 | Photodetectors | Heterogeneous integration of AlGaAs/GaAs photodiodes on tantala waveguides for visible-light applications | 10.1364/cleo_si.2022.stu5g.5 |
| 42 | CLEO | 9 | Switches | Ultra-low energy programmable non-volatile silicon photonics based on graphene heaters | 10.1364/cleo_si.2022.sm3p.1 |
| 43 | CLEO | 9 | Lasers and sources | Low-threshold Plasmonic Nanolasers at Optical Communication Wavelengths | 10.1364/cleo_si.2022.stu4e.5 |
| 44 | CLEO | 9 | Lasers and sources | 1.3 µm High Speed Heterogeneous Quantum-Dot Lasers on Si | 10.1364/cleo_si.2022.sm2p.1 |
| 45 | CLEO | 9 | Passive components | MOS Capacitor Driven Silicon Microring Resonator with Large Wavelength Tunability | 10.1364/cleo_si.2022.sth4g.2 |
| 46 | CLEO | 9 | Modulators | High-modulation-efficiency graphene-silicon slot-waveguide micro-ring modulator | 10.1364/cleo_at.2022.jth6b.8 |
| 47 | CLEO | 9 | Other | An optical parametric Bragg amplifier on a CMOS-chip | 10.1364/cleo_qels.2022.fth1a.6 |
| 48 | Advanced Photonics Congress | 9 | Passive components | Realization of a micro-cavity via the integration of Silicon Nitride and Lithium Niobate using micro transfer printing | 10.1364/iprsn.2022.im3b.6 |
| 49 | CLEO | 9 | Passive components | Silicon-on-Insulator Couplers for SDM Transmission | 10.1364/cleo_at.2022.jw3b.178 |
| 50 | CLEO | 9 | Lasers and sources | Distributed Bragg Reflector Lasers at 689.45 nm for Sr Spectroscopy | 10.1364/cleo_at.2022.am2d.2 |
| 51 | OFC | 9 | Other | 3D printed and spiral lithographically patterned Erbium-doped polymer micro-waveguide amplifiers | 10.1364/ofc.2022.w3j.6 |
| 52 | OFC | 9 | Lasers and sources | Semiconductor laser stabilized by a photonic integrated 4 meter coil-waveguide resonator | 10.1364/ofc.2022.tu3d.2 |
| 53 | CLEO | 9 | Lasers and sources | Monolithically Integrated Extended Cavity Diode Laser emitting at 778 nm | 10.1364/cleo_at.2022.aw4m.5 |
| 54 | ACP | 9 | Lasers and sources | Heteroepitaxial Integration of III-V Quantum Dot Lasers and Silicon Waveguides on SOI Substrate for Silicon Photonics | 10.1109/acp55869.2022.10088956 |
| 55 | OFC | 9 | Lasers and sources | A hybrid-integrated external cavity laser with ultra-wide wavelength tuning range and high side-mode suppression | 10.1364/ofc.2022.tu3d.4 |
| 56 | CLEO | 9 | Lasers and sources | Virtually Noiseless Phase Sensitive Amplifier using χ2 in AlGaAs with 30 dB Gain | 10.1364/cleo_si.2022.sm5k.7 |
| 57 | CLEO-PR | 9 | Passive components | Low-loss adiabatic silicon chip-to-fibre couplers in the mid-infrared and applications to nonlinear optics | 10.1364/cleopr.2022.cfa12e_04 |
| 58 | CLEO | 9 | Lasers and sources | Electrically Pumped Silicon Waveguide Optical Amplifier at Communication Wavelengths by Deep Cooling | 10.1364/cleo_si.2022.sm2p.6 |
| 59 | CLEO | 9 | Lasers and sources | 56 dB Parametric Gain in AlGaAs-on-insulator Nanowaveguides | 10.1364/cleo_si.2022.sm4o.6 |
| 60 | IPC | 9 | Lasers and sources | 940 nm VCSEL arrays for optical wireless | 10.1109/ipc53466.2022.9975628 |
| 61 | CLEO-PR | 9 | Passive components | High-Efficiency Overlay Grating Fiber-Chip Couplers for Aluminum Nitride-on-Sapphire Waveguide Platform | 10.1364/cleopr.2022.ctua11c_05 |
| 62 | CLEO | 9 | Modulators | Large >0.2dB/µm Modulation Depth Double-Layer Graphene Electro-Absorption Modulator on Slot waveguide | 10.1364/cleo_si.2022.sf4k.4 |
| 63 | CLEO-PR | 9 | Passive components | Cascaded multi-stage directional coupler on silicon-on-insulator | 10.1364/cleopr.2022.cwp10b_02 |
| 64 | IPC | 9 | Modulators | 30 Gb/s NRZ Transmission with Lumped-Element Silicon Photonic Mach-Zehnder Modulator | 10.1109/ipc53466.2022.9975756 |
| 65 | CLEO | 9 | Passive components | Sub-decibel Efficiency, Bi-Layer, O-band Fiber-to-Chip Grating Coupler Demonstrated in a 45 nm CMOS Foundry Platform | 10.1364/cleo_si.2022.stu5g.4 |
| 66 | CLEO-PR | 9 | Platforms and materials | High Quality Factor Deuterated Silicon-Rich Nitride Micro-Ring Resonators | 10.1364/cleopr.2022.cthp12d_05 |
| 67 | CLEO | 9 | Passive components | Monolithically Integrated High-Order Vernier Filters and Tuning Circuits for Electronic-Photonic Quantum System-on-Chip | 10.1364/cleo_si.2022.sth4h.4 |
| 68 | OFC | 9 | Passive components | Optical Binary Switched Delay Line based on Low Loss Multimode Waveguide | 10.1364/ofc.2022.th1d.2 |
| 69 | ACP | 9 | Lasers and sources | Demonstration of Single-mode Surface-emitting Laser with High-order Mode | 10.1109/acp55869.2022.10088477 |
| 70 | CLEO | 9 | Modulators | Integrated All-Optical Controlled Amplitude Modulator Using Laser Delivered Signals | 10.1364/cleo_at.2022.jth3a.48 |
| 71 | IPC | 9 | Lasers and sources | Highly linear FMCW signal using an InP integrated tunable laser | 10.1109/ipc53466.2022.9975484 |
| 72 | CLEO | 9 | Modulators | Silicon Microring Modulator for High SFDR Analog Links in Monolithic 45nm CMOS | 10.1364/cleo_si.2022.sf4l.1 |
| 73 | IPC | 9 | Modulators | Saturable absorption of a double layer graphene modulator on a slot waveguide | 10.1109/ipc53466.2022.9975477 |
| 74 | CLEO | 9 | Passive components | Polarization-Insensitive One-Dimensional Grating Coupler Demonstrated in a CMOS-Photonics Foundry Platform | 10.1364/cleo_at.2022.jth3a.46 |
| 75 | IPC | 9 | Photodetectors | InGaAs/InP single photon avalanche diodes for quantum communication and sensing | 10.1109/ipc53466.2022.9975693 |
| 76 | IPC | 9 | Photodetectors | High-Speed Waveguide Integrated Avalanche Photodiode for InP-PICs | 10.1109/ipc53466.2022.9975496 |
| 77 | OFC | 9 | Lasers and sources | Sub-10 kHz Intrinsic Linewidth Extended Cavity DBR laser on InP Generic Foundry Platform | 10.1364/ofc.2022.tu3d.7 |
| 78 | ACP | 9 | Lasers and sources | High-speed Tunable Hybrid external-cavity laser with Photonic Wire Bonds | 10.1109/acp55869.2022.10088509 |
| 79 | CLEO | 9 | Modulators | Compact Piezoelectric Photonic Crystal Modulator in a Visible-NIR 200 mm CMOS Architecture | 10.1364/cleo_si.2022.stu5g.1 |
| 80 | OFC | 8 | Lasers and sources | Nano-iTLA based on Multi-Channel Interference Widely Tunable Laser | 10.1364/ofc.2022.tu3d.6 |
| 81 | OFC | 8 | Lasers and sources | Reach Extension for 100 Gb/s PAM-4 IM/DD Transmission by Chirp Managed Laser | 10.1364/ofc.2022.m4h.3 |
| 82 | CLEO | 8 | Transceivers and links | A Novel 16-Channel WDM Silicon Photonics Transceiver with Interleavers for Simplified Ring Modulator/Filter Implementation | 10.1364/cleo_si.2022.sth4k.3 |
| 83 | ACP | 8 | Transceivers and links | Up to 170Gbaud Optical Interconnects with Integrated CMOS-Silicon Photonics Transmitter | 10.1109/acp55869.2022.10088674 |
| 84 | IPC | 8 | Photodetectors | High-Speed Avalanche Photodiodes with Composite Charge Layer and Flip-Chip Bonding Package for 106 Gbit/sec Transmission | 10.1109/ipc53466.2022.9975644 |
| 85 | OFC | 8 | Modulators | 384-Gb/s/lane PAM8 Operation Using 76-GHz Bandwidth EA-DFB Laser at 50ºC with 1.0-Vpp Swing over 2-km Transmission | 10.1364/ofc.2022.th4c.4 |
| 86 | CLEO | 8 | Lasers and sources | Microresonator Frequency Comb-Based Transmission of Intensity Modulated Direct Detection Data | 10.1364/cleo_si.2022.sm3j.5 |
| 87 | OFC | 8 | Transceivers and links | Ultra Compact Athermal 400G-FR4 Silicon Photonics Receiver with Polarization Diversity | 10.1364/ofc.2022.m2d.6 |
| 88 | ECOC | 8 | Modulators | A Low Chirp Electroabsorption Modulated Laser Suitable for 200Gb/s PAM4 CWDM Transmission Over 2km | ecoc-toc:2022:p0273 |
| 89 | OFC | 8 | Circuits for optical links | A 106 Gb/s 2.5 Vppd Linear Microring Modulator Driver with Integrated Photocurrent Sensor in 28nm CMOS | 10.1364/ofc.2022.m2d.1 |
| 90 | ECOC | 8 | Photodetectors | 136-Gbit/s Optical QAM-OFDM Receiver with MZI DeMux Waveguide Ge Photodiode for O- band SMF Link | ecoc-toc:2022:p0922 |
| 91 | CLEO | 8 | Modulators | High-performance Dual-Polarization IQ Modulator Based on Hybrid Silicon and Lithium Niobate Platform | 10.1364/cleo_si.2022.sf1c.4 |
| 92 | OFC | 8 | Lasers and sources | Nanosecond-scale Hitless λ-switching of SOA-integrated Electro-optically Tunable RTF Laser with +/-2.5-GHz Dynamic Frequency Accuracy | 10.1364/ofc.2022.tu3d.5 |
| 93 | OFC | 8 | Switches | Scalable and Fast Optical Circuit Switch Exploiting Colorless Coherent Detection | 10.1364/ofc.2022.m1i.3 |
| 94 | OFC | 8 | Transceivers and links | MicroLED Array-based Optical Links Using Imaging Fiber for Chip-to-chip Communications | 10.1364/ofc.2022.w1e.1 |
| 95 | OFC | 8 | Switches | Broadband, Low-Crosstalk and Power-Efficient 32×32 Optical Switch on a Dual-Layer Si3N4-on-SOI Platform | 10.1364/ofc.2022.w4b.4 |
| 96 | ACP | 8 | Passive components | Single-Carrier 400-Gb/s DP-16QAM Self-Homodyne Coherent Transmission Using an Integrated Thin-Film Lithium Niobate Polarization Controller | 10.1109/acp55869.2022.10088501 |
| 97 | ECTC | 8 | Packaging | 90-degree bent core polymer optical waveguide coupler for low loss lens-less light coupling between laser / photodetector and fiber | 10.1109/ectc51906.2022.00076 |
| 98 | OFC | 8 | Modulators | Over-67-GHz-bandwidth Membrane InGaAlAs EADFB Laser on Si Platform | 10.1364/ofc.2022.m3d.2 |
| 99 | CLEO | 8 | Transceivers and links | Microcomb based silicon photonics data link with 100Gbps/Lane PAM4 transmission | 10.1364/cleo_si.2022.sm5g.3 |
| 100 | ECOC | 8 | Lasers and sources | 200 Gb/s Unamplified IM/DD Transmission Over 20-Km SMF with an O-band Low-Chirp Directly Modulated Laser | ecoc-toc:2022:p1272 |
| 101 | ECOC | 8 | Circuits for optical links | Over 2-Tb/s Net Bitrate Single-carrier Transmission Based on >130-GHz-Bandwidth InP-DHBT Baseband Amplifier Module | ecoc-toc:2022:p0481 |
| 102 | OFC | 8 | Modulators | Uncooled 100 GBd O-Band EML for Datacom Transmitter Arrays | 10.1364/ofc.2022.m3d.4 |
| 103 | OFC | 8 | Modulators | Net 1 Tbps/λ Transmission Over 80 km of SSMF Using a Single Segment SiP IQM With All-Electronic Equalization | 10.1364/ofc.2022.th4a.5 |
| 104 | OFC | 8 | Modulators | CMOS-level-voltage Substrate-removed Thin-film Lithium Niobate Modulator | 10.1364/ofc.2022.th1j.3 |
| 105 | OFC | 8 | Modulators | Demonstration of 120-GBaud 16-QAM Driver-less Coherent Transmitter with 80-km SSMF Transmission | 10.1364/ofc.2022.m3h.3 |
| 106 | ACP | 8 | Transceivers and links | A 128 Gbit/s 3D-Integrated Silicon Photonics Receiver with 1.5 pJ/bit Power Consumption | 10.1109/acp55869.2022.10088619 |
| 107 | VLSI Symposia | 8 | Circuits for optical links | A 25.78125Gbps Bi-directional Transceiver with Framed-Pulsewidth Modulation (FPWM) for Extended Reach Optical Links in 28nm CMOS | 10.1109/vlsitechnologyandcir46769.2022.9830361 |
| 108 | OFC | 8 | Transceivers and links | Temperature Tolerant On-Chip WDM Silicon Photonic Transmitter and AWGR-based Routing Interconnects | 10.1364/ofc.2022.w4h.2 |
| 109 | CLEO | 8 | Transceivers and links | Inverse-designed multi-wavelength, multi-mode optical interconnects using soliton microcombs | 10.1364/cleo_si.2022.sth4f.2 |
| 110 | IPC | 8 | Packaging | Low-loss, Single-shot Fiber-Array to Chip Attach Using Laser Fusion Splicing | 10.1109/ipc53466.2022.9975465 |
| 111 | OFC | 8 | Modulators | Highly Reliable Organic Polymer Optical Modulators | 10.1364/ofc.2022.th1j.4 |
| 112 | ECOC | 8 | Photodetectors | 200Gb/s Per Lane Ge/Si Waveguide Avalanche Photodiode | ecoc-toc:2022:p0382 |
| 113 | IPC | 8 | Lasers and sources | DFB Laser Array Based on Four Phase-Shifted Sampled Bragg Gratings | 10.1109/ipc53466.2022.9975710 |
| 114 | CLEO | 8 | Photodetectors | High-gain photoreceiver module integrated with QD-SOA for high-baud-rate optical communication | 10.1364/cleo_si.2022.sf3g.7 |
| 115 | Advanced Photonics Congress | 8 | Circuits for optical links | 128 GSa/s SiGe Analog Multiplexer Enabling PDM-DSCM-PCS-256QAM Transmission over 80 km SSMF | 10.1364/sppcom.2022.spth1i.6 |
| 116 | IPC | 8 | Modulators | EDFA-Free Net 500 Gbps Transmission over 2 km Using a Thin-Film Lithium Niobate IQM | 10.1109/ipc53466.2022.9975772 |
| 117 | ECOC | 8 | Modulators | Net 556.8 Gbps/pol Coherent Transmission Enabled by a Two-Segment All-Silicon Modulator | ecoc-toc:2022:p1402 |
| 118 | OFC | 8 | Modulators | Up to 360 Gb/s Optical Interconnects with Ultra-high Bandwidth Thin Film Lithium Niobate Modulator | 10.1364/ofc.2022.m4h.5 |
| 119 | CLEO-PR | 8 | Modulators | 110 Gbaud PAM-4 Silicon Microring Modulator operating in the C-band | 10.1364/cleopr.2022.cwp12a_01 |
| 120 | ACP | 8 | Packaging | PCB Lamination Process Compatible Low-loss Single-mode Polymer Waveguides | 10.1109/acp55869.2022.10088852 |
| 121 | OFC | 8 | Switches | Low-Loss Wafer-Bonded Silicon Photonic MEMS Switches | 10.1364/ofc.2022.m2d.8 |
| 122 | OFC | 8 | Transceivers and links | Up to 600 Gbit/s data transmission over 100 m of single multi-mode fiber using 4×λ 850-940 nm VCSELs | 10.1364/ofc.2022.tu2d.3 |
| 123 | OFC | 8 | Lasers and sources | High-temperature error-free operation in a heterogeneous silicon quantum dot comb laser | 10.1364/ofc.2022.tu2e.2 |
| 124 | ECOC | 8 | Transceivers and links | 800G DR8 Transceiver Based on Thin-Film Lithium Niobate Photonic Integrated Circuits | ecoc-toc:2022:p0409 |
| 125 | OFC | 8 | Transceivers and links | Highly power-efficient (2 pJ/bit), 128Gbps 16QAM signal generation of coherent optical DAC transmitter using 28-nm CMOS driver and all-silicon segmented modulator | 10.1364/ofc.2022.m1d.4 |
| 126 | ECOC | 8 | Modulators | 216 GBd Plasmonic Ferroelectric Modulator Monolithically Integrated on Silicon Nitride | ecoc-toc:2022:p0800 |
| 127 | CLEO | 8 | Lasers and sources | Lensed MMF and SMF coupling of tri-mode VCSEL for 62-Gbps OOK and 164-Gbps OFDM transmission | 10.1364/cleo_at.2022.ath2l.7 |
| 128 | ECOC | 8 | Modulators | 200 Gb/s Uncooled EML with Single MQW Layer Stack Design | ecoc-toc:2022:p0276 |
| 129 | OFC | 8 | Modulators | Realization of EML Submodule for 100-Gbaud Operation Using LC Resonance with Optimization of Load Resistance | 10.1364/ofc.2022.th2a.2 |
| 130 | ACP | 8 | Modulators | A 67 GHz Silicon Slow Light Modulator Using Slow Wave Electrode for Velocity Matching | 10.1109/acp55869.2022.10088498 |
| 131 | OFC | 8 | Packaging | High-Speed Performance of 140 cm-long Flexible Multimode Polymer Waveguides Link Supporting 1 mm-radius Bend | 10.1364/ofc.2022.m3e.4 |
| 132 | OFC | 8 | Modulators | Segmented Silicon Photonic Modulator with a 67-GHz Bandwidth for High-Speed Signaling | 10.1364/ofc.2022.th3c.1 |
| 133 | CLEO | 8 | Modulators | Demonstration of Non-Symmetric Thin-Film Lithium Niobate Modulator with a 3-dB Bandwidth Beyond 100 GHz | 10.1364/cleo_si.2022.sf4g.1 |
| 134 | OFC | 8 | Photodetectors | Development and Modeling of Ge-free Microring Avalanche Photodiode in Optical Communication Band | 10.1364/ofc.2022.w3d.4 |
| 135 | ECOC | 8 | Transceivers and links | 300-M Multimode Fiber Transmission of 106Gbps PAM-4 Using 850nm High-Contrast-Grating Few-Mode VCSELs | ecoc-toc:2022:p0691 |
| 136 | OFC | 8 | Modulators | 110 Gbit/s NRZ and 160 Gbit/s PAM-4 GeSi Electro-Absorption Modulator | 10.1364/ofc.2022.th3c.4 |
| 137 | ECOC | 8 | Photodetectors | Single Lane Beyond 400 Gbit/s Optical Direct Detection Based on a Sidewall-Doped Ge-Si Photodetector | ecoc-toc:2022:p0390 |
| 138 | ISSCC | 8 | Circuits for optical links | A 2.4pJ/b 100Gb/s 3D-integrated PAM-4 Optical Transmitter with Segmented SiP MOSCAP Modulators and a 2-Channel 28nm CMOS Driver | 10.1109/isscc42614.2022.9731563 |
| 139 | CLEO | 8 | Lasers and sources | Single-mode 1060nm Bottom Emitting Metal Aperture VCSEL Array for Co-packaged Optics | 10.1364/cleo_si.2022.stu5e.6 |
| 140 | OFC | 8 | Packaging | No-polish Air-gap Single-mode Low-loss Multi-fiber Anti-reflection Coated Connector | 10.1364/ofc.2022.m4e.5 |
| 141 | CLEO | 8 | Modulators | Transmission of 100 GBaud 64QAM Using an All-Silicon IQ modulator | 10.1364/cleo_si.2022.sf3m.3 |
| 142 | ECOC | 8 | Modulators | Low-Loss Ti-diffused LiNbO3 Modulator Integrated with Electro-Optic Frequency-Domain Equalizer for High Bandwidth Exceeding 110 GHz | ecoc-toc:2022:p0788 |
| 143 | OFC | 8 | Switches | Multiband Optical Switch Technology | 10.1364/ofc.2022.w4b.1 |
| 144 | OFC | 8 | Lasers and sources | 1060nm Single-mode Transverse Coupled Cavity VCSEL with Surface Relief Engineering for 80Gbps PAM4 Modulation | 10.1364/ofc.2022.m3d.3 |
| 145 | OFC | 8 | Lasers and sources | Hybrid InP-SiN microring-resonator based tunable laser with high output power and narrow linewidth for high capacity coherent systems | 10.1364/ofc.2022.tu3d.3 |
| 146 | CLEO | 8 | Photodetectors | High-Speed Photodiodes on Silicon Nitride with a Bandwidth beyond 100 GHz | 10.1364/cleo_si.2022.sm3k.3 |
| 147 | OFC | 8 | Transceivers and links | 800 Gbps Fully Integrated Silicon Photonics Transmitter for Data Center Applications | 10.1364/ofc.2022.m2d.7 |
| 148 | ECOC | 8 | Modulators | Thermally Stable Silicon-Organic Hybrid (SOH) Mach-Zehnder Modulator for 140 GBd PAM4 Transmission with Sub-1 V Drive Signals | ecoc-toc:2022:p0459 |
| 149 | CLEO | 8 | Modulators | High Speed Etched Facet Traveling Wave Modulators for Micro Transfer Print Integration | 10.1364/cleo_at.2022.atu5m.6 |
| 150 | ECOC | 8 | Circuits for optical links | Experimental Study of the Equalization Requirements of a 2.5D Co-Packaged 16-nm CMOS Optical Receiver Up to 160 Gb/s | ecoc-toc:2022:p0934 |
| 151 | OFC | 8 | Switches | Path-Independent Insertion-Loss (PILOSS) 8 × 8 Silicon Photonics Switch with <8 nsec Switching Time | 10.1364/ofc.2022.w4b.3 |
| 152 | OFC | 8 | Lasers and sources | Electrically pumped high power laser transmitter integrated on thin-film lithium niobate | 10.1364/ofc.2022.m4d.5 |
| 153 | OFC | 8 | Modulators | Generation and transmission of 160-Gbaud QPSK Coherent Signals using a Dual-Drive Plasmonic-Organic Hybrid I/Q modulator on Silicon Photonics | 10.1364/ofc.2022.th1j.5 |
| 154 | CLEO | 8 | Switches | Design and Operation of Silicon Monolithic 1 × 4 Wavefront-control-type Wavelength Selective Switch | 10.1364/cleo_at.2022.jth3b.13 |
| 155 | OFC | 8 | Lasers and sources | Single-mode 850nm VCSELs Demonstrate 96 Gb/s PAM4 OM4 Fiber Link for Extended Reach to 1km | 10.1364/ofc.2022.w2a.7 |
| 156 | ACP | 8 | Modulators | High Extinction Ratio Dual-Racetrack Modulator for DAC-less PAM4 Modulation | 10.1109/acp55869.2022.10088644 |
| 157 | OFC | 8 | Packaging | Stripping-Free Direct Fiber Insertion Connectors Using Thin-Coated Optical Fibers | 10.1364/ofc.2022.m4e.6 |
| 158 | OFC | 8 | Lasers and sources | 16 Wavelengths Comb Source Using Large-Scale Hybrid Photonic Integration | 10.1364/ofc.2022.tu2e.4 |
| 159 | Advanced Photonics Congress | 8 | Modulators | Broadband Mach-Zehnder Modulator with Linear Driver in Electronic-Photonic Co-Integrated Platform | 10.1364/iprsn.2022.im4c.1 |
| 160 | CLEO | 8 | Packaging | Free-Form Micro-Optical Reflectors for Broadband and Low-Loss Fiber-to-Chip Coupling | 10.1364/cleo_si.2022.sf2k.3 |
| 161 | ACP | 8 | Photodetectors | Lateral PIN Ge/Si Avalanche Photodiode for High-speed, Low-budget Silicon Photonics Interconnects | 10.1109/acp55869.2022.10088998 |
| 162 | ECOC | 8 | Transceivers and links | Transmission of Net 200 Gbps/λ Over 40 Km of SMF Using an Integrated SiP Phase-Diverse Receiver | ecoc-toc:2022:p0477 |
| 163 | ECOC | 8 | Photodetectors | High-Bandwidth Photodiodes on Silicon Nitride Supporting Net Bitrates in Excess of 350 Gbit/s | ecoc-toc:2022:p0387 |
| 164 | ACP | 8 | Lasers and sources | High Order Colliding Pulse Mode-Lock Laser for WDM Interconnects | 10.1109/acp55869.2022.10088733 |
| 165 | OFC | 8 | Packaging | 3D-Printed Optical Elements for Coupling of VCSEL and Photodiode Arrays to Multi-Core Fibers in an SFP Transceiver Assembly | 10.1364/ofc.2022.w2a.1 |
| 166 | OFC | 8 | Transceivers and links | Optical Amplification-Free 200 Gbaud On-Off Keying Link for Intra-Data Center Communications | 10.1364/ofc.2022.th4a.6 |
| 167 | VLSI Symposia | 8 | Photodetectors | Low-capacitance Ultrathin InGaAs Membrane Photodetector on Si Slot Waveguide towards Receiver-less System | 10.1109/vlsitechnologyandcir46769.2022.9830204 |
| 168 | OFC | 8 | Transceivers and links | 64-QAM Self-Coherent Transmission Using Symmetric Silicon Photonic Stokes-Vector Receiver | 10.1364/ofc.2022.m4j.6 |
| 169 | IPC | 8 | Modulators | High Bandwidth Thin-Film Lithium Niobate MZM for Net 300 Gbps/λ IM/DD Transmission | 10.1109/ipc53466.2022.9975680 |
| 170 | OFC | 8 | Modulators | A 240 Gb/s PAM4 Silicon Micro-Ring Optical Modulator | 10.1364/ofc.2022.m2d.4 |
| 171 | ECOC | 8 | Lasers and sources | Uncooled 100-GBaud Operation of Directly Modulated Membrane Lasers on High-Thermal- Conductivity SiC Substrate | ecoc-toc:2022:p1200 |
| 172 | CLEO-PR | 8 | Modulators | High Performance Si and InP/EO Polymer Hybrid Optical Modulators for Data Communication and Computing | 10.1364/cleopr.2022.cwp12a_02 |
| 173 | OFC | 8 | Circuits for optical links | 180 GBd Electronic-Plasmonic IC Transmitter | 10.1364/ofc.2022.m2d.3 |
| 174 | Advanced Photonics Congress | 9 | Switches | A Universal 20-mode Quantum Photonic Processor in Silicon Nitride | 10.1364/iprsn.2022.itu4b.2 |
| 175 | CLEO | 9 | Other | Two-dimensional Visible and Near-infrared Beam Steering of Silicon Nitride Optical Phased Arrays | 10.1364/cleo_at.2022.jw3b.13 |
| 176 | Advanced Photonics Congress | 9 | Lasers and sources | High-power quantum-cascade lasers for 8 µm spectral region | 10.1364/noma.2022.now4d.5 |
| 177 | Advanced Photonics Congress | 9 | Other | Bimodal Plasmonic Interferometer Based on SU-8 Waveguides | 10.1364/iprsn.2022.iw4b.3 |
| 178 | CLEO | 9 | Passive components | Quasi-Phase Matched Second Harmonic Generation in Orientation-Patterned Gallium Phosphide Waveguides | 10.1364/cleo_at.2022.jw3b.184 |
| 179 | CLEO | 9 | Passive components | High-Efficiency On-Chip Frequency Conversion in the Telecom Band | 10.1364/cleo_si.2022.sm4k.2 |
| 180 | CLEO | 9 | Passive components | Visible-wavelength optomechanical crystal for coupling phonons to a silicon vacancy center in diamond | 10.1364/cleo_qels.2022.fw4d.2 |
| 181 | CLEO | 9 | Passive components | AlGaAsOI Photonics and Low-Loss Links for High-Speed Entanglement-Based Quantum Key Distribution | 10.1364/cleo_qels.2022.ff4j.5 |
| 182 | CLEO | 9 | Platforms and materials | Efficient second-harmonic generation in silicon carbide nanowaveguides | 10.1364/cleo_si.2022.sm4o.7 |
| 183 | CLEO | 9 | Other | All-optical, ultrafast energy-efficient ReLU function for nanophotonic neural networks | 10.1364/cleo_si.2022.sth5g.6 |
| 184 | ACP | 9 | Lasers and sources | 2.2 km Ranging Based on Hybrid Integrated FMCW Laser | 10.1109/acp55869.2022.10088467 |
| 185 | ACP | 9 | Passive components | Ultrahigh-Q Packaged Microrod Resonator for Efficient FWM Wavelength Conversion | 10.1109/acp55869.2022.10088925 |
| 186 | CLEO | 9 | Modulators | Monolithic Integration of 110 GHz Thin-film Lithium Niobate Modulator and High-Q Silicon Microring Resonator for Photon-Pair Generation | 10.1364/cleo_at.2022.jth6b.9 |
| 187 | CLEO | 9 | Other | Toward quantum electronic-photonic systems-on-chip: a monolithic source of quantum-correlated photons with integrated frequency locking electronics and pump rejection | 10.1364/cleo_si.2022.sm3n.2 |
| 188 | IPC | 9 | Lasers and sources | High-Power and High-Speed Multi-Junction VCSEL Arrays for Automotive LiDAR | 10.1109/ipc53466.2022.9975568 |
| 189 | ECOC | 8 | Modulators | Highest Performance Open Access Modulators on InP Platform | ecoc-toc:2022:p0804 |
| 190 | OFC | 8 | Photodetectors | Real-Time 58,2Gb/s Equalization-Free NRZ Mode Burst Transmission for Upstream HS-PON and beyond with Monolithically Integrated SOA-UTC Receiver | 10.1364/ofc.2022.m3g.2 |
| 191 | ECOC | 8 | Lasers and sources | Record High Power 13dBm Electro-Absorption Modulated Laser for 50G-PON | ecoc-toc:2022:p0280 |
| 192 | CLEO | 8 | Lasers and sources | A New Method to Measure Thermal Impedance for All-Active Semiconductor Lasers using the Athermalisation Condition | 10.1364/cleo_at.2022.jth3a.35 |
| 193 | CLEO | 8 | Modulators | Cosmic radiation effect on silicon photonic Mach-Zehnder Modulator | 10.1364/cleo_si.2022.sf1c.5 |
| 194 | CLEO-PR | 8 | Modulators | Optimized Design of Inductive-peaking Si Microring Modulator for Operating Bandwidth over 65 GHz | 10.1364/cleopr.2022.ctua11d_02 |
| 195 | OFC | 8 | Passive components | Group-velocity Dispersion Compensation of Telecom Data Signals using Compact Discrete Phase Filters in Silicon | 10.1364/ofc.2022.th1d.3 |
| 196 | IPC | 8 | Photodetectors | High speed Si-waveguide coupled III-V photodetectors selectively grown on SOI by lateral MOCVD | 10.1109/ipc53466.2022.9975698 |
| 197 | IPC | 8 | Passive components | Post-fabrication trimming of high Q/V silicon photonic slot-bridge nanobeam cavities | 10.1109/ipc53466.2022.9975522 |
| 198 | CLEO-PR | 8 | Lasers and sources | Increasing the Q-Factor-Product and Efficiency of Raman Silicon Nanocavity Lasers Fabricated by Photolithography | 10.1364/cleopr.2022.cfa12f_02 |
| 199 | CLEO | 8 | Lasers and sources | High-power 894nm semiconductor lasers for Cs atom pumping based on surface high-order gratings | 10.1364/cleo_at.2022.jth3b.39 |
| 200 | OFC | 8 | Modulators | 63 fJ/bit heterogeneous III-V on Si modulator for the C band | 10.1364/ofc.2022.w2a.9 |
| 201 | CLEO | 8 | Platforms and materials | Low-loss lithium niobate integrated photonics with tight optical confinement | 10.1364/cleo_at.2022.am4i.7 |
| 202 | ACP | 8 | Photodetectors | GaAs-Based Modified Uni-Traveling Carrier Photodetector for Simultaneous High-Speed Data Transmission and DC Electrical Power Generation | 10.1109/acp55869.2022.10088749 |
| 203 | CLEO | 8 | Passive components | Electrically-driven Nonreciprocal Polarization Rotation at 780 nm in Thin-Film Lithium Niobate | 10.1364/cleo_si.2022.sw5o.7 |
| 204 | CLEO | 8 | Passive components | High-quality factor tantalum pentoxide microring resonator mirror at 780 nm | 10.1364/cleo_si.2022.sm3g.2 |
| 205 | Advanced Photonics Congress | 8 | Lasers and sources | Reliable Quantum Dot Laser Grown by MOCVD | 10.1364/iprsn.2022.iw2b.1 |
| 206 | CLEO | 8 | Passive components | Expanding the Quantum Photonic Toolbox with Low-Loss AlGaAs-on-Insulator | 10.1364/cleo_si.2022.sf3g.1 |
| 207 | CLEO | 8 | Modulators | High speed mid-infrared Stark modulator for optical data transmission up to 10 Gbit.s−1 | 10.1364/cleo_at.2022.atu4o.2 |
| 208 | ECOC | 8 | Passive components | 1×40 100 GHz Spacing Low-Crosstalk Mux/Demux Based on Cascaded Planar Echelle Gratings on 3-μm Silicon Platform | ecoc-toc:2022:p1418 |
| 209 | CLEO-PR | 8 | Passive components | A silicon micro-ring resonator with a curved directional coupler for wavelength-independent operation | 10.1364/cleopr.2022.p_ctu12_03 |
| 210 | ACP | 8 | Passive components | Reconfigurable Sb2Se3-Silicon Waveguide Based Mode-Order Converter for On-Chip Multimode Silicon Photonics | 10.1109/acp55869.2022.10088771 |
| 211 | Advanced Photonics Congress | 8 | Passive components | Compact and Fabrication Tolerant Silicon Strip-Slot Waveguide Mode Converter | 10.1364/iprsn.2022.ith2b.4 |
| 212 | ACP | 8 | Lasers and sources | High Speed Directly Modulated 1.3 μm InGaAlAs/InP MQW DFB Laser | 10.1109/acp55869.2022.10088881 |
| 213 | CLEO | 8 | Platforms and materials | Ultralow-loss etchless lithium niobate integrated photonics at near-visible wavelengths | 10.1364/cleo_si.2022.stu4g.6 |
| 214 | CLEO | 8 | Passive components | High-Q Silicon-Germanium On-Chip Ring Resonator in the Mid-Infrared | 10.1364/cleo_si.2022.sw5o.2 |
| 215 | CLEO | 8 | Passive components | Ultra-low Crosstalk Multiplexer for Neuromorphic Photonic Data Processing | 10.1364/cleo_at.2022.jth3a.51 |
| 216 | CLEO | 8 | Passive components | Silicon Nitride Ring Resonators Based on Subwavelength Grating Metamaterials | 10.1364/cleo_si.2022.sth2h.3 |
| 217 | CLEO | 8 | Switches | Ultra-Low Power and Scalable Programmable Silicon Photonic MEMS | 10.1364/cleo_at.2022.am3c.1 |
| 218 | Advanced Photonics Congress | 8 | Platforms and materials | Waveguide writing in polymers with femtosecond laser | 10.1364/assl.2022.jtu6a.21 |
| 219 | CLEO | 8 | Platforms and materials | SiN-based waveguides with ultra-low thermo-optic effect | 10.1364/cleo_si.2022.sm4g.3 |
| 220 | CLEO | 8 | Lasers and sources | Sub-milliwatt coherent microcomb generation | 10.1364/cleo_si.2022.sf2g.7 |
| 221 | IPC | 8 | Lasers and sources | Asymmetric Twin-Waveguide 1.55-μm DFB Lasers for an Optical Beam Forming Network | 10.1109/ipc53466.2022.9975781 |
| 222 | IPC | 8 | Passive components | Sub-dB/m loss integrated 103 and 90 million Q resonators for laser stabilization at rubidium and strontium wavelengths | 10.1109/ipc53466.2022.9975529 |
| 223 | ECOC | 8 | Transceivers and links | 60 GHz Analog Radio-Over-Fiber Single Sideband Transmitter Chipset with 55nm SiGe BiCMOS Driver RFIC and Silicon Photonics Modulator PIC | ecoc-toc:2022:p0194 |
| 224 | CLEO | 8 | Passive components | Non-Hermitian Engineered Low Power Thermo-Optic Silicon Phase Shifter | 10.1364/cleo_si.2022.sw5e.7 |
| 225 | Advanced Photonics Congress | 8 | Passive components | Sampled Subwavelength Grating Waveguide Bragg Grating Structures | 10.1364/iprsn.2022.ith2b.7 |
| 226 | CLEO | 8 | Lasers and sources | Low-Threshold Thulium-Silicon Microdisk Lasers | 10.1364/cleo_si.2022.sf2g.5 |
| 227 | Advanced Photonics Congress | 8 | Passive components | A MEMS-Tunable Polarization Rotator for PICs | 10.1364/iprsn.2022.im4b.6 |
| 228 | CLEO | 8 | Passive components | Ultra-compact polarization-independent 3 dB power splitter in silicon | 10.1364/cleo_at.2022.jw3b.188 |
| 229 | CLEO | 8 | Passive components | Waveguide integrated nonreciprocal optical routers for silicon photonics | 10.1364/cleo_at.2022.jw3b.17 |
| 230 | ACP | 8 | Passive components | Wavelength and Bandwidth Tunable Silicon Photonic Filter Over O+C+L Band | 10.1109/acp55869.2022.10088584 |
| 231 | CLEO | 8 | Modulators | Silicon Photonic Modulators with Electro-Optic Polymer Embedded Ladder-Slot Waveguide | 10.1364/cleo_si.2022.sf1d.2 |
| 232 | CLEO | 8 | Lasers and sources | High-performance III-V/Si3N4 O-band External Cavity Tunable Laser | 10.1364/cleo_si.2022.sm2p.5 |
| 233 | CLEO | 8 | Other | Wavelength Conversion of a 36 Gb/s Net Rate PAM-4 Signal Using an a-Si Waveguide | 10.1364/cleo_si.2022.sth5m.4 |
| 234 | IPC | 8 | Lasers and sources | Dual-Wavelength DFB Laser with 1.28 THz Frequency Spacing Based on Four Phase Shifted Sampling Gratings | 10.1109/ipc53466.2022.9975634 |
| 235 | CLEO | 8 | Lasers and sources | Continous-wave travelling wave optical parametric amplification on a photonic chip | 10.1364/cleo_si.2022.sm4o.1 |
| 236 | CLEO | 8 | Lasers and sources | Interband Cascade Lasers with Optimized Waveguide Design for High Power Operation | 10.1364/cleo_at.2022.atu4o.5 |
| 237 | OFC | 8 | Passive components | Fast-response, energy-efficient thermo-optic silicon phase shifter based on non-Hermitian engineering | 10.1364/ofc.2022.m3e.5 |
| 238 | CLEO | 8 | Lasers and sources | Ultra-Low Threshold Single Mode Surface-Grating DFB Lasers for Chip-Scale Atomic Clocks | 10.1364/cleo_si.2022.sm3g.6 |
| 239 | CLEO | 8 | Passive components | Electro-Optic-Modulator-Based Integrated Optical Isolator | 10.1364/cleo_si.2022.stu1c.1 |
| 240 | CLEO | 8 | Modulators | Low insertion loss, graphene-based platform for loss modulation | 10.1364/cleo_si.2022.sm5p.4 |
| 241 | IPC | 8 | Passive components | Subwavelength Grating Waveguide-Based 1310/1550 nm Diplexer | 10.1109/ipc53466.2022.9975638 |
| 242 | CLEO | 8 | Passive components | Silicon Nitride Fabry-Perot Bragg Grating Nanoresonator with Ultrahigh Intrinsic Q | 10.1364/cleo_si.2022.sm4g.7 |
| 243 | IPC | 8 | Passive components | Random Subwavelength Grating Waveguide Bragg Gratings | 10.1109/ipc53466.2022.9975633 |
| 244 | OFC | 8 | Passive components | A CMOS Compatible On-Chip MMI based Wavelength Diplexer with 60 Gbit/s System Demonstration | 10.1364/ofc.2022.m4j.3 |
| 245 | ACP | 8 | Passive components | TE-Pass Polarizer Based on Asymmetrical Directional Couplers on Thin-Film Lithium Niobate | 10.1109/acp55869.2022.10088514 |
| 246 | CLEO | 8 | Modulators | All-Optical 25-Gbps Silicon Carbide Kerr Switching Intensity Modulator On Silicon Platform | 10.1364/cleo_at.2022.jth3b.8 |
| 247 | CLEO | 8 | Passive components | Silicon Photonic Bandpass Filters with Polarization Diversity | 10.1364/cleo_at.2022.jth3a.53 |
| 248 | CLEO | 8 | Modulators | Integrated 2-µm electro-optic modulator based on graphene-silicon slot-waveguide microring resonator | 10.1364/cleo_si.2022.sf1c.3 |
| 249 | CLEO-PR | 8 | Passive components | Programmable MZI Based on Si Photonic MEMS Tunable Delay Line | 10.1364/cleopr.2022.cthp8f_07 |
| 250 | CLEO | 8 | Platforms and materials | Heterogeneously integrated lithium niobate photonics | 10.1364/cleo_si.2022.stu4g.4 |
| 251 | ECOC | 8 | Lasers and sources | Micro-Transfer-printed Membrane DR Lasers on Si Waveguide Modulated with 50-Gbit/s NRZ Signal | ecoc-toc:2022:p1204 |
| 252 | OFC | 8 | Modulators | A Highly Compact Thin-film Lithium Niobate Modulator with Low Half-wave Voltage | 10.1364/ofc.2022.th1j.6 |
| 253 | CLEO | 8 | Passive components | A Sub-mW Silicon Waveguide Microheater | 10.1364/cleo_at.2022.jw3b.186 |
| 254 | IPC | 8 | Modulators | Critical Coupling-based ITO Integrated Photonics High Speed and Energy Efficient Modulator | 10.1109/ipc53466.2022.9975779 |
| 255 | CLEO | 8 | Modulators | Highly linear integrated lithium niobate modulator based on ring-assisted Mach–Zehnder interferometer | 10.1364/cleo_at.2022.jw3b.187 |
| 256 | CLEO-PR | 8 | Passive components | Experimental Demonstration of High Extinction TE-Pass Polarizers in Thin Film Lithium Niobate on Insulator | 10.1364/cleopr.2022.cwp10b_04 |
| 257 | IPC | 8 | Lasers and sources | Selective Area Epitaxy of InP/InAsP Multi-Quantum Well Micro-Ring Lasers | 10.1109/ipc53466.2022.9975650 |
| 258 | ACP | 8 | Modulators | Ultra-High Dynamic Extinction Ratio Electro-Optical Modulator with Coupled Microring on SOI Platform | 10.1109/acp55869.2022.10089079 |
| 259 | CLEO | 8 | Platforms and materials | Nonlinear behavior of InP-on-insulator waveguide at 2-μm wavelength range | 10.1364/cleo_si.2022.sm5k.6 |
| 260 | ACP | 8 | Lasers and sources | Narrow Linewidth DFB Semiconductor Laser Based on Distributed Phase Compensation | 10.1109/acp55869.2022.10088565 |
| 261 | CLEO | 8 | Lasers and sources | On-chip Integration of High-Power Lasers and Thin-film Lithium Niobate Modulators | 10.1364/cleo_si.2022.stu4g.1 |
| 262 | CLEO | 8 | Photodetectors | Waveguide-Coupled Mid-IR Photodetector Based on Interlayer Excitons Absorption in a WS2/HfS2 Heterostructure | 10.1364/cleo_si.2022.sm3k.8 |
| 263 | CLEO | 8 | Passive components | Ultra-broadband, Low Loss 3dB Splitter in Silicon Photonics Waveguides | 10.1364/cleo_at.2022.jw3a.46 |
| 264 | CLEO | 8 | Lasers and sources | Quantum cascade laser frequency combs covering up to 80 cm-1 for dual-comb spectroscopy at 8μm. | 10.1364/cleo_at.2022.jm4e.2 |
| 265 | CLEO | 8 | Passive components | A Dual-Stage Photonic Integrated Circuit Spectrometer | 10.1364/cleo_si.2022.sm4g.2 |
| 266 | CLEO | 8 | Lasers and sources | Phase Noise Reduction in Semiconductor Optical Amplifiers using Low-Index Quantum Barrier Structures | 10.1364/cleo_si.2022.sm3g.3 |
| 267 | CLEO | 8 | Passive components | High quality factor slow light modes and localized defect modes in a microgear photonic crystal ring | 10.1364/cleo_si.2022.ss2b.4 |
| 268 | CLEO | 8 | Lasers and sources | 225 GHz Mode-Hop-Free Tuning with a Narrow Linewidth Integrated InP/Si Laser | 10.1364/cleo_si.2022.sm2p.3 |
| 269 | CLEO | 8 | Passive components | Wafer-Scale-Compatible Substrate Undercut for Ultra-Efficient SOI Thermal Phase Shifters | 10.1364/cleo_at.2022.jth3b.24 |
| 270 | IPC | 8 | Photodetectors | All-Silicon Low Noise Photonic Frontend For LIDAR Applications | 10.1109/ipc53466.2022.9975750 |
| 271 | IPC | 8 | Lasers and sources | C- and L-band InAs/InP quantum dot lasers | 10.1109/ipc53466.2022.9975684 |
| 272 | CLEO-PR | 8 | Platforms and materials | Femtosecond Laser Writing Circular Cladding Waveguide in Er:SrF2 Crystal | 10.1364/cleopr.2022.p_cth1_17 |
| 273 | CLEO | 8 | Passive components | 4-bit Ultra Low-loss Cascaded Nonvolatile Photonic Memories Using Broadband Transparent Phase change materials | 10.1364/cleo_si.2022.sf2n.6 |
| 274 | IPC | 8 | Lasers and sources | Impact of Cavity Resonance Detuning on Watt-Level PCSELs | 10.1109/ipc53466.2022.9975563 |
| 275 | ACP | 8 | Lasers and sources | A Low-Fabrication-Temperature Erbium-Based Waveguide Amplifier | 10.1109/acp55869.2022.10088861 |
| 276 | CLEO | 8 | Modulators | Pre-Compensating the Shifted Power-to-Bias Response of Si Waveguide Modulator Induced by High-Speed Encoding | 10.1364/cleo_at.2022.jth3b.29 |
| 277 | ACP | 8 | Passive components | One-Dimensional Grating Coupler on Thin Film Lithium Niobate for High-Efficiency and Polarization-Independent Coupling | 10.1109/acp55869.2022.10089121 |
| 278 | CLEO | 8 | Lasers and sources | High-Power Fully-Integrated Frequency Comb Generation | 10.1364/cleo_si.2022.sf2g.2 |
| 279 | CLEO | 8 | Lasers and sources | III-V Lasers on Silicon by Selective Area Heteroepitaxy | 10.1364/cleo_si.2022.sf2g.4 |
| 280 | ECOC | 8 | Modulators | Electro-Optic Frequency Response of Thin-Film Barium Titanate (BTO) from 20 to 270 GHz | ecoc-toc:2022:p1811 |
| 281 | IPC | 8 | Modulators | Broadband Mach-Zehnder interferometer modulator on indium tin oxide (ITO) platform operating at 100 GHz with asymmetric power splitting | 10.1109/ipc53466.2022.9975565 |
| 282 | CLEO | 8 | Passive components | Silicon Nitride Process for Mode-Orthogonal MEMS-Tunable Photonic Devices | 10.1364/cleo_at.2022.am2c.1 |
| 283 | ACP | 8 | Lasers and sources | Low Divergence Angle InP Based InGaAlAs 1.3 μm Laser Having Reverse Mesa SSC | 10.1109/acp55869.2022.10089067 |
| 284 | CLEO | 8 | Passive components | Low-Loss, Narrowband Integrated Si3N4 Pulse Shaper for Quantum Photonic Applications | 10.1364/cleo_at.2022.jth3a.52 |
| 285 | CLEO | 8 | Modulators | Resonant Acousto-optic Modulator using Thin-film Lithium Niobate on Sapphire | 10.1364/cleo_si.2022.sm4o.5 |
| 286 | CLEO | 8 | Lasers and sources | Broadband, high polarization extinction ratio, and mirror-integrated superluminescent diode for light source of Si photonics | 10.1364/cleo_at.2022.aw1d.6 |
| 287 | Advanced Photonics Congress | 8 | Passive components | Silicon-Germanium Integrated Ring Resonator with High Q-factor in the Mid-Infrared | 10.1364/iprsn.2022.im3b.3 |
| 288 | CLEO | 8 | Lasers and sources | Quantum noise of dark pulse microcombs | 10.1364/cleo_qels.2022.fw4j.7 |
| 289 | IPC | 8 | Platforms and materials | Ferroelectric ScAlN: Epitaxy, Properties, and Emerging Photonic Device Applications | 10.1109/ipc53466.2022.9975776 |
| 290 | OFC | 8 | Passive components | Dispersion Compensation of 30GBaud/s NRZ and PAM4 data using integrated Silicon Nitride Gratings | 10.1364/ofc.2022.th1d.4 |
| 291 | Advanced Photonics Congress | 8 | Modulators | Broadband Optical Phase Modulator with Low Residual Amplitude Modulation | 10.1364/iprsn.2022.iw4b.4 |
| 292 | ACP | 8 | Lasers and sources | Wide-band Fast-sweeping Tunable Laser Based on Mutliwavelength DFB Semiconductor Laser Array | 10.1109/acp55869.2022.10088571 |
| 293 | CLEO | 8 | Passive components | Silicon Nitride Waveguide Polarization Components for Rubidium Saturated Absorption Spectroscopy On-Chip | 10.1364/cleo_at.2022.jw3a.40 |
| 294 | CLEO | 8 | Passive components | Shaping Free-space Emission with Monolithically Integrated Metalenses on Silicon Photonic Waveguides | 10.1364/cleo_si.2022.sm4p.7 |
| 295 | CLEO-PR | 8 | Switches | A Silicon Thermo-optic Switch With Sub-10 mW Switching Power And Sub-10 µs Switching Time | 10.1364/cleopr.2022.p_ctu12_01 |
| 296 | CLEO | 8 | Modulators | A low-power PZT stress-optic Si3N4 micro-ring modulator for PDH locking applications | 10.1364/cleo_si.2022.stu5g.2 |
| 297 | ECOC | 8 | Photodetectors | Long-Wavelength Avalanche Photodiodes Operating Over a 30 dB Optical Input Power Range | ecoc-toc:2022:p1553 |
| 298 | OFC | 8 | Passive components | Compact adiabatic silicon photonic filters with arbitrary and ultra-broadband response | 10.1364/ofc.2022.th4c.3 |
| 299 | CLEO | 8 | Modulators | Polarization-insensitive thin-film lithium niobate electro-optic modulator | 10.1364/cleo_si.2022.sf4g.7 |
| 300 | IPC | 8 | Lasers and sources | Dual-wavelength laser in the C-band with narrow-linewidth reduced by optical feedback | 10.1109/ipc53466.2022.9975567 |
| 301 | IPC | 8 | Passive components | Inverse-designed, normal incidence grating couplers for multi-core fiber I/O | 10.1109/ipc53466.2022.9975574 |
| 302 | ACP | 8 | Modulators | Hybrid SiN Polymer Waveguide Ring Resonator Modulator | 10.1109/acp55869.2022.10088988 |
| 303 | CLEO | 8 | Lasers and sources | Low-Threshold Lasing in GeSnOI Microdisk Lasers with Reduced Defect Density | 10.1364/cleo_si.2022.sf3p.5 |
| 304 | OFC | 8 | Lasers and sources | 850 nm hybrid-integrated tunable laser with Si3N4 micro-ring resonator feedback circuits | 10.1364/ofc.2022.th1e.6 |
| 305 | ACP | 8 | Lasers and sources | High Power, Narrow Linewidth, High Speed 1.55-μm Direct Modulation DFB Laser | 10.1109/acp55869.2022.10088752 |
| 306 | IPC | 8 | Passive components | Si3 N4 Waveguide Polarization Components for Atomic Systems | 10.1109/ipc53466.2022.9975656 |
| 307 | CLEO | 8 | Lasers and sources | FMCW Source based on a Hybrid Integrated III-V/ Si-Si3N4 Dual-Layer External Cavity Laser | 10.1364/cleo_si.2022.sm2p.7 |
| 308 | CLEO | 8 | Platforms and materials | Large mode area waveguide for silicon photonics and modelocked lasers | 10.1364/cleo_at.2022.jth3a.56 |
| 309 | ECOC | 8 | Lasers and sources | InP/Si3N4 Hybrid External-Cavity Laser with sub-kHz Linewidth Acting as a Pump Source for Kerr Frequency Combs | ecoc-toc:2022:p1299 |
| 310 | CLEO | 8 | Passive components | Add-drop silicon ring resonator with low-power MEMS tuning of phase and coupling | 10.1364/cleo_si.2022.sf4m.5 |
| 311 | CLEO-PR | 8 | Lasers and sources | A High-Gain Cladded Erbium-Doped LNOI Waveguide Amplifier Fabricated by PLACE | 10.1364/cleopr.2022.cwp10a_04 |
| 312 | ACP | 8 | Passive components | Ultra-high Resolution On-chip Spectrometer with a Large Working Window | 10.1109/acp55869.2022.10089076 |
| 313 | CLEO | 8 | Lasers and sources | Generation of Tunable, Picosecond Pulses from a MEMS-VCSEL | 10.1364/cleo_si.2022.stu5e.2 |
| 314 | CLEO | 8 | Lasers and sources | Native Waveguide Light Emitting Diodes in Silicon Electronic-Photonic Platforms | 10.1364/cleo_si.2022.sm3n.3 |
| 315 | OFC | 8 | Lasers and sources | Regrowth-Free 1.3μm Directly Modulated DBR Lasers Based on Inverted Trapezoid High-Order Surface-Gratings | 10.1364/ofc.2022.m3d.5 |
| 316 | CLEO | 8 | Passive components | Tunable bound states in the continuum with high Q factors | 10.1364/cleo_qels.2022.ff2c.6 |
| 317 | CLEO-PR | 8 | Passive components | Integrated spatiotemporal circulator on thin-film lithium niobate platform | 10.1364/cleopr.2022.ctua11c_03 |
| 318 | CLEO | 8 | Modulators | Slotted Silicon Microring Resonator Gated by Transparent Conducting Oxide Capacitor | 10.1364/cleo_si.2022.sf4m.4 |
| 319 | Advanced Photonics Congress | 8 | Passive components | A Dual-Stage Photonic Integrated Circuit Spectrometer | 10.1364/iprsn.2022.itu1b.1 |
| 320 | CLEO | 8 | Photodetectors | Monolithic integration of single-photon detectors with low-loss reconfigurable LNOI optical circuits | 10.1364/cleo_qels.2022.ff4j.3 |
| 321 | OFC | 8 | Photodetectors | GHz high-power MUTC waveguide photodiode for 1310 nm | 10.1364/ofc.2022.w2a.11 |
| 322 | IPC | 8 | Passive components | Silicon Photonics Optical Mode Division Multiplexing integrated with internal modulators | 10.1109/ipc53466.2022.9975564 |
| 323 | OFC | 8 | Passive components | Ultra-low loss silicon nitride ring modulator with low power PZT actuation for photonic control | 10.1364/ofc.2022.w3d.5 |
| 324 | OFC | 8 | Passive components | Dimensional Variation Tolerant Inverse Designed Broadband Mode Converter | 10.1364/ofc.2022.w2a.6 |
| 325 | CLEO | 8 | Other | Electrically induced adiabatic wavelength conversion in an integrated lithium niobate ring resonator | 10.1364/cleo_si.2022.sm4o.4 |
| 326 | ACP | 8 | Modulators | Ultra-Compact Integrated Graphene-Silicon Slot-Waveguide Electro-Optic Modulator | 10.1109/acp55869.2022.10088719 |
| 327 | OFC | 8 | Passive components | O-Band Fiber-to-Chip Edge Coupler for High NA Fiber Based on a CMOS Compatible SOI Platform | 10.1364/ofc.2022.th2a.5 |
| 328 | CLEO | 8 | Photodetectors | Polarization independence in superconducting microwire single-photon detectors | 10.1364/cleo_si.2022.sm3k.2 |
| 329 | ECOC | 8 | Modulators | Low-Loss Plasmonically Enhanced Graphene-Organic Hybrid Phase Modulator with >270 GHz Modulation Bandwidth | ecoc-toc:2022:p0469 |
| 330 | OFC | 8 | Lasers and sources | Widely Tunable 1030 nm Gallium Arsenide Sampled Grating Distributed Bragg Reflector Lasers and Photonic Integrated Circuits | 10.1364/ofc.2022.w2a.40 |
| 331 | CLEO | 8 | Modulators | Broadband and Low Residual Amplitude Modulation Phase Modulator Arrays for Optical Beamsteering Applications | 10.1364/cleo_si.2022.ss1d.4 |
| 332 | CLEO-PR | 8 | Switches | Integrated Broadband Tunable Electro-Optic Switch in Lithium Niobate Waveguide Circuits | 10.1109/cleo-pr62338.2022.10432578 |
| 333 | CLEO | 8 | Platforms and materials | Validation of Si3N4 Integrated Photonics Platform for Low-Loss Operation at Wavelengths up to 2.7 μm | 10.1364/cleo_at.2022.jth3a.47 |
| 334 | OFC | 8 | Modulators | 40GBaud PAM4 silicon Mach-Zehnder modulator boosted by a heterogeneously integrated SOA with 10dB-gain | 10.1364/ofc.2022.th3c.2 |
| 335 | CLEO-PR | 8 | Passive components | Liquid Crystal Integrated Tunable Micro-ring For Energy-Efficient Programmable Photonic Circuit | 10.1364/cleopr.2022.cthp12d_03 |
| 336 | CLEO | 8 | Lasers and sources | Photonic integrated cascade-inhibited Brillouin laser with sub-100-mHz fundamental linewidth | 10.1364/cleo_si.2022.sf2k.1 |
| 337 | CLEO-PR | 8 | Passive components | Highly efficient power splitter with arbitrary ratios based on inverse shape optimization | 10.1364/cleopr.2022.ctua11d_03 |
| 338 | ACP | 8 | Passive components | Demonstration of a Silicon Photonic Mode Coupler Using Periodic Grating Structures | 10.1109/acp55869.2022.10088481 |
| 339 | CLEO | 8 | Passive components | Compact, broadband CWDM demultiplexer using energy constrained inverse design | 10.1364/cleo_si.2022.ss2b.3 |
| 340 | CLEO-PR | 8 | Platforms and materials | Fabrication technology of a low-loss plasmonic waveguide containing both “plasmonic- friendly” and “plasmonic- unfriendly” metals | 10.1364/cleopr.2022.cmp16b_03 |
| 341 | IPC | 8 | Lasers and sources | Dual-Wavelength DFB Laser with 640 GHz Frequency Spacing Based on Sidewall Grating and Reconstruction Equivalent-Chirp Technology | 10.1109/ipc53466.2022.9975688 |
| 342 | CLEO | 8 | Lasers and sources | Lithium-niobate-based narrow-linewidth integrated lasers with petahertz frequency tuning rate | 10.1364/cleo_si.2022.sf2g.6 |
| 343 | CLEO | 8 | Passive components | Polarization splitting dual-band grating coupler for wavelength multiplexing at 1310 nm and 1550 nm | 10.1364/cleo_at.2022.jth3b.25 |
| 344 | CLEO | 8 | Platforms and materials | 250C Process for < 2dB/m Ultra-Low Loss Silicon Nitride Integrated Photonic Waveguides | 10.1364/cleo_si.2022.sf3o.1 |
| 345 | CLEO | 8 | Passive components | Passive 1×32 Multiplexer with 200GHz Channel Spacing in Silicon Photonics | 10.1364/cleo_si.2022.sth4p.5 |
| 346 | ACP | 8 | Passive components | High-Q Subwavelength Grating Racetrack Micro-ring Resonators Based on Bound State in Continuum | 10.1109/acp55869.2022.10089029 |
| 347 | ACP | 8 | Modulators | Over 40 GHz Bandwidth and 0.7-V Vπ Compact InP-Based Electro-optic Modulator with n-i-n MQBs | 10.1109/acp55869.2022.10088783 |
| 348 | OFC | 8 | Switches | Scalable On-Chip Single-Photon Cross-Bar Switching | 10.1364/ofc.2022.th4c.6 |
| 349 | CLEO | 8 | Lasers and sources | Single-frequency Single-resonator Lasers on Erbium Doped Lithium Niobate on Insulator | 10.1364/cleo_si.2022.sth4k.6 |
| 350 | IPC | 8 | Photodetectors | Plasmonic Slot Waveguide - Integrated MoTe2 Photodetector with 30-GHz Bandwidth at Telecom Wavelength | 10.1109/ipc53466.2022.9975520 |
| 351 | OFC | 8 | Modulators | Ultrahigh extinction ratio silicon micro-ring modulator by MDM resonance for high speed PAM modulation | 10.1364/ofc.2022.th2a.8 |
| 352 | CLEO | 8 | Modulators | Low-Loss Graphene Organic Hybrid Phase Modulators | 10.1364/cleo_si.2022.sm5p.6 |
| 353 | IEDM | 8 | Photodetectors | Monolithic Integration of Top Si3N4 - Waveguided Germanium Quantum-Dots Microdisk Light Emitters and PIN Photodetectors for On-chip Ultrafine Sensing | 10.1109/iedm45625.2022.10019407 |
| 354 | CLEO | 8 | Passive components | On-chip lithium niobate isolators at 780 nm with nm-scale tuning bandwidth | 10.1364/cleo_si.2022.sw5o.6 |
| 355 | CLEO | 8 | Modulators | Low Half-wave Voltage Thin-film Lithium Niobate Modulator with Ultra-flat Electro-optic Response | 10.1364/cleo_si.2022.sf4g.5 |
| 356 | CLEO-PR | 8 | Lasers and sources | Bandwidth Evaluation of Orthogonal Lattice Waveguide (OLW) for Circular Defect in Photonic Crystal (CirD) Lasers | 10.1364/cleopr.2022.p_cm11_01 |
| 357 | ECOC | 8 | Modulators | Cryogenic Operation of a Silicon-Organic Hybrid (SOH) Modulator at 50 Gbit/s and 4 K Ambient Temperature | ecoc-toc:2022:p0463 |
| 358 | CLEO | 8 | Switches | Ultra-Low-Power Unitary Matrix Multiplier Based on Silicon Photonic MEMS | 10.1364/cleo_si.2022.sth5g.5 |
| 359 | CLEO | 8 | Lasers and sources | Widely Tunable O-band Lithium Niobite/III-V Hybrid Laser | 10.1364/cleo_at.2022.ath2l.4 |
| 360 | CLEO | 8 | Lasers and sources | Properties of Heterogeneously Integrated Photonic Crystal Nanolasers with Ultra-low Threshold Current | 10.1364/cleo_si.2022.stu4e.1 |
| 361 | ECOC | 8 | Modulators | Plasmonic 100-GHz Electro-Optic Modulators for Cryogenic Applications | ecoc-toc:2022:p0587 |
| 362 | CLEO | 8 | Passive components | Multimode Interferometer in Lithium Niobate-on-Insulator centered at 780 nm | 10.1364/cleo_si.2022.sw5o.5 |
| 363 | Advanced Photonics Congress | 8 | Passive components | Silicon Rib-waveguide based On-chip Optical Attenuator | 10.1364/bgppm.2022.jw3a.3 |
| 364 | ACP | 8 | Photodetectors | High-Performance Black Phosphorus Photodetector on Thin Film Lithium Niobate | 10.1109/acp55869.2022.10088668 |
| 365 | ACP | 8 | Passive components | A High-efficiency Silicon Nitride Edge Coupler for the Monolithically Integrated III-V-on-Si Laser | 10.1109/acp55869.2022.10088996 |
| 366 | ACP | 8 | Packaging | Robustness of Ultrahigh-Q Microcavity General Packaged Devices | 10.1109/acp55869.2022.10089016 |
| 367 | OFC | 8 | Passive components | High-performance and Ultra-compact Endless Automatic Polarization Controller based on Thin-film Lithium Niobate | 10.1364/ofc.2022.th1d.5 |
| 368 | CLEO | 8 | Switches | Broadband Tunable Electro-Optic Switch in Integrated Lithium Niobate Waveguide Circuits | 10.1364/cleo_at.2022.jth3b.18 |
| 369 | ACP | 8 | Passive components | Silicon Integrated Continuously Tunable Dispersion Compensator Based on Cascaded Micro-Ring Resonators | 10.1109/acp55869.2022.10088552 |
| 370 | ACP | 8 | Passive components | Slow-Light Waveguide Structure Using Coupled Bragg Grating Resonators on Thin-Film Lithium Niobate | 10.1109/acp55869.2022.10088457 |
| 371 | CLEO | 8 | Other | Dispersion management in integrated lithium niobate photonics enabling on-chip femtosecond pulse generation | 10.1364/cleo_si.2022.sth2f.1 |
| 372 | ACP | 8 | Lasers and sources | Defective Soliton Crystal Microcomb in Silicon Nitride Microresonator | 10.1109/acp55869.2022.10089034 |
| 373 | ACP | 8 | Passive components | Parallel Arrayed Waveguide Grating for Multi-plane Light Conversion Mode Multiplexer | 10.1109/acp55869.2022.10088679 |
| 374 | CLEO | 8 | Passive components | Wavelength Conversion Based on Four-Wave Mixing and Coherency Broken Bragg Gratings | 10.1364/cleo_at.2022.jth3a.54 |
| 375 | CLEO-PR | 8 | Passive components | A Novel Ultra-high Q Buckle-free Large Silica Rib Microdisk with Sub-Micron Thickness | 10.1364/cleopr.2022.ctha8c_01 |
| 376 | CLEO | 8 | Lasers and sources | Multichannel phase sensitive amplification in periodically poled thin-film lithium niobate waveguides | 10.1364/cleo_at.2022.jw3b.85 |
| 377 | CLEO-PR | 8 | Passive components | High-density non-Hermitian photonic integrated circuits | 10.1364/cleopr.2022.p_ctu12_02 |
| 378 | CLEO | 8 | Switches | Low-loss broadband nonvolatile 2×2 switch based on Sb2Se3 for programmable silicon photonics | 10.1364/cleo_si.2022.sth4g.6 |
| 379 | CLEO | 8 | Platforms and materials | Low-loss Germanium-on-Silicon Waveguides and Ring Resonators for the Mid-Wave Infrared | 10.1364/cleo_si.2022.sw5o.1 |
| 380 | IPC | 8 | Lasers and sources | Single-mode Distributed Feedback Lasers for 87Rb Two-Photon Quantum Technology Systems | 10.1109/ipc53466.2022.9975651 |
| 381 | Advanced Photonics Congress | 8 | Platforms and materials | Fabrication and Characterization of Femtosecond Laser Written Low Loss Depressed Cladding Waveguides in Diamond | 10.1364/assl.2022.ath2a.5 |
| 382 | CLEO | 8 | Platforms and materials | Frequency comb generation in a silicon nitride microring resonator fabricated by using hot-wire CVD method | 10.1364/cleo_si.2022.sth2f.5 |
| 383 | IPC | 8 | Lasers and sources | Improvement in High-Speed Data Transmission of Coupled Cavity VCSEL Arrays at 850 nm using Separated Electrodes | 10.1109/ipc53466.2022.9975642 |
| 384 | CLEO | 8 | Platforms and materials | Silicon-based high contrast waveguides for visible light | 10.1364/cleo_si.2022.sth2h.2 |
| 385 | Advanced Photonics Congress | 8 | Lasers and sources | Self-injection locking of a Fabry-Pérot laser diode in gain-switched regime for visible range | 10.1364/lsc.2022.lsm6c.4 |
| 386 | OFC | 8 | Photodetectors | Optical Damage Threshold Screening Methodology for 28 GBd, Long Wavelength Avalanche Photodiodes | 10.1364/ofc.2022.th2a.39 |
| 387 | ACP | 7 | Transceivers and links | 32×800Gb/s/carrier DWDM Coherent Transmission over 1050km EDFA amplified G.652 Fiber using OE-MCM Prototype with up to 140GBd Symbol Rate | 10.1109/acp55869.2022.10089135 |
| 388 | ECTC | 7 | Packaging | New Packaging Technology for Disruptive 1- and 2- Dimensional VCSEL Arrays and Their Electro- Optical Performance and Applications | 10.1109/ectc51906.2022.00298 |
| 389 | ECTC | 7 | Packaging | A Novel Packaging Platform for High-Performance Optical Engines in Hyperscale Data Center Applications | 10.1109/ectc51906.2022.00074 |
| 390 | CLEO | 7 | Transceivers and links | 80-channel WDM-MDM communication link utilizing a Photonic Crystal Resonator and Inverse-Designed Mode-Division Multiplexers | 10.1364/cleo_si.2022.sth4n.2 |
| 391 | OFC | 7 | Transceivers and links | Beyond Mrad/s Polarization Tracking Speed of Complementary Polarization-diversity Coherent Receiver for Remote LO | 10.1364/ofc.2022.w1g.3 |
| 392 | ACP | 7 | Transceivers and links | Optical Data Communications Using Integrated Soliton Microcomb Laser Source | 10.1109/acp55869.2022.10088770 |
| 393 | OFC | 7 | Circuits for optical links | A Low-power, 128-Gbit/s, DC-coupled linear driver IC for Electro-absorption Modulated DFB Laser | 10.1364/ofc.2022.m2d.2 |
| 394 | Advanced Photonics Congress | 7 | Transceivers and links | Multiple orthogonal free-space channels for chip-to-chip communication using self-configuring MZI meshes | 10.1364/iprsn.2022.im2b.3 |
| 395 | CLEO | 7 | Switches | Multi-Channel Network of the Optical Hitless Wavelength-Selective Switches Using the MZI-Embedded MRR | 10.1364/cleo_si.2022.sth4k.7 |
| 396 | OFC | 7 | Passive components | Streamlined Architecture for Thermal Control and Stabilization of Cascaded DWDM Micro-Ring Filters Bus | 10.1364/ofc.2022.w2a.2 |
| 397 | OFC | 7 | Transceivers and links | Experimental Investigation of Influence of SOA-Induced Nonlinear Distortion on High-Symbol-Rate 168-GBaud Signal for Achieving Ultra-Broadband Optical Frontend | 10.1364/ofc.2022.m3h.2 |
| 398 | OFC | 7 | Switches | Demonstration of High-Throughput Intra-Datacenter Switches Using Interleaved AWGs for Nyquist WDM | 10.1364/ofc.2022.th3a.2 |
| 399 | OFC | 7 | Lasers and sources | Narrow Linewidth Lasers for Low-Energy Coherent Communications | 10.1364/ofc.2022.tu2i.3 |
| 400 | CLEO | 8 | Lasers and sources | Highly efficient hybrid integrated microcomb source | 10.1364/cleo_si.2022.sm4k.5 |
| 401 | IPC | 8 | Passive components | Circularly Polarized OAM Multiplexing Using an Integrated Phased Array | 10.1109/ipc53466.2022.9975557 |
| 402 | CLEO | 8 | Lasers and sources | On-Chip Injection Locked Nonlinear Wavelength Conversion | 10.1364/cleo_si.2022.sm5k.3 |
| 403 | CLEO | 8 | Other | Third-harmonic generation on chip through cascaded χ(2) processes | 10.1364/cleo_si.2022.sf4g.3 |
| 404 | CLEO | 8 | Lasers and sources | Ultra-wide soliton access window in an AlN microresonator | 10.1364/cleo_at.2022.jth3b.41 |
| 405 | CLEO | 8 | Other | Silicon Optical Phased Array with High Sidelobe Suppression on Both Horizontal and Vertical Directions | 10.1364/cleo_si.2022.sth2g.7 |
| 406 | CLEO | 8 | Platforms and materials | Optimization of Stimulated Brillouin Scattering Gain in a Double-Stripe Si3N4 Waveguide | 10.1364/cleo_si.2022.sm4g.5 |
| 407 | CLEO | 8 | Other | Low Temperature Heterogeneous Integration of Structured III-V Semiconductors for Quantum Optics Applications | 10.1364/cleo_si.2022.sth2o.6 |
| 408 | CLEO | 8 | Lasers and sources | Octave-spanning Kerr solitons with repetition rates of 1, 2, and 3 THz in a Si3N4 microresonator | 10.1364/cleo_si.2022.sw4h.7 |
| 409 | CLEO | 8 | Lasers and sources | Tunable mid-infrared frequency combs from nanophotonic parametric oscillators | 10.1364/cleo_at.2022.jth6b.6 |
| 410 | Advanced Photonics Congress | 8 | Lasers and sources | Tunable frequency combs in nanophotonic parametric oscillators from visible to mid-IR | 10.1364/bgppm.2022.jth4a.7 |
| 411 | CLEO | 8 | Passive components | Silicon photonics mean wavelength monitor for fiber optics gyroscope applications | 10.1364/cleo_at.2022.jw3b.165 |
| 412 | CLEO | 8 | Lasers and sources | Multimode Quantum Correlations of Soliton Microcombs in Silicon Carbide Microrings | 10.1364/cleo_si.2022.sw4h.1 |
| 413 | IPC | 8 | Other | Optomechanical Crystal Nanobeam Cavities in Single Crystal Diamond | 10.1109/ipc53466.2022.9975524 |
| 414 | CLEO | 8 | Passive components | Multi-wavelength reconstruction in a compact (< mm) high-resolution (< 0.1 nm) random photonic crystal spectrometer | 10.1364/cleo_si.2022.sm3k.6 |
| 415 | Advanced Photonics Congress | 8 | Other | Mid-IR Supercontinuum in Gallium Arsenide Waveguide | 10.1364/assl.2022.atu3a.6 |
| 416 | ACP | 8 | Lasers and sources | An Ultrafast Wavelength-swept REC-DFB Laser Based on the Instantaneous Injection Current | 10.1109/acp55869.2022.10088934 |
| 417 | CLEO | 8 | Lasers and sources | Near Unit Efficiency in Microresonator Combs | 10.1364/cleo_si.2022.sth4f.3 |
| 418 | Advanced Photonics Congress | 8 | Lasers and sources | Optical Parametric Oscillator Based on Tantalum Pentoxide Waveguides | 10.1364/bgppm.2022.jth4a.2 |
| 419 | CLEO | 8 | Lasers and sources | Deterministic double DKS generation in an 88 GHz single-mode Si3N4 microring with controlled spacing | 10.1364/cleo_qels.2022.fth4b.4 |
| 420 | CLEO | 8 | Lasers and sources | Nonlinear Broadening of an Electro-Optic Pulse Source on Thin-Film Lithium Niobate | 10.1364/cleo_si.2022.sm3o.4 |
| 421 | CLEO | 8 | Platforms and materials | Reconfigurable Lithium Niobate nanophotonic circuits for quantum information processing with InAs/GaAs Quantum Dot single-photon sources | 10.1364/cleo_qels.2022.ff4j.2 |
| 422 | CLEO | 8 | Other | Ultra-broadband Optical Frequency Doubler at Telecom Wavelength | 10.1364/cleo_at.2022.jth3a.37 |
| 423 | CLEO | 8 | Passive components | 1D Beam Steering by a Waveguide-Integrated MEMS Cantilever in the Visible Spectrum | 10.1364/cleo_at.2022.am2c.4 |
| 424 | IEDM | 8 | Platforms and materials | Biochemical spectroscopy based on germanium-on-insulator platform for mid-infrared optical sensor | 10.1109/iedm45625.2022.10019351 |
| 425 | CLEO | 8 | Other | Ultrahigh-Q packaged silica microrod cavity for microcomb generation | 10.1364/cleo_si.2022.sth2f.4 |
| 426 | ACP | 8 | Passive components | Ultra-broadband and high-resolution On-chip Silicon Spectrometer | 10.1109/acp55869.2022.10089011 |
| 427 | CLEO | 8 | Other | 1000-Element Silicon Optical Phased Array for Aliasing-Free 2D Optical Beam Steering | 10.1364/cleo_at.2022.jth6c.3 |
| 428 | Advanced Photonics Congress | 8 | Lasers and sources | Optical Parametric Oscillator Based on Silicon Nitride Waveguides | 10.1364/bgppm.2022.jth4a.3 |
| 429 | ACP | 8 | Passive components | High-resolution on-chip Fourier Transform Spectrometer Based on MZI Array and PCSBL Reconstruction Algorithm | 10.1109/acp55869.2022.10089045 |
| 430 | CLEO | 8 | Other | Ultra-High-Resolution Beam Steering using Non-Redundant Optical Phased Array | 10.1364/cleo_si.2022.sth4j.2 |
| 431 | CLEO | 8 | Other | Widely Tunable Mid-IR Optical Parametric Oscillator in Nanophotonic PPLN | 10.1364/cleo_si.2022.sw5o.4 |
| 432 | CLEO | 8 | Lasers and sources | Efficiency of pulse pumped microcavity solitons | 10.1364/cleo_si.2022.sw4h.5 |
| 433 | CLEO | 8 | Other | Octave-Spanning Supercontinuum Generation in a Nonlinear Ultra-Silicon-Rich Nitride Waveguide | 10.1364/cleo_at.2022.jw3b.83 |
| 434 | CLEO-PR | 8 | Other | Free-Space Optical Transmission using Si Photonics Slow Light Grating Beam Switching Device | 10.1364/cleopr.2022.cwp12a_03 |
| 435 | CLEO-PR | 8 | Lasers and sources | Dark-pulse Microcombs in Integrated Chalcogenide Microresonators | 10.1364/cleopr.2022.p_ctu8_01 |
| 436 | CLEO | 8 | Other | Telecom-Wavelength Bright Single Photon Sources with Post-Selected Indistinguishability | 10.1364/cleo_qels.2022.ff2j.5 |
| 437 | CLEO | 8 | Passive components | 2-D Optical Phased Arrays with Multilayer Antenna Elements and Off-Aperture Phase Control | 10.1364/cleo_si.2022.sth2g.2 |
| 438 | CLEO | 8 | Platforms and materials | Low-concentration detection of CO2 using suspended silicon waveguides in the mid-IR | 10.1364/cleo_si.2022.sf4o.1 |
| 439 | CLEO-PR | 8 | Passive components | Milliwatt-threshold widely-tunable optical parametric oscillation in integrated chalcogenide microresonators | 10.1364/cleopr.2022.p_ctu8_02 |
| 440 | CLEO | 8 | Lasers and sources | A Chip-Based, 1 Hz Integrated Linewidth Laser | 10.1364/cleo_si.2022.sf2g.3 |
| 441 | CLEO | 8 | Other | Electro-Optical Biosensor Based on Embedded Graphene Capacitor | 10.1364/cleo_at.2022.jth3b.16 |
| 442 | IPC | 8 | Other | High-resolution Radiation Characterization for an Uniformly Emitted SiNx Nanophotonic Phased Array | 10.1109/ipc53466.2022.9975485 |
| 443 | CLEO | 8 | Other | Scalable two-dimensional photonic phased array with compact and ultralow power resonator phase shifters | 10.1364/cleo_at.2022.jth6c.2 |
| 444 | Advanced Photonics Congress | 8 | Lasers and sources | Dispersion engineering for Kerr frequency comb generation in gallium phosphide photonic crystal cavity resonators | 10.1364/np.2022.npth2g.7 |
| 445 | CLEO | 8 | Passive components | Second harmonic generation of blue light on integrated thin-film lithium niobate waveguides | 10.1364/cleo_si.2022.sm4o.3 |
| 446 | CLEO | 8 | Other | A Nanophotonic Broadband Quantum Optical Frequency Comb | 10.1364/cleo_qels.2022.fth5c.3 |
| 447 | CLEO | 8 | Other | Ultrabroadband mid-infrared generation in dispersion-engineered thin-film lithium niobate | 10.1364/cleo_si.2022.sw5o.3 |
| 448 | CLEO | 8 | Switches | 8-Channel Quantum Photonic Network Switch | 10.1364/cleo_qels.2022.ff3k.3 |
| 449 | CLEO | 8 | Other | Semicircular Dielectric Gratings for Strongly Polarized and Enhanced Emission from InAs Quantum Dots | 10.1364/cleo_si.2022.sm3h.2 |
| 450 | CLEO | 8 | Passive components | Silicon Optical Phased Array with 180-degree Field of View for Solid-State 2D Beam Steering | 10.1364/cleo_si.2022.ss1d.3 |
| 451 | CLEO | 8 | Other | Coherent Single Photon Source in an Integrated Diamond Nanophotonic System | 10.1364/cleo_qels.2022.fw5f.2 |
| 452 | OFC | 8 | Passive components | Liquid Waveguide Cladding for 2D Beam Steering of An Optical Phased Array at a Single Wavelength | 10.1364/ofc.2022.th2a.3 |
| 453 | CLEO | 8 | Lasers and sources | Widely separated optical parametric oscillation in Chalcogenide microrings | 10.1364/cleo_at.2022.jth3b.51 |
| 454 | CLEO | 7 | Passive components | Ultrafast-Laser-Inscribed Type-I Waveguides and Beamsplitters inside IG2 for Mid-IR Astrophotonics | 10.1364/cleo_at.2022.am4i.3 |
| 455 | Advanced Photonics Congress | 7 | Passive components | GaN-on-Sapphire Photonic Circuit with Polarization Independent Grating Coupler at 1550 nm | 10.1364/iprsn.2022.itu4b.1 |
| 456 | CLEO | 7 | Modulators | Flexible Time-Domain De-Multiplexing of Nyquist OTDM Channels by Orthogonal Sampling in Silicon Photonics | 10.1364/cleo_si.2022.sth5m.2 |
| 457 | Advanced Photonics Congress | 7 | Lasers and sources | 1.3-μm Nd3+:BaY2F8 Waveguide Laser Fabricated by Femtosecond Laser Inscription | 10.1364/assl.2022.ath2a.2 |
| 458 | CLEO | 7 | Platforms and materials | Thermo-Optic Characterization of SU-8 at Cryogenic Temperature | 10.1364/cleo_si.2022.sf3o.7 |
| 459 | IPC | 7 | Photodetectors | Photon-number Resolving Detection Based on High Efficiency InGaAs/InAlAs Single Photon Avalanche Diode | 10.1109/ipc53466.2022.9975448 |
| 460 | CLEO | 7 | Lasers and sources | Electrically Driven Bound-state-in-the-Continuum Laser | 10.1364/cleo_si.2022.ss1b.1 |
| 461 | CLEO | 7 | Lasers and sources | Electro-optic frequency-comb generation in monolithically integrated, low-loss barium titanate waveguides | 10.1364/cleo_si.2022.stu1c.2 |
| 462 | CLEO | 7 | Lasers and sources | Electrically-Driven Light Emitter in Tailor-Made Photonic Crystal Cavity | 10.1364/cleo_si.2022.sm3h.3 |
| 463 | Advanced Photonics Congress | 7 | Lasers and sources | Long-term Frequency Stabilization of a Hybrid-integrated InP-Si3N4 Diode Laser | 10.1364/iprsn.2022.im4c.3 |
| 464 | CLEO | 7 | Lasers and sources | Low-noise near-ultraviolet photonic integrated lasers | 10.1364/cleo_si.2022.sf3g.6 |
| 465 | CLEO | 7 | Lasers and sources | On-chip electro-optic frequency comb generation using a heterogeneously integrated laser | 10.1364/cleo_at.2022.jth6b.7 |
| 466 | IPC | 7 | Switches | Automatic Self-calibration of Programmable Photonic Processors | 10.1109/ipc53466.2022.9975587 |
| 467 | CLEO-PR | 7 | Switches | Programmable Waveguides on 2D Coupled Silicon Ring Resonator Array | 10.1364/cleopr.2022.cfa12f_01 |
| 468 | CLEO | 7 | Switches | Large scale programmable photonic circuits using silicon photonic MEMS | 10.1364/cleo_at.2022.am2c.5 |
| 469 | IPC | 7 | Lasers and sources | Single-mode emission from a monolithically integrated III-V/Si topological lattice | 10.1109/ipc53466.2022.9975547 |
| 470 | CLEO-PR | 7 | Passive components | Expanding ultrahigh-Q r/a range of L3 nanocavity by large-scale automated optimization | 10.1364/cleopr.2022.ctup8a_05 |
| 471 | OFC | 7 | Platforms and materials | BTO-enhanced silicon photonics – a scalable PIC platform with ultra-efficient electro-optical modulation | 10.1364/ofc.2022.th1j.1 |
| 472 | IPC | 7 | Lasers and sources | Capture Time as a Limit to Pulsed Power in 940 nm Broad Area Diode Lasers | 10.1109/ipc53466.2022.9975763 |
| 473 | IPC | 7 | Passive components | Low-loss, high finesse, add-drop resonators from a commercial silicon photonics foundry | 10.1109/ipc53466.2022.9975618 |
| 474 | IPC | 7 | Passive components | Heterogeneous III-V/Si (De-)Interleaver Filters with Non-Volatile Memristive Behavior | 10.1109/ipc53466.2022.9975647 |
| 475 | IPC | 7 | Lasers and sources | Finely tunable monolithically integrated laser with a simple wavelength control mechanism | 10.1109/ipc53466.2022.9975457 |
| 476 | IPC | 7 | Platforms and materials | High performance 300mm silicon photonics platform for R&D and product prototyping | 10.1109/ipc53466.2022.9975609 |
| 477 | IPC | 7 | Platforms and materials | MoOx: A transparent phase change material for integrated photonics applications? | 10.1109/ipc53466.2022.9975594 |
| 478 | OFC | 7 | Modulators | High performance thin-film lithium niobate MZ modulator ready for massive production | 10.1364/ofc.2022.m2d.5 |
| 479 | CLEO | 7 | Platforms and materials | Highly-confined, low-loss visible photonics using foundry-fabricated Silicon Nitride circuits | 10.1364/cleo_at.2022.jth3b.14 |
| 480 | CLEO | 7 | Passive components | Bragg Reflector Co-integrated with SiN and a-Si on 300 mm Wafers for Low Loss Optical Beamformers | 10.1364/cleo_si.2022.sm4g.6 |
| 481 | IPC | 7 | Passive components | Synthesis of Narrowband Spectral Filters in Active Photonic Multi-Project Wafer Runs | 10.1109/ipc53466.2022.9975746 |
| 482 | CLEO-PR | 7 | Lasers and sources | Single soliton generation with deuterated SiN ring resonator fabricated at low temperature | 10.1364/cleopr.2022.cthp12d_06 |
| 483 | CLEO | 7 | Lasers and sources | High Power and High Efficiency on-chip Integrated Laser | 10.1364/cleo_si.2022.sm2p.2 |
| 484 | ACP | 7 | Passive components | High Baud Rate On-chip Spatial Mode Signaling Based on Tapered Asymmetric Directional Coupler | 10.1109/acp55869.2022.10088895 |
| 485 | CLEO-PR | 7 | Photodetectors | Ultra-broadband photodetector module toward 200 GHz using UTC-PD and frequency compensation technique | 10.1364/cleopr.2022.ctup11e_05 |
| 486 | IPC | 7 | Passive components | Arrayed Waveguide Grating with Reusable Delay Lines (RDL-AWG) for High Resolving Power, Highly Compact, Photonic Spectrographs | 10.1109/ipc53466.2022.9975744 |
| 487 | OFC | 7 | Transceivers and links | Surface Normal Electro-Absorption Modulators as Colorless Upstream Transmitters in a WDM Passive Optical Network | 10.1364/ofc.2022.m4g.3 |
| 488 | OFC | 7 | Circuits for optical links | Real-time In-field Automatic Bias Control and Self-calibration Module for High-baud Coherent Driver Modulator | 10.1364/ofc.2022.m1h.6 |
| 489 | Advanced Photonics Congress | 7 | Packaging | Probe-Card Based Automatic Testing of Photonic Integrated Filters | 10.1364/iprsn.2022.im4c.2 |
| 490 | IPC | 6 | Packaging | 2D Electrothermal MEMS Waveguide Positioner | 10.1109/ipc53466.2022.9975630 |
| 491 | OFC | 6 | Packaging | 84-fiber MPO connector employing solid refractive index matching material formed on perpendicular polished MT ferrule end | 10.1364/ofc.2022.w1e.2 |
| 492 | OFC | 6 | Packaging | GI-core Multimode and Single-mode Polymer Waveguides for High-density Co-packaging | 10.1364/ofc.2022.w1e.3 |
| 493 | CLEO-PR | 6 | Packaging | New Image Recognition Approach by Using Image Senser and Machine-Learning for Grating Coupler Alignment | 10.1364/cleopr.2022.p_ctu12_04 |
| 494 | OFC | 6 | Packaging | Glass Interposer for High-Density Photonic Packaging | 10.1364/ofc.2022.tu3a.3 |
| 495 | IPC | 6 | Packaging | In-situ Optical Characterisation of Integrated Photonic Devices During Transfer Printing | 10.1109/ipc53466.2022.9975558 |
| 496 | ACP | 7 | Packaging | Low-loss Fusion Splicing between Antiresonant-HCFs and AR-coated SMFs with Low Return Loss | 10.1109/acp55869.2022.10089113 |
| 497 | OFC | 7 | Packaging | Ultralow-Loss, Plug-and-Play Hollow-Core Fiber Interconnection | 10.1364/ofc.2022.w4e.4 |
| 498 | ACP | 7 | Packaging | Enhanced Spatial Light Coupling Efficiency of Polymer Optical Fiber via Micro-lens Self-heating Melting Technique | 10.1109/acp55869.2022.10088914 |
| 499 | ACP | 7 | Packaging | Ultralow-Loss and Polarization-Maintained Fusion Splicing for Asymmetric Antiresonant Hollow-Core Fibers | 10.1109/acp55869.2022.10088826 |
| 500 | ECTC | 7 | Packaging | Low cost copper based sintered interconnect material for optoelectronics packaging | 10.1109/ectc51906.2022.00270 |

## Industry and invited talks for the talk-ingest route (not in the selection)

| Conference | Score | Title | Id |
|---|---|---|---|
| Advanced Photonics Congress | 2 | Realizing Pb/s IO with Silicon Photonic Chiplets | 10.1364/networks.2022.netu1d.1 |
| Advanced Photonics Congress | 3 | Motion: A High speed, low cost, low energy chip scale optical module for co-packaging on a first-level organic substrate for HPC and Data Centers | 10.1364/networks.2022.netu1d.2 |
| CLEO-PR | 0 | Silicon Photonics Integrated Circuit for Co-Packaged Optical-IO | 10.1364/cleopr.2022.ctua11d_01 |
| ECTC | 0 | Advanced Packaging Technologies for Copackaged Optics | 10.1109/ectc51906.2022.00014 |
| ECTC | 3 | Advanced 2.5D and 3D packaging technologies for next generation Silicon Photonics in high performance networking applications | 10.1109/ectc51906.2022.00075 |
| OFC | 5 | Characteristics of Field Operation Data for Optical Transceivers in Hyperscale Data Centers | 10.1364/ofc.2022.th2a.1 |
| OFC | 2 | Highlights of 10-years of Research in a Japanese Si Photonics Project | 10.1364/ofc.2022.th3c.6 |
| OFC | 0 | Performance and Reliability of Advanced CW Lasers for Silicon Photonics Applications | 10.1364/ofc.2022.tu2d.1 |
| VLSI Symposia | 5 | A Wafer Scale Hybrid Integration Platform for Co-packaged Photonics using a CMOS based Optical InterposerTM | 10.1109/vlsitechnologyandcir46769.2022.9830432 |
