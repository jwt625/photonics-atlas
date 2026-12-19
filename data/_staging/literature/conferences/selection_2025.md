# Conference selection 2025 (DevLog-043)

Written by `scripts/conf_prefilter.py select --year 2025 --top 500` from the scored batches (git-ignored `cache/literature/conf_scoring/2025/`). Rule: score 7+ eligible (8+ for records without an abstract, 6+ for core interconnect and packaging records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated conditions, stated numbers; floors of 45 packaging and 25 link-circuit papers measured with optics, up to the eligible supply; at most 30 % per topic; 4 per last author per topic below score 9. Papers already in the atlas are not candidates (counted below). Rerunning overwrites this file.

Selected 500 of 4313 scored records; lowest selected score 7.

| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |
|---|---|---|---|---|---|
| CLEO | 1544 | 179 | 234 | 134 | 7 |
| OFC | 782 | 122 | 158 | 114 | 2 |
| ECOC | 529 | 100 | 129 | 87 | 2 |
| ACP | 668 | 82 | 109 | 73 | 1 |
| IPC | 341 | 40 | 47 | 31 | 1 |
| Silicon Photonics Conference | 83 | 33 | 41 | 28 | 0 |
| Advanced Photonics Congress | 264 | 14 | 17 | 11 | 0 |
| ECTC | 28 | 11 | 11 | 11 | 9 |
| VLSI Symposia | 17 | 5 | 5 | 5 | 0 |
| IEDM | 37 | 5 | 6 | 4 | 1 |
| ISSCC | 20 | 2 | 3 | 2 | 0 |
| Total | 4313 | 593 | 760 | 500 | 23 |

| Topic | Eligible | Selected |
|---|---|---|
| Lasers and sources | 185 | 116 |
| Modulators | 118 | 108 |
| Passive components | 159 | 94 |
| Transceivers and links | 64 | 54 |
| Photodetectors | 45 | 40 |
| Packaging | 33 | 33 |
| Platforms and materials | 41 | 22 |
| Switches | 32 | 17 |
| Circuits for optical links | 13 | 12 |
| Other | 70 | 4 |

## Selected papers

| # | Conference | Score | Topic | Title | Id |
|---|---|---|---|---|---|
| 1 | ECOC | 10 | Circuits for optical links | Net Bitrate of $2.52-Tb/s/\lambda$ 120-km Single-Channel Transmission and $>\text{2-Tb/s/}\lambda \text{ 1040-km}$ WDM Transmission using InP-DHBT-Based All-Electronically Multiplexed 248-GBd Transmitter | 10.1109/ecoc66593.2025.11263002 |
| 2 | ECOC | 10 | Packaging | Photonic Integrated Circuit CPO Module with Polymer Waveguides for Optical PCIe Transmission | 10.1109/ecoc66593.2025.11263050 |
| 3 | IPC | 10 | Packaging | Integrated, Heat Resistant, Glass Waveguides with 0.01 \text{dB}/\text{cm}$ Bend Loss for $50-\mu \mathrm{m}$ Pitch Conversion in High-Density Optical Interconnects | 10.1109/ipc65510.2025.11282159 |
| 4 | ECOC | 10 | Modulators | Multi-Functional Heterogeneously Integrated TFLN on Silicon Photonics Platform Enabling $540 \text{Gbps} / \text{lane}$ Imdd Transmission With 0.9 Vpp Driving Voltage | 10.1109/ecoc66593.2025.11262939 |
| 5 | ECTC | 10 | Packaging | Large-Scale Glass Waveguide Circuit for Board-Level Optical Interconnects Between Faceplate and Co-Packaged Optical Transceivers | 10.1109/ectc51687.2025.00016 |
| 6 | ECOC | 10 | Modulators | First Demonstration of MRM on Low-Loss SiN-SOI Platform for High-Density and Low-Power Optical Interconnection | 10.1109/ecoc66593.2025.11263030 |
| 7 | IEDM | 10 | Modulators | Heterogeneous Integration of Performant Lithium Niobate-On-Silicon Micro-Ring Modulator by High-Precision Micro-Transfer Printing | 10.1109/iedm50572.2025.11353731 |
| 8 | ECOC | 10 | Transceivers and links | Hybrid Integrated 1.6T 2xFR4 Transmitter PIC Using a CMOS Based Optical Interposer ™ | 10.1109/ecoc66593.2025.11263191 |
| 9 | CLEO | 10 | Modulators | Scalable-manufactured of Lithium-Tantalate-on-Insulator (LTOI) Mach-Zehnder Modulators | 10.1364/cleo_si.2025.ss183_3 |
| 10 | ECOC | 10 | Circuits for optical links | 651-Gb/s Net Bitrate IMDD Transmission Using Electrical Bandwidth Multiplexing and Demultiplexing Techniques Based on Ultra-Broadband InP-DHBT Mixers | 10.1109/ecoc66593.2025.11262960 |
| 11 | Advanced Photonics Congress | 10 | Lasers and sources | Ultrafast tunable photonic integrated extended-DBR Pockels laser | 10.1364/iprsn.2025.im2a.2 |
| 12 | ECOC | 10 | Lasers and sources | Directly Modulated $1.55 \ \mu\text{m}$-Wavelength Photonic-Crystal Surface-Emitting Lasers for Free-Space Optical Communication | 10.1109/ecoc66593.2025.11263226 |
| 13 | CLEO | 10 | Modulators | A Carrier Injection Mode O-Band Mach-Zehnder Modulator with 0.02 V·mm VπL in 45nm Monolithic CMOS-SOI Process | 10.1364/cleo_si.2025.ss187_3 |
| 14 | ACP | 10 | Photodetectors | Ultra-High Sensitivity 50G-Class APD Based on a Microhole Array Metasurface for High-Speed PON Applications | 10.1109/acp66871.2025.11350586 |
| 15 | Silicon Photonics Conference | 10 | Lasers and sources | Two-step Transfer Printed Vernier Laser on Commercial Silicon Nitride Platform | 10.1109/siphotonics64386.2025.10985117 |
| 16 | ECOC | 10 | Lasers and sources | Scalable Multi-Band Narrow Linewidth Operation by a Single-Chip Tunable Laser with InP/Si Heterogeneous Integration | 10.1109/ecoc66593.2025.11262950 |
| 17 | CLEO | 10 | Lasers and sources | Ultrafast tunable photonic integrated extended-DBR Pockels laser | 10.1364/cleo_at.2025.aa122_8 |
| 18 | CLEO | 9 | Modulators | O-Band Lithium-Tantalate-on-Insulator (LTOI) Mach-Zehnder Modulators (MZM) Operating at Line Rates of 480 Gbit/s | 10.1364/cleo_si.2025.ss183_2 |
| 19 | ECOC | 9 | Modulators | An AI-Accelerated Silicon Slow-Light Modulator Chip for 400 Gbps PAM-4 with a Total Data Capacity of 3.2 Tbps | 10.1109/ecoc66593.2025.11263446 |
| 20 | CLEO | 9 | Lasers and sources | 200-Gbps Directly Modulated 1060 nm Single-Mode VCSEL with Metal-aperture Coupled Cavity Achieving a Record Data-rate and Link-length Product of 400-Gbps·km | 10.1364/cleo_si.2025.ss126_1 |
| 21 | Silicon Photonics Conference | 9 | Photodetectors | Record 52.8 GHz 3-dB Bandwidth GeSn Photodiode Enabling 100 Gbps at 2 μm for Optical Interconnects | 10.1109/siphotonics64386.2025.10985464 |
| 22 | ECOC | 9 | Modulators | Driver-Free and Bias-Free 112 Gb/S NRZ O-Band Silicon Microring Modulator with 95 GHz Bandwidth | 10.1109/ecoc66593.2025.11263342 |
| 23 | OFC | 9 | Transceivers and links | Experimental Demonstration of 2×112Gbit/s PM-PAM4 IM/DD System using TFLN Polarization Controller | 10.1364/ofc.2025.w1e.5 |
| 24 | OFC | 9 | Switches | Monolithically Integrated Ultra-dense Polarization Insensitive 8x8 InP Switch for Optical Networks | 10.1364/ofc.2025.m2k.4 |
| 25 | ECOC | 9 | Transceivers and links | Ultra-High-Capacity (288 Channel, 30 Tbit/S) Diverse Space-Division Multiplexing (MCF, FMF, OAM, SMF) Fiber-Chip-Fiber Optical Data Transmission and Signal Processing System Using 2D/3D Heterogeneous Integrated Photonics Chips | 10.1109/ecoc66593.2025.11263292 |
| 26 | OFC | 9 | Lasers and sources | DSP-free 500-meter Single-mode Fiber Transmission with Record High Bandwidth 1060nm Intra-cavity Metal-aperture Coupled-cavity VCSEL | 10.1364/ofc.2025.m3k.7 |
| 27 | ECOC | 9 | Modulators | Highly Efficient Homodyne Cryogenic Readout Link Based on a Silicon-Organic Hybrid (SOH) Phase Modulator | 10.1109/ecoc66593.2025.11263365 |
| 28 | ECOC | 9 | Transceivers and links | Silicon Photonic Integrated Carrier-Extracted Self-Coherent Detection Receiver Based on a Second-Order CROW Filter for Short-Reach Interconnects | 10.1109/ecoc66593.2025.11263256 |
| 29 | ACP | 9 | Modulators | 62 GHz Silicon Photonic Lumped Mach-Zehnder Modulator with Passive RC Equalizer | 10.1109/acp66871.2025.11350492 |
| 30 | ECOC | 9 | Transceivers and links | 60 Gbaud NRZ Transmission with 0.94 PJ/b Direct-Drive Optical Transmitter Using SM 1060 NM VCSEL Over 5 KM SMF | 10.1109/ecoc66593.2025.11263225 |
| 31 | OFC | 9 | Photodetectors | 230 GHz MUTC Photodiodes Integrated on Thin-film Lithium Niobate | 10.1364/ofc.2025.m2k.7 |
| 32 | OFC | 9 | Transceivers and links | Monolithical Equalization-Modulation In Optical Transmitter For High-rate Data Link | 10.1364/ofc.2025.tu2j.6 |
| 33 | ECOC | 9 | Passive components | A Fully Reconfigurable Integrated CWDM (de)Multiplexer with a 250nm Operational Bandwidth | 10.1109/ecoc66593.2025.11262986 |
| 34 | OFC | 9 | Transceivers and links | Burst-Mode Coherent PON Upstream with Rapid Wavelength Measurement and Fast Local Oscillator Tuning Over 20 nm | 10.1364/ofc.2025.th4c.5 |
| 35 | Silicon Photonics Conference | 9 | Modulators | Microring Modulator-Based O-Band Coherent Transmission: 400-Gbps Net Rate per Polarization | 10.1109/siphotonics64386.2025.10985070 |
| 36 | OFC | 9 | Modulators | Silicon-Organic Hybrid (SOH) Mach-Zehnder Modulator (MZM) for Single-Carrier IMDD Line Rates of 500 Gbit/s and Beyond | 10.1364/ofc.2025.m4k.1 |
| 37 | ECOC | 9 | Transceivers and links | An Ultra-Compact 50-Gbaud × 16-Channel CPO Transceiver Employing a 1060-nm Single-Mode VCSEL Array and Multicore Fibres | 10.1109/ecoc66593.2025.11263436 |
| 38 | IPC | 9 | Modulators | Traveling-Wave SiP Mach-Zehnder Modulator for Beyond Net 263 Gb/s Transmission in O-Band | 10.1109/ipc65510.2025.11282287 |
| 39 | Silicon Photonics Conference | 9 | Modulators | Full Short-wave Infrared High-speed Thin-film Lithium Niobate Electro-optic Modulator | 10.1109/siphotonics64386.2025.10985297 |
| 40 | OFC | 9 | Passive components | 7×100 Gb/s Multicore Fiber Link Enabled by an Inverse-Designed Dual-Polarization Coupler | 10.1364/ofc.2025.m4j.8 |
| 41 | OFC | 9 | Lasers and sources | Record 4 x 106 Gbps Transmission from a Directly Modulated Laser Array Using Photon-Photon Resonance | 10.1364/ofc.2025.tu3j.5 |
| 42 | OFC | 9 | Modulators | Traveling-Wave Silicon Photonics Mach-Zehnder Modulator for Beyond 350 Gb/s Transmission in C-band | 10.1364/ofc.2025.m1g.2 |
| 43 | OFC | 9 | Photodetectors | Ge/Si APD Receiver with Record-high Sensitivity Exceeding −30 dBm for 50G PON | 10.1364/ofc.2025.m4k.4 |
| 44 | OFC | 9 | Passive components | Ultra-compact silicon rings with high thermal tuning efficiency demonstrated as an 8 × 400 GHz WDM filter | 10.1364/ofc.2025.tu2g.2 |
| 45 | OFC | 9 | Transceivers and links | Monolithically Integrated Microring Transmitter and Receiver for High-Density 3D Co-Packaged Optics | 10.1364/ofc.2025.tu3j.6 |
| 46 | OFC | 9 | Modulators | Fully Packaged 100-GHz-Bandwidth EO-Equalizer- Integrated TFLN Modulator with Record-High Slope Efficiency Enabling 200-GBaud Signaling | 10.1364/ofc.2025.th4d.4 |
| 47 | OFC | 9 | Photodetectors | Towards 200 GBaud Line Rates with Waveguide-Integrated Plasmonic Graphene Photodetectors | 10.1364/ofc.2025.th3e.4 |
| 48 | ECOC | 9 | Transceivers and links | Integrated 200 G Pre-Amplified SC-PON Receiver | 10.1109/ecoc66593.2025.11263101 |
| 49 | OFC | 9 | Modulators | 540Gbps IMDD Transmission over 30km SMF using 110GHz Bandwidth InP EML | 10.1364/ofc.2025.th4b.2 |
| 50 | ECOC | 9 | Modulators | 110 GHz Bandwidth Flip-Chip Bonded EML for High-Speed IM-DD Applications | 10.1109/ecoc66593.2025.11263109 |
| 51 | ECOC | 9 | Photodetectors | Monolithically Integrated 100 GHz Ge Photodetectors with High Responsivity of 0.96 a / W Across C+L Band | 10.1109/ecoc66593.2025.11263245 |
| 52 | ECOC | 9 | Transceivers and links | High Output Power, 128 GBaud Monolithic InP Integrated Transmitter Fabricated in an Open Access Foundry | 10.1109/ecoc66593.2025.11263304 |
| 53 | ECOC | 9 | Photodetectors | 70 GHz, 2 A/W, Waveguide-Coupled Germanium-in-Silicon Avalanche Photodiode | 10.1109/ecoc66593.2025.11263307 |
| 54 | ECOC | 9 | Transceivers and links | Low Power Consumption and Low Latency SFP112-LPO Transceiver with Real-Time 20 Km Transmission for Next-Generation Fronthaul Networks | 10.1109/ecoc66593.2025.11263297 |
| 55 | ECOC | 9 | Transceivers and links | 320 Gb/s Unamplified Transmission Using 1 00 GHz Ge PD and TFLN MZM on a Foundry-Compatible SiPh Platform Co-Packaged with Traveling-Wave Drivers and TIAs | 10.1109/ecoc66593.2025.11263113 |
| 56 | ECOC | 9 | Transceivers and links | An All-Silicon 4x56 Gbit/s NRZ, 1 pJ/bit Optical Receiver with Ge-on-Si PDs and 28nm CMOS TIA Array | 10.1109/ecoc66593.2025.11263110 |
| 57 | OFC | 9 | Modulators | A 336 Gbps Traveling-Wave Mach-Zehnder Modulator in a 300 mm Silicon Photonic Platform | 10.1364/ofc.2025.m3k.1 |
| 58 | Silicon Photonics Conference | 9 | Modulators | Membrane InGaAlAs Electro-Absorption Modulator Integrated with III-V/Si DFB Laser with 150-Gbaud Modulation on Si Photonics Platform | 10.1109/siphotonics64386.2025.10984878 |
| 59 | ECOC | 9 | Transceivers and links | DWDM Link With Fully Integrated Silicon Photonic Transmitter and Passive Polarization Diversity Receiver | 10.1109/ecoc66593.2025.11263384 |
| 60 | OFC | 9 | Modulators | A 290 Gbps Silicon Photonic Microring Modulator with 83 -aJ/bit Power Consumption | 10.1364/ofc.2025.m3k.5 |
| 61 | OFC | 9 | Packaging | High-power, low-loss, fabrication tolerant multi-tip SiN edge coupler in 300mm monolithic SiPh foundry technology | 10.1364/ofc.2025.m4j.6 |
| 62 | ECOC | 9 | Lasers and sources | Design and Integration of a Two-Port C+L High Performance Amplifier in a Module | 10.1109/ecoc66593.2025.11263156 |
| 63 | VLSI Symposia | 9 | Transceivers and links | A ${4} \times \text{112-Gb}/\mathrm{s}$, 3.51-pJ/Bit Monolithically Integrated Silicon-Photonic Transceiver for High-Density Co-Packaged Optics | 10.23919/vlsitechnologyandcir65189.2025.11074902 |
| 64 | ECOC | 9 | Transceivers and links | Optical Chiplet with 0.75-pJ/bit Transmitter Using Membrane III-V Electro-Absorption Modulators on Si and Differential CMOS Driver | 10.1109/ecoc66593.2025.11263333 |
| 65 | ACP | 9 | Photodetectors | High-Responsivity Ge Photodetector with 110 GHz Bandwidth at 1310 and 1550 nm Based on 300-mm Silicon-Photonic Platform | 10.1109/acp66871.2025.11350519 |
| 66 | ECOC | 9 | Lasers and sources | S-Band Variable-Confinement Semiconductor Optical Amplifiers for High-Capacity Multi-Band WDM Systems | 10.1109/ecoc66593.2025.11262961 |
| 67 | CLEO | 9 | Passive components | Fast-Tuning CMOS Microring Filters for DWDM Links with Optical Circuit Switching | 10.1364/cleo_at.2025.jps100_155 |
| 68 | ISSCC | 9 | Circuits for optical links | A 0.9pJ/b 108Gb/s PAM-4 VCSEL-Based Direct-Drive Optical Engine | 10.1109/isscc49661.2025.10904635 |
| 69 | ACP | 9 | Photodetectors | Beyond 110 GHz L-Band Ge Photodetector under －1 V Based on 300-mm Silicon-Photonic Platform | 10.1109/acp66871.2025.11350780 |
| 70 | ECOC | 9 | Modulators | A 50 Gb/S NRZ O-Band Silicon Disk Modulator with 6.4 THz FSR | 10.1109/ecoc66593.2025.11263194 |
| 71 | OFC | 9 | Modulators | 90 GHz Silicon Mach-Zehnder Modulator with Integrated Equalizer for 1.6 Tbps (200G/λ) IMDD Transceivers | 10.1364/ofc.2025.m2k.1 |
| 72 | ECOC | 9 | Lasers and sources | Monolithically Integrated O-Band Quantum Dot DFB Laser with a SOA Section | 10.1109/ecoc66593.2025.11263332 |
| 73 | ISSCC | 9 | Circuits for optical links | A 212Gb/s PAM-4 Retimer with Integrated High-Swing Optical Driver and Chip-to-Module Long Reach Capability of 40dB in 5nm FinFET | 10.1109/isscc49661.2025.10904515 |
| 74 | ECOC | 9 | Lasers and sources | Efficient Uncooled High-Power $1.31 \ \mu\text{m}$ DFB Laser Diode for Co-Packaged Optics | 10.1109/ecoc66593.2025.11263130 |
| 75 | OFC | 9 | Lasers and sources | Flip-Chip Bonded 450-nm InGaN Laser Diodes in a Foundry Fabricated Visible-Light Silicon Photonics Platform | 10.1364/ofc.2025.m1k.5 |
| 76 | ECOC | 9 | Modulators | 110 GHz GeSi Electroabsorption Modulator on a 300mm SiPh Platform Enabling High-Density 400G/lane IM/DO Links | 10.1109/ecoc66593.2025.11262984 |
| 77 | ACP | 9 | Photodetectors | 57-GHz C+L Band Germanium Waveguide Photodetector with Interleaved Junctions | 10.1109/acp66871.2025.11349916 |
| 78 | ECOC | 9 | Modulators | Suspended Membrane TWE-TFLN Mach-Zehnder Modulator on Silicon Substrate | 10.1109/ecoc66593.2025.11263214 |
| 79 | ECTC | 9 | Lasers and sources | InP/Si Integrated Laser With High-Tolerance-Multi-Step-Long-Period Diffraction Grating | 10.1109/ectc51687.2025.00105 |
| 80 | VLSI Symposia | 9 | Circuits for optical links | A Monolithic $\mathbf{400Gbps}$ Electro-Optical Retimer with Integrated TIA and Class-AB Silicon-Photonics/VCSEL Driver in 5nm FinFET | 10.23919/vlsitechnologyandcir65189.2025.11074826 |
| 81 | ECTC | 9 | Packaging | Low-Cost Transceiver Integration for Next Generation Passive Optical Network | 10.1109/ectc51687.2025.00107 |
| 82 | ECTC | 9 | Lasers and sources | A +21-dBm Per Channel Operation of a 16-Channel CWDM ELSFP Module in Practical Air-Cooling Conditions | 10.1109/ectc51687.2025.00018 |
| 83 | ECOC | 9 | Circuits for optical links | A Co-Designed DC-Coupled 30-Gbps Burst-Mode Receiver and CDR with 3.2-ns Locking Time for Fast Optical Switching | 10.1109/ecoc66593.2025.11263367 |
| 84 | CLEO | 9 | Modulators | High-Speed Mach-Zehnder Modulator with Linear Segmented On-Chip Drivers in Photonic 45nm SOI-CMOS Technology | 10.1364/cleo_at.2025.jps100_151 |
| 85 | ECOC | 9 | Lasers and sources | High Power Wideband Quantum Dot Comb Laser with 200GHz Mode Spacing for Short Reach Optical I/O Applications | 10.1109/ecoc66593.2025.11263185 |
| 86 | ECTC | 9 | Packaging | Die-to-Die Bonding Development Employing Atomic Layer Deposition to Enable Heterogeneous Integration of Optoelectronic Integrated Circuits | 10.1109/ectc51687.2025.00307 |
| 87 | ECOC | 9 | Photodetectors | InP-Based Polarization Independent LAN WDM Photodetector PIC | 10.1109/ecoc66593.2025.11263413 |
| 88 | ECTC | 9 | Packaging | All-SMF Arrays for Co-Packaged Optics: Optimizing Cost, Complexity and Performance | 10.1109/ectc51687.2025.00017 |
| 89 | IEDM | 9 | Transceivers and links | Heterogeneously Integrated Membrane Lasers and EAMs on Si Platform for Energy-Efficient Optical Link | 10.1109/iedm50572.2025.11353607 |
| 90 | ECOC | 9 | Photodetectors | Broadband 205-GHz Vertical-Illumination Photodiode Enabled by Interference-based Absorption and Field Engineering | 10.1109/ecoc66593.2025.11263150 |
| 91 | Silicon Photonics Conference | 9 | Circuits for optical links | A 25-Gbaud 4-Lane Fully-Integrated CMOS Optical Receiver IC Array | 10.1109/siphotonics64386.2025.10985066 |
| 92 | ECTC | 9 | Transceivers and links | An Ultra-Compact 8-Channel Linear-Drive VCSEL-based CPO Transceiver for Networks and AI/ML Applications in a Data Center | 10.1109/ectc51687.2025.00104 |
| 93 | Silicon Photonics Conference | 9 | Modulators | Silicon-rich Silicon Nitride on Lithium Niobate thin film modulators with 100 GHz Electro-Optical bandwidth in the C-band | 10.1109/siphotonics64386.2025.10985475 |
| 94 | ECTC | 9 | Packaging | 6.4Tbps, 224Gbps/Lane Co-Packaged Optical Engines With Fine Pitch Through-Package Interconnects: Powering AI/ML and Next-Gen Data Centers | 10.1109/ectc51687.2025.00013 |
| 95 | OFC | 9 | Modulators | 25Gb/s Offset-QAM-4 Optical Transmitter using Micro-ring Modulators | 10.1364/ofc.2025.w3h.4 |
| 96 | ACP | 9 | Passive components | Suspended Mid-Infrared Nanobeam Cavity based on Thin Film Lithium Niobate | 10.1109/acp66871.2025.11350499 |
| 97 | CLEO | 9 | Lasers and sources | Sub-100 fs Bragg Laser Diodes at 800 nm | 10.1364/cleo_si.2025.ss130_4 |
| 98 | CLEO | 9 | Lasers and sources | High-Energy Mode-Locked Pulses from a Photonic Integrated Mamyshev Oscillator | 10.1364/cleo_si.2025.pd102_3 |
| 99 | Advanced Photonics Congress | 9 | Platforms and materials | Silicon Nitride Photonic Integrated Circuits on Glass Substrates for Next Generation Packaging | 10.1364/iprsn.2025.jd1.11 |
| 100 | ACP | 9 | Transceivers and links | Towards over 100 Gb/s Channel Rate Arrayed 850-nm Transmitter for High-Speed Optical Wireless Communication | 10.1109/acp66871.2025.11350528 |
| 101 | OFC | 9 | Switches | 85 fJ/bit Silicon-Organic Hybrid Kerr All-Optical Switch Based on Photonic Crystal Slot Nanobeam Cavity | 10.1364/ofc.2025.m3g.4 |
| 102 | CLEO | 9 | Lasers and sources | Etchless Dion–Jacobson-phase perovskite surface-emitting circular Bragg lasers with an ultrahigh Q factor | 10.1364/cleo_si.2025.ss124_2 |
| 103 | CLEO | 9 | Lasers and sources | Ultra-broadband Flat-Top Electro-Optic Frequency Combs on a Lithium Niobate Platform | 10.1364/cleo_si.2025.ss164_3 |
| 104 | ECOC | 9 | Switches | Transmission over Randomly-Coupled Multi-Core Fiber Enabled by All-Optical MIMO Demultiplexing | 10.1109/ecoc66593.2025.11263222 |
| 105 | ACP | 9 | Modulators | Self-Amplified High Speed Transmission Based on Erbium-Doped Lithium Niobate Platform | 10.1109/acp66871.2025.11350681 |
| 106 | IPC | 9 | Passive components | Integrated High-Q Fabry-PéRot Cavity at 780 Nm with Ultrabroad Operating Bandwidth | 10.1109/ipc65510.2025.11282196 |
| 107 | IPC | 9 | Photodetectors | High-Gain, Low-Noise Ge-On-Si Short-Wave Infrared Avalanche Photodiodes Linear Arrays | 10.1109/ipc65510.2025.11282016 |
| 108 | CLEO | 9 | Platforms and materials | High-Q Ring Resonators in Low-Loss Monolithic Barium Titanate on Silicon | 10.1364/cleo_at.2025.aa126_4 |
| 109 | ECOC | 9 | Lasers and sources | 1 OGbps Visible Light Optical Interconnection Based on Single- Pixel Si-Substrate GaN DBR-LED with 3D PN-Junction | 10.1109/ecoc66593.2025.11263192 |
| 110 | ACP | 9 | Lasers and sources | C-band thin film lithium niobate hybrid integrated actively mode-locked laser | 10.1109/acp66871.2025.11350712 |
| 111 | CLEO | 9 | Passive components | Dispersion Compensating Silicon Nitride Waveguide Bragg Gratings for Ultrashort Pulse Compression | 10.1364/cleo_at.2025.aa124_3 |
| 112 | CLEO | 9 | Lasers and sources | First MBE-Grown Continuous-Wave Electrically-Pumped AlGaN UV-A Lasers with Buried Tunnel Junctions | 10.1364/cleo_si.2025.pd102_6 |
| 113 | Silicon Photonics Conference | 9 | Lasers and sources | Ultra-High-Coherence Quantum-Dot Laser for Silicon Photonic Integrated Circuits | 10.1109/siphotonics64386.2025.10984901 |
| 114 | OFC | 9 | Lasers and sources | Integrated visible light coil-resonator stabilized Brillouin lasers for Sr neutral and trapped-ion clock and qubit transitions | 10.1364/ofc.2025.m3e.1 |
| 115 | ECOC | 9 | Lasers and sources | High-gain Suspended Silicon Nitride Waveguide Amplifiers En-abled by Double-sided $\text{Er}^{3+}:\mathrm{A}1_{2}\mathrm{O}_{3}$ Coating | 10.1109/ecoc66593.2025.11263196 |
| 116 | OFC | 9 | Modulators | Integrated Compact Optical Vortex Beam Modulators | 10.1364/ofc.2025.w2a.26 |
| 117 | CLEO | 9 | Lasers and sources | Low-noise self-injection-locked laser on LNOI platform achieving high-performance FMCW generation | 10.1364/cleo_si.2025.ss166_3 |
| 118 | CLEO | 9 | Lasers and sources | Agile hybrid integrated Si3N4-LNOI laser with an intrinsic linewidth below 20 Hz | 10.1364/cleo_si.2025.ss166_4 |
| 119 | Silicon Photonics Conference | 9 | Passive components | Creating free-space beams with metamaterial engineered optical antennas | 10.1109/siphotonics64386.2025.10985105 |
| 120 | CLEO | 9 | Passive components | Record-Efficiency Bi-Layer Grating Couplers for Thin-Film SiN Photonics | 10.1364/cleo_si.2025.ss192_3 |
| 121 | OFC | 9 | Lasers and sources | Low-noise Hybrid III-V/Si3N4 Laser with a Fast Wavelength Switching Range of 21 nm | 10.1364/ofc.2025.w2a.19 |
| 122 | CLEO | 9 | Lasers and sources | Broadband Frequency Comb Generation on CMOS-Compatible 8-inch Aluminum Nitride Photonics Platform | 10.1364/cleo_si.2025.ss185_5 |
| 123 | ECOC | 9 | Modulators | Ultra-high Linearity Silicon Dual-microring Modulator with High Extinction Ratio and High Bandwidth Based on DC Kerr Effect | 10.1109/ecoc66593.2025.11263004 |
| 124 | OFC | 9 | Platforms and materials | Advancements in LPCVD SiN Waveguides: Achieving 3 dB/m Propagation Loss on 200 mm Wafers | 10.1364/ofc.2025.w2a.8 |
| 125 | IPC | 9 | Lasers and sources | Reliability Issues of GaAs-Based Laser Diodes Emitting at 730 Nm and 808 Nm for Quantum-, Communicationand Sensing Applications | 10.1109/ipc65510.2025.11282370 |
| 126 | Advanced Photonics Congress | 9 | Platforms and materials | A Standardized Thin-Film Lithium Niobate Platform for Photonic Integrated Circuits | 10.1364/iprsn.2025.itu2a.1 |
| 127 | IPC | 9 | Lasers and sources | Multi-Junction Grating-Stabilized Diode Lasers for Nanosecond-Pulse LIDAR | 10.1109/ipc65510.2025.11282357 |
| 128 | CLEO | 9 | Photodetectors | Metal Grid-Enhanced Schottky Photodetectors in Bulk CMOS | 10.1364/cleo_si.2025.ss181_5 |
| 129 | CLEO | 9 | Photodetectors | High-Density Integration of High-Performance Detectors on the LIGENTEC Low-Loss platform | 10.1364/cleo_at.2025.aa129_4 |
| 130 | ECOC | 9 | Lasers and sources | Ultrafast Tunable Photonic Integrated Pockels Extended-DBR Laser | 10.1109/ecoc66593.2025.11263390 |
| 131 | ACP | 9 | Modulators | Silicon-Based One-dimensional Slow-Light Waveguide Modulator with High Modulation Efficiency for High-Speed Transmission | 10.1109/acp66871.2025.11349894 |
| 132 | Silicon Photonics Conference | 9 | Photodetectors | Demonstration of High Responsivity, Low Dark Current Ge/Si Avalanche Photodiode using Silicon Photonics Foundry Process with Zero Change | 10.1109/siphotonics64386.2025.10985253 |
| 133 | CLEO | 9 | Lasers and sources | A photonic integrated Erbium DBR laser via scalable manufacturing | 10.1364/cleo_at.2025.aa122_7 |
| 134 | CLEO | 9 | Lasers and sources | Broadband Kerr soliton frequency combs reaching visible wavelengths in two different 300 mm foundry-based SiN platforms | 10.1364/cleo_si.2025.ss180_6 |
| 135 | CLEO | 9 | Photodetectors | High-saturation-current waveguide-coupled Ge-on-Si photodetector fabricated by a standard foundry process for RF applications | 10.1364/cleo_si.2025.ss181_3 |
| 136 | CLEO | 9 | Modulators | High-Efficiency mmWave-to-Optical Converter with >30dB Sideband SNR on a Monolithic Integration Platform | 10.1364/cleo_si.2025.ss167_6 |
| 137 | OFC | 9 | Lasers and sources | C- and L-band tunable integrated Erbium lasers via scalable manufacturing | 10.1364/ofc.2025.m3j.4 |
| 138 | CLEO | 9 | Passive components | Piezo-Optomechanically Tunable Alumina Resonators at Ultraviolet Wavelengths in a CMOS-Fabricated Architecture | 10.1364/cleo_si.2025.ss189_1 |
| 139 | CLEO | 9 | Modulators | Foundry-Fabricated Visible and Near-Infrared Thin-Film Lithium Niobate Modulators with Thermo-Optic Bias | 10.1364/cleo_si.2025.ss168_4 |
| 140 | ECOC | 9 | Passive components | Enhancing Non-Volatile and Reversible Phase Shift in Si-Rich SiN Waveguide | 10.1109/ecoc66593.2025.11263173 |
| 141 | Silicon Photonics Conference | 9 | Platforms and materials | Low loss PVD SiN waveguides with 300mm wafer size | 10.1109/siphotonics64386.2025.10985021 |
| 142 | Silicon Photonics Conference | 9 | Lasers and sources | 300mm IIIV on SOI laser integration process, fabrication and prototyping | 10.1109/siphotonics64386.2025.10985732 |
| 143 | ECTC | 9 | Lasers and sources | Development of Transfer-Printed III-V C-Band Lasers on Silicon Photonic Integrated Circuits for Multi-Project Wafer Offering | 10.1109/ectc51687.2025.00106 |
| 144 | CLEO | 9 | Platforms and materials | Ultra-high-Q photonic integrated chips on 8-inch dispersion-engineered Si3N4-SiO2-Si wafer | 10.1364/cleo_at.2025.aa129_6 |
| 145 | IPC | 9 | Lasers and sources | Extra-Large Aperture Multi-Junction VCSELs for High-Performance LiDAR Applications | 10.1109/ipc65510.2025.11282424 |
| 146 | ECOC | 9 | Photodetectors | Single-Photon Avalanche Diode with kHz Dark Count Rates at Room Temperature for O-Band QKD | 10.1109/ecoc66593.2025.11263161 |
| 147 | CLEO | 9 | Platforms and materials | Piezo-Optomechanically Tunable Ultra-Low-Loss Silicon Nitride Waveguide Photonic Circuits | 10.1364/cleo_si.2025.ss190_7 |
| 148 | CLEO | 9 | Lasers and sources | Broadband Thermal Emission from an Integrated Silicon Waveguide | 10.1364/cleo_si.2025.ss190_4 |
| 149 | Silicon Photonics Conference | 9 | Lasers and sources | InGaAs/GaAs Nano-Ridge Laser Based on Bound States in the Continuum Epitaxially Grown on a Si Wafer | 10.1109/siphotonics64386.2025.10985097 |
| 150 | CLEO | 9 | Modulators | Acousto-Optic Frequency-Control of Visible Light in a CMOS-Fabricated Photonic Circuit | 10.1364/cleo_si.2025.ss167_1 |
| 151 | OFC | 9 | Passive components | Ultra-Broadband Double-Layered Polarization Rotator by Inverse Design and 193-nm DUV Lithography | 10.1364/ofc.2025.m1d.4 |
| 152 | IPC | 9 | Passive components | Low-loss Euler Waveguide Bends in Silicon Nitride Photonic Integrated Circuits | 10.1109/ipc65510.2025.11282252 |
| 153 | CLEO | 9 | Platforms and materials | Waveguide Undercut for Increased Efficiency in Integrated Optical Phased Arrays | 10.1364/cleo_at.2025.aa129_2 |
| 154 | ECOC | 9 | Lasers and sources | Micro-transfer Printed Widely Tunable Membrane Laser on a SiN Platform | 10.1109/ecoc66593.2025.11263017 |
| 155 | OFC | 9 | Platforms and materials | Wafer Scale TFLN Platform Exhibiting 0.1 dB/cm Single Mode Propagation Loss | 10.1364/ofc.2025.w2a.1 |
| 156 | OFC | 9 | Passive components | High-Q and Low Mode Volume Photonic Crystal Nanobeam Cavities on a Commercial 300 mm Silicon Photonic Platform | 10.1364/ofc.2025.th2a.59 |
| 157 | IPC | 9 | Modulators | High-Efficiency Graphene Electro-Absorption Modulator on Silicon Nitride Photonic Platform | 10.1109/ipc65510.2025.11282028 |
| 158 | Silicon Photonics Conference | 9 | Lasers and sources | Single-mode laser strategies for edge-coupled micro-transfer printed devices on silicon | 10.1109/siphotonics64386.2025.10984998 |
| 159 | ECOC | 9 | Passive components | Silicon Nitride TE-Pass Polarizer for E+S+C+L Bands | 10.1109/ecoc66593.2025.11263372 |
| 160 | Silicon Photonics Conference | 9 | Passive components | Mode-evolution based polarization rotator with adiabatic vertical transition between SiN and Si layers | 10.1109/siphotonics64386.2025.10985102 |
| 161 | CLEO | 9 | Modulators | Traveling-Wave Acousto-Optic Modulators on Thin Silicon Nitride | 10.1364/cleo_si.2025.ss189_5 |
| 162 | ECOC | 8 | Transceivers and links | 200Gbps PAM4 Transmission over 150-m OM5 Fiber Using A Multimode 940-nm VCSEL | 10.1109/ecoc66593.2025.11263317 |
| 163 | IPC | 8 | Packaging | VCSEL-Based Photonic Interposer Chips | 10.1109/ipc65510.2025.11282012 |
| 164 | OFC | 8 | Modulators | Tapered-Hybrid Bend, Interior-Ridge Modulator and Filter Supporting Tbps-Scale Links | 10.1364/ofc.2025.w2a.21 |
| 165 | OFC | 8 | Modulators | Enhancement of RF Performance of 128-Gbaud Lumped EML Submodule Utilizing LC Resonance with Capacitive Wire-Bonding Pad | 10.1364/ofc.2025.w2a.2 |
| 166 | ECOC | 8 | Transceivers and links | Enabling 448-Gbps-Per-Wavelength Fiber Communications with Integrated Silicon Photonic Transceiver and Processor | 10.1109/ecoc66593.2025.11263174 |
| 167 | CLEO | 8 | Transceivers and links | A 100 Gbps Fully Packaged O-band Micro-ring Modulator Based Coherent Transmitter | 10.1364/cleo_si.2025.ss172_2 |
| 168 | ACP | 8 | Modulators | 200-Gb/s/λ PAM4 Operation for CWDM4-EML Using a Simple Ridge Waveguide Structure and CoC Assembly | 10.1109/acp66871.2025.11350823 |
| 169 | CLEO | 8 | Passive components | Monolithically integrated high-performance O-band multi-tip SiN edge couplers with sub-1 dB insertion loss | 10.1364/cleo_at.2025.aa129_1 |
| 170 | ECOC | 8 | Transceivers and links | 8-Channel Monolithic InP Transmitter PIC Integrating DFB and MZM Arrays, Capable of Operating 106 GBd PAM4 at 85 °C | 10.1109/ecoc66593.2025.11263295 |
| 171 | CLEO | 8 | Modulators | Low-Loss and High-Speed Heterogeneous Lithium Tantalate-on-Si3N4 Modulator via Micro-Transfer Printing | 10.1364/cleo_at.2025.pd104_4 |
| 172 | ACP | 8 | Modulators | High-bandwidth and broad-passband silicon slow-light modulator enabling C+L dual-band operation | 10.1109/acp66871.2025.11350872 |
| 173 | OFC | 8 | Packaging | Photonic Chip with Embedded Data Center Fabric | 10.1364/ofc.2025.w2a.36 |
| 174 | OFC | 8 | Photodetectors | Ultrafast Waveguide MUTC Photodiode Targeting Over 200 GBaud Applications at 1310 nm and 1550 nm | 10.1364/ofc.2025.w2a.17 |
| 175 | OFC | 8 | Transceivers and links | Silicon photonics DWDM transmitter with heterogeneously integrated multiwavelength DFB laser and SOA | 10.1364/ofc.2025.w3h.2 |
| 176 | OFC | 8 | Transceivers and links | A Reconfigurable 4-λ × 25-Gb/s/λ Silicon Ring-Resonator-Based WDM Receiver with Fast Wavelength Calibration | 10.1364/ofc.2025.th2a.1 |
| 177 | CLEO | 8 | Modulators | Lithium tantalate high-speed modulators on a silicon photonics platform | 10.1364/cleo_at.2025.pd104_5 |
| 178 | OFC | 8 | Photodetectors | 135 GHz Waveguide-Coupled Germanium Photodiode | 10.1364/ofc.2025.m2k.2 |
| 179 | OFC | 8 | Transceivers and links | Integrated Optical Link on Si Wafer Using Low Energy Membrane InP-based Photonic Devices | 10.1364/ofc.2025.m2k.6 |
| 180 | CLEO | 8 | Modulators | Ultra-high speed topological photonic crystal modulator based on thin film lithium niobate | 10.1364/cleo_at.2025.aa125_6 |
| 181 | VLSI Symposia | 8 | Transceivers and links | A 3D-Integrated 56 Gb/s Silicon Photonic Transceiver with 5nm CMOS Electronics for Optical Compute Interconnects | 10.23919/vlsitechnologyandcir65189.2025.11075134 |
| 182 | ECOC | 8 | Transceivers and links | Energy-Efficient DWDM Transmitter for Silicon Optical I/O Enabled by FP-Cavity Modulators | 10.1109/ecoc66593.2025.11263379 |
| 183 | ECOC | 8 | Switches | Two-dimensional Photonic-switched High-speed Interconnects for AI-driven Data Centre Networks | 10.1109/ecoc66593.2025.11262923 |
| 184 | CLEO | 8 | Photodetectors | Broadband Waveguide MUTC Photodetector Module with 0.5 A/W Responsivity and 105 GHz Bandwidth | 10.1364/cleo_si.2025.ss163_3 |
| 185 | OFC | 8 | Passive components | Demonstration of the WDM Performance of a SiP Polarization Compensator and Modulator operating at 300 Gbps in the O-band Over 2 km | 10.1364/ofc.2025.w1e.4 |
| 186 | OFC | 8 | Lasers and sources | High-power and narrow linewidth SOA-integrated DFB laser for 400-mW class external laser sources | 10.1364/ofc.2025.w1g.7 |
| 187 | IPC | 8 | Passive components | Coarse Wavelength Division (De)Multiplexer Based on Sin Cascaded Mach-Zehnder Interferometers with Low-Loss Waveguide Bends and Directional Couplers | 10.1109/ipc65510.2025.11282369 |
| 188 | OFC | 8 | Passive components | A High-Order Lattice Filter with Enhanced Passband and Roll-off for CWDM4 Applications | 10.1364/ofc.2025.tu2g.3 |
| 189 | CLEO | 8 | Modulators | Silicon Photonic Highly Doped Ring Modulators for Cryogenic & Radiation-Hard WDM Readout | 10.1364/cleo_at.2025.aa126_2 |
| 190 | OFC | 8 | Photodetectors | Monolithically integrated high-performance Ge-on-Si PIN photodetectors with nearly 60 GHz EO bandwidth, 0.95 A/W responsivity, <30 nA dark current and -36 dB optical return loss enabled by Ge shape optimization | 10.1364/ofc.2025.th3e.6 |
| 191 | OFC | 8 | Modulators | Uncooled O-band InP MZ Modulator PIC for 3.2 Tb/s (400 Gb/s/lane) Pluggable Transceiver | 10.1364/ofc.2025.th4d.1 |
| 192 | OFC | 8 | Lasers and sources | Ultra-Wideband, Flat-Top, 100 GHz Spacing Quantum-Dot Comb Laser for CW-WDM Data Transmission in O-Band | 10.1364/ofc.2025.th4d.3 |
| 193 | OFC | 8 | Switches | 8× 8 Polarization-Insensitive Silicon Optical Switch | 10.1364/ofc.2025.w2a.6 |
| 194 | CLEO | 8 | Packaging | Low Loss Chip-to-Chip Couplers for Flip-Chip Assembly of Photonic Die in Co-Packaged Optics | 10.1364/cleo_si.2025.ss137_4 |
| 195 | ACP | 8 | Photodetectors | A 106 Gbps Silicon-Germanium Photodiode with 0.94 A/W Responsivity at the O-Band Eabled by Microring Resonator Enhancement | 10.1109/acp66871.2025.11350921 |
| 196 | OFC | 8 | Transceivers and links | Micro-transfer Printed Membrane Laser and Electro-absorption Modulator on Si waveguide Integrated with Polymer Spot-size Converter | 10.1364/ofc.2025.tu3j.4 |
| 197 | ACP | 8 | Modulators | High-Speed O-Band Ring Resonator Modulators for Short-Reach Optical Interconnects | 10.1109/acp66871.2025.11350707 |
| 198 | CLEO | 8 | Lasers and sources | High-speed InGaN-based Blue Mini-LD with 8.4 GHz Modulation Bandwidth for VLC Applications | 10.1364/cleo_si.2025.pd102_5 |
| 199 | OFC | 8 | Modulators | Dual-band 390 Gbps High Coupling Efficiency Thin Film Lithium Niobate Modulator with 3-dB Bandwidth Exceeding 110 GHz | 10.1364/ofc.2025.tu2j.4 |
| 200 | ECOC | 8 | Lasers and sources | A Ultra-Stable Broadband Novel Comb Laser with Tunable Free Spectral Range and Spectra | 10.1109/ecoc66593.2025.11263398 |
| 201 | ACP | 8 | Photodetectors | High-speed germanium-on-silicon multimode photodiode | 10.1109/acp66871.2025.11349828 |
| 202 | ECOC | 8 | Lasers and sources | 2.88 Terabit-Per-Second 16-Channel VCSEL Array for Co-Packaged Optics with Multi-Core Fiber | 10.1109/ecoc66593.2025.11263122 |
| 203 | IPC | 8 | Modulators | 100 Gb/s PAM-4 and Low-Chirp Silicon Photonics SiGe Electro-Absorption Modulator for Short-reach Data Transmission | 10.1109/ipc65510.2025.11282250 |
| 204 | ECOC | 8 | Modulators | O-Band Plasmonic MZM Enabling Single Carrier net 400 Gbit/s IMIDD Over 1 km Fiber | 10.1109/ecoc66593.2025.11263107 |
| 205 | ACP | 8 | Transceivers and links | 36×200 Gbps Hybrid Mode/Wavelength Division Multiplexing Transmitter in Lithium Niobate on Insulator | 10.1109/acp66871.2025.11350698 |
| 206 | OFC | 8 | Modulators | 200 GBd Electro-optic PLZT Modulator for O-band Transmission | 10.1364/ofc.2025.th1e.2 |
| 207 | Silicon Photonics Conference | 8 | Modulators | High-Speed Silicon-Conductive Oxide Microring Modulator Array with Thermal-Free Wavelength Control | 10.1109/siphotonics64386.2025.10985259 |
| 208 | ACP | 8 | Transceivers and links | A 1.28 Tbps/Fiber Silicon Photonic DWDM Transceiver for Advanced Optical Interconnects | 10.1109/acp66871.2025.11350843 |
| 209 | IPC | 8 | Modulators | High-Speed 100 Gbps Traveling-Wave (TW) Electro-Absorption Modulator Laser (EML) Using Ridge-Type Waveguide | 10.1109/ipc65510.2025.11282292 |
| 210 | ECOC | 8 | Passive components | Silicon Photonic Crow Filter for Integrated Carrier-Extracted Self-Coherent Receiver with Signal Guard Band Optimization | 10.1109/ecoc66593.2025.11263291 |
| 211 | OFC | 8 | Modulators | Ultra-compact and high-speed topological photonic crystal modulator based on thin film lithium niobate | 10.1364/ofc.2025.tu2j.5 |
| 212 | OFC | 8 | Circuits for optical links | A 15-25GHz RF Photonic Front-End with 22nm CMOS Dual-Differential Driver and Silicon Traveling-Wave Mach-Zehnder Modulator | 10.1364/ofc.2025.th3j.6 |
| 213 | ECOC | 8 | Modulators | High-Speed Direct-Detection Advanced Modulation Format Transmission Using a Silicon Microring Modulator with >90 GHz Bandwidth | 10.1109/ecoc66593.2025.11263448 |
| 214 | ACP | 8 | Modulators | High-speed Broadband Wavelength-Parallel Modulation Enabled by Lithium Niobate Asymmetric Modulator | 10.1109/acp66871.2025.11350620 |
| 215 | OFC | 8 | Modulators | High-speed 340 Gbps PAM4 and 450 Gbps PAM6 Operations of Narrow High-Mesa EML | 10.1364/ofc.2025.tu2j.7 |
| 216 | OFC | 8 | Photodetectors | 200 GHz Bandwidth Ultrafast Evanescently Coupled Waveguide MUTC-PDs with High Responsivity | 10.1364/ofc.2025.m4k.3 |
| 217 | IEDM | 8 | Modulators | Simultaneously Improving Power Consumption and Linearity of Digital-to-Optical Converters (DOCs) for Energy-Efficient Optical Data Transmission | 10.1109/iedm50572.2025.11353702 |
| 218 | ECOC | 8 | Modulators | Low Chirp and Trimmable Push-Pull Thin-Film Lead Zirconate Titanate Ring Modulator | 10.1109/ecoc66593.2025.11263336 |
| 219 | Silicon Photonics Conference | 8 | Modulators | Multi-band 200 GBd Transmission Using a PLZT Modulator | 10.1109/siphotonics64386.2025.10984521 |
| 220 | OFC | 8 | Packaging | Integrated Glass Waveguide Circuit for Co-packaged Optics in Radio-Access Networks | 10.1364/ofc.2025.th1g.1 |
| 221 | CLEO | 8 | Transceivers and links | 4 x 150Gb/s Mode Division Multiplexing Integrated with internal SiGe EAM on a Silicon Photonics Platform | 10.1364/cleo_at.2025.jps100_121 |
| 222 | OFC | 8 | Transceivers and links | Demonstration of 12.3-THz Wide-Bandwidth Tunable CFP2 Coherent Transceiver Operating at C6T+L6T Band | 10.1364/ofc.2025.m4c.2 |
| 223 | OFC | 8 | Switches | Silicon 4×4×8λ space-and-wavelength selective optical switch with resonant phase shifters | 10.1364/ofc.2025.w3f.1 |
| 224 | OFC | 8 | Photodetectors | 100 GHz Ultra-thin Germanium Photodetector with 1.05 A/W Responsivity at 1550 nm | 10.1364/ofc.2025.m4k.2 |
| 225 | CLEO | 8 | Lasers and sources | DWDM Source Utilizing a 4PS-SBG DFB Laser Array with Monolithic ATG Technology | 10.1364/cleo_at.2025.aa125_3 |
| 226 | OFC | 8 | Transceivers and links | Compact WDM Coherent Transmitter using Silicon Micro-Ring Modulators | 10.1364/ofc.2025.tu3j.7 |
| 227 | OFC | 8 | Modulators | 413 Gbits/s PAM-6 O-band CWDM Electroabsorption Modulated Lasers for 400G per lane IM-DD Applications | 10.1364/ofc.2025.tu2j.2 |
| 228 | OFC | 8 | Modulators | Hybrid Silicon Nitride/Lithium Niobate Electro-Optical Modulator with Wide Optical Bandwidth and High RF Bandwidth Based on Ion-cut Wafer-level Bonding Technology | 10.1364/ofc.2025.th1e.1 |
| 229 | CLEO | 8 | Modulators | Resistively/Capacitively-Coupled Silicon-Organic Hybrid (RCC-SOH) Mach-Zehnder Modulator Offering Line Rates Beyond 400 Gbit/s | 10.1364/cleo_si.2025.ss187_1 |
| 230 | OFC | 8 | Packaging | 200 mW High-Power Tolerant Vertically-Coupled Beam-Expanding Lens (VCBEL) for PIC to Fiber Coupling | 10.1364/ofc.2025.m4j.3 |
| 231 | OFC | 8 | Packaging | Hybrid InP-Si Photonic Integration via 3D-nanoprinted Non-waveguided Couplers | 10.1364/ofc.2025.m4j.1 |
| 232 | ECOC | 8 | Transceivers and links | Demonstration of a 1-Tb/s Coherent Receiver Using Silicon Photonic Wavelength Demultiplexed $90^{\circ}$ Optical Hybrid | 10.1109/ecoc66593.2025.11263323 |
| 233 | ECOC | 8 | Lasers and sources | High-Speed 200 Gbps 1 060 nm Single-Mode Coupled-Cavity VCSEL Enabling 30 m OM4 Multimode Fiber Links | 10.1109/ecoc66593.2025.11263195 |
| 234 | OFC | 8 | Passive components | Ultra-compact and Low-loss Pixelated Mode (De)-Multiplexer for Mode-division Multiplexed Coherent-lite Optical Interconnects | 10.1364/ofc.2025.m1d.1 |
| 235 | Silicon Photonics Conference | 8 | Modulators | High Bandwidth All Silicon 3nm-MOSCAP Ring Modulators | 10.1109/siphotonics64386.2025.10984589 |
| 236 | ACP | 8 | Lasers and sources | High-power and dense semiconductor optical amplifier array | 10.1109/acp66871.2025.11350765 |
| 237 | ACP | 8 | Lasers and sources | A 4×50 Gb/s Electro-absorption Modulated Tunable DBR Laser Array | 10.1109/acp66871.2025.11350737 |
| 238 | CLEO | 8 | Modulators | Demonstration and Non-Volatile Trimming of a 64-Channel Parallel Ring modulators | 10.1364/cleo_at.2025.aa125_1 |
| 239 | OFC | 8 | Circuits for optical links | 440-GBaud All-Electronic Signaling Enabling Single- Wavelength Net Rate over 1 Tb/s per Modulation Dimension | 10.1364/ofc.2025.th4b.7 |
| 240 | ECOC | 8 | Modulators | Graphene-Based Athermal Optical Transmitter | 10.1109/ecoc66593.2025.11262924 |
| 241 | ECOC | 8 | Modulators | 420 Gb/s Plasmonic Optical DAC for Coherent and IM/DD | 10.1109/ecoc66593.2025.11262933 |
| 242 | OFC | 8 | Modulators | 112 GBaud PAM4 Barium Titanate Coupling Modulated Ring Modulator Monolithically Integrated on a Silicon Substrate | 10.1364/ofc.2025.m3k.4 |
| 243 | ACP | 8 | Packaging | 3.5D Co-Packaged Optics Based on a Silicon Interposer for High Density Interconnects | 10.1109/acp66871.2025.11350399 |
| 244 | OFC | 8 | Packaging | Ultra-compact Reflow-compatible Detachable Optical Connector for Co-Packaged Optics | 10.1364/ofc.2025.m4j.2 |
| 245 | OFC | 8 | Transceivers and links | A SiP O-Band Transmitter Implementing Polarization Compensation Enabling Remote Operation of the Carrier Laser | 10.1364/ofc.2025.w3h.1 |
| 246 | ACP | 8 | Switches | 8×8×2λ optical switch based on 3D integrated dual coupled microring resonators | 10.1109/acp66871.2025.11350790 |
| 247 | OFC | 8 | Transceivers and links | A 4λ× 50-Gb/s Si Photonic WDM Transmitter with Code-Based Wavelength Calibration and Locking | 10.1364/ofc.2025.w1e.2 |
| 248 | ECOC | 8 | Photodetectors | $150-\text{GHz}$ Bandwidth, −30 dB CMRR Balanced Photodetector for High-Baud Rate PSK Signal Detection | 10.1109/ecoc66593.2025.11263057 |
| 249 | OFC | 8 | Modulators | 256-Gbps Whispering-Gallery Mode Enhanced Silicon Microring Modulator with a Free Spectral Range of 4.5 THz | 10.1364/ofc.2025.tu3j.1 |
| 250 | CLEO | 8 | Modulators | Heterogeneously-Integrated Electro-Optical Transmitter with Thin Film Lithium Niobate | 10.1364/cleo_at.2025.aa127_1 |
| 251 | ECOC | 8 | Passive components | A Programmable and Reconfigurable On-Chip Photonic Filter for Next-Generation Multi-Channel DWDM | 10.1109/ecoc66593.2025.11263250 |
| 252 | OFC | 8 | Photodetectors | 16 A/W, DC–200 GHz ultra-broadband photoreceiver module for high baud rate small signal detection | 10.1364/ofc.2025.th3e.2 |
| 253 | Silicon Photonics Conference | 8 | Modulators | Silicon Photonic Traveling Wave Mach-Zehnder Modulators for 400G/Lane Transmitters | 10.1109/siphotonics64386.2025.10985400 |
| 254 | CLEO | 8 | Lasers and sources | High-performance Quantum Dot DFB Laser Applied in 800G LAN-WDM Optoelectronic Transceiver System | 10.1364/cleo_at.2025.jps100_90 |
| 255 | OFC | 8 | Transceivers and links | An 8×256 Gbps Silicon Photonic DWDM Transmitter with Thermally Stable Microring Modulators | 10.1364/ofc.2025.th1e.3 |
| 256 | OFC | 8 | Circuits for optical links | A 100 Gbps, sub-pJ/bit Transimpedance Amplifier in 90-nm SiGe in a Reconfigurable IMDD/Coherent Optical Receiver | 10.1364/ofc.2025.m2h.3 |
| 257 | OFC | 8 | Modulators | 226 Gbps PAM4 Operation Using Differential Drive EA-DFB Laser with 2.0-Vppd Swing over 10-km SSMF Transmission for 1.6TbE Transceivers | 10.1364/ofc.2025.m4k.6 |
| 258 | ACP | 8 | Lasers and sources | Hybrid-Integrated Multi-Port Multi-Wavelength Laser Source for Optical I/O | 10.1109/acp66871.2025.11350788 |
| 259 | OFC | 8 | Transceivers and links | Adaptive Wavelength Tracking and Temperature Tuning of A 45Gbps Coupled Ring Resonator Based DWDM Link | 10.1364/ofc.2025.m2h.4 |
| 260 | OFC | 8 | Modulators | Thin-film lithium niobate modulators with ultra-high modulation efficiency | 10.1364/ofc.2025.m3k.2 |
| 261 | OFC | 8 | Transceivers and links | A 4λ×128Gb/s PAM-4 Si-Photonic Transmitter with Micro-Ring Modulator and Co-designed Linear Driver for Chiplet Optical I/O | 10.1364/ofc.2025.m2h.2 |
| 262 | OFC | 8 | Transceivers and links | Energy-Efficient DWDM Transmitter for Optical I/O enabled by FP-cavity-based PZT optical memristors | 10.1364/ofc.2025.th4c.3 |
| 263 | OFC | 8 | Passive components | Novel ML-Assisted Optical Equalization Photonic Integrated Circuit for High-Speed IM/DD Systems | 10.1364/ofc.2025.w4h.6 |
| 264 | OFC | 8 | Photodetectors | A 112 Gbps Silicon-Germanium Avalanche Photodiode with Ultra-High Gain-Bandwidth Product | 10.1364/ofc.2025.m4k.5 |
| 265 | OFC | 8 | Modulators | 180Gb/s High-Speed Electroabsorption Modulator (EAM) integrated with DFB Laser using Traveling-Wave electrode for bandwidth enhancment | 10.1364/ofc.2025.tu3j.2 |
| 266 | IEDM | 8 | Switches | Ultralow-power, High-speed Integrated Si Photonic Switch Enabled by III–V/Si Hybrid MOS Optical Phase Shifters | 10.1109/iedm50572.2025.11353517 |
| 267 | OFC | 8 | Transceivers and links | Multi-rate PAM4 Silicon Photonic Based Receiver Assembly with -10dBm iFEC Sensitivity at 226Gb/s/λ and 125mW/Ch CMOS TIA | 10.1364/ofc.2025.m2g.1 |
| 268 | OFC | 8 | Transceivers and links | 42-Gbps/ch x 4 ch Simultaneous Error-Free Operation with Low-Power Transmitter Flip-Chip-Bonded 1.3-μm LD-Array-on-Si | 10.1364/ofc.2025.m2g.2 |
| 269 | ECOC | 8 | Transceivers and links | High-Performance Heterogeneously Integrated Coherent Optical Sub-Assembly Enabling 130 Gbaud DP-QPSK Transmission | 10.1109/ecoc66593.2025.11263018 |
| 270 | ECOC | 8 | Photodetectors | Integrated Eight-Channel WDM Receiver Utilizing Plasmonic Graphene Photodetectors Enabling Line Rates >800 Gbit/s | 10.1109/ecoc66593.2025.11263306 |
| 271 | CLEO | 8 | Packaging | Aberration-Free 3D-Nanoprinted Fiber-to-chip Coupler with Ellipsoidal Reflectors | 10.1364/cleo_si.2025.ss193_6 |
| 272 | ECOC | 8 | Transceivers and links | 850 nm VCSELs Exceeding 40 GHz Bandwidth Enable 200 Gbps Transmission over 1 00 m Multimode Fiber Link | 10.1109/ecoc66593.2025.11263181 |
| 273 | OFC | 8 | Modulators | High-Speed EML and Assembly Techniques for GPU Cluster System | 10.1364/ofc.2025.tu2j.3 |
| 274 | ACP | 8 | Modulators | High-bandwidth Compact Thin-Film Lithium Niobate Mach-Zehnder Modulator with Transparent Electrode | 10.1109/acp66871.2025.11350744 |
| 275 | ACP | 8 | Modulators | Silicon Photonic Elliptical Microring Modulator with Ultra-Wide Bandwidth over 110 GHz | 10.1109/acp66871.2025.11350627 |
| 276 | ACP | 8 | Circuits for optical links | Monolithic SiGe-BiCMOS Receiver with Inductorless Pseudo-Differential Photodetection Achieving 138.9 Gbps/mm 2 Bandwidth Density | 10.1109/acp66871.2025.11350649 |
| 277 | CLEO | 8 | Transceivers and links | A 448Gbps Silicon Photonic Transceiver with On-Chip Polarization Control | 10.1364/cleo_at.2025.aa125_2 |
| 278 | CLEO | 8 | Photodetectors | Minimizing back reflection of high-speed Ge-on-Si PIN photodetectors with advanced Ge shaping techniques | 10.1364/cleo_at.2025.aa121_1 |
| 279 | OFC | 8 | Lasers and sources | Power-Efficient Tuning (<150 mW) of Electro-optically Tunable RTF Laser with Control Board for Digital Coherent Communications | 10.1364/ofc.2025.m1k.2 |
| 280 | IPC | 8 | Modulators | Compact Silicon Photonics PAM-4 Transmitter by Integrating Dual Parallel Electro-Absorption Modulators and 2D Grating Couplers | 10.1109/ipc65510.2025.11282422 |
| 281 | OFC | 8 | Modulators | Silicon 6.4 Tb/s micro-ring modulator array chip with wavelength multiplexed and port multiplexed for optical interconnect | 10.1364/ofc.2025.w2a.15 |
| 282 | OFC | 8 | Transceivers and links | 60 Tb/s Silicon Photonic Transmission Link Based on Ultrahigh-Coherence Microcomb | 10.1364/ofc.2025.w3h.3 |
| 283 | OFC | 8 | Transceivers and links | Real-time 1.6-Tbps Transmission over 10 km for 6G Fronthaul in Co-packaged Optics Radio Access Networks using Eye-Safe Standard-Single-Mode-Fiber-Fed Remote Laser Sources | 10.1364/ofc.2025.w1c.5 |
| 284 | OFC | 8 | Lasers and sources | High-Temperature Silicon-Based InAs QD Laser for Optical Interconnects | 10.1364/ofc.2025.m1k.4 |
| 285 | ACP | 8 | Passive components | Compact and Broadband Thin-film Lithium Niobate Fast Quasi-adiabatic Mode (De)Multiplexer for 800G Photonic Interconnection | 10.1109/acp66871.2025.11350925 |
| 286 | IPC | 8 | Passive components | Ultra-Dense and Efficient 98-Channel Fiber-to-Chip Connectivity with Polarization Diversity | 10.1109/ipc65510.2025.11282275 |
| 287 | ACP | 8 | Lasers and sources | Thermally Stable High Power 1.3 μm InAs/GaAs Quantum Dot Distributed Feedback Laser Arrays with Ultra-Narrow Linewidth and Low Noise (2025) | 10.1109/acp66871.2025.11350496 |
| 288 | OFC | 8 | Transceivers and links | Simplified Coherent Transceiver Based on DFB Lasers and TFLN Chip for the Next Generation Coherent PON | 10.1364/ofc.2025.tu3g.4 |
| 289 | ECOC | 8 | Transceivers and links | A Si Photonic WDM Receiver with Micro-Ring Resonator Crosstalk Cancellation | 10.1109/ecoc66593.2025.11263075 |
| 290 | ECOC | 8 | Lasers and sources | 16-Wavelength Comb Source Based on Integrated Multiwavlength DFB Lasers for Optical I/O Technology | 10.1109/ecoc66593.2025.11262968 |
| 291 | ECOC | 8 | Lasers and sources | Heterogeneously Integrated III-V/Si DFB Laser Arrays for Dense Wavelength Division Multiplexing | 10.1109/ecoc66593.2025.11262953 |
| 292 | ACP | 8 | Lasers and sources | Monolithically Integrated 4×100 Gb/s Directly Modulated Laser Array | 10.1109/acp66871.2025.11350978 |
| 293 | VLSI Symposia | 8 | Modulators | Digital-To-Optical Converters (DOCs) With Improved Nonlinearity for Energy-Efficient Optical Data Transmission | 10.23919/vlsitechnologyandcir65189.2025.11074976 |
| 294 | ECOC | 8 | Transceivers and links | Co-Packaged Optics Technology Evaluation for Hyperscale Data Center Fabric Switches | 10.1109/ecoc66593.2025.11263202 |
| 295 | ECOC | 8 | Lasers and sources | Demonstration of ±0.5 GHz Lasing Frequency Stability of DFB-CAN with One-Chip Wavelength Monitor and Evaluation of 16QAM 40-km Fiber Transmission | 10.1109/ecoc66593.2025.11263408 |
| 296 | ECTC | 8 | Packaging | Novel Optical Chiplet Structure Based on MCeP® | 10.1109/ectc51687.2025.00306 |
| 297 | OFC | 9 | Switches | Full C-band Two-Dimensional Beam-Steering Silicon PIC and 15.36-Tbit/s Free-Space Optical Transmission | 10.1364/ofc.2025.th4d.2 |
| 298 | CLEO | 9 | Passive components | Second Harmonic Generation in Periodically Poled Thin-Film Lithium Tantalate | 10.1364/cleo_si.2025.ss195_3 |
| 299 | ECOC | 9 | Passive components | InGaP-on-insulator Waveguides for Entangled Pair Generation | 10.1109/ecoc66593.2025.11263179 |
| 300 | IPC | 9 | Other | Octave-Spanning Supercontinua Generation from a Sub-Millimeter-Length Gallium Phosphide Waveguide | 10.1109/ipc65510.2025.11282240 |
| 301 | CLEO | 9 | Lasers and sources | Low voltage, high speed PZT actuated Si3N4 microcombs for laser-tuning-free soliton generation and modulation | 10.1364/cleo_si.2025.ss180_1 |
| 302 | OFC | 9 | Passive components | Integrated reconstructive spectrometer with dispersion-engineered components | 10.1364/ofc.2025.m2d.4 |
| 303 | ACP | 9 | Passive components | Brillouin Scattering Induced Absorption via Backward Brillouin Scattering on SOI platform | 10.1109/acp66871.2025.11350553 |
| 304 | ECOC | 9 | Passive components | Highly Efficient All-Optical Control of Optomechanical Photonic Crystal Nanobeam Cavities via the Mechanical Kerr Effect | 10.1109/ecoc66593.2025.11262990 |
| 305 | CLEO | 9 | Other | Quantum frequency conversion for networking via the telecom E-band | 10.1364/cleo_si.2025.ss115_2 |
| 306 | ECOC | 9 | Other | Integrated Silicon Photonic Phased Arrays for Joint Optical Wire-Less Communications and LiDAR Sensing Applications | 10.1109/ecoc66593.2025.11263119 |
| 307 | VLSI Symposia | 8 | Platforms and materials | Monolithic Optical Clock Distribution in Bulk CMOS Using I-Beam Waveguides | 10.23919/vlsitechnologyandcir65189.2025.11074804 |
| 308 | CLEO | 8 | Lasers and sources | InP-based Membrane Surface-Emitting Lasers in O-band with Highly-Efficient Grating-Coupled Surface Emission | 10.1364/cleo_si.2025.ss126_7 |
| 309 | ACP | 8 | Passive components | Bandgap-Dispersion Engineered Athermal MZI Filter with Wavelength-Selective Thermal Drift | 10.1109/acp66871.2025.11350421 |
| 310 | Advanced Photonics Congress | 8 | Passive components | One Million Quality Factor CMOS-based Integrated Ring Resonators in the Mid-Infrared | 10.1364/iprsn.2025.iw4a.2 |
| 311 | ACP | 8 | Lasers and sources | High-Power hybrid integrated 850 nm III-V-Si 3 N 4 DBR laser | 10.1109/acp66871.2025.11350433 |
| 312 | IPC | 8 | Lasers and sources | Sub-Hertz-Linewidth and Isolator-Free External-Cavity-Locked Laser | 10.1109/ipc65510.2025.11282295 |
| 313 | ACP | 8 | Lasers and sources | Enhancing output of DFB Lasers with Asymmetric Phase Shift and Coupling Coefficient | 10.1109/acp66871.2025.11349765 |
| 314 | CLEO | 8 | Lasers and sources | Wavelength-Tunable Nanophotonic Mode-Locked Laser around 1600 nm | 10.1364/cleo_si.2025.ss166_7 |
| 315 | ACP | 8 | Passive components | Ultra-low loss and ultrabroadband Si 3 N 4 waveguidecrossing using an inverse design method | 10.1109/acp66871.2025.11350560 |
| 316 | CLEO | 8 | Other | Integrated DUV Micro-LED Array with Superior Electrical and Optical Characteristics for Intermixed Solar-Blind Optical Communication | 10.1364/cleo_at.2025.jps100_154 |
| 317 | Silicon Photonics Conference | 8 | Passive components | Aluminum nitride-silicon hybrid thermo-optic phase shifter | 10.1109/siphotonics64386.2025.10984728 |
| 318 | IPC | 8 | Passive components | Vertically Coupled Si 3 N 4 Double Microdisks as a Photonic Molecule for 3D Nanophotonics | 10.1109/ipc65510.2025.11282186 |
| 319 | CLEO | 8 | Lasers and sources | Weakly Anti-Guided Dual Cavity Photonic Crystal VCSEL Arrays | 10.1364/cleo_si.2025.ss126_4 |
| 320 | ECOC | 8 | Lasers and sources | Monolithic Ring Laser for Optical Frequency Comb Generation | 10.1109/ecoc66593.2025.11263301 |
| 321 | Advanced Photonics Congress | 8 | Passive components | High Efficient Grating Couplers for 300 nm Thick Silicon Nitride Platform | 10.1364/iprsn.2025.ith2b.4 |
| 322 | ACP | 8 | Modulators | Thin-film lithium tantalate electro-optic modulator operating at 900nm wavelength | 10.1109/acp66871.2025.11350720 |
| 323 | OFC | 8 | Lasers and sources | Tunable Quantum Dot Lasers Monolithically Integrated with Silicon Photonics Rings and DBR Gratings | 10.1364/ofc.2025.w1g.6 |
| 324 | OFC | 8 | Photodetectors | A Novel On-Chip Bridged Balanced Photodetector with High Common-Mode Rejection Ratio (~49dB) for FMCW LiDAR | 10.1364/ofc.2025.m3j.2 |
| 325 | Silicon Photonics Conference | 8 | Modulators | Universal All-Silicon Microring Modulator and Detector for O-Band operation | 10.1109/siphotonics64386.2025.10985653 |
| 326 | ACP | 8 | Lasers and sources | Common-Mode Noise Suppression with Dual Self-Injection Locked DFB Lasers on a Si 3 N 4 Microring | 10.1109/acp66871.2025.11349787 |
| 327 | OFC | 8 | Passive components | High-performance and Scalable Four-mode Cyclic Mode Converter Enabled by Semi-inverse Designed Directional Couplers | 10.1364/ofc.2025.m1d.3 |
| 328 | ACP | 8 | Lasers and sources | Heterogeneous Integrated MEMS-VCSEL: A New Generation of High-Speed Broad-Spectrum Gas Detector | 10.1109/acp66871.2025.11350732 |
| 329 | CLEO | 8 | Modulators | Monolithic Thin-Film Lithium Niobate Electro-Optic Modulator Operating at 805 nm | 10.1364/cleo_si.2025.ss183_7 |
| 330 | IPC | 8 | Platforms and materials | Wafer-Scale Integration of Lithium Niobate on a Silicon Photonics 200-mm Platform | 10.1109/ipc65510.2025.11282050 |
| 331 | ACP | 8 | Lasers and sources | 100 Gb/s directly modulated 1.3 μm dual wavelength DFB laser for THz communications | 10.1109/acp66871.2025.11350706 |
| 332 | IPC | 8 | Lasers and sources | Single-Output InAs Quantum Dot DFB Laser Using Integrated MMIR for Photonic Applications | 10.1109/ipc65510.2025.11282162 |
| 333 | CLEO | 8 | Lasers and sources | Development of 10-mm-diameter photonic-crystal surface-emitting laser | 10.1364/cleo_si.2025.ss127_6 |
| 334 | CLEO | 8 | Modulators | Highly efficient intramodal and intermodal acousto-optic modulation on an etchless lithium niobate integrated platform | 10.1364/cleo_si.2025.ss189_2 |
| 335 | ACP | 8 | Passive components | Ultra-Compact Inverse-Designed On-Chip Photonic Differentiator | 10.1109/acp66871.2025.11350734 |
| 336 | CLEO | 8 | Passive components | A Compact Integrated Silicon Photonic Processor for Real-Time Polarization Control | 10.1364/cleo_at.2025.aa128_6 |
| 337 | CLEO | 8 | Lasers and sources | Broadband III-V/LiNbO3 Mode-locked Laser | 10.1364/cleo_si.2025.ss150_4 |
| 338 | Silicon Photonics Conference | 8 | Photodetectors | Germanium microring avalanche photodetector for 2 μm wavelengths | 10.1109/siphotonics64386.2025.10984851 |
| 339 | CLEO | 8 | Passive components | A polarization insensitive erbium-doped waveguide amplifier | 10.1364/cleo_si.2025.ss187_8 |
| 340 | ECOC | 8 | Passive components | Integrated Multi-Band Photonic Filter Based on MRR–SSG for Tunable Frequency Hopping | 10.1109/ecoc66593.2025.11263410 |
| 341 | IPC | 8 | Modulators | 25-Gbps All-Optical Prz-Ook Inversion Modulation Via Two-Photon-Absorption-Induced Free-Carrier-Absorption Effect in SiC Micro-Ring | 10.1109/ipc65510.2025.11282218 |
| 342 | ECOC | 8 | Transceivers and links | Heterogeneous Integrated III-V-on-Soi Transmitter for 6G FiWi mmWave/FSO Integrated Sensing and Communication | 10.1109/ecoc66593.2025.11263375 |
| 343 | ACP | 8 | Photodetectors | Waveguide-Integrated Graphene-Colloidal-Quantum-Dots-Graphene heterostructure Photodetector with High sensitivity | 10.1109/acp66871.2025.11350661 |
| 344 | OFC | 8 | Modulators | Integrated Frequency-agile 780 nm PZT Silicon Nitride Ring Modulator and Application to sub-Doppler Atom Cooling | 10.1364/ofc.2025.th2a.58 |
| 345 | CLEO | 8 | Modulators | MOSCAP Silicon Microring Modulator with Enhanced Linearity | 10.1364/cleo_si.2025.ss187_2 |
| 346 | CLEO | 8 | Modulators | Micro-Transfer Printed 58 Gbps Indium Phosphide Modulators Integrated with Low-Loss Silicon Nitride | 10.1364/cleo_at.2025.aa127_7 |
| 347 | CLEO | 8 | Platforms and materials | Fabrication of heterogeneously integrated GaN microresonator on SiO2/Si substrate | 10.1364/cleo_si.2025.ss194_5 |
| 348 | CLEO | 8 | Passive components | Electro-Optic Polarization Mode Converter on Periodically Poled Thin Film Lithium Niobate on Insulator Platform | 10.1364/cleo_si.2025.ss168_6 |
| 349 | ACP | 8 | Lasers and sources | High-Performance III-V/Si 3 N 4 Hybrid-Integrated Mode-Locked Laser | 10.1109/acp66871.2025.11350683 |
| 350 | CLEO | 8 | Modulators | Silicon-based Acousto-optic Mach-Zehnder Modulators | 10.1364/cleo_si.2025.ss189_6 |
| 351 | CLEO | 8 | Modulators | Micro-transfer printed Si-LN Bragg Grating modulator | 10.1364/cleo_at.2025.jps100_101 |
| 352 | ACP | 8 | Photodetectors | Suspended thin-film lithium tantalate waveguide-integrated photodetector based on pyroelectric effect | 10.1109/acp66871.2025.11350936 |
| 353 | OFC | 8 | Passive components | Low-loss Fan-in/Fan-out Device for Coupled four-core Fiber Using a Femtosecond Laser Direct Inscription Technique | 10.1364/ofc.2025.m4j.5 |
| 354 | CLEO | 8 | Passive components | GaN Photonic Integrated Circuits with High Extinction Ratio in O-band and Short-Wavelength Infrared Range | 10.1364/cleo_at.2025.jps100_139 |
| 355 | OFC | 8 | Modulators | Programmable Microring Modulators with High Extinction Ratio and Tunable Quality Factor | 10.1364/ofc.2025.w2a.23 |
| 356 | OFC | 8 | Switches | Enhanced Atmospheric Turbulence Resiliency in Free Space Optical Communication (FSOC) with MIMO Programmable Silicon-Photonics Processor | 10.1364/ofc.2025.m4g.4 |
| 357 | CLEO | 8 | Lasers and sources | 40-Hz linewidth laser on lithium niobate on insulator | 10.1364/cleo_si.2025.ss166_1 |
| 358 | IPC | 8 | Switches | Nanophotonic Resistive Switching in Ag-ITO-SiO 2 on Si: A Pathway to High-Density Optical Storage | 10.1109/ipc65510.2025.11282274 |
| 359 | CLEO | 8 | Modulators | Lithium-niobate nanophotonic digital-to-analog link for efficient computing | 10.1364/cleo_si.2025.ss183_1 |
| 360 | CLEO | 8 | Lasers and sources | Brillouin laser and high-resolution filter using an integrated tellurite covered silicon nitride microdisk | 10.1364/cleo_si.2025.ss192_7 |
| 361 | IPC | 8 | Modulators | Efficient All-Optical Modulation via ENZ-Statedriven ITO Ring Resonator with Layered Bus-Ring Integration | 10.1109/ipc65510.2025.11282221 |
| 362 | Silicon Photonics Conference | 8 | Modulators | Acousto-optic modulation on aluminum scandium nitride - silicon hybrid integrated platform | 10.1109/siphotonics64386.2025.10985654 |
| 363 | CLEO | 8 | Modulators | Efficient wideband RF/mm-wave-to-optical signal transduction by a monolithic CMOS LNA and photonic molecule modulator | 10.1364/cleo_at.2025.pd104_6 |
| 364 | CLEO | 8 | Passive components | Narrowband wavelength division multiplexing enabled by co-optimization with distributed Bragg gratings | 10.1364/cleo_si.2025.ss165_6 |
| 365 | Silicon Photonics Conference | 8 | Switches | Silicon thermo-optic switch based on photonic crystal nanobeam cavity with doped-silicon heaters | 10.1109/siphotonics64386.2025.10985597 |
| 366 | CLEO | 8 | Passive components | Single-shot Integrated Computational Spectrometer with Random Projection and Antenna Arrays | 10.1364/cleo_at.2025.aa124_2 |
| 367 | ECOC | 8 | Lasers and sources | Novel Polarization-Dependence-Free Optical Injection-Locking Circuit Using $\lambda / 4$ Phase-Shift-Free HR DFB LD at $1.5 \mu ~\mathrm{m}$ | 10.1109/ecoc66593.2025.11263060 |
| 368 | CLEO | 8 | Switches | Polarization-Insensitive Silicon Optical Switch with Nanosecond Switching Speed | 10.1364/cleo_at.2025.aa120_5 |
| 369 | ACP | 8 | Passive components | High-delay-density and Low-loss Silicon Optical Delay Line Using Waveguide Superlattice | 10.1109/acp66871.2025.11350776 |
| 370 | CLEO | 8 | Modulators | Micro-transfer-printed up to 1.1-cm-long Thin-Film Lithium Niobate Mach-Zehnder Modulator Coupon | 10.1364/cleo_si.2025.ss183_5 |
| 371 | CLEO | 8 | Lasers and sources | Broadband Light Emission from InP Based Nanostructures using MOVPE | 10.1364/cleo_si.2025.ss136_2 |
| 372 | CLEO | 8 | Passive components | Silicon Carbide Euler Spiral-Ring Resonator for Kerr nonlinearity | 10.1364/cleo_at.2025.jps100_6 |
| 373 | CLEO | 8 | Lasers and sources | Intrinsically Radiation Tolerant Quantum Dot Lasers | 10.1364/cleo_si.2025.ss124_7 |
| 374 | ECOC | 8 | Passive components | Broadband Athermal Silicon Nitride Microring Resonators with Improved Stability | 10.1109/ecoc66593.2025.11263452 |
| 375 | Advanced Photonics Congress | 8 | Passive components | Highly Sensitive, Direct Dispersion Characterization of Short Silicon Nitride Waveguides and Their Couplers | 10.1364/iprsn.2025.iw4a.3 |
| 376 | ECOC | 8 | Lasers and sources | A Photonic Integrated Erbium DBR Laser Via Scalable Manufacturing | 10.1109/ecoc66593.2025.11263131 |
| 377 | OFC | 8 | Passive components | A Spot-Size-Converter for O-Band Standard Single Mode Fiber with Sub-decibel Coupling Loss | 10.1364/ofc.2025.w2a.12 |
| 378 | CLEO | 8 | Passive components | High-Resolution Spectrometer Chip using a Tunable Multimode Waveguide on Thin-Film Lithium Niobate | 10.1364/cleo_at.2025.jps100_17 |
| 379 | CLEO | 8 | Photodetectors | High-Responsivity Ge-Si Photodetector based on Phototransistor Arrays | 10.1364/cleo_at.2025.aa121_3 |
| 380 | ECOC | 8 | Lasers and sources | Tunable Long Range OFDR Enabled by Ultrastable SiN ECTL | 10.1109/ecoc66593.2025.11263385 |
| 381 | CLEO | 8 | Lasers and sources | Linewidth-Reduced Optical Injection-Locked Laser Utilizing Four-Phase-Shifted Sampled Bragg Gratings | 10.1364/cleo_at.2025.jps200_65 |
| 382 | CLEO | 8 | Passive components | Graphene oxide waveguide and microring polarizers on silicon photonic platform | 10.1364/cleo_at.2025.jps100_88 |
| 383 | CLEO | 8 | Passive components | 900k Finesse Micro-Cavities in the Near Infrared Regime | 10.1364/cleo_si.2025.ss191_7 |
| 384 | CLEO | 8 | Passive components | Germano-Silicate Ultra-high Q Anneal-free Integrated Miroresonators | 10.1364/cleo_si.2025.ss191_2 |
| 385 | ACP | 8 | Platforms and materials | Ultra-Low-Loss 250nm-thick Silicon Nitride Photonic Integrated Circuits | 10.1109/acp66871.2025.11350021 |
| 386 | CLEO | 8 | Modulators | Integrated Low-Power Blue Light PZT Silicon Nitride Ring Modulator for Atomic and Quantum Applications | 10.1364/cleo_si.2025.ss160_5 |
| 387 | ACP | 8 | Passive components | Generalized Inverse Design of a Compact Polarization Beam Splitter on X-cut TFLN | 10.1109/acp66871.2025.11349989 |
| 388 | CLEO | 8 | Modulators | 25-Gbps All-Optical Mach-Zehnder Modulator Induced by Kerr-effect-assisted Silicon Carbide Micro-ring Resonator with interfered Fano resonance | 10.1364/cleo_at.2025.jps100_52 |
| 389 | CLEO | 8 | Modulators | Electro-optic modulation on low-loss hybrid Si3N4 – ScAlN platform | 10.1364/cleo_si.2025.ss140_2 |
| 390 | CLEO | 8 | Passive components | Low-power 7-bit hybrid volatile/ nonvolatile tuning of ring resonators | 10.1364/cleo_at.2025.aa120_3 |
| 391 | CLEO | 8 | Lasers and sources | Continuous Wave Mid-Infrared Lasing from Single InAs Nanowires Grown on Silicon | 10.1364/cleo_si.2025.ss126_6 |
| 392 | IPC | 8 | Lasers and sources | Agile Quantum-Dash Comb Laser with Phase-Tuned Optical Feedback | 10.1109/ipc65510.2025.11282154 |
| 393 | CLEO | 8 | Platforms and materials | Integrated TiO2 photonics on glass substrates | 10.1364/cleo_at.2025.aa127_6 |
| 394 | ACP | 8 | Lasers and sources | Heterogeneous integration of III-V semiconductor lasers on 300 mm 220 nm silicon photonics platform | 10.1109/acp66871.2025.11349759 |
| 395 | ECOC | 8 | Lasers and sources | Hybrid Integrated Wavelength Tunable Laser Based on Sampled Multimode Waveguide Gratings | 10.1109/ecoc66593.2025.11263032 |
| 396 | OFC | 8 | Transceivers and links | 650 nm LED Integrated in PON Optical Sub Assembly for Future PON Management | 10.1364/ofc.2025.w3j.7 |
| 397 | ECTC | 8 | Platforms and materials | Imaging Assisted Dual Sided Light Coupling Technique for Propagation Loss Estimation of Waveguide Interconnects | 10.1109/ectc51687.2025.00389 |
| 398 | CLEO | 8 | Modulators | Microwave-Photonic Link with 33 dB Gain Based on All-Optical Amplification and Highly Efficient Silicon-Organic Hybrid (SOH) Modulators | 10.1364/cleo_si.2025.ss167_4 |
| 399 | OFC | 8 | Lasers and sources | Strong Bandwidth Enhancement of Zn-Diffusion Single-Mode 850 nm VCSEL Transmission over Graded-Index Single-Mode Fiber | 10.1364/ofc.2025.w2a.16 |
| 400 | CLEO | 8 | Photodetectors | Edge-coupled III-V SPADs with high avalanche triggering probabilities | 10.1364/cleo_si.2025.ss136_4 |
| 401 | ACP | 8 | Switches | Non-Uniform Programmable Silicon Photonic Mesh | 10.1109/acp66871.2025.11350656 |
| 402 | ACP | 8 | Switches | Single-layer Polarization-insensitive Silicon Optical Switch based on Series Phase Shifter | 10.1109/acp66871.2025.11350733 |
| 403 | CLEO | 8 | Passive components | Magneto-Optic Non-Reciprocal Behavior in Silicon Photonic Resonators with Integrated 2D CuCrP2S6 | 10.1364/cleo_at.2025.jps200_25 |
| 404 | ACP | 8 | Passive components | Low-loss and Compact Silicon Nitride Photonic Chip for Dispersion Control | 10.1109/acp66871.2025.11349906 |
| 405 | ACP | 8 | Passive components | Inverse-designed compact waveguide crossing for short-wavelength mid-infrared | 10.1109/acp66871.2025.11349938 |
| 406 | ACP | 8 | Platforms and materials | Wafer-Level Characterization of Low-Loss Silicon Photonic Devices Using a High-Throughput and Robust On-Chip Test Structure | 10.1109/acp66871.2025.11350590 |
| 407 | ACP | 8 | Modulators | Highly efficient acousto-optic modulation in antimony trisulfide with strong photoelasticity integrated on thin-film lithium niobate | 10.1109/acp66871.2025.11349985 |
| 408 | IPC | 8 | Passive components | Waveguide Grating on Lithum Niobate on Insulator for Electrically Modulated Filter | 10.1109/ipc65510.2025.11281990 |
| 409 | CLEO | 8 | Passive components | Large quadratic modulation instability gain in nanophotonic lithium niobate | 10.1364/cleo_si.2025.ss100_4 |
| 410 | ACP | 8 | Passive components | Multi-Wavelength Selective Control System Design for Microring Resonator | 10.1109/acp66871.2025.11349871 |
| 411 | ECOC | 8 | Passive components | Ultralow-Loss Silicon Optical Tunable Delay Lines Using Ridge Waveguides | 10.1109/ecoc66593.2025.11263401 |
| 412 | OFC | 8 | Photodetectors | Planar Tandem APD Arrays with a Large Window Size, High-Responsivity and High-Speed Performance | 10.1364/ofc.2025.th3e.5 |
| 413 | IPC | 8 | Lasers and sources | Semiconductor Laser with Mode-Locking and Single-Longitudinal Bifunctional Operation | 10.1109/ipc65510.2025.11282010 |
| 414 | ACP | 8 | Lasers and sources | Optically pumped vertical-cavity surface-emission laser based on quasi-2D perovskite | 10.1109/acp66871.2025.11349857 |
| 415 | IPC | 8 | Modulators | Experimental Investigation of Compact Electro-Optic Modulators Based on Meandered Thin-Film Lithium Niobate Waveguides | 10.1109/ipc65510.2025.11282266 |
| 416 | CLEO | 8 | Passive components | High-efficiency 3D Multi-tip Edge Coupler Fabricated by Grayscale Lithography | 10.1364/cleo_at.2025.aa124_5 |
| 417 | ACP | 8 | Passive components | Ultra-Compact Si-SiN Interlayer Coupling Using Shortcuts-to-Adiabaticity | 10.1109/acp66871.2025.11349815 |
| 418 | CLEO | 8 | Lasers and sources | Distributed-feedback InP-based laser diode on high-thermal conductivity silicon carbide substrate | 10.1364/cleo_at.2025.jps200_155 |
| 419 | CLEO | 8 | Passive components | Pulse-Pumped Second-Order and Third-Order Nonlinear Interactions using Integrated Lithium Niobate Chips | 10.1364/cleo_si.2025.ss100_2 |
| 420 | CLEO | 8 | Lasers and sources | Heterostructure photonic crystal lasers monolithically integrated on SOI | 10.1364/cleo_si.2025.ss127_2 |
| 421 | CLEO | 8 | Lasers and sources | LNOI external cavity laser with 25 Hz intrinsic linewidth | 10.1364/cleo_si.2025.ss125_2 |
| 422 | CLEO | 8 | Lasers and sources | High-Speed Blue Superluminescent Diode Array for 34.17Gbps Visible Light Communication | 10.1364/cleo_at.2025.jps100_34 |
| 423 | CLEO | 8 | Passive components | Efficient and Compact Multimode Interior-Ridge Heater for DWDM Systems | 10.1364/cleo_at.2025.aa124_1 |
| 424 | CLEO | 8 | Modulators | Interdigitated T-Electrodes for High-Speed, Low Drive-Voltage Electro-Optic Modulators | 10.1364/cleo_si.2025.ss183_6 |
| 425 | CLEO | 8 | Passive components | Ultra High-Q tunable microring resonators by slow light | 10.1364/cleo_si.2025.ss191_3 |
| 426 | ACP | 8 | Passive components | Inverse-designed Multi-mode Recirculating Structures on Silicon | 10.1109/acp66871.2025.11350637 |
| 427 | ACP | 8 | Passive components | Design and Implementation of a Tunable On-Chip Multi-Channel Optical Filter | 10.1109/acp66871.2025.11350631 |
| 428 | Advanced Photonics Congress | 8 | Passive components | Enhancement of Optical Bistability in Suspended Photonic Crystal Cavity for Switching Application | 10.1364/iprsn.2025.iw2a.2 |
| 429 | IPC | 8 | Passive components | Inverse-Designed Ultra-Wideband and Compact SU-8 Polymer Waveguide Crossing | 10.1109/ipc65510.2025.11282015 |
| 430 | CLEO | 8 | Lasers and sources | Eccentric Annular VCSEL for Speckle-Free Imaging and Far-Field Shaping | 10.1364/cleo_at.2025.aa122_4 |
| 431 | CLEO | 8 | Passive components | Nonreciprocal Intermodal Conversion and Acousto-Optic Modulation in Thin-Film Lithium Niobate | 10.1364/cleo_si.2025.ss189_3 |
| 432 | OFC | 8 | Lasers and sources | InP-Based Photonic Crystal Surface Emitting Lasers for Optical Communication and LiDAR Applications | 10.1364/ofc.2025.th3e.3 |
| 433 | ACP | 8 | Passive components | Inverse design of on-chip optical filter by tandem neural networks | 10.1109/acp66871.2025.11350820 |
| 434 | CLEO | 8 | Lasers and sources | Low Loss Surface Gratings Demonstrated in Bragg Laser Diodes | 10.1364/cleo_si.2025.ss126_5 |
| 435 | OFC | 8 | Modulators | Demonstration of Mid-Wavelength Infrared IM/DD Communications Using Air-suspended Thin-Film Lithium Niobate Intensity Modulator | 10.1364/ofc.2025.th3j.1 |
| 436 | ACP | 8 | Lasers and sources | Versatile low-noise laser via multi-material hybrid integration | 10.1109/acp66871.2025.11350582 |
| 437 | Advanced Photonics Congress | 8 | Platforms and materials | Multilayer integration platform with low propagation and transition losses for dense optical phased arrays | 10.1364/iprsn.2025.iw3a.2 |
| 438 | ACP | 8 | Passive components | Advanced Mid-Infrared On-Chip Spectrometer with High Resolution and Broad Bandwidth | 10.1109/acp66871.2025.11350831 |
| 439 | ACP | 8 | Lasers and sources | An ultra-broadband optical parametric amplifier based on Ge-Sb-S integrated waveguide | 10.1109/acp66871.2025.11349729 |
| 440 | OFC | 8 | Passive components | Ultra-Narrow-Bandwidth Silicon Photonic Tunable Second-Order CROW Filter with Low Insertion Loss for Carrier-Extracted Self-Coherent (CESC) Detection | 10.1364/ofc.2025.tu2g.4 |
| 441 | CLEO | 8 | Lasers and sources | Vortex Nanolaser based on Pseudospin in Photonic Graphene | 10.1364/cleo_si.2025.ss188_2 |
| 442 | OFC | 8 | Lasers and sources | A Zero-Change Isolator-Replacement Circuit in Silicon-On-Insulator Leveraging Controlled Self-Injections | 10.1364/ofc.2025.m3j.6 |
| 443 | ACP | 8 | Photodetectors | High Responsivity and High Output Power Photodiodes Utilizing Distributed Bragg Reflectors | 10.1109/acp66871.2025.11350993 |
| 444 | Silicon Photonics Conference | 8 | Passive components | High-Efficiency Apodized Si-SiN Dual-Layer Waveguide Grating Antenna | 10.1109/siphotonics64386.2025.10984563 |
| 445 | CLEO | 8 | Passive components | Continuously Tunable Power Splitter for Monolithically Integrated Silicon Photonics | 10.1364/cleo_at.2025.jps100_92 |
| 446 | ACP | 8 | Passive components | An Ultra-compact Scalable Three-mode (De)Multiplexer by GPU-accelerated Inverse Design | 10.1109/acp66871.2025.11350828 |
| 447 | ACP | 8 | Photodetectors | Microring Resonator Enhanced Graphene Photodetector Based on Photo-Thermoelectric Effect | 10.1109/acp66871.2025.11350842 |
| 448 | CLEO | 8 | Passive components | Integrated Metamaterial Quarter Waveplate for Vertical Emission with Polarization Control | 10.1364/cleo_at.2025.jps100_65 |
| 449 | CLEO | 8 | Lasers and sources | A Large-mode-area Erbium-doped waveguide amplifier with more than 18 dBm output power | 10.1364/cleo_at.2025.jps100_150 |
| 450 | OFC | 8 | Switches | Broadband and Low-Crosstalk 2×2 Electro-Optic Switch via Micro-Transfer Printing TFLN on Si3N4 | 10.1364/ofc.2025.w3f.2 |
| 451 | CLEO | 8 | Passive components | Periodically poled lithium niobate linearly-uncoupled resonators for reconfigurable spontaneous parametric downconversion | 10.1364/cleo_fs.2025.ff106_6 |
| 452 | ACP | 8 | Passive components | Band-Rejection Filter with Grating-Assisted Directional Couplers Embedded in Mach-Zehnder Interferometer Arms | 10.1109/acp66871.2025.11350948 |
| 453 | CLEO | 8 | Passive components | Nonlinear Cavity Mode Hybridization and Dispersion Engineering Using an Inverse-Designed Mode Converter | 10.1364/cleo_si.2025.ss192_4 |
| 454 | Silicon Photonics Conference | 8 | Modulators | Optical Power Induced Bandwidth Enhancement in Silicon Microring Modulator (SiMRM) | 10.1109/siphotonics64386.2025.10985454 |
| 455 | CLEO | 8 | Passive components | Plasmonic Signal Amplification in Plasmonic Waveguide by Surface Acoustic Wave | 10.1364/cleo_fs.2025.ff127_7 |
| 456 | IPC | 8 | Platforms and materials | Systematic Study of Sin Films Towards Cost-Effective and Low-Loss Photonic Applications | 10.1109/ipc65510.2025.11282183 |
| 457 | CLEO | 8 | Lasers and sources | Enhanced Gain in 1.3 μm Quantum-Dot Semiconductor Optical Amplifiers Using a Double-Pass Configuration | 10.1364/cleo_at.2025.jps200_70 |
| 458 | CLEO | 8 | Lasers and sources | Large Bandwidth Electro-optically Tunable Hybrid Integrated Laser at 780 nm | 10.1364/cleo_si.2025.ss166_5 |
| 459 | OFC | 8 | Passive components | Asymmetric bridged coupler-based polarization beam splitter on thin-film lithium niobate platform | 10.1364/ofc.2025.w2a.9 |
| 460 | CLEO | 8 | Platforms and materials | High-Power Tolerance of PFAS-Free Single-Mode Polymer Optical Waveguides at 1550 nm | 10.1364/cleo_si.2025.ss194_4 |
| 461 | OFC | 8 | Passive components | 9-THz Wideband PPLN-Based Wavelength Converter for Simultaneous Conversion of C+L-Band WDM Signal to Full S-Band | 10.1364/ofc.2025.w1i.2 |
| 462 | ECOC | 8 | Lasers and sources | High-Power, Narrow-Linewidth Multi-Channel Interference Widely Tunable Lasers Based on Butt-Joint Regrowth | 10.1109/ecoc66593.2025.11263160 |
| 463 | CLEO | 8 | Lasers and sources | High Gain and Adjustable Polarization Sensitivity in Silicon Photonics LMA Amplifiers | 10.1364/cleo_si.2025.ss161_6 |
| 464 | CLEO | 8 | Passive components | Photonic integrated silicon nitride 17-meter-long 250-million-Q coil waveguide resonator | 10.1364/cleo_si.2025.ss192_1 |
| 465 | ACP | 8 | Passive components | Broadband and Robust Suspended Grating Coupler on Ultra Thin Lithium Niobate | 10.1109/acp66871.2025.11349867 |
| 466 | Silicon Photonics Conference | 8 | Passive components | Towards precise trimming and programming of photonic integrated circuits | 10.1109/siphotonics64386.2025.10984480 |
| 467 | Advanced Photonics Congress | 8 | Lasers and sources | Silicon Nitride Ring Resonator Integrated Tunable Lasers Using Chip-to-Chip Butt-Coupling Technology | 10.1364/iprsn.2025.jtu3a.3 |
| 468 | ACP | 8 | Lasers and sources | Bidirectional Electrostatic-Actuated HI MEMS-VCSEL | 10.1109/acp66871.2025.11350909 |
| 469 | CLEO | 8 | Platforms and materials | An Active Building Block for Transition to Three-Dimensional Photonic Integrated Circuits | 10.1364/cleo_at.2025.jps100_103 |
| 470 | OFC | 8 | Lasers and sources | Widely Tunable InP-on-silicon Lasers based on the Micro-Transfer Printing of Double-Ridge Coupons | 10.1364/ofc.2025.w1g.5 |
| 471 | ACP | 8 | Modulators | On-chip Fourier Transform Spectrometer based on Thin Film Lithium Niobate Michelson Interferometer Modulator | 10.1109/acp66871.2025.11351001 |
| 472 | OFC | 8 | Passive components | Measuring Broadly Spanning Lasers at Nanosecond Speed with a Silicon Photonic Wavemeter | 10.1364/ofc.2025.m2d.6 |
| 473 | CLEO | 8 | Lasers and sources | Low-Phase-Noise Quantum-Dash Mode-Locked Laser Diodes with Integrated External Feedback Circuits Based on Facet-Attached Micro-Lenses | 10.1364/cleo_at.2025.aa122_1 |
| 474 | Advanced Photonics Congress | 8 | Passive components | Characterization of DC Kerr Effect in Silicon Microring Resonators | 10.1364/iprsn.2025.jtu3a.1 |
| 475 | ECOC | 8 | Modulators | Efficient InGaAsP MOSCAP Microring Optical Modulator on III-V Membrane Platform | 10.1109/ecoc66593.2025.11263386 |
| 476 | CLEO | 8 | Platforms and materials | Development of fabrication technology for silicon photonic circuits using UV nanoimprint lithography | 10.1364/cleo_si.2025.ss173_3 |
| 477 | IPC | 8 | Lasers and sources | 6-GHz Bandwidth and Sub-0.01% Nonlinearity in 1.55-μm DFB Laser for FMCW LiDAR Systems | 10.1109/ipc65510.2025.11282011 |
| 478 | ACP | 8 | Lasers and sources | An Edge Emitting Laser With on-Chip Integrated Two-Photon Polymerization 3D Printed Sidewall Convex Lens | 10.1109/acp66871.2025.11349846 |
| 479 | Advanced Photonics Congress | 8 | Passive components | Photonic integrated components based on aluminum oxide for the blue and near-UV spectral range | 10.1364/iprsn.2025.iw3a.3 |
| 480 | OFC | 8 | Platforms and materials | Low-Loss Photonic Circuits Fabricated on Antimony Trisulphide on Thin-Film Lithium Niobate Towards Nonlinear-Optic Applications | 10.1364/ofc.2025.w2a.29 |
| 481 | CLEO | 8 | Lasers and sources | Wavelength-Controllable Nanolasers at ~1.5 μm based on Single-crystal 2D ErOCl with Giant Optical Gain | 10.1364/cleo_at.2025.aa122_6 |
| 482 | IPC | 8 | Lasers and sources | Miniaturized VCSEL Array With Ring-Shaped Zn-Diffusion Apertures for High-Speed and High-Brightness Performances | 10.1109/ipc65510.2025.11282146 |
| 483 | CLEO | 8 | Modulators | Fully Micro-Transfer Printed Heterogenous Thin-Film Lithium Niobate – Silicon Nitride Microring Modulator at Visible Wavelengths | 10.1364/cleo_at.2025.aa119_3 |
| 484 | ACP | 8 | Switches | Nonvolatile Silicon-based Optical Switch based on Low-loss Phase Change Material | 10.1109/acp66871.2025.11350472 |
| 485 | Silicon Photonics Conference | 7 | Packaging | Electronic-Photonic Integrated Circuits through Micro-Transfer Printing | 10.1109/siphotonics64386.2025.10984590 |
| 486 | CLEO | 7 | Packaging | High-performance and diverse optical I/O solutions on a 300-mm monolithic CMOS-SiPh platform | 10.1364/cleo_at.2025.aa129_3 |
| 487 | CLEO | 7 | Packaging | Towards Scalable Photonic Motherboards | 10.1364/cleo_si.2025.ss172_7 |
| 488 | ACP | 7 | Circuits for optical links | A Preset-free Wavelength Locking Method for Microring Resonators Based on Temporal Logic and Dithering Signals | 10.1109/acp66871.2025.11350489 |
| 489 | CLEO | 6 | Packaging | Improved Automated Assembly Process for Edge-Coupled Chip-Scale Hybrid Laser Systems | 10.1364/cleo_at.2025.aa124_6 |
| 490 | CLEO | 6 | Packaging | High throughput micro-lens integration with micro-dispenser | 10.1364/cleo_si.2025.ss137_2 |
| 491 | OFC | 6 | Packaging | Photonic Modules with High Density Polymer Waveguide Interface | 10.1364/ofc.2025.th3h.4 |
| 492 | CLEO | 6 | Packaging | Pluggable Single-Mode Fiber-Chip Connections Using Facet- Attached Microlenses (FaML) and Passive Mechanical Joints | 10.1364/cleo_si.2025.ss172_4 |
| 493 | CLEO | 6 | Packaging | Robust photonic chip packaging for extreme environments | 10.1364/cleo_si.2025.ss137_5 |
| 494 | CLEO | 6 | Packaging | Direct Laser Written Tapered Polymer Optical Probes for in-situ Fiber-to-Device Coupling and Wafer-Scale Optical Probing | 10.1364/cleo_at.2025.jps100_78 |
| 495 | ACP | 6 | Packaging | Fast Fiber Alignment System for Silicon Photonics Using Model Fitting Approach | 10.1109/acp66871.2025.11350402 |
| 496 | ECOC | 6 | Packaging | 3D Silicon Nitride Waveguide Interposers for High-Density Scale-up Chiplet Interconnects | 10.1109/ecoc66593.2025.11263305 |
| 497 | OFC | 6 | Packaging | Connectorized Optical I/O Chiplet with V-groove for AI and High Performance Computing | 10.1364/ofc.2025.th3h.2 |
| 498 | ACP | 7 | Packaging | A Low-Loss Fan-In/Fan-Out Device Based on Mode-Field Robust Bridge Fiber | 10.1109/acp66871.2025.11350565 |
| 499 | ECOC | 7 | Packaging | Anti-Reflection Coated SSMF to Hollow-Core Fiber Splicing with Low-Loss and Low Back-Reflection | 10.1109/ecoc66593.2025.11263094 |
| 500 | CLEO | 7 | Packaging | Fully spliced SSMF-hollow-core-fiber-SSMF interconnection with low-loss and low back-reflection | 10.1364/cleo_si.2025.ss128_5 |

## Industry and invited talks for the talk-ingest route (not in the selection)

| Conference | Score | Title | Id |
|---|---|---|---|
| ECOC | 0 | IP Over DWDM at Scale: Pluggable Transformation at Meta | 10.1109/ecoc66593.2025.11263368 |
| IEDM | 3 | Silicon Photonics Modulators and Photodetectors for Next-Generation CPO and Optical I/O | 10.1109/iedm50572.2025.11353833 |
| OFC | 1 | Performance Limitations and Optimizations of Linear Driver Optics for 200G/Lane and beyond | 10.1364/ofc.2025.m2h.1 |
| OFC | 0 | Electronic-Photonic Co-design for Next Generation Optical Transceivers | 10.1364/ofc.2025.m2h.5 |
| OFC | 2 | TSMC in the Silicon Photonics Era - an electrical perspective | 10.1364/ofc.2025.tu3g.1 |
| OFC | 0 | Reliable Deployment and Operation of 400ZR Pluggable Optics for DCI at Hyperscale | 10.1364/ofc.2025.tu3i.1 |
| OFC | 2 | Multi-Wavelength Quantum Dot Comb Lasers | 10.1364/ofc.2025.w1g.3 |
| OFC | 0 | Photonic Fabric for Memory and Compute Disaggregation | 10.1364/ofc.2025.w3d.1 |
| OFC | 0 | Photonic and Electronic Co-Packaging Technologies – From Research to Pilot Manufacturing | 10.1364/ofc.2025.w4a.1 |
| VLSI Symposia | 3 | Key Technologies and Performance Aspects for Electrical and Optical Interconnects | 10.23919/vlsitechnologyandcir65189.2025.11075044 |
