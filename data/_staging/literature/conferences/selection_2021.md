# Conference selection 2021 (DevLog-043)

Written by `scripts/conf_prefilter.py select --year 2021 --top 500` from the scored batches (git-ignored `cache/literature/conf_scoring/2021/`). Rule: score 7+ eligible (8+ for records without an abstract, 6+ for core interconnect and packaging records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated conditions, stated numbers; floors of 45 packaging and 25 link-circuit papers measured with optics, up to the eligible supply; at most 30 % per topic; 4 per last author per topic below score 9. Papers already in the atlas are not candidates (counted below). Rerunning overwrites this file.

Selected 500 of 3833 scored records; lowest selected score 7.

| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |
|---|---|---|---|---|---|
| CLEO | 1765 | 128 | 183 | 157 | 5 |
| OFC | 620 | 93 | 125 | 116 | 2 |
| ACP | 496 | 49 | 67 | 59 | 1 |
| ECOC | 275 | 40 | 55 | 50 | 3 |
| IPC | 246 | 33 | 44 | 42 | 3 |
| Group IV Photonics | 87 | 28 | 32 | 31 | 2 |
| Advanced Photonics Congress | 259 | 21 | 28 | 26 | 1 |
| ECTC | 30 | 3 | 7 | 7 | 0 |
| VLSI Symposia | 12 | 7 | 8 | 7 | 0 |
| IEDM | 23 | 4 | 5 | 4 | 0 |
| ISSCC | 20 | 1 | 2 | 1 | 0 |
| Total | 3833 | 407 | 556 | 500 | 17 |

| Topic | Eligible | Selected |
|---|---|---|
| Lasers and sources | 133 | 113 |
| Passive components | 114 | 110 |
| Modulators | 50 | 50 |
| Other | 81 | 50 |
| Photodetectors | 48 | 47 |
| Transceivers and links | 47 | 47 |
| Switches | 30 | 30 |
| Platforms and materials | 28 | 28 |
| Packaging | 23 | 23 |
| Circuits for optical links | 2 | 2 |

## Selected papers

| # | Conference | Score | Topic | Title | Id |
|---|---|---|---|---|---|
| 1 | OFC | 10 | Modulators | Cryo-Compatible, Silicon Spoked-Ring Modulator in a 45nm CMOS Platform for 4K-to-Room-Temperature Optical Links | 10.1364/ofc.2021.m3b.3 |
| 2 | OFC | 10 | Transceivers and links | 8 Tbps Co-Packaged FPGA and Silicon Photonics Optical IO | 10.1364/ofc.2021.th4a.2 |
| 3 | CLEO | 10 | Modulators | High Shift Efficiency O-band Spoked-Ring Modulator Allowing Fully Electro-Optic Channel Tuning in a 45nm CMOS Platform | 10.1364/cleo_si.2021.sw3c.5 |
| 4 | OFC | 10 | Lasers and sources | Integrated Coherent Tunable Laser (ICTL) with 118 nm Tuning Range and sub-100 Hz Lorentzian Linewidth | 10.1364/ofc.2021.w1b.3 |
| 5 | VLSI Symposia | 10 | Transceivers and links | Monolithic Microring-based WDM Optical I/O for Heterogeneous Computing | 10.23919/vlsicircuits52068.2021.9492382 |
| 6 | OFC | 10 | Modulators | MOSCAP Ring Modulator with 1.5 µm Radius, 8.5 THz FSR and 30 GHz/V Shift Efficiency in a 45 nm SOI CMOS Process | 10.1364/ofc.2021.th5a.3 |
| 7 | VLSI Symposia | 10 | Transceivers and links | Silicon Photonic Micro-Ring Modulator-based 4 x 112 Gb/s O-band WDM Transmitter with Ring Photocurrent-based Thermal Control in 28nm CMOS | 10.23919/vlsicircuits52068.2021.9492486 |
| 8 | ECTC | 10 | Packaging | Packaging High-Power Photodiodes for Microwave Photonic Applications | 10.1109/ectc32696.2021.00049 |
| 9 | OFC | 10 | Passive components | Broadband Polarization Beam Splitters Based on MMI Couplers with Internal Photonic Crystals Fabricated Using 193 nm Photolithography | 10.1364/ofc.2021.w6a.46 |
| 10 | OFC | 10 | Modulators | Photonic crystal modulator in a CMOS foundry platform | 10.1364/ofc.2021.f4b.1 |
| 11 | OFC | 9 | Lasers and sources | Record-High Power 1.55-μm Distributed Feedback Laser Diodes for Optical Communication | 10.1364/ofc.2021.w1b.7 |
| 12 | Advanced Photonics Congress | 9 | Lasers and sources | Heterogeneously Integrated O-band SG-DBR Lasers for Short Reach Analog Coherent Links | 10.1364/iprsn.2021.jth3a.1 |
| 13 | OFC | 9 | Switches | Lossless Silicon Photonic ROADM based on a Si3N4 platform and a Monolithically Integrated Erbium Doped Amplifier | 10.1364/ofc.2021.tu1k.2 |
| 14 | OFC | 9 | Lasers and sources | Advanced Single-Mode 850 nm VCSELs for Record NRZ and PAM4 Data Rate on SMF-28 Fiber up to 1 km | 10.1364/ofc.2021.tu5c.2 |
| 15 | OFC | 9 | Modulators | Ultra-wide Bandwidth Thin-film LiNbO3 Modulator with Record-Low Half-wave-voltage Length Product | 10.1364/ofc.2021.tu1d.5 |
| 16 | ECOC | 9 | Lasers and sources | 1060nm Single-mode Metal-aperture VCSEL Array with Transverse Resonance and Low Power Consumption below 50 fJ/bit | 10.1109/ecoc52684.2021.9606028 |
| 17 | CLEO | 9 | Transceivers and links | Error-Free Kerr Comb-Driven SiP Microdisk Transmitter | 10.1364/cleo_si.2021.stu2b.5 |
| 18 | OFC | 9 | Transceivers and links | Silicon Photonic ZR/ZR+ DCO-CFP2 Interface for DCI and Metro-Regional 400G Optical Communications | 10.1364/ofc.2021.m3f.2 |
| 19 | ECOC | 9 | Passive components | First Demonstration of Monolithic Silicon Photonic Integrated Circuit 32×32 Thin-CLOS AWGR for All-to-All Interconnections | 10.1109/ecoc52684.2021.9605973 |
| 20 | OFC | 9 | Photodetectors | Record Performance of 53GB Ge/Si Avalanche Photodiode ROSA | 10.1364/ofc.2021.m5a.4 |
| 21 | ECTC | 9 | Packaging | Integrated Laser Attach Technology on a Monolithic Silicon Photonics Platform | 10.1109/ectc32696.2021.00048 |
| 22 | Group IV Photonics | 9 | Modulators | 60-GHz-bandwidth O-band Membrane InGaAlAs Electro-Absorption Modulator on Si Platform | 10.1109/gfp51802.2021.9674001 |
| 23 | Group IV Photonics | 9 | Passive components | Ultra-Power Efficient Heterogeneous III-V/Si De-Interleavers for DWDM Optical Links | 10.1109/gfp51802.2021.9673963 |
| 24 | ECOC | 9 | Packaging | Demonstration of Intra-Data Center Link Based on 1x4 Multicore Fiber (MCF) Edge-Coupled to Silicon Photonics | 10.1109/ecoc52684.2021.9606042 |
| 25 | ISSCC | 9 | Circuits for optical links | 11.6 A 100Gb/s-8.3dBm-Sensitivity PAM-4 Optical Receiver with Integrated TIA, FFE and Direct-Feedback DFE in 28nm CMOS | 10.1109/isscc42613.2021.9365802 |
| 26 | ECOC | 9 | Transceivers and links | Error-Free Operation for Fully Connected Wavelength-Routing Interconnect among 8 FPGAs with 2.8-Tbit/s Total Bandwidth | 10.1109/ecoc52684.2021.9606014 |
| 27 | ECOC | 9 | Transceivers and links | High Optical Output Power and High-responsivity IC-TROSA for 800 Gbps applications | 10.1109/ecoc52684.2021.9606101 |
| 28 | IPC | 9 | Photodetectors | Waveguide-Coupled Ge Photodiodes with 3-dB Bandwidth ≥110 GHz | 10.1109/ipc48725.2021.9593030 |
| 29 | ECOC | 9 | Lasers and sources | 2-channel 112-Gbps NRZ Short-Reach Transmission Based on 60-GHz-Bandwidth Directly-Modulated Membrane Laser Array on Si | 10.1109/ecoc52684.2021.9605922 |
| 30 | Group IV Photonics | 9 | Lasers and sources | A multi-wavelength III-V/Si hybrid DFB laser with even wavelength spacing and uniform output power | 10.1109/gfp51802.2021.9673975 |
| 31 | ECOC | 9 | Modulators | Silicon IQ Modulator for 120 Gbaud QAM | 10.1109/ecoc52684.2021.9605951 |
| 32 | OFC | 9 | Passive components | Fabrication-Tolerant Nitride Lattice Filter for CWDM | 10.1364/ofc.2021.tu5b.2 |
| 33 | ECOC | 9 | Packaging | Passive Aligned Glass Waveguide Connector for Co-Packaged Optics | 10.1109/ecoc52684.2021.9605856 |
| 34 | ECOC | 9 | Transceivers and links | Ultra-Wideband Silicon Photonic BiCMOS Coherent Receiver for O- and C-Band | 10.1109/ecoc52684.2021.9606051 |
| 35 | ECOC | 9 | Transceivers and links | A 260 Gb/s/λ PDM Link with Silicon Photonic Dual-Polarization Transmitter and Polarization Demultiplexer | 10.1109/ecoc52684.2021.9606144 |
| 36 | IPC | 9 | Modulators | A 100 Gb/s PAM4 Two-Segment Silicon Microring Resonator Modulator | 10.1109/ipc48725.2021.9592844 |
| 37 | ECOC | 9 | Transceivers and links | A 4×50 Gb/s All-Silicon Ring-based WDM Transceiver with CMOS IC | 10.1109/ecoc52684.2021.9605947 |
| 38 | IPC | 9 | Lasers and sources | 1.3 μm High Performance Regrown Distributed Feedback Lasers Epitaxially Grown on Si | 10.1109/ipc48725.2021.9593034 |
| 39 | IPC | 9 | Lasers and sources | Bragg waveguide DFB lasers | 10.1109/ipc48725.2021.9592944 |
| 40 | Group IV Photonics | 9 | Circuits for optical links | Self-Stabilized Silicon Mach-Zehnder Interferometers by Integrated CMOS Controller | 10.1109/gfp51802.2021.9673835 |
| 41 | CLEO | 9 | Photodetectors | Fractal Superconducting Nanowire Avalanche Photodetectors with 84% System Efficiency at 1600 nm, 1.02 Polarization Sensitivity, and 29 ps Timing Resolution | 10.1364/cleo_at.2021.am1s.2 |
| 42 | OFC | 9 | Passive components | Inverse-Designed InP-Based Polarization Rotator-Splitter | 10.1364/ofc.2021.w6a.49 |
| 43 | VLSI Symposia | 9 | Photodetectors | First InGaAs/InAlAs Single-Photon Avalanche Diodes (SPADs) Heterogeneously Integrated with Si Photonics on SOI Platform for 1550 nm Detection | 10.23919/vlsicircuits52068.2021.9492337 |
| 44 | ACP | 9 | Modulators | Mode conversion based silicon Mach-Zehnder modulator with L-shaped PN junction for 0.37- V·cm vπ·lπ high efficiency modulation | 10.1364/acpc.2021.t4a.175 |
| 45 | OFC | 9 | Passive components | Record high-order mode-division-multiplexed transmission on chip using gradient-duty-cycle subwavelength gratings | 10.1364/ofc.2021.f3a.2 |
| 46 | IPC | 9 | Modulators | Sputter-deposited PZT-on-Silicon electro-optic modulator | 10.1109/ipc48725.2021.9592886 |
| 47 | VLSI Symposia | 9 | Photodetectors | First Demonstration of Waveguide-Coupled Ge0.92Sn0.08/Ge Multiple-Quantum-Well Photodetector on the SOI Platform for 2-μm Wavelength Optoelectronic Integrated Circuit | 10.23919/vlsicircuits52068.2021.9492371 |
| 48 | CLEO | 9 | Platforms and materials | Ultralow-loss meter-long dispersion-engineered silicon nitride waveguides | 10.1364/cleo_si.2021.sf1c.5 |
| 49 | IPC | 9 | Lasers and sources | RIN of Gain-Switched Quantum Dot Laser | 10.1109/ipc48725.2021.9593031 |
| 50 | OFC | 9 | Photodetectors | Butt-Coupled III-V Photodetector Monolithically Integrated on SOI with data reception at 50 Gbps OOK | 10.1364/ofc.2021.f2c.2 |
| 51 | Group IV Photonics | 9 | Photodetectors | Photodetection at 3.8 µm Using Intrinsic Monolithic Integrated Germanium Photodiodes | 10.1109/gfp51802.2021.9673858 |
| 52 | OFC | 9 | Passive components | Wideband Laser Linewidth Reduction Using a Hybrid Integrated Phase Noise Filter | 10.1364/ofc.2021.tu1k.4 |
| 53 | ECOC | 9 | Passive components | Mode-Evolution-based Symmetrical Polarization Splitter-Rotator on Monolithic InP Platform | 10.1109/ecoc52684.2021.9606038 |
| 54 | IEDM | 9 | Photodetectors | TiOx/Ti/TiOx Film-based Waveguide Bolometric Detector for On-Chip Si Photonic Sensors | 10.1109/iedm19574.2021.9720594 |
| 55 | ACP | 9 | Photodetectors | High-Power and High-Speed Traveling-Wave Photodetectors with Genetic Algorithm Optimization | 10.1364/acpc.2021.m5d.4 |
| 56 | CLEO | 9 | Lasers and sources | A nanosecond-tunable capacitive III-V/Si distributed feedback laser | 10.1364/cleo_si.2021.sm1h.2 |
| 57 | ACP | 9 | Lasers and sources | Sole Excited-State InAs Quantum Dot Laser on Silicon with Strong Feedback Resistance | 10.1364/acpc.2021.t4a.171 |
| 58 | CLEO | 9 | Passive components | Demonstration of Tunable High Q Aluminum Nitride on Sapphire Microring Resonator at Green and UV Wavelengths | 10.1364/cleo_at.2021.am4q.4 |
| 59 | IPC | 9 | Platforms and materials | Efficient Optical Coupling between III-V Semiconductor and SiNx Waveguides via Heteroepitaxial Integration | 10.1109/ipc48725.2021.9593053 |
| 60 | CLEO | 9 | Lasers and sources | Low-noise, Frequency-agile, Hybrid Integrated Lasers for LiDAR | 10.1364/cleo_si.2021.sm1h.7 |
| 61 | IEDM | 9 | Photodetectors | First Demonstration of Monolithic Waveguide-Integrated Group IV Multiple-Quantum-Well Photodetectors on 300 mm Si Substrate for $2\ \mu \mathrm{m}$ Optoelectronic Integrated Circuits | 10.1109/iedm19574.2021.9720709 |
| 62 | Advanced Photonics Congress | 9 | Photodetectors | Heterogeneous quantum-dot microring photodetector on silicon | 10.1364/iprsn.2021.im5a.4 |
| 63 | CLEO | 9 | Lasers and sources | Ultra-narrow linewidth GaAs-based DBR Lasers | 10.1364/cleo_at.2021.ath4g.3 |
| 64 | VLSI Symposia | 9 | Photodetectors | FIRST INGAAS/INALAS SINGLE-PHOTON AVALANCHE DIODES (SPADS) HETERO INTEGRATED WITH SI PHOTONICS ON SOI PLATFORM FOR 1550 NM DETECTION | vlsit-toc:2021:p0033 |
| 65 | OFC | 9 | Lasers and sources | Self-Similar Ultra-High Q Si3N4 Integrated Resonators for Brillouin Laser Linewidth Narrowing and Stabilization | 10.1364/ofc.2021.th4b.2 |
| 66 | OFC | 9 | Passive components | High-performance Silicon Quadplexer for Passive Optical Networks | 10.1364/ofc.2021.tu1c.4 |
| 67 | CLEO | 9 | Lasers and sources | Approaching 200 fs, using dispersion engineering, in passively mode-locked Bragg waveguide laser structures | 10.1364/cleo_si.2021.sf2f.5 |
| 68 | OFC | 9 | Platforms and materials | Edge-Coupled Active and Passive Wafer-Scale Measurements on 300mm Silicon Photonics Wafers | 10.1364/ofc.2021.m3a.1 |
| 69 | CLEO | 9 | Lasers and sources | High-efficiency and broadband electro-optic frequency combs using coupled lithium-niobate microresonators | 10.1364/cleo_si.2021.stu2g.2 |
| 70 | Advanced Photonics Congress | 9 | Passive components | On-chip Integrated Magneto-Optical Nonreciprocal Photonic Devices | 10.1364/iprsn.2021.im1b.4 |
| 71 | CLEO | 9 | Platforms and materials | Monolithic Amorphous Hybrid Plasmonic Circuits | 10.1364/cleo_si.2021.sth4b.7 |
| 72 | CLEO | 9 | Lasers and sources | High temperature reliable epitaxially grown quantum dot lasers on (001) Si with record performance | 10.1364/cleo_si.2021.sf1b.7 |
| 73 | VLSI Symposia | 9 | Modulators | Graphene electro-absorption modulators integrated at wafer-scale in a CMOS fab | 10.23919/vlsicircuits52068.2021.9492495 |
| 74 | ECOC | 9 | Passive components | Efficient Ultra-Broadband C-to-O Band Converter Based on Multi-Mode Silicon-on-Insulator Waveguides | 10.1109/ecoc52684.2021.9606033 |
| 75 | CLEO | 9 | Modulators | Microring Modulators in a New Silicon Photonics-Optimized 45 nm Monolithic Electronics-Photonics SOI CMOS Platform | 10.1364/cleo_si.2021.sw3c.1 |
| 76 | Group IV Photonics | 9 | Passive components | High Q, Compact Photonic Crystal Nanobeam Cavity for an Active Device Platform in a CMOS Silicon Photonics Process | 10.1109/gfp51802.2021.9673876 |
| 77 | ECOC | 9 | Passive components | Robust Topology Optimization for Foundry-Photonics Inverse Design: Examining Compact and Arbitrary Power Splitters | 10.1109/ecoc52684.2021.9606156 |
| 78 | CLEO | 9 | Platforms and materials | Low-Loss Nanoslot Waveguides for Sensing Fabricated in a CMOS Foundry | 10.1364/cleo_si.2021.stu1a.7 |
| 79 | ACP | 9 | Platforms and materials | New-generation ultra-low loss silicon photonic waveguide and devices | 10.1364/acpc.2021.t1i.6 |
| 80 | ECOC | 9 | Modulators | High-Density Coplanar Strip-Line Mach-Zehnder Modulators in a InP Generic Platform | 10.1109/ecoc52684.2021.9606108 |
| 81 | CLEO | 9 | Platforms and materials | Dual-layer thick LPCVD SiN waveguides for low-loss photonics on 200 mm wafers | 10.1364/cleo_si.2021.sf2a.3 |
| 82 | CLEO | 9 | Lasers and sources | Hertz-level-linewidth semiconductor laser via injection locking to an ultra-high Q silicon nitride microresonator | 10.1364/cleo_si.2021.sm1a.2 |
| 83 | ECOC | 9 | Modulators | Wide Wavelength Polarization-insensitive Electro-absorption Modulator with Low-driving Voltage | 10.1109/ecoc52684.2021.9605848 |
| 84 | CLEO | 9 | Passive components | Silicon photonic MEMS phase shifter with μs time constant built on a foundry platform | 10.1364/cleo_si.2021.stu2q.1 |
| 85 | OFC | 9 | Passive components | Widely Tunable Apodized Bragg Grating Filter Fabricated in a Silicon Photonic Foundry | 10.1364/ofc.2021.w6a.22 |
| 86 | ECOC | 9 | Lasers and sources | Flat Noise Figure Semiconductor Optical Amplifiers | 10.1109/ecoc52684.2021.9605812 |
| 87 | Group IV Photonics | 9 | Platforms and materials | A Precision in-situ Waveguide Loss Measurement Technique Using In-line Silicon Photodetectors | 10.1109/gfp51802.2021.9673830 |
| 88 | Group IV Photonics | 9 | Passive components | Crosstalk Suppression in Adiabatic 2x2 Couplers via Device Perturbative Reshaping | 10.1109/gfp51802.2021.9673853 |
| 89 | Advanced Photonics Congress | 9 | Platforms and materials | Towards Low Propagation Losses in Active Photonic Multi-Project Wafer Runs | 10.1364/iprsn.2021.itu3a.5 |
| 90 | CLEO | 9 | Lasers and sources | High reliability and advanced manufacturing of 6x25 Gb/s uncooled directly modulated CWDM lasers for 5G wireless | 10.1364/cleo_at.2021.jtu3a.139 |
| 91 | IPC | 9 | Lasers and sources | Widely Tunable Laser with a 1×3 Multi-Mode Interferometer Based on a Generic Photonic Integration Platform | 10.1109/ipc48725.2021.9592945 |
| 92 | Group IV Photonics | 9 | Modulators | Acousto-optic modulation in a Si-waveguide | 10.1109/gfp51802.2021.9673971 |
| 93 | Advanced Photonics Congress | 9 | Passive components | Broadband Repeatable <0.025 dB Average Loss Rapid Adiabatic Based 3-dB Coupler in a 45 nm SOI CMOS Process | 10.1364/iprsn.2021.jth3a.3 |
| 94 | IPC | 9 | Passive components | Experimental characterization of Inverse-Designed Vertical Grating Couplers in the O-band | 10.1109/ipc48725.2021.9592923 |
| 95 | OFC | 8 | Lasers and sources | Long-Term Reliable >200-Gb/s Directly Modulated Lasers with 800GbE-Compliant DSP | 10.1364/ofc.2021.f3a.3 |
| 96 | OFC | 8 | Transceivers and links | Real-Time 400G CFP2-DCO Using 69GBaud/DP-16QAM- PS Over 1000km 75GHz-Spaced DWDM Systems | 10.1364/ofc.2021.tu6d.3 |
| 97 | OFC | 8 | Transceivers and links | Real-Time 100.4 GBd PCS-64QAM Transmission of a 1.6 Tb/s Super-Channel Over 1600 km of G.654.E Fiber | 10.1364/ofc.2021.tu6d.2 |
| 98 | ACP | 8 | Modulators | Ultra-fast silicon optical modulators and photodetectors operating beyond 100 Gbaud | 10.1364/acpc.2021.t2d.1 |
| 99 | ECOC | 8 | Switches | MEMS mirror-based 1×4 Core Selective Switch for 12-core fiber with low insertion-loss | 10.1109/ecoc52684.2021.9605920 |
| 100 | IPC | 8 | Modulators | A 100 Gb/s PAM-4 Silicon Photonic Transmitter with Two Binary-Driven EAMs in MZI Structure | 10.1109/ipc48725.2021.9593028 |
| 101 | OFC | 8 | Transceivers and links | Integrated Silicon Photonics Transmitter in 400GBASE-DR4 QSFP-DD Transceiver | 10.1364/ofc.2021.m3a.2 |
| 102 | ECOC | 8 | Modulators | Plasmonic Racetrack Modulator Transmitting 220 Gbit/s OOK and 408 Gbit/s 8PAM | 10.1109/ecoc52684.2021.9605911 |
| 103 | OFC | 8 | Photodetectors | Recess-type waveguide integrated germanium on silicon avalanche photodiode | 10.1364/ofc.2021.f2c.3 |
| 104 | ACP | 8 | Switches | 8×8 Microring Optical Switch on a Dual-layer Si3N4-on-SOI Platform | 10.1364/acpc.2021.t1i.1 |
| 105 | ECOC | 8 | Packaging | Glass Molded Optical Interposers for Wafer Scale Datacom Component Packaging | 10.1109/ecoc52684.2021.9605906 |
| 106 | OFC | 8 | Switches | High Radix SOA-Based Lossless Optical Switch Prototyping for 25 GBaud PAM4 Transmission in Modern Intra-datacenter Applications | 10.1364/ofc.2021.w6a.26 |
| 107 | ACP | 8 | Packaging | 2.5D Optoelectronic Integration for 400G (8×56Gbps) CPO-based Optical Interconnects | 10.1364/acpc.2021.t2d.2 |
| 108 | OFC | 8 | Transceivers and links | Hybrid-Integrated 400G TROSA Module and Its Performance Evaluation Using PAM4 DSP Chip | 10.1364/ofc.2021.w7a.3 |
| 109 | OFC | 8 | Transceivers and links | 850-nm Dual-Mode VCSEL Carried 53-Gbps NRZ- OOK Transmission in 100-m Graded-Index Single-Mode Fiber | 10.1364/ofc.2021.tu5c.3 |
| 110 | OFC | 8 | Lasers and sources | 1060nm single-mode metal aperture VCSEL array with transverse resonance for 5km single-mode fiber transmission | 10.1364/ofc.2021.tu5c.1 |
| 111 | OFC | 8 | Transceivers and links | An Error-free 1 Tbps WDM Optical I/O Chiplet and Multi-wavelength Multi-port Laser | 10.1364/ofc.2021.f3c.6 |
| 112 | OFC | 8 | Switches | Ultra-Wideband and Low-Loss Core Selective Switch Employing Two-Dimensionally Arranged MEMS Mirrors | 10.1364/ofc.2021.w1a.3 |
| 113 | CLEO | 8 | Packaging | 3D Micro Lenses for Efficient Edge Coupling by Two-Photon Lithography | 10.1364/cleo_si.2021.sm4c.6 |
| 114 | OFC | 8 | Switches | Experimental assessment of an ultra-wide band (O to L) polymer thermo-optic switch matrix | 10.1364/ofc.2021.th1a.41 |
| 115 | OFC | 8 | Lasers and sources | High-power low-modulating-voltage 1.5 μm-band CWDM Uncooled EMLs for 800 Gb/s (53.125 Gbaud-PAM4) Transceivers | 10.1364/ofc.2021.tu1d.2 |
| 116 | OFC | 8 | Transceivers and links | Silicon Photonic Based Stacked Die Assembly for 4×200-Gbit/s Short-Reach Transmission | 10.1364/ofc.2021.f2f.2 |
| 117 | ECOC | 8 | Lasers and sources | Inductance Impact on Digital Encoding Performance of 850-nm Multimode VCSELs for 50-Gbps NRZ-OOK Data Link | 10.1109/ecoc52684.2021.9605887 |
| 118 | IPC | 8 | Lasers and sources | 30 GHz Highly Damped Oxide Confined Vertical-Cavity Surface-Emitting Laser | 10.1109/ipc48725.2021.9592916 |
| 119 | CLEO | 8 | Transceivers and links | 1.23-Tb/s per Wavelength Single-Waveguide On-Chip Optical Interconnect Enabled by Mode-division Multiplexing | 10.1364/cleo_at.2021.jw1a.110 |
| 120 | OFC | 8 | Lasers and sources | 106-Gb/s PAM4 Operation of Directly Modulated DFB Lasers from 25 to 70ºC for Transmission over 2-km SMF in the CWDM range | 10.1364/ofc.2021.tu1d.4 |
| 121 | OFC | 8 | Switches | Fully-Loaded Operation of 0.29-pJ/bit Wall-plug Efficiency, 81.9-Tb/s Throughput 32 × 32 Silicon Photonics Switch | 10.1364/ofc.2021.tu6a.2 |
| 122 | IPC | 8 | Transceivers and links | A Fully Integrated O-band Coherent Optical Receiver Operating up to 80 Gb/s | 10.1109/ipc48725.2021.9592881 |
| 123 | CLEO | 8 | Lasers and sources | 50Gbps single mode 1060nm intracavity metal aperture VCSEL with transverse resonance | 10.1364/cleo_si.2021.sf2f.6 |
| 124 | ECOC | 8 | Transceivers and links | 10-Mode-Multiplexed Transmitter Employing 2-D VCSEL Matrix | 10.1109/ecoc52684.2021.9605822 |
| 125 | ACP | 8 | Lasers and sources | O-band 100 GHz quantum dot mode-locked optical frequency comb with 128 Gbit/s/ λ PAM-4 optical transmission ability | 10.1364/acpc.2021.t4d.7 |
| 126 | OFC | 8 | Lasers and sources | Cryogenic Oxide-VCSELs with Bandwidth over 50 GHz at 82 K for Next-Gen High-Speed Computing | 10.1364/ofc.2021.tu5c.4 |
| 127 | Advanced Photonics Congress | 8 | Transceivers and links | 8×25 Gb/s DWDM Transmitter Demonstration on a Heterogeneous Silicon Photonic Platform | 10.1364/iprsn.2021.itu3a.4 |
| 128 | OFC | 8 | Transceivers and links | Self-tuning Bidirectional 50GBASE-ER Optical Transceiver based on Temperature Control and Silica-based Comb Filter | 10.1364/ofc.2021.w7a.4 |
| 129 | Group IV Photonics | 8 | Transceivers and links | Silicon photonics transceiver evaluation for immersion cooled data center and HPC environments | 10.1109/gfp51802.2021.9673907 |
| 130 | OFC | 8 | Lasers and sources | 224-Gb/s PAM4 Uncooled Operation of Lumped-electrode EA-DFB Lasers with 2-km Transmission for 800GbE Application | 10.1364/ofc.2021.tu1d.1 |
| 131 | OFC | 8 | Modulators | Transmission of 200-GBaud PDM Probabilistically Shaped 64-QAM Signals Modulated via a 100-GHz Thin-film LiNbO3 I/Q Modulator | 10.1364/ofc.2021.f3c.5 |
| 132 | OFC | 8 | Packaging | Hybrid III-V laser integration on a monolithic silicon photonic platform | 10.1364/ofc.2021.m5a.2 |
| 133 | ECOC | 8 | Transceivers and links | 50 GBaud QPSK 0.98 pJ/bit Receiver in 45 nm CMOS and 90 nm Silicon Photonics | 10.1109/ecoc52684.2021.9606026 |
| 134 | OFC | 8 | Switches | 140 Gb/s WDM Data Routing in a Lossless Strictly Non- Blocking SOA-Based Photonic Integrated 8×8 Space Switch | 10.1364/ofc.2021.w1c.1 |
| 135 | ACP | 8 | Packaging | Hybrid integration of Lithium niobate on insulator waveguide and AlGaInAs laser | 10.1364/acpc.2021.t4a.191 |
| 136 | Advanced Photonics Congress | 8 | Transceivers and links | 3D-Integrated DWDM Silicon Photonics Receiver | 10.1364/iprsn.2021.itu4a.4 |
| 137 | IPC | 8 | Transceivers and links | A 50 Gbps 9.5 pJ/bit VCSEL-based Optical Link | 10.1109/ipc48725.2021.9592905 |
| 138 | OFC | 8 | Switches | Calibration-Free Mach-Zehnder Silicon-Photonic Switch | 10.1364/ofc.2021.tu5b.3 |
| 139 | ACP | 8 | Modulators | Silicon DC Kerr modulator enhanced by slow light for 112 Gbit/s PAM4 | 10.1364/acpc.2021.t2i.1 |
| 140 | ECOC | 8 | Packaging | VCSEL to Single-Mode Fiber Coupling Module for C-band Optical Transmitter | 10.1109/ecoc52684.2021.9606016 |
| 141 | ECOC | 8 | Lasers and sources | 112-Gb/s PAM-4 Uncooled Directly Modulated BH Lasers | 10.1109/ecoc52684.2021.9606099 |
| 142 | ECTC | 8 | Packaging | A PCB Packaging Platform Enabling 100+ Gbaud Optoelectronic Device Testing | 10.1109/ectc32696.2021.00214 |
| 143 | OFC | 8 | Transceivers and links | 10Gb/s Intra-Chip Compact Electro-Optical Interconnect | 10.1364/ofc.2021.f2f.3 |
| 144 | OFC | 8 | Transceivers and links | Integrated Silicon Photonics Transceiver Module for 100Gbit/s 20km Transmission | 10.1364/ofc.2021.m3a.3 |
| 145 | OFC | 8 | Transceivers and links | Transmitter-Receiver Optical Sub Assembly using Ultra-Compact Tunable DBR/Ring Laser | 10.1364/ofc.2021.f2a.2 |
| 146 | CLEO | 8 | Switches | Ultra-broadband and Low-loss 16 × 16 SiPh Switch | 10.1364/cleo_si.2021.sf2b.2 |
| 147 | OFC | 8 | Transceivers and links | 3.2T/6.4T CWDM ROSA for Co-Packaged Optic Transceiver | 10.1364/ofc.2021.th4a.3 |
| 148 | CLEO | 8 | Modulators | A 30 Gb/s Monolithic Traveling-Wave Amplified Mach-Zehnder Modulator | 10.1364/cleo_si.2021.sw2c.4 |
| 149 | ACP | 8 | Transceivers and links | A 4× 100 Gb/s DWDM Optical Link with all-Silicon Microring Transmitters and Receivers | 10.1364/acpc.2021.t2d.4 |
| 150 | CLEO | 8 | Photodetectors | WDM integrated silicon nano-slab photodetector for short-reach datacom on silicon nitride-on-SOI platform | 10.1364/cleo_at.2021.jw1a.134 |
| 151 | OFC | 8 | Transceivers and links | Silicon Photonics Coherent Optical Subassembly for High-Data-Rate Signal Transmissions | 10.1364/ofc.2021.th5f.2 |
| 152 | CLEO | 8 | Lasers and sources | 1.3 μm regrown quantum-dot distributed feedback lasers on (001) Si: a pathway to scale towards 1 Tbit/s | 10.1364/cleo_si.2021.sm1h.6 |
| 153 | OFC | 8 | Lasers and sources | 8-ch, 160-nm-Wavelength-Range Membrane Laser Array Using Selective Epitaxy on InP-on-Insulator Substrate | 10.1364/ofc.2021.w1b.2 |
| 154 | ACP | 8 | Lasers and sources | Ultra-fast and Highly Efficient 850-nm VCSELs for Next-gen PAM-4 Transceivers | 10.1364/acpc.2021.w3d.4 |
| 155 | OFC | 8 | Switches | Scalable 1×N switch via on-chip tunable metasurface | 10.1364/ofc.2021.th4e.7 |
| 156 | OFC | 8 | Transceivers and links | System Optimization of High-efficiency 400 Gb/s PAM4 Silicon Photonics Transmitter for Data Center Applications | 10.1364/ofc.2021.m3a.4 |
| 157 | CLEO | 8 | Modulators | A high-speed micro-ring modulator for next generation energy-efficient optical networks beyond 100 Gbaud | 10.1364/cleo_si.2021.sf1c.3 |
| 158 | ECOC | 8 | Modulators | Plasmonic-MZM-based Short-Reach Transmission up to 10 km Supporting >304 GBd Polybinary or 432 Gbit/s PAM-8 Signaling | 10.1109/ecoc52684.2021.9606060 |
| 159 | ECOC | 8 | Transceivers and links | 8x 2Gb/s LED-Based Optical Link at 420nm for Chip-to-Chip Applications | 10.1109/ecoc52684.2021.9606135 |
| 160 | OFC | 8 | Transceivers and links | Wide and parallel LED-based optical links using multi-core fiber for chip-to-chip communications | 10.1364/ofc.2021.f3a.1 |
| 161 | ECOC | 8 | Modulators | Plasmonic Graphene Organic Hybrid Phase Modulator with 10 µm Length, >70 GHz Bandwidth and 4.5 dB Insertion Loss | 10.1109/ecoc52684.2021.9605831 |
| 162 | Advanced Photonics Congress | 8 | Modulators | High Modulation Efficiency Segmented Mach-Zehnder Modulator Monolithically Integrated with Linear Driver in 0.25 µm BiCMOS Technology | 10.1364/iprsn.2021.iw1b.1 |
| 163 | OFC | 8 | Transceivers and links | 4.36 Tbit/s Silicon Chip-to-Chip Transmission via Few-Mode Fiber (FMF) using 2D Sub-wavelength Grating Couplers | 10.1364/ofc.2021.m3d.6 |
| 164 | OFC | 8 | Transceivers and links | High-performance 100 Gbaud Coherent Photonic Modules | 10.1364/ofc.2021.f2a.3 |
| 165 | OFC | 8 | Packaging | A New FOWLP Platform for Hybrid Optical Packaging - Demonstration on 100Gbps Transceiver | 10.1364/ofc.2021.m2b.1 |
| 166 | ACP | 8 | Lasers and sources | High-performance thermo-optically tuned multi-channel interference widely tunable laser in TOSA package | 10.1364/acpc.2021.t4a.169 |
| 167 | OFC | 8 | Photodetectors | InP-based PIC integrated with Butt-joint Coupled Waveguide p-i-n PDs for 100GBaud Coherent Networks | 10.1364/ofc.2021.f2c.6 |
| 168 | ECOC | 8 | Transceivers and links | Novel EA-DFB Mode-Switching Transmitter Supporting Continuous Phase Frequency Shift Keying and Intensity Modulation for All-Photonics Network | 10.1109/ecoc52684.2021.9605834 |
| 169 | CLEO | 9 | Other | On-chip lithium niobate optical parametric oscillator with micro-watts threshold | 10.1364/cleo_si.2021.sm4l.5 |
| 170 | CLEO | 9 | Passive components | An efficient nanophotonic source of ultra-broadband entangled photons | 10.1364/cleo_at.2021.jm3f.2 |
| 171 | CLEO | 9 | Other | Visible Wavelength Beam Steering in Silicon Nitride Nanophotonic Phased Arrays with a Supercontinuum Laser | 10.1364/cleo_at.2021.jw1a.22 |
| 172 | CLEO | 9 | Lasers and sources | Mode-locked dark-pulse Kerr combs in normal-dispersion AlGaAs-on-insulator microresonators | 10.1364/cleo_si.2021.stu2g.4 |
| 173 | CLEO | 9 | Lasers and sources | Octave-spanning dissipative Kerr soliton frequency comb in an AlN microring resonator | 10.1364/cleo_qels.2021.ftu2j.8 |
| 174 | IPC | 9 | Passive components | High-Q Slot-Waveguide-Based Ring Resonator on a 3C-SiC-on-Insulator Platform for Ultrasensitive Sensing Applications | 10.1109/ipc48725.2021.9593068 |
| 175 | CLEO | 9 | Passive components | High-Throughput, Multimode Spectroscopy Using Cross-Dispersive Serpentine Integrated Grating Arrays | 10.1364/cleo_si.2021.sf1c.2 |
| 176 | Group IV Photonics | 9 | Other | Wafer level characterization of high channel count Optical Phased Array | 10.1109/gfp51802.2021.9674016 |
| 177 | IPC | 9 | Other | Dispersive OPA at Very Near-Infrared Wavelengths | 10.1109/ipc48725.2021.9592920 |
| 178 | CLEO | 8 | Photodetectors | Record Schottky detector sensitiviy using hybrid plasmonic supermode hybridization | 10.1364/cleo_si.2021.sm1d.1 |
| 179 | OFC | 8 | Lasers and sources | Narrow linewidth and low thermal tuning power thermally tuned multi-channel interference widely tunable semiconductor laser | 10.1364/ofc.2021.w1b.5 |
| 180 | ACP | 8 | Lasers and sources | Wavelength Locking of Multi-Channel Interference Widely Tunable Laser | 10.1364/acpc.2021.t4a.212 |
| 181 | OFC | 8 | Lasers and sources | 25-Gbit/s 100-km Transmission using 1358-nm-wavelength SOA Assisted Extended Reach EADFB Laser (AXEL) for 25 Gbit/s-class PON | 10.1364/ofc.2021.tu1d.7 |
| 182 | CLEO | 8 | Lasers and sources | Ultra-stable 25.5 GHz quantum dot mode-locked frequency comb operating up to 120 °C | 10.1364/cleo_si.2021.sf2f.3 |
| 183 | CLEO | 8 | Passive components | Broadband Adiabatic Couplers in Thin-Film Lithium Niobate On Insulator | 10.1364/cleo_si.2021.sm4l.3 |
| 184 | OFC | 8 | Passive components | Silicon Nitride Bus-Coupled Spiral-Ring Resonator for Dual-Mode Locking Temperature Stabilization | 10.1364/ofc.2021.th4b.5 |
| 185 | OFC | 8 | Passive components | Demonstration of Crosstalk-Free WDM Demultiplexing on Si Nanowire PIC Controlled by Si CMOS ASIC | 10.1364/ofc.2021.tu6a.3 |
| 186 | ACP | 8 | Lasers and sources | Monolithic High Power Master Oscillator Power Amplifier Emitting 2.2 W at 1550 nm | 10.1364/acpc.2021.w1f.3 |
| 187 | ACP | 8 | Passive components | GHz-bandwidth Optical Filters Based on High-order Lithium Niobate Microring Resonators | 10.1364/acpc.2021.w4c.5 |
| 188 | ECOC | 8 | Switches | 36-THz Bandwidth Wavelength Selective Switch | 10.1109/ecoc52684.2021.9606114 |
| 189 | OFC | 8 | Photodetectors | Monolithic Integration of III-V/Si Hybrid MOS Optical Phase Shifter and InGaAs Membrane Photodetector | 10.1364/ofc.2021.f2c.1 |
| 190 | CLEO | 8 | Photodetectors | Sub-millimeter large high-speed photodetector for FSO communications | 10.1364/cleo_si.2021.sw2c.5 |
| 191 | Advanced Photonics Congress | 8 | Modulators | Athermal Travelling Wave Mach-Zehnder Modulators for Optical Interconnects | 10.1364/networks.2021.nef1b.4 |
| 192 | OFC | 8 | Lasers and sources | A Quantum-Dash Dual-Wavelength DFB Laser for Optical Millimeter-Wave Radio-over-Fiber Systems | 10.1364/ofc.2021.w1j.5 |
| 193 | ACP | 8 | Passive components | Ultra-low Loss and Broadband Silicon Photonics 1×2 Multimode Interference Splitter Based on Topology Optimization | 10.1364/acpc.2021.t4a.194 |
| 194 | OFC | 8 | Passive components | Arbitrary Dispersion Compensation of Periodic Waveforms using On-chip Discrete Phase Filters | 10.1364/ofc.2021.th4b.3 |
| 195 | Advanced Photonics Congress | 8 | Switches | Silicon rich silicon nitride for efficient thermo-optic switches | 10.1364/noma.2021.notu2d.5 |
| 196 | CLEO | 8 | Passive components | High Coupling-Efficiency Ridge-Waveguide Gratings on Single Crystal Thin-Film Lithium Niobate (TFLN) | 10.1364/cleo_at.2021.jw1a.78 |
| 197 | CLEO | 8 | Photodetectors | Silicon Nitride Waveguide-Integrated Silicon Photodiodes for Blue Light | 10.1364/cleo_si.2021.sm1a.3 |
| 198 | OFC | 8 | Passive components | An Ultra-Broadband Two-Mode Transverse-Electric Multiplexer in SOI platform | 10.1364/ofc.2021.w6a.10 |
| 199 | CLEO | 8 | Platforms and materials | Low loss Gallium Oxide core/Silica cladding planar waveguide | 10.1364/cleo_si.2021.sth2h.8 |
| 200 | OFC | 8 | Passive components | Orbital Angular Momentum Mode Multiplexing and Data Transmission using a Silicon Photonic Integrated MUX | 10.1364/ofc.2021.f4a.5 |
| 201 | ACP | 8 | Modulators | Broadband Capacitive-Loaded Thin-Film Lithium Niobate Modulator with On-Chip Terminal Resistor | 10.1364/acpc.2021.t1i.5 |
| 202 | CLEO | 8 | Passive components | Compact Broadband Rapid-Adiabatic Polarization Splitter- Rotators in a Monolithic Electronic-Photonic SOI Platform | 10.1364/cleo_si.2021.sw4e.2 |
| 203 | Advanced Photonics Congress | 8 | Photodetectors | Strain Induced Exciton Absorption Shift WS2 Monolayer Integrated Photodetector | 10.1364/noma.2021.nom5b.2 |
| 204 | OFC | 8 | Modulators | 60Gb/s waveguide-coupled O-band GeSi quantum-confined Stark effect electro-absorption modulator | 10.1364/ofc.2021.tu1d.3 |
| 205 | CLEO | 8 | Platforms and materials | Writing Photonic Components in Polymers Using Femtosecond Pulses | 10.1364/cleo_at.2021.ath4p.4 |
| 206 | OFC | 8 | Photodetectors | High-Speed and High Saturation Power Avalanche Photodiode for Coherent Communication | 10.1364/ofc.2021.f2c.5 |
| 207 | IPC | 8 | Passive components | Bandwidth Enhancement of 2x4-MMI-Coupler-Based Optical 90° Hybrid on Silicon-on-Insulator | 10.1109/ipc48725.2021.9592967 |
| 208 | CLEO | 8 | Lasers and sources | Integrated Ge-Sb-S Chalcogenide Raman Laser | 10.1364/cleo_at.2021.jw1a.101 |
| 209 | OFC | 8 | Passive components | Mode-Evolution-based InP/InGaAsP Polarization Rotator with Etching-Stop Layer | 10.1364/ofc.2021.tu1c.2 |
| 210 | ECOC | 8 | Photodetectors | Submillimeter Large High-speed Photodetector for High Optical Alignment Robustness Optical Wireless Communications | 10.1109/ecoc52684.2021.9606165 |
| 211 | ACP | 8 | Lasers and sources | Demonstration of 25 Gb/s NRZ modulated 1.3 μm surface-emitting DFB lasers | 10.1364/acpc.2021.t4a.150 |
| 212 | CLEO | 8 | Lasers and sources | Electrically Injected GeSn Laser on Si Operating up to 110K | 10.1364/cleo_si.2021.sm1h.4 |
| 213 | ECOC | 8 | Passive components | An Ultra-Compact CMOS Compatible MMI based 1310/1550 nm Wavelength (de) Multiplexer | 10.1109/ecoc52684.2021.9606089 |
| 214 | OFC | 8 | Other | Overcoming the Quantum Noise Limit with Continuous-wave Phase-Sensitive Parametric Amplification Based on a Single Integrated Silicon-Nitride Waveguide | 10.1364/ofc.2021.f3a.5 |
| 215 | ACP | 8 | Modulators | 70 Gbit/s Optical NRZ modulation based on Silicon Photonic Crystal Modulator | 10.1364/acpc.2021.t2d.3 |
| 216 | Advanced Photonics Congress | 8 | Lasers and sources | A Thulium-Silicon Hybrid Microdisk Laser | 10.1364/iprsn.2021.jth3a.2 |
| 217 | ECOC | 8 | Passive components | Data Transmission using Orbital Angular Momentum Mode Multiplexing and Wavelength Division Multiplexing with a Silicon Photonic Integrated MUX Chip | 10.1109/ecoc52684.2021.9606096 |
| 218 | ACP | 8 | Lasers and sources | Single-frequency Dual-cavity Laser on Erbium-doped Lithium Niobate on Insulator | 10.1364/acpc.2021.t1i.4 |
| 219 | ACP | 8 | Modulators | Flat Optical Comb Generation Using LNOI-based Dual-parallel Mach-Zehnder Modulator | 10.1364/acpc.2021.w4c.3 |
| 220 | OFC | 8 | Passive components | Mach-Zehnder Interferometer based Endlessly Adaptive Polarization Controller on Silicon-Photonic Platform | 10.1364/ofc.2021.th1a.33 |
| 221 | IPC | 8 | Platforms and materials | Fabrication of Borosilicate glass surface waveguides using a pulsed CO2Laser | 10.1109/ipc48725.2021.9592887 |
| 222 | ACP | 8 | Lasers and sources | Widely Tunable 1.3 μm InGaAlAs/InP DBR Laser | 10.1364/acpc.2021.t4a.204 |
| 223 | CLEO | 8 | Platforms and materials | Inverse Design of Visible Integrated Photonics for an Ultracold Strontium Optical Clock | 10.1364/cleo_si.2021.sf2b.4 |
| 224 | CLEO | 8 | Modulators | Residual Amplitude Modulation Reduction in Integrated Indium Phosphide Phase Modulators | 10.1364/cleo_si.2021.sth4b.3 |
| 225 | CLEO | 8 | Switches | Non-volatile silicon photonic switches based on phase change materials | 10.1364/cleo_at.2021.jtu2p.1 |
| 226 | ACP | 8 | Photodetectors | High-performance waveguide Ge/Si avalanche photodiode with simplified fabrication processes | 10.1364/acpc.2021.t1d.4 |
| 227 | Advanced Photonics Congress | 8 | Passive components | Phase-shifted waveguide Bragg gratings enabled by subwavelength grating structures | 10.1364/iprsn.2021.im2a.4 |
| 228 | CLEO | 8 | Passive components | High quality factor chalcogenide microresonators with low parametric oscillation threshold | 10.1364/cleo_at.2021.jw1a.107 |
| 229 | Advanced Photonics Congress | 8 | Modulators | GHz Plasmonic Broadband ITO MZI Modulator in Si Photonics | 10.1364/iprsn.2021.iw1b.3 |
| 230 | CLEO | 8 | Passive components | Cantilever Edge Coupler for Lithium Niobate On Insulator Platform | 10.1364/cleo_at.2021.jw1a.61 |
| 231 | CLEO | 8 | Photodetectors | 40 G III-V photodetectors on a monolithic InP/SOI platform | 10.1364/cleo_si.2021.sw2c.2 |
| 232 | CLEO | 8 | Lasers and sources | III-V-on-Silicon-Nitride Mode-Locked Laser with 2 pJ On-Chip Pulse Energy | 10.1364/cleo_si.2021.sm1a.1 |
| 233 | ACP | 8 | Platforms and materials | Ultralow-loss compact silicon photonic waveguide spirals | 10.1364/acpc.2021.t1d.3 |
| 234 | CLEO | 8 | Passive components | Integrated gallium nitride microresonators for broadband Kerr comb generation | 10.1364/cleo_si.2021.stu1f.1 |
| 235 | Group IV Photonics | 8 | Passive components | High-Q-factor tellurium oxide clad silicon microring resonators | 10.1109/gfp51802.2021.9673831 |
| 236 | CLEO | 8 | Passive components | Observation of Induced Transparency and Slow Light via Thermo-Optic Effect on a Silicon Chip | 10.1364/cleo_qels.2021.fth1j.4 |
| 237 | CLEO | 8 | Passive components | C and L band 1×12 AWG based on 3-μm SOI platform with 100 GHz channel spacing and low polarization sensitivity | 10.1364/cleo_si.2021.sw4e.7 |
| 238 | ACP | 8 | Transceivers and links | 10 Gb/s bidirectional transmission via exploiting optimized integrated EML-SOA based ONU | 10.1364/acpc.2021.t4a.49 |
| 239 | CLEO | 8 | Passive components | High-efficiency Chirped Grating Couplers on Lithium Niobate on Insulator | 10.1364/cleo_si.2021.sm4l.2 |
| 240 | CLEO | 8 | Photodetectors | Effect of Strain in WS2 Monolayer Integrated Excitonic Photodetector | 10.1364/cleo_at.2021.jtu3a.90 |
| 241 | OFC | 8 | Switches | 8×8 Programmable Multi-Beam Pattern Projection Based on Multicast Silicon Photonic MEMS Switches | 10.1364/ofc.2021.f4a.3 |
| 242 | CLEO | 8 | Passive components | Generation of Multiple Sharp Fano Resonances based on a Silicon Nanobeam-Microring Resonator | 10.1364/cleo_si.2021.stu1f.5 |
| 243 | OFC | 8 | Lasers and sources | High-Power, Low-Noise, and High-Speed 850 nm VCSEL Arrays with for Optical Wireless Transmission | 10.1364/ofc.2021.tu5c.5 |
| 244 | CLEO | 8 | Modulators | Wideband Acousto-Optical Modulation on Suspended Thin-Film Lithium Niobate | 10.1364/cleo_si.2021.sw3h.7 |
| 245 | OFC | 8 | Photodetectors | Multi-channel quantum communication receiver made from waveguide-integrated superconducting nanowire single-photon detectors | 10.1364/ofc.2021.m3b.5 |
| 246 | CLEO | 8 | Platforms and materials | Probing the Limits of Optical Loss in Ion-Sliced Thin-film Lithium Niobate | 10.1364/cleo_si.2021.sth4j.4 |
| 247 | CLEO | 8 | Passive components | Tunable High Quality-Factor Silicon Microring Resonator Driven by High-Mobility Transparent Conductive Oxide | 10.1364/cleo_si.2021.sth1q.3 |
| 248 | IPC | 8 | Passive components | 3D printed microtoroid resonators and nested double spiral waveguides | 10.1109/ipc48725.2021.9593046 |
| 249 | ACP | 8 | Passive components | High Q silicon micro-ring resonator based on elliptical bending waveguides | 10.1364/acpc.2021.t4a.254 |
| 250 | OFC | 8 | Lasers and sources | Tunable DBR Laser with Integrated Optical Isolator | 10.1364/ofc.2021.w1b.6 |
| 251 | CLEO | 8 | Passive components | A 2 × 2 Broadband Athermal Mach-Zehnder Interferometer with Sub-Wavelength Adiabatic Couplers | 10.1364/cleo_at.2021.ath4g.6 |
| 252 | IPC | 8 | Photodetectors | Modeling and Measurement of a HSQ Passivated UTC-PD with a 68.9 GHz Bandwidth | 10.1109/ipc48725.2021.9593051 |
| 253 | Group IV Photonics | 8 | Photodetectors | Compact amorphous-silicon visible-light monitor integrated in silicon nitride waveguides | 10.1109/gfp51802.2021.9673949 |
| 254 | CLEO | 8 | Photodetectors | High Responsivity MoSe2 Photodetector integrated in Si3N4 waveguide for quantum application | 10.1364/cleo_at.2021.jth3a.41 |
| 255 | ACP | 8 | Passive components | Compact athermal silicon Mach-Zehnder interferometer based on bi-level taper | 10.1364/acpc.2021.t4a.275 |
| 256 | Group IV Photonics | 8 | Photodetectors | Engineering Low Dark Current Density for Ge-on-Si Photodiodes | 10.1109/gfp51802.2021.9673841 |
| 257 | CLEO | 8 | Lasers and sources | High power and high beam quality surface grating VCSEL | 10.1364/cleo_si.2021.sth1g.5 |
| 258 | IPC | 8 | Passive components | Multilayer Silicon Nitride Photonic Coupling System for Monolithic Integration of III/V Lasers | 10.1109/ipc48725.2021.9592955 |
| 259 | ACP | 8 | Lasers and sources | High optical feedback tolerance of InAs/GaAs quantum dot distributed feedback lasers | 10.1364/acpc.2021.t4a.186 |
| 260 | OFC | 8 | Modulators | DAC-Less PAM-4 Slow-Light Silicon Photonic Modulator Assisted by Coupled Bragg Grating Resonators | 10.1364/ofc.2021.tu1d.6 |
| 261 | CLEO | 8 | Passive components | Inverse-designed Optical Vortex Beam Emitters | 10.1364/cleo_si.2021.sm4c.2 |
| 262 | CLEO | 8 | Other | 100 dB/cm broadband optical parametric amplification in dispersion engineered nanophotonic lithium niobate waveguides | 10.1364/cleo_si.2021.sf1c.7 |
| 263 | CLEO | 8 | Passive components | Low-channel-crosstalk WDM (de)multiplexer based on Sagnac-grating-assisted cascaded MZIs on SOI | 10.1364/cleo_si.2021.sw4e.5 |
| 264 | OFC | 8 | Photodetectors | High Speed and Low Dark Current InGaAs Photodiodes on CMOS-Compatible Silicon by Heteroepitaxy | 10.1364/ofc.2021.f2c.4 |
| 265 | IPC | 8 | Modulators | Attojoule-per-bit electrical energy consumption optical modulators at 4K and 300K through energy harvesting | 10.1109/ipc48725.2021.9592911 |
| 266 | CLEO | 8 | Modulators | An InP Reflective SOA-EAM for 10 Gb/s Colorless Multi-IFoF/mmWave Fiber-Wireless Uplink in 5G Networks | 10.1364/cleo_si.2021.sw3a.6 |
| 267 | IPC | 8 | Lasers and sources | $16\ \mu \mathrm{m}$ GaAs/AlGaAs Quantum Cascade Laser | 10.1109/ipc48725.2021.9593023 |
| 268 | ACP | 8 | Passive components | Mid-infrared subwavelength grating coupler | 10.1364/acpc.2021.t4a.190 |
| 269 | Advanced Photonics Congress | 8 | Photodetectors | High-Speed Si/Ge Avalanche Photodiodes with Enhanced Responsivity | 10.1364/iprsn.2021.im5a.1 |
| 270 | CLEO | 8 | Switches | Femtojoule, Femtosecond, All-Optical Switching in Integrated Lithium Niobate Photonics | 10.1364/cleo_si.2021.sth1q.7 |
| 271 | IPC | 8 | Photodetectors | Antimonide-Based Avalanche Photodiodes on InP Substrates | 10.1109/ipc48725.2021.9592949 |
| 272 | ECOC | 8 | Transceivers and links | Silicon Photonics Integrated Circuits for Nonlinear Fourier Transform Based Transmission | 10.1109/ecoc52684.2021.9606134 |
| 273 | ECOC | 8 | Passive components | Stable Laser Without a Magneto-optic Isolator | 10.1109/ecoc52684.2021.9605978 |
| 274 | CLEO | 8 | Passive components | High Q-factor microring resonator using local oxidation of silicon (LOCOS) and adiabatic geometry | 10.1364/cleo_at.2021.jth3a.77 |
| 275 | CLEO | 8 | Passive components | Laser Frequency Drift Stabilization using an Integrated Dual-Mode Locking Si3N4 Waveguide Reference Cavity | 10.1364/cleo_si.2021.sth2b.7 |
| 276 | CLEO | 8 | Passive components | Integrated Nonvolatile Phase-shifter Based on Electrically Reconfigurable Low-loss Phase-change Materials | 10.1364/cleo_at.2021.jtu2p.2 |
| 277 | IPC | 8 | Passive components | Electrically Tunable Graphene Organic Hybrid Ring Resonators | 10.1109/ipc48725.2021.9593048 |
| 278 | ACP | 8 | Photodetectors | Silicon-Graphene Heterojunction Waveguide Photodetector with a 3dB-bandwidth of >14 GHz | 10.1364/acpc.2021.t4a.205 |
| 279 | Group IV Photonics | 8 | Passive components | Dynamic Compensation of Nonlinear Phenomena in Silicon Photonic Microring Resonator Filter | 10.1109/gfp51802.2021.9674014 |
| 280 | CLEO | 8 | Modulators | Demonstration of on-chip gigahertz acousto-optic modulation at near-visible wavelengths | 10.1364/cleo_si.2021.sw2c.6 |
| 281 | IPC | 8 | Passive components | Ultra-broadband silicon photonic polarization beam splitter with anisotropic subwavelength grating metamaterials | 10.1109/ipc48725.2021.9592882 |
| 282 | OFC | 8 | Passive components | Silicon Nitride Band Splitter Based on Multimode Bragg Gratings | 10.1364/ofc.2021.f2b.5 |
| 283 | IPC | 8 | Lasers and sources | Sub-mA Threshold Current Vertical Cavity Surface Emitting Lasers with a Simple Fabrication Process | 10.1109/ipc48725.2021.9592977 |
| 284 | ECOC | 8 | Modulators | Ge Ring Modulator Based on Carrier-injection Phaser Shifter Operating at Two Micrometer Band | 10.1109/ecoc52684.2021.9605873 |
| 285 | IPC | 8 | Platforms and materials | High Birefringence in CMOS-compatible ultra-silicon rich nitride vertical slot waveguides | 10.1109/ipc48725.2021.9593027 |
| 286 | OFC | 8 | Passive components | Fabrication-Tolerant Polarization Rotator-Splitter based on Silicon Nitride Platform | 10.1364/ofc.2021.th1a.31 |
| 287 | CLEO | 8 | Passive components | Independently Coupled and PZT Controllable Photonic Integrated Three-Resonator Photonic Molecule | 10.1364/cleo_si.2021.stu1f.7 |
| 288 | ACP | 8 | Passive components | Flat-Top Passband Optical Filters on Lithium Niobate on Insulator (LNOI) | 10.1364/acpc.2021.t4a.210 |
| 289 | ACP | 8 | Photodetectors | Highly reliable and high speed InGaAs PIN photodetector on Si by heteroepitaxy | 10.1364/acpc.2021.w1f.2 |
| 290 | IPC | 8 | Photodetectors | Low noise InGaAs/InP SPAD for fiber-based quantum applications | 10.1109/ipc48725.2021.9593004 |
| 291 | CLEO | 8 | Lasers and sources | Ultra-low threshold quantum cascade laser | 10.1364/cleo_si.2021.stu1h.5 |
| 292 | Advanced Photonics Congress | 8 | Modulators | Magneto-optic Modulator Fabricated Using Polymer-Coated Magnetic Nanoparticles with 4.75dB Extinction Ratio | 10.1364/noma.2021.nof2c.2 |
| 293 | CLEO | 8 | Switches | Up to 50 dB Extinction in Broadband Single-Stage Thermo- Optic Mach-Zehnder Interferometers for Programmable Low-Loss Silicon Nitride Photonic Circuits | 10.1364/cleo_si.2021.sm1a.7 |
| 294 | ACP | 8 | Lasers and sources | Low Timing Jitter (58 fs) 20-GHz Hybrid Mode-Locked Lasers Diodes | 10.1364/acpc.2021.t4a.245 |
| 295 | CLEO | 8 | Lasers and sources | Photonic-Chip-Based Femtosecond Pulse Generator | 10.1364/cleo_si.2021.sm4l.8 |
| 296 | CLEO | 8 | Passive components | Integrated thin-film lithium niobate non-reciprocal circulator | 10.1364/cleo_si.2021.sf1c.6 |
| 297 | CLEO | 8 | Lasers and sources | Amplitude- and frequency-modulated comb laser with sub-kHz RF beat note line width | 10.1364/cleo_si.2021.sf2f.4 |
| 298 | CLEO | 8 | Modulators | Electro Optical Waveguide Based on Embedded Double-Monolayer Graphene Capacitor | 10.1364/cleo_si.2021.sth4b.4 |
| 299 | Advanced Photonics Congress | 8 | Lasers and sources | A Thulium-Doped Tantalum Pentoxide Waveguide Laser | 10.1364/noma.2021.now2a.3 |
| 300 | OFC | 8 | Transceivers and links | Optical Arbitrary Waveform Measurement (OAWM) on the Silicon Photonic Platform | 10.1364/ofc.2021.f2e.6 |
| 301 | Group IV Photonics | 8 | Modulators | Beyond 60-Gbit/s Modulation of Impedance Mismatched Silicon MZI Modulator | 10.1109/gfp51802.2021.9673846 |
| 302 | OFC | 8 | Passive components | Active Compensation of Nonlinear Effects in Silicon Photonic Microring Filters | 10.1364/ofc.2021.th4b.7 |
| 303 | OFC | 8 | Transceivers and links | Demonstration of a Tunable, Broadband Pixel-Array-based Photonic-Integrated-Circuit Receiver for Recovering Two 100-Gbit/s QPSK Orbital-Angular-Momentum Multiplexed Channels | 10.1364/ofc.2021.w7a.2 |
| 304 | CLEO | 8 | Lasers and sources | Fully Integrated Broad-Band High Power Frequency Comb Based on a Multimode Gain Chip | 10.1364/cleo_si.2021.sw4a.6 |
| 305 | CLEO | 8 | Photodetectors | High-performance Silicon/Graphene Photodetector Employing Double Slot Structure | 10.1364/cleo_si.2021.sth5b.2 |
| 306 | Group IV Photonics | 8 | Passive components | Fabrication-tolerant Y-junction for high-performance power division using subwavelength silicon metamaterials | 10.1109/gfp51802.2021.9673896 |
| 307 | OFC | 8 | Passive components | Sub-wavelength Gratings Assisted Ridge Waveguide Surface Couplers on Lithium Niobate Thin Film | 10.1364/ofc.2021.th1a.23 |
| 308 | ACP | 8 | Lasers and sources | Wavelength Tunable Hybrid-Cavity Laser Based on Whispering-Gallery Cavity in Potential for Sensing | 10.1364/acpc.2021.t3d.3 |
| 309 | ACP | 8 | Lasers and sources | Design and Fabrication of High-Power Bottom-Emitting 980-nm VCSELs | 10.1364/acpc.2021.t4a.202 |
| 310 | ACP | 8 | Lasers and sources | Heterogeneous O-Band InAs/GaAs Quantum-Dot Optical Amplifier on Silicon | 10.1364/acpc.2021.w1f.4 |
| 311 | CLEO | 8 | Lasers and sources | Milliwatt Threshold Ultra-Low Linewidth Photonic Integrated Si3N4 Brillouin Laser | 10.1364/cleo_si.2021.sf2o.1 |
| 312 | CLEO | 8 | Lasers and sources | Low Divergence Dual-Grating Distributed Feedback Lasers Operating at 1.0 μm | 10.1364/cleo_si.2021.sw2a.2 |
| 313 | IEDM | 8 | Photodetectors | InGaAs/InP SPAD detecting single photons at 1550 nm with up to 50% efficiency and low noise | 10.1109/iedm19574.2021.9720559 |
| 314 | CLEO | 8 | Switches | Electrical Switching of Nonvolatile Phase-Change Materials for Integrated Photonics: a Comparison | 10.1364/cleo_at.2021.jtu2p.3 |
| 315 | CLEO | 8 | Passive components | Magnetic-free Nitride Optical Isolator on Chip | 10.1364/cleo_si.2021.sf1c.4 |
| 316 | Group IV Photonics | 8 | Switches | Self-Configuring Silicon-Photonic Receiver for Multimode Free Space Channels | 10.1109/gfp51802.2021.9674015 |
| 317 | CLEO | 8 | Passive components | Ultra-high Q Silica Microcavity Fabrication Using Conventional Photolithography Combined with Chemo-Mechanical Polishing | 10.1364/cleo_at.2021.jtu3a.85 |
| 318 | Group IV Photonics | 8 | Lasers and sources | External Cavity Laser with Alignment Tolerant III-V Gain Chip to PIC Edge Coupler in Silicon Nitride | 10.1109/gfp51802.2021.9673967 |
| 319 | Advanced Photonics Congress | 8 | Passive components | Hybrid integration of tantalum pentoxide microresonators on silicon-on-insulator | 10.1364/iprsn.2021.itu2b.4 |
| 320 | Advanced Photonics Congress | 8 | Passive components | Ultra-high extinction-ratio silicon photonic polarization beam splitter with anisotropic metamaterials | 10.1364/iprsn.2021.ith2b.4 |
| 321 | CLEO | 8 | Lasers and sources | Narrow Linewidth, Widely Tunable Integrated Lasers from Visible to Near-IR | 10.1364/cleo_si.2021.sf1b.6 |
| 322 | OFC | 8 | Passive components | Four-mode waveguide crossing via digitized meta-structure | 10.1364/ofc.2021.f2b.3 |
| 323 | CLEO | 8 | Photodetectors | Loop Reflector Assisted Si-Ge Waveguide Avalanche Photodiodes | 10.1364/cleo_si.2021.sw3c.2 |
| 324 | CLEO | 8 | Lasers and sources | Efficient Broadly Tunable Waveguide Lasers in Yb3+:CaF2 Produced by Deep Diamond Saw Dicing | 10.1364/cleo_at.2021.jtu3a.26 |
| 325 | CLEO | 8 | Lasers and sources | Electrically injection-locked quantum dash frequency-modulated comb | 10.1364/cleo_si.2021.sf2f.1 |
| 326 | CLEO | 8 | Photodetectors | Ultrafast Modified Uni-Traveling Carrier Photodiode with 3-dB Bandwidth of 150 GHz | 10.1364/cleo_si.2021.sm1d.3 |
| 327 | CLEO | 8 | Passive components | High efficiency Silicon nitride gratings for fiber-chip coupling in 850-900 nm wavelength. | 10.1364/cleo_at.2021.jw1a.27 |
| 328 | Advanced Photonics Congress | 8 | Platforms and materials | Gallium Arsenide Photonic Integrated Circuit Platform for 1030 nm Applications | 10.1364/iprsn.2021.itu4a.5 |
| 329 | ACP | 8 | Passive components | Ultra-broadband and Efficient Edge-Coupler on LNOI Platform | 10.1364/acpc.2021.w4c.4 |
| 330 | CLEO | 8 | Passive components | Compact, Energy-Efficient, and Low-Loss Thermo-Optic Silicon Optical Phase Shifter | 10.1364/cleo_at.2021.jw1a.137 |
| 331 | Group IV Photonics | 8 | Passive components | High-performance Silicon Photonic Filters based on High-order Adiabatic Elliptical-microrings | 10.1109/gfp51802.2021.9673824 |
| 332 | ACP | 8 | Passive components | Fano Resonance with Sharp Transmittance Slope Based on High-Q Factor Multi-Mode Micro-Ring Resonator | 10.1364/acpc.2021.w2g.3 |
| 333 | Group IV Photonics | 8 | Switches | Fast volatile response in GST/Si waveguides for all-optical modulation | 10.1109/gfp51802.2021.9673955 |
| 334 | CLEO | 8 | Modulators | High-speed Silicon Mach-Zehnder Modulator with Corrugated Waveguides for Data Center Interconnects | 10.1364/cleo_si.2021.sw2c.7 |
| 335 | CLEO | 8 | Lasers and sources | Monolithically integrated laser platform for the mid-infrared | 10.1364/cleo_at.2021.jw1a.46 |
| 336 | CLEO | 8 | Passive components | Athermal WDM (de)multiplexer based on polysilicon cascaded Mach-Zehnder interferometers in bulk CMOS | 10.1364/cleo_si.2021.sw4e.4 |
| 337 | IPC | 8 | Passive components | Wideband apodized phase-shifted subwavelength grating waveguide Bragg grating | 10.1109/ipc48725.2021.9593062 |
| 338 | Group IV Photonics | 8 | Modulators | Broadband mid-infrared integrated electro-optic modulator based on a Schottky diode embedded in a graded SiGe waveguide | 10.1109/gfp51802.2021.9674022 |
| 339 | Group IV Photonics | 8 | Platforms and materials | Low-loss reactive sputter deposited titanium oxide waveguides | 10.1109/gfp51802.2021.9673908 |
| 340 | OFC | 8 | Passive components | Ultra-compact and broadband 3-dB power splitter based on subwavelength grating at 2-μm | 10.1364/ofc.2021.tu1c.5 |
| 341 | Advanced Photonics Congress | 8 | Passive components | Efficient Polarization Rotator for Thick-film Si3N4 Integrated Photonics Platform | 10.1364/iprsn.2021.im4a.5 |
| 342 | CLEO | 8 | Passive components | Low-loss Bi-layer Edge Couplers for Blue Light | 10.1364/cleo_si.2021.sm4c.7 |
| 343 | OFC | 8 | Passive components | High Speed, Low Voltage Polarization Controller Based on Heterogeneous Integration of Silicon and Lithium Niobate | 10.1364/ofc.2021.th1a.12 |
| 344 | CLEO | 8 | Photodetectors | Shot-Noise Limited Hot Electron Bolometer Integrated on Silicon-On-Insulator Photonics | 10.1364/cleo_qels.2021.fw2p.2 |
| 345 | ACP | 8 | Lasers and sources | On-Chip, Optical Injection-Locked III-V/Si Micro-Ring Lasers | 10.1364/acpc.2021.w3d.3 |
| 346 | CLEO | 8 | Modulators | High-performance Bias-drift-free Modulators Based on Heterogeneous Silicon and Lithium Niobate Platform | 10.1364/cleo_si.2021.sm4b.2 |
| 347 | ECOC | 8 | Switches | Multimode Free Space Optical Link Enabled by SiP Integrated Meshes | 10.1109/ecoc52684.2021.9606098 |
| 348 | IPC | 8 | Lasers and sources | Supermode Dynamics for VCSEL Modulation | 10.1109/ipc48725.2021.9592985 |
| 349 | ACP | 8 | Lasers and sources | High power DFB laser integrated with laterally tapered SSC in revers mesa shape | 10.1364/acpc.2021.t4a.209 |
| 350 | CLEO | 8 | Lasers and sources | PT-symmetric double ridge semiconductor lasers emitting at 980 nm | 10.1364/cleo_at.2021.jw1a.161 |
| 351 | CLEO | 8 | Lasers and sources | 320 Gb/s WDM Transmission in Monolithically Integrated Al2O3: Er3+ Spiral Amplifier on Si3N4 | 10.1364/cleo_si.2021.sw2c.3 |
| 352 | OFC | 8 | Passive components | Polarization-transparent FSR-free microring resonator filter with wide hitless tunability | 10.1364/ofc.2021.tu6a.4 |
| 353 | Group IV Photonics | 8 | Passive components | Compact low-loss strip to double-slot waveguide coupler for sensing application | 10.1109/gfp51802.2021.9673948 |
| 354 | ACP | 8 | Lasers and sources | Mode Selection in L40 Photonic Crystal Cavities via Spatially Distributed Pumping | 10.1364/acpc.2021.t4a.198 |
| 355 | IPC | 8 | Lasers and sources | Fully self-contained turn-key soliton microcomb source | 10.1109/ipc48725.2021.9593091 |
| 356 | CLEO | 8 | Platforms and materials | Observation of Stimulated Brillouin Scattering in Ge25Sb10S65 Chalcogenide Waveguides | 10.1364/cleo_si.2021.sm4b.7 |
| 357 | CLEO | 8 | Photodetectors | High Performance Silicon Waveguide Photodetector at Communication Wavelengths by Deep Cooling | 10.1364/cleo_si.2021.sm1d.4 |
| 358 | ACP | 8 | Passive components | Effect of High Energy Irradiation on 3 μm Top Silicon Photonic Passive Devices | 10.1364/acpc.2021.t4a.188 |
| 359 | CLEO | 8 | Lasers and sources | Large Range Athermalisation of Multi-Section Surface Grating Lasers for DWDM-PONs | 10.1364/cleo_at.2021.jth3a.6 |
| 360 | Group IV Photonics | 8 | Platforms and materials | Suspended germanium waveguides with metamaterial lateral cladding for mid-infrared integrated photonics | 10.1109/gfp51802.2021.9673882 |
| 361 | IPC | 8 | Platforms and materials | QWI based on group V inter-diffusion for SOA photonic integration | 10.1109/ipc48725.2021.9592984 |
| 362 | CLEO | 8 | Passive components | Hybrid Chalcogenide-Silicon Subwavelength Grating Waveguides Microring Resonators | 10.1364/cleo_si.2021.sw3c.6 |
| 363 | CLEO | 8 | Lasers and sources | Thulium-Doped Tellurium Oxide Laser for Optical Communication at 2-µm Window | 10.1364/cleo_si.2021.sm1a.6 |
| 364 | CLEO | 8 | Passive components | Compact, Broadband Waveguide Two-Mode (De)-Multiplexers based on Rapid Adiabatic Coupling | 10.1364/cleo_si.2021.sw4e.6 |
| 365 | OFC | 8 | Platforms and materials | Monolithically integrated silicon nitride platform | 10.1364/ofc.2021.th1a.46 |
| 366 | CLEO | 8 | Lasers and sources | Electrically-operated buried-heterostructure nanocavity laser with sub-20 μA threshold current | 10.1364/cleo_si.2021.stu2c.3 |
| 367 | CLEO | 8 | Lasers and sources | III-V-on-Silicon 1-GHz Mode-Locked Lasers Towards Frequency-Comb Applications | 10.1364/cleo_si.2021.sm1h.1 |
| 368 | Group IV Photonics | 8 | Passive components | Thermal-Free Tunable Silicon Microring Resonator Driven by High-Mobility Conducting Oxide | 10.1109/gfp51802.2021.9673825 |
| 369 | ECOC | 8 | Lasers and sources | Novel Semiconductor Optical Amplifier with Large Gain and High Saturation Output Power | 10.1109/ecoc52684.2021.9605952 |
| 370 | CLEO | 7 | Switches | InP Monolithically Integrated 1×8 Broadcast and Select Polarization Insensitive Switch for optical switching systems | 10.1364/cleo_si.2021.stu2q.7 |
| 371 | Group IV Photonics | 7 | Passive components | Buried 3D silicon photonics spot-size convertors | 10.1109/gfp51802.2021.9673849 |
| 372 | OFC | 7 | Transceivers and links | Kerr Comb-Driven Silicon Photonic Transmitter | 10.1364/ofc.2021.th4a.5 |
| 373 | ECTC | 7 | Packaging | Self-assembly and mass reflow of copper bumps for flip-chip hybridization in photonic applications | 10.1109/ectc32696.2021.00046 |
| 374 | IPC | 7 | Lasers and sources | Multiwavelength Membrane Laser Array on Si Using Selective-area Epitaxial Growth | 10.1109/ipc48725.2021.9592983 |
| 375 | Advanced Photonics Congress | 7 | Transceivers and links | Optical data transmission with high spectral efficiency at 44Terabits/s with a soliton crystal micro-comb | 10.1364/sppcom.2021.spm1f.2 |
| 376 | CLEO | 7 | Switches | PAM4 Transmission Experiment and Scalability Simulations on Multi-wavelength Selective Crossbar Switch | 10.1364/cleo_si.2021.stu2q.6 |
| 377 | OFC | 7 | Switches | Experimental Demonstration of a Nanoseconds Optical Switch based Disaggregated Data Center Network | 10.1364/ofc.2021.tu5j.2 |
| 378 | OFC | 7 | Switches | Device Response Time Reduction for Large-Scale and Fast Optical Switching Systems | 10.1364/ofc.2021.tu6a.6 |
| 379 | OFC | 7 | Switches | Fast Optical Switch Utilizing Coherent Detection Enabled by Cooperative Filtering of Transmission Signal and Local Oscillator (LO) Wavelength Sourced from an LO Bank | 10.1364/ofc.2021.w1a.6 |
| 380 | CLEO | 8 | Other | Optical Parametric Oscillator in Thin-Film Lithium Niobate with a 130 µW Threshold | 10.1364/cleo_si.2021.sm4l.6 |
| 381 | CLEO | 8 | Other | Efficient Ultra-broadband Optical Parametric Generation with Picojoule Pulse Energies | 10.1364/cleo_si.2021.sf1b.1 |
| 382 | CLEO | 8 | Platforms and materials | Mid-Infrared Supercontinuum Generation in a Pure Germanium-on-Silicon Ridge Waveguide | 10.1364/cleo_si.2021.sm3j.4 |
| 383 | OFC | 8 | Other | Optical-phased array beam-steering using multi-input slab coupler in silicon nitride waveguides | 10.1364/ofc.2021.w1d.4 |
| 384 | CLEO | 8 | Other | Raman-Kerr Combs in High-Q Chalcogenide Microresonators Coupled to Silicon Waveguides | 10.1364/cleo_si.2021.stu2g.3 |
| 385 | CLEO | 8 | Other | Highly efficient photon pair generation in AlGaAs-on-insulator waveguides | 10.1364/cleo_si.2021.sm1a.4 |
| 386 | CLEO | 8 | Lasers and sources | Octave-spanning lithium niobate soliton microcombs | 10.1364/cleo_si.2021.stu2g.1 |
| 387 | OFC | 8 | Switches | Large-scale Silicon Photonics Focal Plane Switch Array for Optical Beam Steering | 10.1364/ofc.2021.f4a.2 |
| 388 | CLEO | 8 | Other | Entangled Photon Pair Generation from an AlGaAs-on-Insulator Microring Resonator | 10.1364/cleo_qels.2021.fth1o.4 |
| 389 | OFC | 8 | Other | Time-energy Entangled Photon Pairs Generated via SFWM in an AlGaAsOI Ring Resonator | 10.1364/ofc.2021.m3b.1 |
| 390 | ACP | 8 | Other | Silicon Nitride Optical Phased Arrays with Large Beam Steering Range and Small Divergence Angle | 10.1364/acpc.2021.t4a.148 |
| 391 | CLEO | 8 | Other | Two-octaves mid-infrared supercontinuum generation in integrated SiGe waveguides | 10.1364/cleo_si.2021.sm3j.5 |
| 392 | OFC | 8 | Other | Uniform emission of large-scale optical phase arrays with wide wavelength tuning | 10.1364/ofc.2021.w1d.5 |
| 393 | CLEO | 8 | Passive components | Nonlinearity modulated structure in a type-II lithium niobate waveguide by femtosecond laser direct writing | 10.1364/cleo_at.2021.ath2r.5 |
| 394 | ACP | 8 | Platforms and materials | Nonlinearity Enhancement in Organic-Silicon Hybrid Slot Waveguide | 10.1364/acpc.2021.t1d.5 |
| 395 | ECOC | 8 | Other | Compact 1D/2D VCSEL Beam Scanner with Enhanced Field of View and High Resolution | 10.1109/ecoc52684.2021.9605830 |
| 396 | CLEO | 8 | Other | Ultra-low power wavelength conversion via four-wave mixing in a Ge11.5As24Se64.5 chalcogenide microring resonator | 10.1364/cleo_si.2021.stu2g.7 |
| 397 | CLEO | 8 | Photodetectors | Timing Jitter of Fractal Superconducting Nanowire Avalanche Photodetectors in the 2-Micrometer Wavelength Range | 10.1364/cleo_at.2021.jw1a.138 |
| 398 | CLEO | 8 | Other | Fully-Resonant Second Harmonic Generation in Periodically Poled Thin-Film Lithium Niobate | 10.1364/cleo_si.2021.sm4l.7 |
| 399 | Group IV Photonics | 8 | Other | Integrated metamaterial surface-emitting antenna for beam steering applications | 10.1109/gfp51802.2021.9673881 |
| 400 | CLEO | 8 | Other | Design Rules for Low Electrical Power Consumption in Nonlinear Silicon Waveguides with Active Carrier Removal | 10.1364/cleo_at.2021.jth3a.7 |
| 401 | CLEO | 8 | Platforms and materials | Ultra-low-loss photonic circuits with integrated quantum dot single-photon sources | 10.1364/cleo_si.2021.sf2b.5 |
| 402 | ACP | 8 | Other | 512-Channel Optical Phased Array with Large Field of View and High Resolution | 10.1364/acpc.2021.t1i.3 |
| 403 | CLEO | 8 | Other | Bidirectional electro-optic conversion reaching 1% efficiency with thin film lithium niobate | 10.1364/cleo_si.2021.sm4l.4 |
| 404 | CLEO | 8 | Other | Photonic Crystal Optical Parametric Oscillator | 10.1364/cleo_si.2021.sth4o.5 |
| 405 | ACP | 8 | Other | Silicon Optical Phased Array Based on Carrier-depletion Phase Shifters | 10.1364/acpc.2021.t4a.149 |
| 406 | ECOC | 8 | Modulators | Novel Single-Sideband Modulator in Silicon on Insulator Technology with Widely Tunable Carrier-to-Sideband Ratio for Broadband RF Signals | 10.1109/ecoc52684.2021.9606088 |
| 407 | CLEO | 8 | Other | A high-cooperativity, nano-optomechanical system comprised of high stress Si3N4 | 10.1364/cleo_qels.2021.fth2p.6 |
| 408 | CLEO | 8 | Other | Bright Quantum Dot Single-Photon Source at 1.55 μm Heterogeneously Integrated on Si | 10.1364/cleo_si.2021.sm1q.2 |
| 409 | Group IV Photonics | 8 | Other | Mid-infrared supercontinuum generation in suspended silicon rib waveguides | 10.1109/gfp51802.2021.9673903 |
| 410 | ACP | 8 | Other | Demonstration of stimulated Brillouin scattering in low-loss chalcogenide waveguides | 10.1364/acpc.2021.t1d.2 |
| 411 | CLEO | 8 | Lasers and sources | Broadband Dual-Pumped Normal-GVD Kerr Combs | 10.1364/cleo_si.2021.sw4a.4 |
| 412 | IPC | 7 | Modulators | Acousto-optic modulation in lithium niobate on silicon nitride heterogeneous waveguides | 10.1109/ipc48725.2021.9592917 |
| 413 | CLEO | 7 | Lasers and sources | Topological insulator vertically-emitting laser array | 10.1364/cleo_qels.2021.fth4h.1 |
| 414 | CLEO | 7 | Lasers and sources | Room temperature electrically pumped topological insulator laser based on quantum spin Hall effect | 10.1364/cleo_si.2021.sth1g.4 |
| 415 | IPC | 7 | Lasers and sources | Edge Emitting 1st Order DFB Lasers from Metal-Halide Perovskite by Nanoimprint Lithography | 10.1109/ipc48725.2021.9593071 |
| 416 | OFC | 7 | Lasers and sources | AlGaInAs MQW Laser Regrowth on Heterogenerous InP- on-SOI : Performance for Different Silicon Cavity Designs | 10.1364/ofc.2021.w1b.1 |
| 417 | CLEO | 7 | Passive components | Low-loss Non-volatile Phase-change Integrated Photonics at 1550nm and 750nm | 10.1364/cleo_si.2021.sth2h.6 |
| 418 | IPC | 7 | Passive components | Impact of devices manufacturing variability on the spectral parameters of silicon ring resonators | 10.1109/ipc48725.2021.9592857 |
| 419 | IPC | 7 | Platforms and materials | Phase change reconfigurable nanophotonics on a foundry-processed SOI platform | 10.1109/ipc48725.2021.9593078 |
| 420 | ECTC | 7 | Passive components | Backside cavities for thermal tuning optimization of silicon ring resonators | 10.1109/ectc32696.2021.00264 |
| 421 | IPC | 7 | Packaging | Femtosecond laser written Bragg grating sensors with passive fiber alignment structures in fused silica | 10.1109/ipc48725.2021.9593075 |
| 422 | CLEO | 7 | Modulators | Synthetic Pockels Modulators in Silicon | 10.1364/cleo_si.2021.sth1q.2 |
| 423 | Group IV Photonics | 7 | Platforms and materials | Fabrication-Robust Silicon Photonics Platform in Standard 220 nm Silicon Processes | 10.1109/gfp51802.2021.9674005 |
| 424 | Group IV Photonics | 7 | Modulators | Dynamics of a silicon ring modulator and demonstration of a frequency comb | 10.1109/gfp51802.2021.9673816 |
| 425 | CLEO | 7 | Passive components | >30 dB Suppression of Intrinsic Backscattering in Whispering-Gallery-Mode Microresonators | 10.1364/cleo_si.2021.stu1f.2 |
| 426 | CLEO | 7 | Photodetectors | Impedance-matched differential SNSPDs for practical photon counting with sub-10 ps timing jitter | 10.1364/cleo_qels.2021.fw2p.1 |
| 427 | Advanced Photonics Congress | 7 | Passive components | Demonstration of an Integrated Optical Equalizer for Direct Detection Links | 10.1364/sppcom.2021.sptu4d.4 |
| 428 | OFC | 7 | Lasers and sources | Broadband Dynamic Injection-Locking Performance of Fabry-Perot LD and Its Application to Coherent Homodyne Receiver | 10.1364/ofc.2021.f2a.5 |
| 429 | ECOC | 7 | Photodetectors | Ultra-Low Noise Balanced Receiver with >20 dB Quantum-to-Classical Noise Clearance at 1 GHz | 10.1109/ecoc52684.2021.9606023 |
| 430 | OFC | 7 | Passive components | Integrated-optic gate-free tunable filter for demultiplexing various channel symbol rate OFDM signals | 10.1364/ofc.2021.tu1c.7 |
| 431 | CLEO | 7 | Lasers and sources | Lasing from TM mode photonic crystal nanobeam cavity | 10.1364/cleo_si.2021.sth4o.7 |
| 432 | Advanced Photonics Congress | 7 | Passive components | Dispersion Management of Periodic Signals using On-chip Dispersive Phase Filters | 10.1364/iprsn.2021.im1b.6 |
| 433 | CLEO | 7 | Other | Actuation bandwidth extension of an integrated piezo-optomechanical nanophotonic device | 10.1364/cleo_si.2021.stu4d.7 |
| 434 | IPC | 7 | Packaging | Sub-micron-accuracy automated position and rotation registration method for transferred devices | 10.1109/ipc48725.2021.9592935 |
| 435 | ECOC | 7 | Passive components | Polarization Transparent Add-Drop Multiplexer with Hitless Tuneability | 10.1109/ecoc52684.2021.9605902 |
| 436 | CLEO | 7 | Lasers and sources | Control of VCSEL polarization via built-in gratings | 10.1364/cleo_at.2021.jtu3a.161 |
| 437 | ECOC | 7 | Lasers and sources | Wavelength Tunable Directly Modulated Laser for TWDM Applications | 10.1109/ecoc52684.2021.9606065 |
| 438 | ACP | 7 | Photodetectors | High-CMRR Balanced Detection Module Based on Complementary Photodetectors | 10.1364/acpc.2021.t4a.196 |
| 439 | OFC | 7 | Photodetectors | Dual M-Layers Avalanche Photodiodes with Extremely Wide Dynamic Ranges and Ultra-High Bandwidth-Responsivity Product Performances in FMCW Lidar Systems | 10.1364/ofc.2021.f2c.7 |
| 440 | CLEO | 7 | Lasers and sources | Towards milli-Hertz laser frequency noise on a chip | 10.1364/cleo_si.2021.sf2o.2 |
| 441 | CLEO | 7 | Passive components | Metallic Grating Couplers – Broadband and Efficient | 10.1364/cleo_si.2021.sm4c.5 |
| 442 | IPC | 7 | Lasers and sources | Linewidth and Cavity Feedback in Photonic Crystal Surface Emitting Lasers | 10.1109/ipc48725.2021.9593049 |
| 443 | OFC | 7 | Passive components | Integrated Tunable Sideband Suppressor for Application of Remote Optical Carrier Reuse | 10.1364/ofc.2021.w1a.2 |
| 444 | CLEO | 7 | Passive components | Fully Reconfigurable Coupled-Resonator Optical Waveguides (CROWs) with 10 nW Static Power MEMS | 10.1364/cleo_si.2021.sth1q.5 |
| 445 | CLEO | 7 | Passive components | Ultra-broadband Nanophotonics via Adaptive Inverse Design | 10.1364/cleo_si.2021.sf2b.3 |
| 446 | CLEO | 7 | Modulators | Semiconductor optical amplifier (SOA) integrated electroabsorption modulator (EAM) for dispersion and amplitude compensation in long-distance optical fiber transmission | 10.1364/cleo_si.2021.sf2d.2 |
| 447 | CLEO | 7 | Switches | Experimental Demonstration of Remotely Controlled and Powered Optical Switching Based on Laser-Delivered Bias and Control Signals | 10.1364/cleo_si.2021.sth1f.7 |
| 448 | Advanced Photonics Congress | 7 | Platforms and materials | Transfer-printing enables multi-material assembly of integrated photonic systems | 10.1364/iprsn.2021.im2a.2 |
| 449 | ACP | 7 | Passive components | High-efficiency Thermo-optical Phase Shifter using Wave-vector and Polarization Multiplexing | 10.1364/acpc.2021.w2g.2 |
| 450 | OFC | 6 | Transceivers and links | Novel Link Architecture Minimizing Thermal Energy Dissipation for Cryogenic Optical Interconnects | 10.1364/ofc.2021.f2e.3 |
| 451 | OFC | 6 | Packaging | Polymer Waveguide-coupled Co-packaged Silicon Photonics-die Embedded Package Substrate | 10.1364/ofc.2021.th4a.1 |
| 452 | OFC | 6 | Modulators | High Temperature Performance of Heterogeneous MOSCAP Microring Modulators | 10.1364/ofc.2021.th5a.1 |
| 453 | OFC | 6 | Transceivers and links | Low power consumption silicon photonics datacenter interconnects enabled by a parallel architecture | 10.1364/ofc.2021.w6a.3 |
| 454 | ACP | 6 | Switches | Calibration-Free 2 x2 Mach-Zehnder Switches with Ultralow-Loss MMI Couplers | 10.1364/acpc.2021.w2g.4 |
| 455 | ACP | 6 | Packaging | Thermal Analysis and Hybrid Packaging Design of SOI Based All Optical Signal Processing Chip | 10.1364/acpc.2021.t4a.228 |
| 456 | ECTC | 6 | Packaging | Reliability of 3D-Opto-MID Packages for Asymmetric Optical Bus Couplers | 10.1109/ectc32696.2021.00014 |
| 457 | CLEO | 6 | Transceivers and links | Inverse-designed optical link for chip-to-chip communication | 10.1364/cleo_si.2021.sm4c.4 |
| 458 | OFC | 6 | Switches | 5.5%-Δ-PLC/Silicon Photonics Hybrid Wavelength MUX/DEMUX-and-Switch Device | 10.1364/ofc.2021.w1a.4 |
| 459 | IEDM | 8 | Other | Reconfigurable Si-based Active Metasurface with Ultra Low Loss and Crosstalk for LiDAR | 10.1109/iedm19574.2021.9720580 |
| 460 | VLSI Symposia | 8 | Other | Fully Integrated Electronic-Photonic Ultrasound Receiver Array for Endoscopic Imaging Applications in a Zero-Change 45nm CMOS-SOI Process | 10.23919/vlsicircuits52068.2021.9492412 |
| 461 | OFC | 7 | Other | Robust polarization-insensitive C & L band FOPA with >17dB gain for both WDM and bursty traffic | 10.1364/ofc.2021.m5b.3 |
| 462 | ECOC | 7 | Other | Polarization- insensitive fibre optic parametric amplifier with gain bandwidth of 35 nm in L-band | 10.1109/ecoc52684.2021.9605891 |
| 463 | CLEO | 7 | Other | Stimulated Raman Scattering in a Tapered Submicron Silicon Core Fiber | 10.1364/cleo_si.2021.sth5a.3 |
| 464 | OFC | 7 | Other | Hollow Core NANFs with Five Nested Tubes and Record Low Loss at 850, 1060, 1300 and 1625nm | 10.1364/ofc.2021.f3a.4 |
| 465 | ECOC | 7 | Lasers and sources | First Experimental Mach-Zehnder FOPA for Polarization- and Wavelength-Division-Multiplexed Signals | 10.1109/ecoc52684.2021.9605811 |
| 466 | OFC | 7 | Other | Record-Low-Loss 83 μm2 Effective Area Fiber and Transmission of 40x369 Gb/s Channels over a Trans-Atlantic Submarine Link with 101 km Spans | 10.1364/ofc.2021.m5e.3 |
| 467 | OFC | 7 | Other | FIFO-less Core-pump Combiner for Multicore Fiber Amplifier | 10.1364/ofc.2021.m3d.3 |
| 468 | OFC | 7 | Other | Dual-Polarization C+L-Band Wavelength Conversion in a Twin-Core Highly Nonlinear Fibre | 10.1364/ofc.2021.m5b.4 |
| 469 | ECOC | 7 | Other | Record (60) Uncoupled Modes in A Step-Index Fiber due to A New Light Guidance Mechanism: Topological Confinement | 10.1109/ecoc52684.2021.9606128 |
| 470 | CLEO | 7 | Other | A Novel Approach to Reduce Attenuation Loss in Silica-based Microstructured Optical Fibers | 10.1364/cleo_at.2021.jw1a.179 |
| 471 | CLEO | 7 | Other | Exceptionally high coupling of light into optical fibers via all-dielectric nanostructures | 10.1364/cleo_si.2021.sm1p.4 |
| 472 | ECOC | 7 | Other | 180µm-Coated Bend-Insensitive Fiber and Micro-Duct Cable | 10.1109/ecoc52684.2021.9605885 |
| 473 | ECOC | 7 | Other | Experimental Demonstration of Amplifying 14 Orbital Angular Momentum Modes in Ring-Core Erbium-Doped Fiber with High Modal Gain | 10.1109/ecoc52684.2021.9605936 |
| 474 | OFC | 7 | Other | Optimization of a Hybrid EDFA-Raman C+L Band Amplifier through Neural-Network Models | 10.1364/ofc.2021.tu1e.5 |
| 475 | OFC | 7 | Lasers and sources | O+E Band BDFA with Flattop 116 nm Gain Bandwidth Pumped with 250 mW at 1256 nm | 10.1364/ofc.2021.tu1e.4 |
| 476 | CLEO | 7 | Packaging | Angled interconnection between standard single-mode fiber and nested nodeless antiresonant fibers | 10.1364/cleo_si.2021.stu1q.5 |
| 477 | OFC | 7 | Lasers and sources | Giant Brillouin Amplification in Gas Using Hollow-core Fiber | 10.1364/ofc.2021.tu1e.7 |
| 478 | ACP | 7 | Lasers and sources | 1.65 μm Pulsed Fiber Laser Source based on Deuterium- filled Hollow-core Photonic Crystal Fibers | 10.1364/acpc.2021.t4a.2 |
| 479 | ECOC | 7 | Other | Transfer Matrix Characterization and Mode-Dependent Loss Optimization of Packaged 7-Core Coupled-Core EDFA | 10.1109/ecoc52684.2021.9605897 |
| 480 | CLEO | 7 | Other | Ultra-narrow Tunable Dip in the Brillouin Gain Spectrum of Spun Birefringent Fiber | 10.1364/cleo_si.2021.sm4k.4 |
| 481 | CLEO | 7 | Lasers and sources | Efficient 976 nm laser based on an all-solid and large-mode-area multicore Yb-doped fiber | 10.1364/cleo_si.2021.stu4a.4 |
| 482 | CLEO | 7 | Other | Fabrication and characterization of Iodine Vapor Photonic Microcell | 10.1364/cleo_si.2021.sth1a.3 |
| 483 | IPC | 7 | Lasers and sources | Narrow Line width and single frequency Raman amplification of distributed feedback laser diode at 1654nm | 10.1109/ipc48725.2021.9592994 |
| 484 | ACP | 7 | Passive components | Inscription of narrow-bandwidth flat-top optical filter based on multi-phase-shifted fiber Bragg grating using Ar+ laser | 10.1364/acpc.2021.t4a.7 |
| 485 | ACP | 7 | Other | C-band Seven-core Erbium Doped Fiber Amplifier | 10.1364/acpc.2021.t4a.272 |
| 486 | ACP | 7 | Lasers and sources | Octave-spanning frequency comb generation based on a dual-mode square microlaser and a Brillouin fiber loop | 10.1364/acpc.2021.w2e.4 |
| 487 | ACP | 7 | Passive components | LP01-LP31 Mode Converter based on Helical Long-Period Grating Inscribed in Six-Mode Fiber using CO2-Laser | 10.1364/acpc.2021.t2a.2 |
| 488 | OFC | 7 | Packaging | Low-Loss Three-Dimensional Fan-in/Fan-out Devices for Multi-Core Fiber Integration | 10.1364/ofc.2021.th1a.37 |
| 489 | ACP | 7 | Lasers and sources | S-band single-longitudinal-mode fiber laser with ultra-narrow linewidth, ultra-high OSNR and high stability | 10.1364/acpc.2021.w3a.3 |
| 490 | CLEO | 7 | Lasers and sources | Laser Diodes as Reliable Pump Source for Space-Borne Methane Remote Sensing Lidar System | 10.1364/cleo_at.2021.jtu3a.108 |
| 491 | CLEO | 7 | Lasers and sources | Broad-range self-sweeping linearly polarized Ho-doped fiber laser | 10.1364/cleo_at.2021.jw1a.121 |
| 492 | IPC | 7 | Passive components | An Antiresonant Hollow-Core Fiber In-Line Bandpass Optical Filter | 10.1109/ipc48725.2021.9593016 |
| 493 | CLEO | 7 | Lasers and sources | Zero-dispersion soliton generation in a high-Q fiber Fabry-Pérot microresonator | 10.1364/cleo_si.2021.sw2h.6 |
| 494 | ACP | 7 | Lasers and sources | A High Slope Efficiency Ring-cavity Single-frequency Fiber Laser Based on Yb: YAG Crystal-derived Silica Fiber | 10.1364/acpc.2021.w3a.2 |
| 495 | CLEO | 7 | Other | Light Guidance Based on Topological Confinement Yielding Fiber Mode Counts Exceeding 50 | 10.1364/cleo_si.2021.sm1f.4 |
| 496 | Advanced Photonics Congress | 7 | Lasers and sources | Tunable Hybrid Silicon-Fiber Laser at 2 µm | 10.1364/iprsn.2021.iw3a.6 |
| 497 | OFC | 7 | Lasers and sources | Parametric frequency comb generation using silicon core fiber | 10.1364/ofc.2021.m5b.5 |
| 498 | CLEO | 7 | Packaging | Quantum Dot Single-Photon Emission Coupled into Single-Mode Fibers with 3D Printed Micro-Objectives | 10.1364/cleo_at.2021.atu2s.5 |
| 499 | ECOC | 7 | Packaging | 110GHz Through-Silicon Via’s Integrated in Silicon Photonics Interposers for Next-Generation Optical Modules | 10.1109/ecoc52684.2021.9605927 |
| 500 | ECTC | 7 | Packaging | Low ESL High Voltage Si-IPD as Enabler for 140 W LD Output and Less 1 ns FWHM LiDAR Module | 10.1109/ectc32696.2021.00051 |

## Industry and invited talks for the talk-ingest route (not in the selection)

| Conference | Score | Title | Id |
|---|---|---|---|
| ECOC | 6 | Live Network Demonstration of Point-to-Multipoint Coherent Transmission for 5G Mobile Transport over Existing Fiber Plant | 10.1109/ecoc52684.2021.9605901 |
| ECTC | 0 | Heterogeneous Integration of a Compact Universal Photonic Engine for Silicon Photonics Applications in HPC | 10.1109/ectc32696.2021.00052 |
| OFC | 0 | High Baud Rate Modulation: Applications for Next-Generation Backbone Networks | 10.1364/ofc.2021.f4g.1 |
| OFC | 0 | Overview and Future Challenges on III-V Integration Technologies in Silicon Photonics Platform | 10.1364/ofc.2021.m5a.1 |
| OFC | 0 | (Invited) Google Fiber Deployments: Lessons Learned and Future Directions | 10.1364/ofc.2021.th4h.2 |
| OFC | 0 | Challenges and Opportunities of Directly Modulated Lasers in Future Data Center and 5G Networks | 10.1364/ofc.2021.tu1b.3 |
