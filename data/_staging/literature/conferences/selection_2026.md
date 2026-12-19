# Conference selection 2026 (DevLog-043)

Written by `scripts/conf_prefilter.py select --year 2026 --top 500` from the scored batches (git-ignored `cache/literature/conf_scoring/2026/`). Rule: score 7+ eligible (8+ for records without an abstract, 6+ for core interconnect and packaging records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated conditions, stated numbers; floors of 45 packaging and 25 link-circuit papers measured with optics, up to the eligible supply; at most 30 % per topic; 4 per last author per topic below score 9. Papers already in the atlas are not candidates (counted below). Rerunning overwrites this file.

Selected 500 of 4429 scored records; lowest selected score 6.

| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |
|---|---|---|---|---|---|
| CLEO | 1572 | 196 | 239 | 153 | 1 |
| ECOC | 671 | 117 | 145 | 112 | 2 |
| ACP | 650 | 77 | 92 | 71 | 0 |
| CLEO-PR | 507 | 45 | 66 | 42 | 0 |
| OFC | 646 | 30 | 62 | 34 | 145 |
| Silicon Photonics Conference | 74 | 31 | 35 | 27 | 0 |
| ECTC | 54 | 18 | 29 | 26 | 11 |
| Advanced Photonics Congress | 189 | 13 | 19 | 13 | 0 |
| VLSI Symposia | 17 | 7 | 9 | 8 | 1 |
| IEDM | 30 | 8 | 9 | 7 | 0 |
| ISSCC | 19 | 7 | 8 | 7 | 1 |
| Total | 4429 | 549 | 713 | 500 | 161 |

| Topic | Eligible | Selected |
|---|---|---|
| Lasers and sources | 164 | 102 |
| Passive components | 144 | 96 |
| Modulators | 94 | 89 |
| Transceivers and links | 61 | 53 |
| Packaging | 56 | 45 |
| Photodetectors | 52 | 42 |
| Switches | 32 | 24 |
| Platforms and materials | 33 | 21 |
| Circuits for optical links | 17 | 15 |
| Other | 60 | 13 |

## Selected papers

| # | Conference | Score | Topic | Title | Id |
|---|---|---|---|---|---|
| 1 | IEDM | 10 | Platforms and materials | Wafer-Scale TFLN-on-Silicon Photonics Heterogeneous Integration Platform Featuring 110- GHz TFLN Modulators and Ge Photodetectors for 400 G/Lane Optical Interconnects | program:iedm2026:8-5 |
| 2 | ECOC | 10 | Transceivers and links | Industry’s First 12.8T 8×DR8 High-Density Liquid-Cooled 64-Channel Pluggable XPO Optical Module for Scale-Up | 10.1364/eceoc.2026.we5_b3 |
| 3 | ECTC | 10 | Packaging | Thin-Film Lithium Niobate Hybrid Integration for Co-packaged Optics | 10.1109/ectc51846.2026.00018 |
| 4 | ECTC | 10 | Packaging | Detachable Glass Waveguide Connector for Co-Packaged Optics on Silicon Photonics platform with <1.5 dB/Facet Passive Coupling and 280 mW Power Handling | 10.1109/ectc51846.2026.00107 |
| 5 | IEDM | 10 | Photodetectors | 10-μm Ge-on-Si SPAD with Record Low DCR of 0.60 Mcps, NEP 1.61×10-15 W-Hz-1/2 at 1310nm under Room Temperature with Good Wafer Uniformity | program:iedm2026:8-1 |
| 6 | Silicon Photonics Conference | 10 | Passive components | Topology Optimized TE-Pass Polarizer on a Commercial Foundry | 10.1109/siphotonics68911.2026.11520772 |
| 7 | ECOC | 9 | Transceivers and links | O-band 3.2 Tb/s Kerr Microcomb Coherent Transmission for Short-Reach DCI Links | 10.1364/eceoc.2026.we4_p61 |
| 8 | ECOC | 9 | Modulators | 90-GHz Cascaded Microring Modulators Enabling 4.8-Tb/s Optical Interconnects at 600 Gb/s/λ | 10.1364/eceoc.2026.pdp_b_3 |
| 9 | ECOC | 9 | Photodetectors | High Performance Waveguide GeSi Avalanche Photodiode Fully-integrated on a 220 nm Silicon Photonics Platform | 10.1364/eceoc.2026.th1_c5 |
| 10 | OFC | 9 | Transceivers and links | Real-Time 1.2 Tb/s S- Band Silicon Photonics Transceiver Operating at 6-THz Tunable Bandwidth | 10.1364/ofc.2026.w1e.3 |
| 11 | ECOC | 9 | Modulators | Highly Efficient Broadband Thin-Film Lithium Niobate MZM for 1μm Optical Communications | 10.1364/eceoc.2026.mo4_p_34 |
| 12 | OFC | 9 | Transceivers and links | Highly-Integrated 16-channel Silicon-Photonics Optical Engine Enabling PAM6 Transmission with BER < 1E-9 | 10.1364/ofc.2026.m4b.5 |
| 13 | CLEO | 9 | Lasers and sources | 256-Gbps PAM4 and 140-Gbps NRZ Direct Modulation of 1060-nm Single-Mode Metal-Aperture VCSEL | 10.1364/cleo_si.2026.stu2g.5 |
| 14 | ECTC | 9 | Packaging | Next-Generation Optical-Electrical Co-Design Interconnect Using Low-Temperature Hybrid Bonding Technology | 10.1109/ectc51846.2026.00063 |
| 15 | ECOC | 9 | Switches | An 8×8 Optical Circuit Switch in Thin-Film Lithium Tantalate | 10.1364/eceoc.2026.tu1_e4 |
| 16 | ECOC | 9 | Modulators | Ultrafast Electro-Absorption Modulators and Fin-Photodiodes in a SiGe Photonics Platform | 10.1364/eceoc.2026.pdp_b_5 |
| 17 | CLEO | 9 | Modulators | An O-band Silicon-Organic Hybrid (SOH) Mach-Zehnder Modulator (MZM) for PAM4 Signaling up to 232 GBd | 10.1364/cleo_si.2026.sw3a.8 |
| 18 | ECOC | 9 | Modulators | Beyond 110 GHz Silicon-Organic Hybrid Modulator | 10.1364/eceoc.2026.we2_b3 |
| 19 | VLSI Symposia | 9 | Modulators | Depletion-Mode Iii-V/Si SISCAP Mach-Zehnder Modulator Breaking the Efficiency-Bandwidth Trade-off for Co-Packaged Optics | 10.1109/vlsitechnologyandcir65830.2026.11577383 |
| 20 | CLEO | 9 | Lasers and sources | Thin-Film Lithium-Niobate Electro-Optic Frequency-Comb Source for Optical Arbitrary Waveform Generation (OAWG) | 10.1364/cleo_si.2026.sm3g.1 |
| 21 | ECOC | 9 | Modulators | Post-Fabrication Laser-Trimmed Microring Modulator Operating Beyond 100 Gbaud | 10.1364/eceoc.2026.we2_b4 |
| 22 | OFC | 9 | Lasers and sources | High-Efficiency Silicon Nitride Microcombs for Co-Packaged Optics | 10.1364/ofc.2026.th2a.13 |
| 23 | ECOC | 9 | Photodetectors | Record Gain-Bandwidth Product Si-Ge Avalanche Photodiode Enabling an 8×300 Gbps DWDM Receiver | 10.1364/eceoc.2026.th1_c1 |
| 24 | OFC | 9 | Lasers and sources | Quantum-dot frequency-modulated combs for ultra-broadband optical interconnects | 10.1364/ofc.2026.w4e.6 |
| 25 | Advanced Photonics Congress | 9 | Modulators | Heterogeneously Integrated InP MQW Mach-Zehnder Modulators on Silicon Photonics Platform | 10.1364/iprsn.2026.itu2b.3 |
| 26 | OFC | 9 | Circuits for optical links | Up to 200 GBd PAM Signal Reception with 33 GHz ADCs Using 256 GSa/s Analog Demultiplexer (ADeMUX) Chip | 10.1364/ofc.2026.w4j.3 |
| 27 | ECOC | 9 | Modulators | High-bandwidth and High-efficiency MOS Mach-Zehnder Modulator based on InGaAsP Membrane/Si Waveguide with Capacitively-loaded Travelling-wave Electrodes | 10.1364/eceoc.2026.mo4_p_21 |
| 28 | ECOC | 9 | Modulators | A 112 Gbps and Direct-drive Silicon Microdisk Modulator | 10.1364/eceoc.2026.mo4_p_24 |
| 29 | ECOC | 9 | Lasers and sources | 62-GHz Bandwidth 1060-nm Metal-Aperture VCSELs Enabling 256-Gbps PAM4 and Modal-Dispersion-Free SMF/MMF Links | 10.1364/eceoc.2026.we5_i2 |
| 30 | ECOC | 9 | Passive components | Ultrasmall 8-Channel Wavelength/Mode Hybrid Multiplexer with Mosaic Structures for Beyond-Tbit/s Optical Ethernet | 10.1364/eceoc.2026.tu4_e3 |
| 31 | IEDM | 9 | Transceivers and links | A 32-Gb/s/λ, 8-λ Fully Integrated DWDM Optical Engine for Co-Packaged Optics | program:iedm2026:8-4 |
| 32 | ECOC | 9 | Transceivers and links | A 4- × 64 Gb/s Polarization-diverse Silicon Photonic DWDM Receiver using low-PDL 2D Grating Couplers | 10.1364/eceoc.2026.th2_e1 |
| 33 | ECOC | 9 | Platforms and materials | Advanced Industrial Silicon Photonics Platform on 300mm wafer for Optical Interconnect and Beyond | 10.1364/eceoc.2026.we5_b4 |
| 34 | VLSI Symposia | 9 | Circuits for optical links | A 0.416-pJ/b, 32-Gb/s 3D-Stacked Optical NRZ Receiver with −18.5-dBm OMA Sensitivity Using Self-Timed Decision Feedback Equalization | 10.1109/vlsitechnologyandcir65830.2026.11577496 |
| 35 | ISSCC | 9 | Circuits for optical links | A 3.19pJ/b Electro-Optical Router with 18ns Setup Frame-Level Routing and 1-to-6 Wavelength-Flexible Link Capacity for Photonic Interposers | 10.1109/isscc49663.2026.11409067 |
| 36 | VLSI Symposia | 9 | Platforms and materials | Monolithic Photonic BiCMOS Technology with 400-GHz SiGe-HBTs and Germanium-Fin Photodiodes | 10.1109/vlsitechnologyandcir65830.2026.11577356 |
| 37 | ISSCC | 9 | Circuits for optical links | 23.6 A 112Gb/s NRZ Heterodyne Detection 23ns Settled Burst-Mode RX with CD Suppression and Envelope Demodulation for 100G PON | 10.1109/isscc49663.2026.11409355 |
| 38 | ISSCC | 9 | Transceivers and links | A 2×500Gb/s Monolithic Silicon-Photonic DWDM PAM-4 Transceiver in 45nm CMOS SOI | 10.1109/isscc49663.2026.11409086 |
| 39 | ECTC | 9 | Packaging | Demonstration of an Optical Packaged Substrate with Embedded Silicon Photonic Transceiver for High Performance Chiplet Packaging | 10.1109/ectc51846.2026.00053 |
| 40 | VLSI Symposia | 9 | Modulators | Membrane III-V Photonic Devices on Silicon Photonics Platform for Short-Distance Optical Interconnections | 10.1109/vlsitechnologyandcir65830.2026.11577289 |
| 41 | ECOC | 9 | Modulators | A Mach-Zehnder Modulator Exceeding 110 GHz in a 300 mm Silicon Photonic Platform towards 400 Gbps/lane Transmission | 10.1364/eceoc.2026.tu3_d3 |
| 42 | ECTC | 9 | Transceivers and links | Photonic Fabric™ Interconnect for a Scale-up Network Solution in Accelerated Computing | 10.1109/ectc51846.2026.00146 |
| 43 | ECTC | 9 | Packaging | Advanced 3D Packaging Optics Engine with Integrated Micro-VCSEL Array for Ultra-High Bandwidth Optical Interconnect | 10.1109/ectc51846.2026.00147 |
| 44 | ECTC | 9 | Transceivers and links | A Compact Optical Engine With Novel 2D Thin Film Micro-VCSEL Array Architecture for CPO and LPO Application at 3.2 Tbps | 10.1109/ectc51846.2026.00358 |
| 45 | ECTC | 9 | Packaging | Multi-Mode Polymer Waveguides for Co-Packaged Optics | 10.1109/ectc51846.2026.00233 |
| 46 | ECTC | 9 | Packaging | Optical RDL Interposer Technology using Polymeric Hybrid Bonding and Waveguide for Integrated CPO | 10.1109/ectc51846.2026.00232 |
| 47 | Silicon Photonics Conference | 9 | Packaging | Demonstration of Expanded Beam Fiber Array Coupling in Silicon Photonics Platform | 10.1109/siphotonics68911.2026.11520735 |
| 48 | ISSCC | 9 | Transceivers and links | A 212Gb/s/λ 0.91pJ/b Direct-Drive O-Band Monolithic Coherent Transmitter Based on Carrier-Injection-Mode Mach-Zehnder Modulator | 10.1109/isscc49663.2026.11409273 |
| 49 | ISSCC | 9 | Circuits for optical links | 23.4 A 6.4Tb/s 4.2pJ/b Co-Packaged Optics ASIC with Direct-Drive Integrated TIA and Retimed Segmented Mach-Zehnder Modulator Driver in 7nm FinFET | 10.1109/isscc49663.2026.11409070 |
| 50 | Advanced Photonics Congress | 9 | Modulators | Optimizing Silicon Microring Modulators on a Foundry Monolithic Platform | 10.1364/iprsn.2026.iw3b.4 |
| 51 | ECTC | 9 | Transceivers and links | A 106-Gb/s × 8-Channel 1060-nm Single-Mode VCSEL-Based Ultra-Compact CPO Transceiver enabling 2-km Parallel-Optical Links | 10.1109/ectc51846.2026.00020 |
| 52 | ECOC | 9 | Modulators | O-band InP Mach-Zehnder Modulator for 400 Gb/s per Lane in a Generic Pure-Play Foundry | 10.1364/eceoc.2026.mo4_p_15 |
| 53 | ECTC | 9 | Lasers and sources | Ultra-High Optical Power ELSFP Modules for CPO SiPh-Based Transceivers | 10.1109/ectc51846.2026.00300 |
| 54 | Silicon Photonics Conference | 9 | Packaging | Out-of-Plane Coupling of Expanded Beam Via Polymer Waveguides for CPO | 10.1109/siphotonics68911.2026.11520717 |
| 55 | VLSI Symposia | 9 | Circuits for optical links | A $\mathbf{3 2 G b} / \mathbf{s}$ Optical Receiver Utilizing a Differential TIA with $- 1 7. 3 d B m$ Sensitivity in a 3D-Stacked Silicon Photonics Platform | 10.1109/vlsitechnologyandcir65830.2026.11577250 |
| 56 | ACP | 9 | Modulators | Impedance-Equalized Silicon MZM with 78 GHz Extrapolated Bandwidth for DSP-Free 224 Gb/S Transmission | 10.1109/acp70761.2026.11823650 |
| 57 | ECOC | 9 | Passive components | Wafer-scale process-decoupled spectral stabilization in SiN CWDM (de)multiplexer | 10.1364/eceoc.2026.mo4_p_25 |
| 58 | ECTC | 9 | Packaging | Unit Level Die-to-die Attach with Low Thermal Input Thermo-compression Bonding towards Co-packaged Optics Applications | 10.1109/ectc51846.2026.00325 |
| 59 | ECTC | 9 | Packaging | Development of a High-Efficiency, Wide-Temperature-Range Optical Coupling Structure for CPO Modules | 10.1109/ectc51846.2026.00109 |
| 60 | ISSCC | 9 | Transceivers and links | 14.2 An $8\lambda\times 38\text{Gb}/\mathrm{s}/\lambda$ 106fJ/b Optical WDM Transmitter in 45nm CMOS SOI | 10.1109/isscc49663.2026.11409254 |
| 61 | CLEO | 9 | Photodetectors | Versatile 300 mm Monolithic Ge Photodetectors for Ultra-High-Speed and High-Power Datacom/CPO Receivers | 10.1364/cleo_at.2026.atu1d.2 |
| 62 | ECTC | 9 | Packaging | Photonic-Electronic Integration on Glass Substrate with Temperature-Stabilized Vertical Optical Coupling by Resin-Encapsulated Collimation Mirror | 10.1109/ectc51846.2026.00017 |
| 63 | IEDM | 9 | Transceivers and links | Photonic Interconnect for Scalable Memory in Accelerated Computing | program:iedm2026:39-4 |
| 64 | ACP | 9 | Packaging | Sub-dB Polymer-to-Silicon Photonic Adiabatic Coupler Enabled by a SiN Interlayer | 10.1109/acp70761.2026.11823496 |
| 65 | VLSI Symposia | 9 | Transceivers and links | A 0.69-pJ/b 4x80-Gb/s MRM-Based Coherent Optical Transmitter with Time-Multiplexed Thermal Tuning | 10.1109/vlsitechnologyandcir65830.2026.11577385 |
| 66 | ECOC | 9 | Transceivers and links | Large-Scale Deployment of LPO in AI Clusters | 10.1364/eceoc.2026.mo3_a5 |
| 67 | CLEO | 10 | Passive components | Free Carrier Mediated Enhancement of Brillouin Optomechanical Interactions in a CMOS Fabricated Platform | 10.1364/cleo_si.2026.sm1a.5 |
| 68 | CLEO | 9 | Lasers and sources | Dual-Wavelength DFB Laser with 0.64 THz Frequency Spacing Based on Continuous Phase Modulation Technology | 10.1364/cleo_si.2026.sm2b.5 |
| 69 | IEDM | 9 | Lasers and sources | First Demonstration of a SISCAP-Based Vernier Ring Laser for High-Speed Wavelength Tuning | program:iedm2026:8-7 |
| 70 | IEDM | 9 | Lasers and sources | First Demonstration of Thermally Robust Wafer-Scale AlGaN/InGaN QD Micro-LEDs with 1.3-GHz Bandwidth at 100 A/cm⊃2] for Optical Interconnects | program:iedm2026:26-4 |
| 71 | CLEO | 9 | Passive components | An Inverse-Designed Multichannel Mode Coupler-Demultiplexer for Few-Mode Fibers | 10.1364/cleo_at.2026.jtu.32 |
| 72 | CLEO | 9 | Modulators | Ultra-Low-Voltage Thin-Film Lithium Niobate Modulator with Gaussian-Shaped Dual-Layer Electrodes | 10.1364/cleo_at.2026.jtu.58 |
| 73 | CLEO | 9 | Passive components | Near-visible arrayed waveguide grating on thin-film lithium tantalate | 10.1364/cleo_si.2026.sm3g.6 |
| 74 | OFC | 9 | Switches | Record 3 ms Switching Time Wavelength Selective Switch | 10.1364/ofc.2026.w1e.2 |
| 75 | CLEO | 9 | Passive components | Graphene-Integrated Arrayed Waveguide Grating Wavelength Demultiplexer | 10.1364/cleo_at.2026.aw2d.7 |
| 76 | CLEO | 9 | Passive components | Ultra-Low-Loss and High-Endurance Nonvolatile Photonics Enabled by Nanostructured Phase-Change Materials | 10.1364/cleo_at.2026.atu1e.1 |
| 77 | CLEO | 9 | Lasers and sources | Fast and efficient extended-DBR Pockels laser based on a Lithium Tantalate photonic platform | 10.1364/cleo_at.2026.am4b.2 |
| 78 | CLEO | 9 | Passive components | Thin-film Lithium Tantalate High-Q 1D Photonic crystal in telecom and near-visible | 10.1364/cleo_si.2026.sth2a.2 |
| 79 | CLEO | 9 | Modulators | Enhanced acousto-optic modulation through a heterogeneously integrated acoustoelectric amplifier on a silicon nitride on lithium niobate platform | 10.1364/cleo_si.2026.sw2b.1 |
| 80 | ECOC | 9 | Passive components | Low‑Loss Subwavelength Grating-Based Waveguide Crossings in Silicon Nitride at 1550 nm | 10.1364/eceoc.2026.mo4_p_16 |
| 81 | CLEO | 9 | Lasers and sources | Eight-Lane Erbium-Doped Waveguide Amplifier (EDWA) Offering an Aggregate Net Transmission Capacity of 29.5 Tbit/s | 10.1364/cleo_si.2026.sth4e.3 |
| 82 | CLEO | 9 | Modulators | Energy-Efficient Near-Visible Electro-Optic Tuning in Liquid-Crystal–Integrated Silicon Nitride Platform | 10.1364/cleo_at.2026.atu2d.5 |
| 83 | CLEO | 9 | Lasers and sources | O-Band Multi-Channel Interference Widely Tunable Laser | 10.1364/cleo_at.2026.am4b.7 |
| 84 | ECOC | 9 | Lasers and sources | First Booster-Free Integrated Tunable Laser achieving 100-mW Output Power over 111-nm Tuning Range | 10.1364/eceoc.2026.pdp_b_1 |
| 85 | ACP | 9 | Passive components | Ultra-Compact Silicon Reflective Arrayed Waveguide Gratings Enabled by Inverse Design | 10.1109/acp70761.2026.11823161 |
| 86 | CLEO-PR | 9 | Modulators | High-Efficiency Acousto-Optic Modulator Based on TFLN-As 2 Se 3 Heterogeneous Integration Platform | 10.1109/cleo-pr70283.2026.11765463 |
| 87 | ACP | 9 | Lasers and sources | Nonlinear Dynamics in Heterogeneously Integrated III-V-on-Si Microring Lasers with on-Chip Delayed Optical Feedback | 10.1109/acp70761.2026.11823593 |
| 88 | ACP | 9 | Passive components | Permanent Tuning of Silicon Photonic Devices by Multiple Near-Infrared Femtosecond Laser Pulses | 10.1109/acp70761.2026.11823324 |
| 89 | CLEO | 9 | Platforms and materials | Low Loss Mid-IR Integrated Photonics with MgO:LiNbO3on Sapphire | 10.1364/cleo_at.2026.aw2e.1 |
| 90 | CLEO | 9 | Passive components | Efficient Thermal Tuning in Hybrid LNOI-Based Platform Using Amorphous Silicon | 10.1364/cleo_at.2026.jtu.208 |
| 91 | ECOC | 9 | Passive components | Large-aperture Optical Antenna with Vertical Emission in Silicon-on-Insulator | 10.1364/eceoc.2026.mo3_h2 |
| 92 | ECOC | 9 | Photodetectors | Four-Port Oblique-Coupled Ge-on-Si Photodetector with Improved Bandwidth Retention at High Photocurrent | 10.1364/eceoc.2026.we4_p15 |
| 93 | CLEO | 9 | Modulators | Vertical Silicon Organic Hybrid (SOH) Modulators for Record Low VπL of 375Vμm | 10.1364/cleo_si.2026.stu1c.3 |
| 94 | CLEO | 9 | Lasers and sources | 4-kHz integrated linewidth laser from 112 million quality-factor integrated microresonators fabricated on a 300-mm wafer | 10.1364/cleo_si.2026.sth2c.6 |
| 95 | CLEO | 9 | Passive components | Seeded Topology Optimized Grating Coupler on a Commercial Foundry | 10.1364/cleo_at.2026.jtu.18 |
| 96 | ACP | 9 | Photodetectors | Surface-Illuminated Ge-on-SOI Photodetector at 2 μm Wavelengths Based on Multi-Holes Array Photonics-Crystal Micro-Cavity | 10.1109/acp70761.2026.11823481 |
| 97 | CLEO | 9 | Platforms and materials | 6-inch wafer-scale fabrication of dispersion-engineered Si3N4 photonic integrated circuits | 10.1364/cleo_at.2026.atu2d.3 |
| 98 | CLEO | 9 | Transceivers and links | Experimental studies of a WDM Cryogenic Electronic-Photonic Receiver in GF45SPCLO Technology for Scalable Quantum Interface | 10.1364/cleo_at.2026.am1b.4 |
| 99 | Silicon Photonics Conference | 9 | Passive components | Energy Constrained Inverse Design for Commercial Foundry Compact Bends | 10.1109/siphotonics68911.2026.11520769 |
| 100 | CLEO | 9 | Passive components | 60 million quality-factor integrated microresonators at 1015 nm fabricated on a 300-mm wafer | 10.1364/cleo_at.2026.atu2d.2 |
| 101 | ECOC | 9 | Transceivers and links | A Monolithic Analog Radio-over-Fiber Uplink Transmitter with –100.8 to –98.3 dBm Effective Isotropic Sensitivity for mm-Wave Communications | 10.1364/eceoc.2026.tu1_h3 |
| 102 | OFC | 9 | Platforms and materials | Wafer-Scale, Ultra-Low-Loss and Polarization-Insensitive Si3N4 Photonic Integrated Circuits | 10.1364/ofc.2026.w2a.4 |
| 103 | CLEO | 9 | Passive components | Single-Mode TE-Pass Waveguide Filter for Silicon Photonics Chips with Edge Couplers | 10.1364/cleo_at.2026.jtu.206 |
| 104 | Advanced Photonics Congress | 9 | Passive components | Seeded TO for Ultra-Compact Arbitrary Angle Bends on Commercial Foundries | 10.1364/iprsn.2026.ith2b.5 |
| 105 | CLEO | 9 | Passive components | Evaluation of Silicon Photonics Wafer-Scale Manufacturing Variability using DBR Filters | 10.1364/cleo_at.2026.jtu.211 |
| 106 | ACP | 9 | Modulators | TCAD-Assisted Analysis of Doping-Diffusion-Induced Performance Variation in 12-inch SOI Dual-Drive Depletion MZMS | 10.1109/acp70761.2026.11823658 |
| 107 | CLEO | 9 | Passive components | Enhancing Commercial Foundry Process Design Kits via Seeded Topology Optimization | 10.1364/cleo_at.2026.jtu.33 |
| 108 | ECOC | 9 | Lasers and sources | Compact Widely Tunable InP Laser with 10 kHz Linewidth | 10.1364/eceoc.2026.mo3_c4 |
| 109 | CLEO | 9 | Packaging | Monolithic Integration of a Piezo-MEMS PIC on a Commercial CMOS EIC Backplane | 10.1364/cleo_si.2026.sth3c.4 |
| 110 | CLEO | 9 | Modulators | One-dimensional Photonic Crystal Mach-Zehnder Modulators using a Foundry Process | 10.1364/cleo_at.2026.jtu.207 |
| 111 | ECTC | 9 | Packaging | Low-Temperature Ultrathin Al2O3-SiO2 Direct Bonding: Development and Optimization for Heterogeneous Integration of All-Optical Neuromorphic Chips | 10.1109/ectc51846.2026.00315 |
| 112 | Advanced Photonics Congress | 8 | Transceivers and links | Cavity-Enhanced EO Comb-Enabled 23.2-Tb/s Bi-Directional Direct Detection Optical Interconnects with Clock Distribution | 10.1364/bgpp.2026.jth3a.4 |
| 113 | OFC | 8 | Transceivers and links | 16-Wavelength 800-Gbps Bidirectional Link over Single-Mode Fiber Using Microring Transceivers | 10.1364/ofc.2026.m4b.3 |
| 114 | ECOC | 8 | Packaging | Double-Layer Metasurface-based Interface for Dense PIC-to-MCF Polarization-Multiplexed Coupling | 10.1364/eceoc.2026.mo5_e5 |
| 115 | CLEO | 8 | Passive components | Fully Integrated Two-Node Recurrent Optical Spectrum Slicer for Data-Center Interconnects | 10.1364/cleo_si.2026.sm1d.2 |
| 116 | ECOC | 8 | Transceivers and links | An Integrated 150 Gb/s NRZ Heterodyne Detection RX Supporting 20km SMF with Simple FFE for VHSP PON | 10.1364/eceoc.2026.mo4_p_80 |
| 117 | CLEO | 8 | Lasers and sources | High Speed 850nm Single Mode Surface-Grating Surface Emitting Laser with Double Oxide Apertures | 10.1364/cleo_at.2026.am3b.7 |
| 118 | ECOC | 8 | Transceivers and links | A 4-λ × 32-Gb/s Silicon Micro-Ring-Resonator-Based DWDM Receiver with On-Chip Temperature Controller | 10.1364/eceoc.2026.mo4_p_37 |
| 119 | CLEO-PR | 8 | Lasers and sources | A Practical Design Baseline for O-Band CW-DFB Lasers Based on a Simple BH Structure | 10.1109/cleo-pr70283.2026.11765775 |
| 120 | ECOC | 8 | Lasers and sources | Over 400-mW O-band Monolithic MOPA Laser Array Based on REC Technology for CPO/OIO | 10.1364/eceoc.2026.mo3_c5 |
| 121 | ACP | 8 | Modulators | S-Band Thin-Film Lithium Niobate Mach-Zehnder Modulator with >200 GHz EO Bandwidth | 10.1109/acp70761.2026.11823463 |
| 122 | CLEO | 8 | Modulators | High-speed and high-efficiency slow light modulators and transmitters | 10.1364/cleo_si.2026.stu1c.1 |
| 123 | ECOC | 8 | Photodetectors | 80 GHz C+L Band Germanium Photodetector via Microheater | 10.1364/eceoc.2026.mo4_p_22 |
| 124 | Silicon Photonics Conference | 8 | Modulators | 280 Gb/s Optical-Amplification-Free Transmission Using O-Band Vertical PN-Junction Based RRM | 10.1109/siphotonics68911.2026.11520755 |
| 125 | ACP | 8 | Modulators | Slow-Light Modulator Based on Localized Mode-Recycling in Thin-Film Lithium Tantalate | 10.1109/acp70761.2026.11823406 |
| 126 | ECOC | 8 | Lasers and sources | Low-Threshold Single-Frequency Intra-Cavity VCSELs for Scalable Cryogenic Computing | 10.1364/eceoc.2026.we5_i3 |
| 127 | CLEO-PR | 8 | Passive components | An On-Chip 4th-Order FIR Optical Pre-Equalization Filter Enabling Transmitter Bandwidth Extension | 10.1109/cleo-pr70283.2026.11764704 |
| 128 | Silicon Photonics Conference | 8 | Packaging | Evolving Photonic Interconnects for High-Density PIC Applications | 10.1109/siphotonics68911.2026.11520716 |
| 129 | OFC | 8 | Packaging | Integrated Glass Waveguide Substrate with Surface Coupled Photonic Chips for Massive Scaling of CPO | 10.1364/ofc.2026.th3c.2 |
| 130 | ECOC | 8 | Modulators | Frequency Response Engineering of EO-Equalized Thin-Film Lithium Niobate Modulator Using Capacitive-Loaded Traveling-Wave Electrodes with Two Distinct Periods | 10.1364/eceoc.2026.we4_p21 |
| 131 | ECOC | 8 | Modulators | Silicon Slow-Light-Based Modulators and High-Efficiency Optical Transmitters | 10.1364/eceoc.2026.th1_a1 |
| 132 | Advanced Photonics Congress | 8 | Photodetectors | High-Speed InGaAs/InP Photodiodes for Applications Beyond 200 Gbaud | 10.1364/iprsn.2026.im1b.3 |
| 133 | ACP | 8 | Transceivers and links | A 1.6 Tb/s Heterogeneously Integrated Optical Transmitter Based on Thin-Film Lithium Niobate and Photonic Wire Bonding | 10.1109/acp70761.2026.11823412 |
| 134 | ECOC | 8 | Modulators | Zero-Post-Processing Micro-Transfer-Printed Heterogeneous Si/TFLN Mach-Zehnder Modulators with >67-GHz Bandwidth | 10.1364/eceoc.2026.tu3_d5 |
| 135 | Silicon Photonics Conference | 8 | Photodetectors | Ge-on-Si Photodetector with Double Reflector for High-Speed Data Links | 10.1109/siphotonics68911.2026.11520778 |
| 136 | ECOC | 8 | Lasers and sources | Semiconductor Optical Amplifier for WDM and High-Power Applications | 10.1364/eceoc.2026.mo3_c1 |
| 137 | CLEO | 8 | Transceivers and links | Hybrid-Integrated TFLN-Based Coherent Optical Sub-Assembly Enabling 128Gbaud DP-16QAM Transmission | 10.1364/cleo_at.2026.jtu.56 |
| 138 | CLEO | 8 | Packaging | Passive Alignment Platform for Sub-Micron Precision in Packaging Electro-Optic Devices | 10.1364/cleo_at.2026.jtu.59 |
| 139 | ECOC | 8 | Modulators | Compact Slow-Light-Enhanced TFLN Modulator for CWDM4 | 10.1364/eceoc.2026.we4_p23 |
| 140 | ECOC | 8 | Transceivers and links | 24×432-Gbps/λ All-Optical Equalization for DSP-Free Optical Interconnects | 10.1364/eceoc.2026.tu3_a2 |
| 141 | Silicon Photonics Conference | 8 | Modulators | Polymer-Mediated Q-Tuning in TFLN Micro-Ring Intensity Modulator for Concurrent Optical Bandwidth (BW) and Extinction Ratio (ER) Gains | 10.1109/siphotonics68911.2026.11520709 |
| 142 | ECOC | 8 | Switches | O-, E- and S-band Silicon Photonics Wavelength Cross- Connect Switch with Waveguide Bragg Gratings | 10.1364/eceoc.2026.mo4_p_31 |
| 143 | ACP | 8 | Modulators | 144 Gbps Traveling-Wave-Electrode EML Based on Identical Epitaxial Layer Scheme for Data Center Interconnects | 10.1109/acp70761.2026.11823215 |
| 144 | OFC | 8 | Packaging | Efficient and Polarization-Independent Coupling of Silicon Photonic Chips with 7-Core Multicore Fibers | 10.1364/ofc.2026.w4b.4 |
| 145 | ECOC | 8 | Modulators | Broadband Vernier-Programmable Thin-Film Lithium Niobate Triple-Ring Electro-Optic Modulator for High-Speed Optical Interconnects | 10.1364/eceoc.2026.mo4_p_23 |
| 146 | ECOC | 8 | Modulators | Flip-chip Integrated Differential Drive EML with Dual Modulator Structure with AC-coupling for 226 Gb/s | 10.1364/eceoc.2026.tu3_d2 |
| 147 | ECOC | 8 | Transceivers and links | A Monolithically Integrated 100-GHz Optical Receiver Demonstrating 224-GBd PAM-4 Operation | 10.1364/eceoc.2026.pdp_b_4 |
| 148 | CLEO | 8 | Lasers and sources | Butterfly-packaged InP-based O-band SOA with 38 dB gain, 25 dBm output power, 4.6 dB noise figure and flat-top gain spectrum | 10.1364/cleo_at.2026.jw1.20 |
| 149 | ECOC | 8 | Packaging | Fully Interconnected Die-to-Wafer Hybrid Copper Bonding Pro-cess for Opto-Electrical Routing Platforms | 10.1364/eceoc.2026.mo5_e3 |
| 150 | CLEO-PR | 8 | Modulators | Single-λ 112 Gb/s Modulation via a 67 GHz Silicon Photonic Microdisk Modulator | 10.1109/cleo-pr70283.2026.11764497 |
| 151 | ECOC | 8 | Transceivers and links | A 3.2 Tbps 2.5D Integrated Silicon Photonic Transmitter for Co-Packaged Optics | 10.1364/eceoc.2026.mo4_p_30 |
| 152 | ECOC | 8 | Packaging | High Δ Single-Mode Polymer Waveguides with Athermal Mode-Field Diameter for Co-Packaged Optics | 10.1364/eceoc.2026.we4_p12 |
| 153 | ECOC | 8 | Modulators | PAM4 448 Gb/s per Lane InP MZM-SOA Array PIC for Next-Generation CPO Applications | 10.1364/eceoc.2026.we4_p33 |
| 154 | ECOC | 8 | Switches | Experimental Assessments of O-band 32x32x8λ Wavelength Cross-connect Switch at 100Gbps/λ for Data Center Networks | 10.1364/eceoc.2026.we4_p89 |
| 155 | ACP | 8 | Packaging | Facet-Attached Microlens via Two-Photon Polymerization for Short Near-Infrared Wavelength Edge Coupling | 10.1109/acp70761.2026.11823731 |
| 156 | CLEO | 8 | Transceivers and links | An 8λ × 40 Gbps Bias- and Driver-Free Silicon Microring WDM transmitter with a 200 GHz Quantum-Dot Mode-locked Frequency Comb | 10.1364/cleo_si.2026.sth1f.3 |
| 157 | ECOC | 8 | Transceivers and links | Energy-Efficient Optical Chiplet Link with Heterogeneously Integrated Membrane EA-DFB Laser Achieving 1.55 pJ/bit at 64-Gbit/s PAM-4 | 10.1364/eceoc.2026.tu3_d4 |
| 158 | ECOC | 8 | Modulators | 200 GBaud PAM-4 Silicon Photonic Traveling-Wave Mach-Zehnder Modulator for 400G/lane IM/DD Links | 10.1364/eceoc.2026.we2_b5 |
| 159 | ACP | 8 | Photodetectors | A High-Speed On-Chip Graphene Bolometer with the Folded Waveguide Structure | 10.1109/acp70761.2026.11823307 |
| 160 | ECOC | 8 | Modulators | A 500 Gbps Ultra-Compact Silicon Photonic Mach-Zehnder Modulator with >110 GHz Bandwidth | 10.1364/eceoc.2026.mo4_p_19 |
| 161 | OFC | 8 | Packaging | Quasi-wavelength-agnostic photonic coupler using 3D-nanoprinting | 10.1364/ofc.2026.w2a.7 |
| 162 | OFC | 8 | Switches | Experimental Demonstration of O-Band 4×4x8λ Wavelength Selective Switch at 100Gbps/λ for Data Center Networks | 10.1364/ofc.2026.m3f.2 |
| 163 | ECOC | 8 | Lasers and sources | High-Power Multi-Wavelength Hybrid Integrated Laser Array for Co-Packaged Optics | 10.1364/eceoc.2026.mo4_p_26 |
| 164 | ECOC | 8 | Transceivers and links | Demonstration and Study of Silicon-Photonics-Based 720-Gbps Dual-polarization IMDD | 10.1364/eceoc.2026.we3_e4 |
| 165 | ECOC | 8 | Modulators | High-speed Mach-Zehnder modulator by sputtered thin-film lithium niobate | 10.1364/eceoc.2026.pdp_b_2 |
| 166 | ECOC | 8 | Modulators | 400-Gb/s PAM4 Operation of an InP-on-Si Membrane EA Modulator Sub-Assembly with 1.0-V Differential Swing Voltage | 10.1364/eceoc.2026.tu3_d1 |
| 167 | ECOC | 8 | Transceivers and links | An All-Silicon Coherent Optical Receiver Beyond 100 GBd Using a Traveling-Wave SiGe BiCMOS TIA | 10.1364/eceoc.2026.mo4_p_32 |
| 168 | ECOC | 8 | Packaging | 8× 40‑channel Gang Connector Using Snap-Beam Connectors in Co-packaged Optics | 10.1364/eceoc.2026.th2_g2 |
| 169 | ECOC | 8 | Modulators | Silicon Microring Modulators with 5.2 THz FSR and 69 GHz EO Bandwidth for 3.2-Tbps DWDM Integrated Photonic Transmitters | 10.1364/eceoc.2026.we2_b2 |
| 170 | ECOC | 8 | Photodetectors | Heterogeneous Integration of Low Loss Si3N4 Waveguides and High-Speed Si-Ge Photodiodes | 10.1364/eceoc.2026.th1_c6 |
| 171 | CLEO-PR | 8 | Modulators | A High Bandwidth and Modulation Efficiency Microring Modulator Based on U-Shaped PN Junction | 10.1109/cleo-pr70283.2026.11764701 |
| 172 | ECOC | 8 | Transceivers and links | 212.5 Gbps SerDes-Driven Optical Engines Based on SiPh and TFLN Platforms | 10.1364/eceoc.2026.mo4_p_35 |
| 173 | ECOC | 8 | Modulators | Over 110 GHz Bandwidth Differential Drive EML with Flip Chip Bonding Technique for 400G/lane Applications | 10.1364/eceoc.2026.we1_c1 |
| 174 | ECOC | 8 | Modulators | 224 Gbaud On-Off Keying Optical Link Using O-Band Vertical P–N Junction Ring Resonator Modulator | 10.1364/eceoc.2026.mo4_p_51 |
| 175 | ECOC | 8 | Modulators | Driverless Net 3.2 Tbps (8×448 Gbps) PAM4 Transmission at 500m Using a Chirped Differential MZM DR8 PIC on TFLN | 10.1364/eceoc.2026.mo4_p_64 |
| 176 | CLEO-PR | 8 | Modulators | Plasmonic-Organic Hybrid Modulator with Large Bandwidth | 10.1109/cleo-pr70283.2026.11765390 |
| 177 | ECOC | 8 | Modulators | A 500 Gbps PAM4 Silicon Microdisk Modulator With a 3.2 THz FSR and >110 GHz Bandwidth | 10.1364/eceoc.2026.mo5_c5 |
| 178 | ACP | 8 | Lasers and sources | 4 Channel Directly Modulated DFB Laser Array for 400Gb/s DR4 Optical Communications | 10.1109/acp70761.2026.11823566 |
| 179 | ECOC | 8 | Lasers and sources | 200 Gbps Coherent Optical Switching Enabled by an Integrated Si3N4-TFLN Laser | 10.1364/eceoc.2026.tu1_e1 |
| 180 | ECOC | 8 | Modulators | A 240 Gb/s O-band Silicon Micro-Ring Modulator with 3 THz FSR and 110 GHz Bandwidth | 10.1364/eceoc.2026.we4_p25 |
| 181 | ECOC | 8 | Passive components | Inverse-Designed Silicon Six-Mode Multiplexer for 1.6T/λ Mode-Division Multiplexing Interconnect with AI-Enhanced Reception | 10.1364/eceoc.2026.we4_p20 |
| 182 | ECOC | 8 | Photodetectors | Compact Waveguide-Integrated Graphene Photodetector with >110-GHz Bandwidth for 240-Gbit/s PAM-4 Reception | 10.1364/eceoc.2026.we4_p36 |
| 183 | ECOC | 8 | Lasers and sources | Monolithically Integrated Quad-Line Comb Generation in Thin-Film LiNbO3 enabling 3.2 Tb/s Superchannel Transmission | 10.1364/eceoc.2026.th1_d4 |
| 184 | CLEO | 8 | Passive components | Dispersion compensation of 30 Gb/s NRZ Data on the CWDM4 Grid using a Silicon Nitride Grating | 10.1364/cleo_si.2026.sth1e.6 |
| 185 | ACP | 8 | Transceivers and links | A PZT Enabled LAN WDM Transmitter with Post Trimming and Efficient Pockels Modulation | 10.1109/acp70761.2026.11823384 |
| 186 | CLEO | 8 | Modulators | A MOSCAP interferometric microring modulator for advanced optical communication | 10.1364/cleo_at.2026.am1c.1 |
| 187 | ACP | 8 | Lasers and sources | Ultra-Compact High-Power 60-μm-Pitch SOA Arrays with Shared Electrodes for Simultaneous Current Injection | 10.1109/acp70761.2026.11823488 |
| 188 | CLEO-PR | 8 | Photodetectors | 51.2 GHz L Band Germanium Photodetector with 3D Circulating Waveguide Loop | 10.1109/cleo-pr70283.2026.11764571 |
| 189 | CLEO | 8 | Transceivers and links | Monolithic Silicon Photonics for Scalable 200 G/λ Optical Links and Beyond | 10.1364/cleo_at.2026.atu1d.1 |
| 190 | ECOC | 8 | Passive components | Self-Adaptive Silicon Photonic Equalizer for Polarization- Insensitive and Multi-Wavelength 200-Gbps O-Band Interconnects | 10.1364/eceoc.2026.mo4_p_55 |
| 191 | CLEO | 8 | Modulators | Design Parameter Influence on Electro-Optic Bandwidth for InP Co-Planar Stripline Mach-Zehnder Modulators | 10.1364/cleo_at.2026.am1c.4 |
| 192 | ECOC | 8 | Transceivers and links | A High-Sensitivity 200 Gbps PAM4 Receiver with Flip-Chip Integrated Si-Ge Avalanche Photodiode and CMOS Transimpedance Amplifier | 10.1364/eceoc.2026.th2_e5 |
| 193 | ACP | 8 | Photodetectors | High-Speed 1310-nm Modified Uni-Traveling-Carrier Photodetector with Diluted Waveguide Spot-Size Converter | 10.1109/acp70761.2026.11823169 |
| 194 | ECTC | 8 | Packaging | Low-Loss Polymer Waveguide Device for Fiber-to-Chip and Chip-to-Chip Connection | 10.1109/ectc51846.2026.00111 |
| 195 | ECOC | 8 | Lasers and sources | 1060 nm back-emitting VCSEL modulated at 106 Gbps PAM4 transmission over 100 m OM3 MMF for NPO Applications | 10.1364/eceoc.2026.we5_i4 |
| 196 | CLEO | 8 | Packaging | High-Capacity WDM Transmission through a Polymer Waveguide Array on Organic Substrate | 10.1364/cleo_at.2026.jw1.39 |
| 197 | ECOC | 8 | Switches | Hybrid Photonic Integrated O-band PLC with SiN SSC and SOA Array Switches for Lossless Wavelength Selective Switching | 10.1364/eceoc.2026.mo5_e6 |
| 198 | ECOC | 8 | Modulators | High-Density High-Throughput WDM Optical Transmitter Based on Lithium-niobate-on-insulator Platform | 10.1364/eceoc.2026.mo4_p_29 |
| 199 | Silicon Photonics Conference | 8 | Modulators | A 106 Gb/s O-Band Ring Modulator with 3 THz FSR | 10.1109/siphotonics68911.2026.11520743 |
| 200 | ACP | 8 | Transceivers and links | Single-Lane 200-GBaud (400-Gb/s) PAM-4 Transmitter Using 28-nm CMOS and Pure Silicon MZM with Bias-Tuned Bandwidth Matching and Swing-Compensated Linearity | 10.1109/acp70761.2026.11823268 |
| 201 | CLEO | 8 | Modulators | A Low-Loss Reconfigurable Germanium Unitary Device for 360 Gbps PAM-8 Modulation and Detection in L band | 10.1364/cleo_si.2026.stu1c.6 |
| 202 | Advanced Photonics Congress | 8 | Circuits for optical links | A High-Swing Monolithic Distributed MZM Driver for High-Linearity Optical Transmitters | 10.1364/iprsn.2026.iw3b.3 |
| 203 | ECOC | 8 | Packaging | Ultra-broadband, Ultra-Dense 2D-Array Optical I/O Interface Enabled by 3D Nanoprinting | 10.1364/eceoc.2026.mo5_e1 |
| 204 | ACP | 8 | Modulators | A Silicon Mach–Zehnder Modulator with Time-Frequency Equalization Achieving a Bandwidth Exceeding 67 GHz | 10.1109/acp70761.2026.11823356 |
| 205 | ECOC | 8 | Photodetectors | 100 GHz Ge/Si Avalanche Photodiodes Enabling Net 400 Gbps Data Reception at a Low Voltage of 5 V | 10.1364/eceoc.2026.th1_c4 |
| 206 | ACP | 8 | Transceivers and links | 1.6 Tb/s OSFP-XD Transceiver Based on Silicon Photonic Integrated Circuit | 10.1109/acp70761.2026.11823607 |
| 207 | ECOC | 8 | Passive components | Ultrafast Resonance-Tracking Thin-Film Lithium Tantalate Resonator: Enabling Colorless Self-Coherent Reception | 10.1364/eceoc.2026.mo5_c1 |
| 208 | ECOC | 8 | Lasers and sources | Recent progress on III-V on Si photonic transmitters | 10.1364/eceoc.2026.we3_c3 |
| 209 | ECTC | 8 | Packaging | Photonic Interconnects in Glass Core for AI Data Center Applications | 10.1109/ectc51846.2026.00145 |
| 210 | ECOC | 8 | Transceivers and links | A 150-GBaud PAM2, 120-GBaud PAM4 Monolithic Transmitter Integrating a Silicon-Photonic Mach–Zehnder Modulator and a CMOS Driver | 10.1364/eceoc.2026.tu3_d6 |
| 211 | ACP | 8 | Photodetectors | High-Speed Waveguide Ge/Si Avalanche Photodetector with Loop-Enhanced Absorption and Inductive Peaking | 10.1109/acp70761.2026.11823443 |
| 212 | CLEO-PR | 8 | Modulators | Graphene-Gold Hybrid Coplanar Waveguide Electrodes for Enhanced Electro-Optic Interaction in Slow-Light Thin-Film Lithium Niobate Modulators | 10.1109/cleo-pr70283.2026.11765549 |
| 213 | CLEO-PR | 8 | Lasers and sources | High-Speed 850-nm Oxide-Confined VCSEL with a Power-Bandwidth Product of 315.3 mW·GHz | 10.1109/cleo-pr70283.2026.11765764 |
| 214 | CLEO | 8 | Lasers and sources | C-band three-active-section DFB laser based on Photon-Photon Resonance | 10.1364/cleo_at.2026.am4b.3 |
| 215 | CLEO | 8 | Modulators | Monolithically integrated 50 Gbaud electro-absorption modulators, tailored by selective area growth over a wide spectral range | 10.1364/cleo_at.2026.am1c.2 |
| 216 | ECOC | 8 | Photodetectors | Highly Reliable CMP-Free Ge-on-Si Waveguide Photodiodes for Data Center Optical Interconnects | 10.1364/eceoc.2026.th2_e3 |
| 217 | OFC | 8 | Transceivers and links | Dispersion Managed Transceiver Extending CWDM IMDD to 100G/lane 20km, 200G/lane 10km, and 400G/lane 3km | 10.1364/ofc.2026.th1c.2 |
| 218 | OFC | 8 | Transceivers and links | A 224-Gb/s Si-Photonic WDM Transmitter with Code-Based Calibration for Simultaneous OMA Locking and RLM Optimization | 10.1364/ofc.2026.m4b.4 |
| 219 | ISSCC | 8 | Circuits for optical links | A 40Gb/s 8mW-OMA 1-to-N VCSEL Driver for Parallel and Wireless Optical Links Using 150nm GaN HEMT | 10.1109/isscc49663.2026.11409357 |
| 220 | ECOC | 8 | Modulators | Low-polarization-dependent Membrane InP-based Electro-absorption Modulator on Si Photonics Platform | 10.1364/eceoc.2026.we1_c2 |
| 221 | ECOC | 8 | Modulators | A 1.2 Vpp Driver-free Differential Ge Eelectro-absorption Modulator Enabling 150 Gbps NRZ and 360 Gbps PAM-8 modulation | 10.1364/eceoc.2026.we4_p32 |
| 222 | ECOC | 8 | Transceivers and links | 19.1-THz Tunable Wideband TFLN/SiPh Hybrid Integrated 800G CFP2 Transceiver for AIDC Scale-Across Clusters | 10.1364/eceoc.2026.we5_b2 |
| 223 | CLEO | 8 | Packaging | Integration of Fiber-to-Hybrid Thin-Film Lithium Niobate Waveguide using Photonic Wire Bonding | 10.1364/cleo_at.2026.am2d.5 |
| 224 | ECOC | 8 | Modulators | 180-GBaud OOK Modulation Using a KNN Crystal-Based Electro-Optic Waveguide Modulator | 10.1364/eceoc.2026.pdp_b_6 |
| 225 | CLEO | 8 | Modulators | Ultralow Capacitance Silicon Photonic Crystal Cavity Modulators Compatible with Foundry Constraints | 10.1364/cleo_si.2026.sth1e.1 |
| 226 | ECOC | 8 | Modulators | Monolithically Integrated 2 × 226 Gbps Dual‑Wavelength EML with a Passive MZI-based Optical Multiplexer | 10.1364/eceoc.2026.mo4_p_12 |
| 227 | OFC | 8 | Circuits for optical links | Modulation Crosstalk Cancellation for Ultra-Dense WDM Silicon Photonic MRM Transmitters | 10.1364/ofc.2026.w1d.2 |
| 228 | ECOC | 8 | Transceivers and links | In-Orbit Demonstration of Dual-ITLA Silicon Photonics Coherent Optical Module Supporting 100/200 Gbps Communications | 10.1364/eceoc.2026.we5_d1 |
| 229 | Advanced Photonics Congress | 8 | Circuits for optical links | A Low-Power Monolithic Transimpedance Amplifier for 112 Gbps Optical Receivers | 10.1364/iprsn.2026.im1b.2 |
| 230 | ACP | 8 | Switches | An 8 × 8 High-Speed MZI Optical Switch With a Scalable Board-Level Driver | 10.1109/acp70761.2026.11823769 |
| 231 | ECOC | 8 | Photodetectors | 100-GHz and >0.5-A/W Balanced Photodiodes with Interference-Enhanced Absorption in O- and C-Bands | 10.1364/eceoc.2026.th1_c2 |
| 232 | ACP | 8 | Lasers and sources | Hybrid Integrated Multi-Wavelength Laser Based on a Multi-Microring External Cavity | 10.1109/acp70761.2026.11823599 |
| 233 | ACP | 8 | Transceivers and links | Photonic Integrated Complementary Carrier-Extracted Self-Coherent Receiver Enabled by Add-Drop Resonators | 10.1109/acp70761.2026.11823733 |
| 234 | CLEO | 8 | Modulators | High-Speed Operation of Trimmable Adiabatic Microring Modulators | 10.1364/cleo_at.2026.atu2d.6 |
| 235 | ACP | 8 | Photodetectors | A Backside-Illuminated 224-Gb/s InGaAs/InP Photodetector Chip for Short-Reach Optical Interconnects | 10.1109/acp70761.2026.11823269 |
| 236 | ECOC | 8 | Circuits for optical links | Photonic-Electronic Arbitrary-Waveform Generation Enabling 276 GBd Electrical and 260 GBd Optical PAM4 Signaling | 10.1364/eceoc.2026.we3_d3 |
| 237 | ECOC | 8 | Lasers and sources | 2.3 Tbit/s Backside-Emitting 1060 nm VCSEL Array on Silicon Interposer for CPO Applications | 10.1364/eceoc.2026.we5_i1 |
| 238 | ACP | 8 | Transceivers and links | A 4×128 Gbps 7.8pJ/b Compact Integrated Transmitter with Silicon Slow-Light Modulator | 10.1109/acp70761.2026.11823375 |
| 239 | ECOC | 8 | Transceivers and links | Fully integrated CWDM Optical Engine with III-V/Si DFB Laser Arrays and Silicon Mach-Zehnder Modulators | 10.1364/eceoc.2026.we4_p37 |
| 240 | Silicon Photonics Conference | 8 | Packaging | Investigation of Humidity Effects on Photonic Wire Bonding in Quantum-Dot Coherent Comb Laser Integration | 10.1109/siphotonics68911.2026.11520714 |
| 241 | ECTC | 8 | Packaging | Assembly Process Development for Ultra-large 88x52mm size Fan-Out Interposer with Bridge Chips to integrate Multi-HPC, HBM, and Photonic Optical Engine Chiplets | 10.1109/ectc51846.2026.00384 |
| 242 | ACP | 8 | Transceivers and links | Transmission Performance of Single-Mode VCSEL-Based 400G QSFP112 SR4 Over Single-Mode Fiber | 10.1109/acp70761.2026.11823604 |
| 243 | CLEO | 9 | Other | Entangled Photon Triplets Using Lithium Niobate Nanophotonics | 10.1364/cleo_fs.2026.ftu1d.4 |
| 244 | CLEO-PR | 9 | Lasers and sources | High-Energy Ultrashort-Pulse Generation in $\mathbf{S i}_{\mathbf{3}} \mathbf{N}_{\mathbf{4}}$ Micro-Resonators | 10.1109/cleo-pr70283.2026.11764589 |
| 245 | CLEO | 9 | Passive components | Sideband-resolved 4H-SiC optomechanical resonator | 10.1364/cleo_si.2026.sm1a.3 |
| 246 | CLEO | 9 | Platforms and materials | Stimulated Inter-modal Brillouin Scattering in Anti-resonant Acoustic Waveguides | 10.1364/cleo_si.2026.sw2b.5 |
| 247 | OFC | 9 | Photodetectors | Sub-100-Hz Dark Count Rate O-Band-Optimized InGaAsP/InP Fiber-Pigtailed SPAD Module | 10.1364/ofc.2026.w4k.7 |
| 248 | ACP | 9 | Passive components | Non-Volatile Optoelectronic Memory Based on Ferroelectric Material $\text{CuInP}_{2} \mathrm{S}_{6}$ | 10.1109/acp70761.2026.11823653 |
| 249 | CLEO | 9 | Passive components | Microresonator-Based On-Chip Pulse Shaping on Thin-Film Lithium Niobate Platforms | 10.1364/cleo_at.2026.am2d.2 |
| 250 | CLEO | 9 | Lasers and sources | Telecom wavelength Kerr Frequency Combs in silicon waveguides | 10.1364/cleo_fs.2026.fw1b.4 |
| 251 | CLEO | 9 | Lasers and sources | Near-Infrared Dark-Soliton Kerr Comb Generation in Silicon Microresonators Using Reverse-Biased p-i-n Junctions | 10.1364/cleo_si.2026.sm3a.6 |
| 252 | CLEO | 9 | Passive components | Sub-picometer-resolution on-chip spectrometer based on thin-film lithium niobate photonics | 10.1364/cleo_at.2026.aw3a.6 |
| 253 | CLEO | 9 | Lasers and sources | High-Energy Kerr Soliton Generation in Over-Coupled Si3N4 Micro-resonators | 10.1364/cleo_si.2026.sm3a.5 |
| 254 | ACP | 9 | Passive components | First Demonstration of a Grating-Lobe-Free 3.45-3.85 μm Silicon Optical Phased Array for Two-Dimensional Solid-State Beam Steering | 10.1109/acp70761.2026.11823267 |
| 255 | CLEO | 9 | Lasers and sources | Actively Mode-Locked Pulses in Integrated Lithium Niobate Optical Parametric Oscillator | 10.1364/cleo_si.2026.sm1f.4 |
| 256 | CLEO | 9 | Passive components | Ultracompact 4H-Silicon Carbide Optomechanical Resonator with fm·Qm Exceeding 1013 Hz | 10.1364/cleo_si.2026.sm4b.2 |
| 257 | CLEO | 9 | Passive components | Zipper photonic crystal cavity based on Thin-film Lithium Tantalate | 10.1364/cleo_si.2026.sm1a.7 |
| 258 | Silicon Photonics Conference | 9 | Passive components | Interferometric Sensor Using Inverse Designed Bimodal Mode Converter | 10.1109/siphotonics68911.2026.11520767 |
| 259 | CLEO | 9 | Passive components | A Foundry-Processed Silicon Photonic Integrated Circuit Fourier Transform Infrared Spectrometer | 10.1364/cleo_si.2026.sth4b.2 |
| 260 | CLEO | 9 | Platforms and materials | Scalable Diamond Quantum Microchiplets Fabricated Using Foundry Silicon Hard Masks for PIC and CMOS Integration | 10.1364/cleo_fs.2026.fm2a.1 |
| 261 | CLEO | 9 | Passive components | CMOS Fabricated, Piezoelectrically Tunable Silicon Cavity Optomechanics | 10.1364/cleo_si.2026.sm1a.4 |
| 262 | OFC | 8 | Platforms and materials | 12-inch Wafer-level Total Ionizing Dose Effect Analysis of Silicon Photonics Active Devices | 10.1364/ofc.2026.w2a.13 |
| 263 | IEDM | 8 | Platforms and materials | First Demonstration of Wafer-Scale Integration of Phase-Change Material (PCM) with Silicon Photonics for Photonics Functional Diversification | program:iedm2026:8-6 |
| 264 | CLEO | 8 | Lasers and sources | A photonic integrated mode-locked laser with dispersion-managed soliton mode-locking | 10.1364/cleo_si.2026.stu1f.4 |
| 265 | ECOC | 8 | Passive components | Inversely Designed Ultrasmall Scrambling-Type Mode Multiplexer Based on Mosaic Structure | 10.1364/eceoc.2026.tu4_e2 |
| 266 | CLEO | 8 | Photodetectors | Micro-Transfer Printed InP Electro-Absorption Modulators Integrated on a Silicon Platform Reconfigured for High-Speed In-Line Photodetection | 10.1364/cleo_at.2026.aw2d.5 |
| 267 | Silicon Photonics Conference | 8 | Modulators | Integrated 3 GHz Bandwidth Optical Modulator Operating in the $5-9 \mu \mathrm{m}$ Wavelength Range | 10.1109/siphotonics68911.2026.11520768 |
| 268 | Silicon Photonics Conference | 8 | Lasers and sources | DFB Laser Linewidth Improvement Using Integrated Thermal Shunts | 10.1109/siphotonics68911.2026.11520710 |
| 269 | CLEO-PR | 8 | Lasers and sources | Low-Noise Narrow-Linewidth 1064-Nm Quantum Dot Laser with External Quasi-Random Distributed Feedback | 10.1109/cleo-pr70283.2026.11765604 |
| 270 | CLEO | 8 | Photodetectors | Heterogeneously Integrated Balanced Photodetector with Ultra-Low Loss Silicon Nitride 15-meter Asymmetric MZI | 10.1364/cleo_si.2026.stu2c.3 |
| 271 | Silicon Photonics Conference | 8 | Modulators | Silicon Microring Resonator Gated by High Mobility Hydrogen-Doped Indium Oxide | 10.1109/siphotonics68911.2026.11520711 |
| 272 | CLEO-PR | 8 | Photodetectors | Mode-Engineered Monolithically Integrated Silicon Photodetectors for Submicrometer NIR Integrated Photonics | 10.1109/cleo-pr70283.2026.11765788 |
| 273 | CLEO | 8 | Modulators | A Heterogeneously Bonded Silicon/Thin-Film Lithium Niobate Coupled Cavity Modulator | 10.1364/cleo_si.2026.stu2c.7 |
| 274 | ACP | 8 | Lasers and sources | Overlap-Free High-Speed Wavelength-Swept Laser Based on On-Chip Switching-SOA-Gated REC-DFB Array for HR-FBG Interrogation | 10.1109/acp70761.2026.11823595 |
| 275 | ACP | 8 | Lasers and sources | Mode-Hop-Free Electro-Optic Synchronous Tuning in an Integrated Vernier Laser | 10.1109/acp70761.2026.11823722 |
| 276 | CLEO | 8 | Passive components | Compact Visible Wavelength Polarization Filters on a CMOS-Compatible Wafer-Scale Platform | 10.1364/cleo_si.2026.sth2d.4 |
| 277 | CLEO | 8 | Lasers and sources | Self-Starting Passively Mode-Locked laser in Nanophotonic Lithium Niobate using a Nonlinear Interferometer | 10.1364/cleo_si.2026.sm1f.3 |
| 278 | ACP | 8 | Photodetectors | Ge-Si Photodetector with Large Bandwidth and High Saturation Based on Hyperparameter Optimization | 10.1109/acp70761.2026.11823586 |
| 279 | CLEO-PR | 8 | Lasers and sources | Suspended Silicon Nitride Erbium-Doped Waveguide Amplifier with 36 dB Net Gain and >100 mW Output Power | 10.1109/cleo-pr70283.2026.11765589 |
| 280 | Advanced Photonics Congress | 8 | Lasers and sources | A Self-Starting Silicon Photonics Mode Locked Laser | 10.1364/bgpp.2026.jth3a.2 |
| 281 | ECOC | 8 | Passive components | Low loss Digitally Tunable Dispersion Controller Using Ridge Waveguides | 10.1364/eceoc.2026.th1_d5 |
| 282 | ACP | 8 | Passive components | Tunable Optical Delay Line Based on Thin-Film Lithium Niobate at 2-μm Waveband | 10.1109/acp70761.2026.11823709 |
| 283 | CLEO | 8 | Other | Silicon photonic load-resistor and current-injection optical-electrical-optical converters | 10.1364/cleo_si.2026.stu2f.6 |
| 284 | CLEO | 8 | Lasers and sources | Picosecond pulse generation from silicon light emitting diodes | 10.1364/cleo_at.2026.am4b.5 |
| 285 | CLEO | 8 | Photodetectors | Segmented waveguide photodetector with ultra-thin absorber and high quantum efficiency | 10.1364/cleo_si.2026.sth3b.2 |
| 286 | CLEO | 8 | Modulators | Simultaneous Electric-field Poling of SiN–Polymer Hybrid Waveguide Array for Uniformly High EO Coefficient | 10.1364/cleo_at.2026.jtu.67 |
| 287 | CLEO | 8 | Photodetectors | Low Detection Threshold Photonic Crystal Cavity All-Silicon on-Chip Avalanche Photodiode | 10.1364/cleo_si.2026.sth3b.8 |
| 288 | Silicon Photonics Conference | 8 | Passive components | Integrated Multistage MZI Delay Line with Continuous Broadband Tunability for Microwave Photonics | 10.1109/siphotonics68911.2026.11520775 |
| 289 | ACP | 8 | Lasers and sources | LED-Pumped Silicon-Based Nanocavity Light Source with Enhanced Spectral Purity | 10.1109/acp70761.2026.11823326 |
| 290 | CLEO-PR | 8 | Platforms and materials | Direct Hydrophilic Bonding for III–V/Si Heterogeneous Photonic Integration | 10.1109/cleo-pr70283.2026.11764708 |
| 291 | CLEO | 8 | Packaging | Evaluation of ultra-low loss optical fiber connector loss for quantum components and applications | 10.1364/cleo_at.2026.jtu.176 |
| 292 | CLEO-PR | 8 | Photodetectors | Micro-Transfer Printed Germanium-On-Silicon Waveguide Photodetector on Thin-Film Lithium Niobate | 10.1109/cleo-pr70283.2026.11764517 |
| 293 | CLEO-PR | 8 | Lasers and sources | Suspended Si 3 N 4- Er 3+:Al 2 O 3 Waveguide Lasers based on High-Order Bragg Grating | 10.1109/cleo-pr70283.2026.11765627 |
| 294 | CLEO-PR | 8 | Photodetectors | Suppressing Bit Error Rate of Ge-on-Si Optical Receiver by 8 Orders of Magnitude via Operating Photodiode Under Avalanche Photodiode Mode | 10.1109/cleo-pr70283.2026.11765503 |
| 295 | CLEO-PR | 8 | Lasers and sources | Silicon-Based Hybrid Integrated Narrow Linewidth Lasers and Optical Frequency Combs | 10.1109/cleo-pr70283.2026.11765647 |
| 296 | CLEO | 8 | Switches | Optically Readable Nanophotonic Switching for Multi-channel Photonic Circuit | 10.1364/cleo_si.2026.sm4a.4 |
| 297 | CLEO | 8 | Modulators | Photonic integrated bias drift-free amplitude modulator | 10.1364/cleo_at.2026.am2d.1 |
| 298 | ACP | 8 | Lasers and sources | 1550 nm High-Power Buried-Heterostructure Distributed Feedback (DFB) Laser with a Partially Corrugated Grating Design | 10.1109/acp70761.2026.11823571 |
| 299 | OFC | 8 | Passive components | Integrated Diffractive Recirculating Microring Mesh for Picometer-Resolution Spectroscopy | 10.1364/ofc.2026.th3d.2 |
| 300 | CLEO-PR | 8 | Lasers and sources | Extended-Range Self-Injection-Locked Narrow-Linewidth Laser Enabled by Adjacent Modes | 10.1109/cleo-pr70283.2026.11764563 |
| 301 | ACP | 8 | Passive components | Wavelength-Insensitive Microrings with Artificial Gauge Field Couplers in the O-Band | 10.1109/acp70761.2026.11823315 |
| 302 | ACP | 8 | Switches | Polarization-Insensitive Si/SiN Thermo-Optic Switch with Power Tolerance Exceeding 335 mW | 10.1109/acp70761.2026.11823649 |
| 303 | ACP | 8 | Lasers and sources | Broadband Tunable Hybrid Integrated $2 \mu \mathrm{m}\text{III}-\mathrm{V}-\text{Si}_{3} \mathrm{N}_{4}$ Laser Based on an InP Gain Chip | 10.1109/acp70761.2026.11823542 |
| 304 | CLEO | 8 | Platforms and materials | Direct growth of crack-free thick stoichiometric silicon nitride films on sapphire for wide-band photonics | 10.1364/cleo_si.2026.sm4b.3 |
| 305 | CLEO-PR | 8 | Switches | High-Efficiency All-Optical Thermo-Optic Silicon Switch Exploiting Intrinsic Optical Absorption | 10.1109/cleo-pr70283.2026.11765614 |
| 306 | CLEO-PR | 8 | Switches | Silicon Photonic MEMS 2 × 2 Optical Switch | 10.1109/cleo-pr70283.2026.11764576 |
| 307 | CLEO | 8 | Transceivers and links | An Integrated Wavelength-tunable Transmitter Enabled by Heterogeneous Integration of an Er-doped Si3N4Laser and a Thin-Film Lithium Tantalate Modulator | 10.1364/cleo_at.2026.am4b.6 |
| 308 | CLEO | 8 | Transceivers and links | Visible/Short-NIR Coherent Demodulation using Silicon Nitride Integrated Photonics | 10.1364/cleo_si.2026.sth2d.2 |
| 309 | CLEO-PR | 8 | Passive components | Post-Fabrication Non-Volatile and Reversible FSR Tuning of SiN MZI Using Poled Electro-Optic Polymers | 10.1109/cleo-pr70283.2026.11764690 |
| 310 | OFC | 8 | Platforms and materials | Dense Interconnect Routing of Visible Deuterated Silicon Nitride (SiNx:D – SiOy:D) Photonic Integrated Circuits | 10.1364/ofc.2026.th1d.2 |
| 311 | CLEO | 8 | Passive components | Integrated Dichroic Spectral Filters Spanning Over Two Octaves of Bandwidth | 10.1364/cleo_at.2026.jtu.26 |
| 312 | ACP | 8 | Photodetectors | A Room-Temperature Waveguide-Integrated Germanium-on-SOI Defect-Mediated Photodetector for Mid-Infrared Sensing | 10.1109/acp70761.2026.11823149 |
| 313 | CLEO | 8 | Modulators | A Plasmonic Waveguide Modulator Integrated with a Transferred Bi2Se3Topological Insulator Film | 10.1364/cleo_at.2026.jtu.40 |
| 314 | CLEO | 8 | Passive components | Return-Loss Evaluation of an Anti-Reflection-Coated Broadband Silicon Surface Optical Coupler | 10.1364/cleo_at.2026.atu1d.5 |
| 315 | CLEO | 8 | Modulators | Simultaneously Low Vπ·L and Low Loss in Epitaxial PLZT Mach–Zehnder Modulators | 10.1364/cleo_at.2026.aw3a.7 |
| 316 | Silicon Photonics Conference | 8 | Passive components | Planar Waveguide SI Photonics without Lateral Confinement: Optical Relays, Waveguide Crossings, Couplers, and High-Q Resonators | 10.1109/siphotonics68911.2026.11520707 |
| 317 | CLEO-PR | 8 | Modulators | High-Performance Silicon Carrier-Injection VOA and SSB Modulator Based on Horizontal PIN Junctions | 10.1109/cleo-pr70283.2026.11765878 |
| 318 | ACP | 8 | Lasers and sources | Linewidth-Reduced Optical Injection-Locked Laser Utilizing Continuous Phase-Shift Grating | 10.1109/acp70761.2026.11823510 |
| 319 | CLEO | 8 | Photodetectors | An efficient p-i-n IIIV-on-lithium-niobate photodetector via covalent bonding and angled mode-transition | 10.1364/cleo_at.2026.aw2d.4 |
| 320 | ACP | 8 | Switches | High-Extinction-Ratio On-Chip Optical Switch for Continuous-Variable Quantum Key Distribution | 10.1109/acp70761.2026.11823390 |
| 321 | ECOC | 8 | Lasers and sources | Low-Noise Agile FMCW Source via Self-Injection Locking of a DFB Laser to a Micro-Transfer-Printed TFLT-on-Si3N4 Cavity | 10.1364/eceoc.2026.mo5_c2 |
| 322 | Silicon Photonics Conference | 8 | Passive components | Rapid UV Trimming of Silicon Nitride for One-Time Programming of Photonic Circuits | 10.1109/siphotonics68911.2026.11520724 |
| 323 | CLEO | 8 | Photodetectors | High Responsivity Back-Reflector-Assisted Suspended Ge MSM Infrared Photodetectors for 1550 nm Wavelength | 10.1364/cleo_si.2026.stu2d.6 |
| 324 | CLEO | 8 | Passive components | A tunable integrated ring resonator by femtosecond laser micromachining | 10.1364/cleo_at.2026.am3a.4 |
| 325 | CLEO | 8 | Passive components | Thermo-Optic Control of Barium Titanate Modulators on Silicon-on-Insulator Substrates | 10.1364/cleo_at.2026.am2d.6 |
| 326 | ACP | 8 | Photodetectors | Heterogeneously-Integrated III-V-on-SOI Photodetector Achieved by Full-Chiplet-Level Micro-Transfer Printing for Boolean Function Construction | 10.1109/acp70761.2026.11823538 |
| 327 | CLEO | 8 | Platforms and materials | PLZT Integrated Photonics with Grating Couplers and Ring Resonators | 10.1364/cleo_si.2026.stu2c.2 |
| 328 | CLEO | 8 | Transceivers and links | Silicon Photonic Coherent Receiver Targeting Unknown Signal Using Optical Frequency Comb | 10.1364/cleo_at.2026.aw2d.2 |
| 329 | Silicon Photonics Conference | 8 | Platforms and materials | Amorphous Silicon-on-Diamond Nanophotonics | 10.1109/siphotonics68911.2026.11520766 |
| 330 | CLEO | 8 | Lasers and sources | 1W Single-Frequency Chip-Scale Hybrid Laser via HR-Facet Self-Injection Locking | 10.1364/cleo_at.2026.aw3a.8 |
| 331 | CLEO | 8 | Lasers and sources | Dynamic Population Grating-Enabled Quantum-Dot Lasers with Wide Tuning and Narrow Linewidth | 10.1364/cleo_si.2026.sw3a.4 |
| 332 | Silicon Photonics Conference | 8 | Passive components | Flat Broadband Si Photonics Metastructure Grating Coupler | 10.1109/siphotonics68911.2026.11520745 |
| 333 | CLEO-PR | 8 | Modulators | Hybrid Thin-Film Lithium Niobate/SiN-on-SOI Photonic Circuits for Submicrometer Near-Infrared Light | 10.1109/cleo-pr70283.2026.11765887 |
| 334 | CLEO | 8 | Lasers and sources | High Power-per-Comb-Line Electro-Optic Frequency Comb from an Integrated Laser in Nanophotonic Lithium Niobate | 10.1364/cleo_si.2026.sw2a.6 |
| 335 | CLEO | 8 | Passive components | High extinction ratio polarization rotator-splitter in C+L bands based on thin-film lithium niobate | 10.1364/cleo_at.2026.jtu.198 |
| 336 | CLEO | 8 | Platforms and materials | Low-Loss Crystalline AlN-on-Sapphire Photonic Platform Using a Sputtered AlN Buffer Layer | 10.1364/cleo_si.2026.sw1a.2 |
| 337 | ACP | 8 | Lasers and sources | A Self-Injection-Locked Laser with Synchronous Electro-Optic Tuning for FMCW Ranging | 10.1109/acp70761.2026.11823677 |
| 338 | ECOC | 8 | Lasers and sources | Single-Drive Flat-Top Near-Visible Electro-Optic Frequency Comb Generation in Lithium Tantalate | 10.1364/eceoc.2026.mo4_p_17 |
| 339 | ACP | 8 | Photodetectors | A Waveguide-Integrated Graphene-Colloidal-Quantum-Dots-Graphene Heterostructure Photodetector Operating at $2\ {\mu} \mathrm{m}$ | 10.1109/acp70761.2026.11823383 |
| 340 | CLEO | 8 | Passive components | Low-Loss Photonic Junction for Scalable Silicon Photonics | 10.1364/cleo_at.2026.atu1d.3 |
| 341 | ECOC | 8 | Switches | Reconfigurable Optical Routing Using Microring Resonators with Interferometric Arms | 10.1364/eceoc.2026.mo5_c4 |
| 342 | ACP | 8 | Lasers and sources | Performance Uniformity Enhancement of III-V/Si 3 N 4 Hybrid Laser Based on Broadband Bent Directional Couplers | 10.1109/acp70761.2026.11823714 |
| 343 | CLEO | 8 | Passive components | Ultra-broadband, Low-loss Wavelength Multiplexers: Novel Designs and Experiments in Thin-film Lithium Niobate | 10.1364/cleo_at.2026.am2d.8 |
| 344 | ACP | 8 | Modulators | High-Extinction-Ratio Thin-Film Lithium-Niobate Electro-Optic Modulator Enabled by Nonvolatile Sb 2 Se 3 Programming | 10.1109/acp70761.2026.11823682 |
| 345 | CLEO | 8 | Lasers and sources | Integrated Ytterbium-Doped Amplifiers | 10.1364/cleo_at.2026.am3b.2 |
| 346 | OFC | 8 | Packaging | Fully Automated Wafer-Level Grating and Edge Coupling Measurement System for Silicon Photonics Integrated Circuits | 10.1364/ofc.2026.tu2d.5 |
| 347 | OFC | 8 | Passive components | Ultra-broadband bidirectional spectrometer for parallel detection | 10.1364/ofc.2026.m1e.5 |
| 348 | ECOC | 8 | Switches | High-Baud-Rate Data Transmission Through a Non-Volatile Sb2Se3 Phase-Change Switch on Silicon Nitride | 10.1364/eceoc.2026.we4_p22 |
| 349 | CLEO | 8 | Switches | Power Efficient Silicon Nitride Thermo-Optic Switch Cladded with Passively Aligned Nematic Liquid Crystal | 10.1364/cleo_at.2026.atu2d.4 |
| 350 | CLEO | 8 | Photodetectors | Heterogeneously Integrated Waveguide Photodiodes on Silicon Nitride with Offset Metal Contact for High Quantum Efficiency | 10.1364/cleo_si.2026.sth3b.3 |
| 351 | CLEO | 8 | Passive components | High-Polarization-Extinction-Ratio and Low-Crosstalk Polarizer on Thin-Film Lithium Niobate | 10.1364/cleo_at.2026.jtu.17 |
| 352 | CLEO | 8 | Passive components | Integrated Visible-Wavelength Thermally Tunable Filters on Lithium Tantalate | 10.1364/cleo_at.2026.ath1b.7 |
| 353 | Silicon Photonics Conference | 8 | Passive components | Compact Anisotropic Insensitive O-Band TFLN Waveguide Crossing | 10.1109/siphotonics68911.2026.11520750 |
| 354 | CLEO | 8 | Lasers and sources | Turnkey O-Band 200-GHz Microcomb Enabled by Quantum-Dot DFB Laser Self-Injection Locking to a Si3N4 Microresonator | 10.1364/cleo_si.2026.sth4e.5 |
| 355 | ACP | 8 | Platforms and materials | An Ultra-Low-Loss Dual-Layer (150/800-nm) Silicon Nitride Photonic Platform | 10.1109/acp70761.2026.11823632 |
| 356 | CLEO-PR | 8 | Lasers and sources | Gain-Enabled Direct Modulation of a Quantum-Dot Semiconductor Optical Amplifier for O-Band Communication | 10.1109/cleo-pr70283.2026.11765785 |
| 357 | Advanced Photonics Congress | 8 | Platforms and materials | Solution Processable Single-mode, Low-loss Mid-IR Waveguides | 10.1364/noma.2026.now3d.3 |
| 358 | ACP | 8 | Lasers and sources | High-Power Narrow-Divergence VCSEL Integrated with Surface Stepped Grating | 10.1109/acp70761.2026.11823751 |
| 359 | Silicon Photonics Conference | 8 | Packaging | Multi-Channel Optical Probes with Embeded Splitters for Wafer-Level Testing of Photonic Chips | 10.1109/siphotonics68911.2026.11520703 |
| 360 | ECOC | 8 | Passive components | High-Extinction-Ratio Integrated Polarizer Based on a Subwavelength Grating Bent Waveguide | 10.1364/eceoc.2026.mo4_p_132 |
| 361 | ECOC | 8 | Lasers and sources | E-band InP-on-Si Tunable Laser via Micro-Transfer Printing | 10.1364/eceoc.2026.mo4_p_14 |
| 362 | CLEO | 8 | Modulators | Micro-Transfer Printing of Fully Pre-Fabricated Thin-Film Lithium Niobate Modulator | 10.1364/cleo_si.2026.sm4k.6 |
| 363 | CLEO | 8 | Lasers and sources | Self-Similar Parabolic Pulse Amplification in an Integrated Erbium-Doped Waveguide Amplifier | 10.1364/cleo_si.2026.stu1f.2 |
| 364 | Silicon Photonics Conference | 8 | Passive components | Low-Loss Silicon Photonic Paper-Clip Spiral as a True-Time Optical Delay Unit | 10.1109/siphotonics68911.2026.11520725 |
| 365 | CLEO | 8 | Passive components | 1×2 Broadband, Ultra‑Low‑Loss, Variable Power Splitter for Passive Optical Networks | 10.1364/cleo_si.2026.sm2d.6 |
| 366 | ECOC | 8 | Modulators | Epitaxial PLZT Mach–Zehnder Modulators with Low VπꞏL, Low Loss, and High-Speed Operation | 10.1364/eceoc.2026.th1_a2 |
| 367 | ACP | 8 | Passive components | Broadband and Compact Silicon Mode Exchanger Enabling Simultaneous Even- and Odd-Mode-Pair Swapping | 10.1109/acp70761.2026.11823807 |
| 368 | ECOC | 8 | Switches | Nanosecond Silicon Photonic BiDi Splitter-Switch for Point-to-Multipoint Networks | 10.1364/eceoc.2026.we4_p29 |
| 369 | CLEO | 8 | Photodetectors | Graphene-Based Bolometers With Plasmonic Metasurfaces | 10.1364/cleo_si.2026.sth1a.5 |
| 370 | CLEO-PR | 8 | Lasers and sources | Efficient on-Chip Waveguide Amplifier in Large-Mode-Area Lithium Niobate Waveguides | 10.1109/cleo-pr70283.2026.11765931 |
| 371 | CLEO-PR | 8 | Switches | Multilevel Nonvolatile Sb 2 Se 3 -on-Silicon Photonic Switches Enabled by Low-Resistance ITO Microheaters | 10.1109/cleo-pr70283.2026.11765380 |
| 372 | Advanced Photonics Congress | 8 | Lasers and sources | High-power, High-SMSR, Ultra-narrow Lorentzian Linewidth Silicon Photonics CW Laser | 10.1364/bgpp.2026.jth3a.1 |
| 373 | CLEO | 8 | Photodetectors | A 65-GHz-Bandwidth Germanium Microring Photodetector for the 2-µm Waveband | 10.1364/cleo_si.2026.sth4c.2 |
| 374 | ACP | 8 | Photodetectors | Low-Voltage High-Speed Lateral Ge-on-Si Avalanche Photodiode with an Intrinsic-Si-Free Doping Architecture | 10.1109/acp70761.2026.11823182 |
| 375 | CLEO-PR | 8 | Lasers and sources | A High-Power, Low-α-Factor RSOA for Narrow-Linewidth Lasers | 10.1109/cleo-pr70283.2026.11764491 |
| 376 | CLEO-PR | 8 | Lasers and sources | Semiconductor Gain Chip with Polarization Dependence | 10.1109/cleo-pr70283.2026.11765504 |
| 377 | CLEO-PR | 8 | Lasers and sources | High-Power, Broadband 100GHz Quantum-Well Mode Locked Frequency Comb | 10.1109/cleo-pr70283.2026.11765861 |
| 378 | CLEO-PR | 8 | Passive components | Non-Volatile Resonance Control in $\mathbf{S b}_{\mathbf{2}} \mathbf{S e}_{\mathbf{3}}-\mathbf{S i}$ Integrated Micro-Rings Via Programmable Phase-Tuning | 10.1109/cleo-pr70283.2026.11764742 |
| 379 | Silicon Photonics Conference | 8 | Passive components | Experimental Demonstration of High-Efficiency $\text{Si}_{3} ~\mathrm{N}_{4}$ Grating Couplers with a-Si Metamaterials | 10.1109/siphotonics68911.2026.11520758 |
| 380 | CLEO | 8 | Photodetectors | Heterogeneous Integration of Single and Balanced Photodiodes on Thin-Film Lithium Niobate Waveguides | 10.1364/cleo_si.2026.sm4k.7 |
| 381 | ECOC | 8 | Passive components | Silicon Photonics Mode-Selective 3-dB Power Splitters | 10.1364/eceoc.2026.mo4_p_20 |
| 382 | CLEO | 8 | Platforms and materials | Metamaterial-Like Waveguide for Low Loss and Athermal Photonics | 10.1364/cleo_si.2026.sw1e.5 |
| 383 | CLEO | 8 | Lasers and sources | ASE Stabilization in Selectively Intermixed InAs QD Emitters for Monolithic Integrated Photonics | 10.1364/cleo_at.2026.am3b.5 |
| 384 | ECOC | 8 | Lasers and sources | C+L Band Tunable External Cavity Laser Array Integrated using Photonic Wire Bonding | 10.1364/eceoc.2026.mo4_p_27 |
| 385 | Advanced Photonics Congress | 8 | Photodetectors | III–V-on-lithium-niobate balanced photodetectors via covalent wafer bonding | 10.1364/iprsn.2026.sow1f.3 |
| 386 | CLEO | 8 | Passive components | Large Non-Volatile and Reversible Phase Shift in Si-Rich SiN Waveguide with Enriched Si Content | 10.1364/cleo_si.2026.sm4a.5 |
| 387 | ACP | 8 | Lasers and sources | Heterogeneously Integrated III-V-on-Silicon Directly Modulated DFB Laser on a Standard 220 nm Silicon Photonics Platform | 10.1109/acp70761.2026.11823392 |
| 388 | CLEO | 8 | Passive components | Air-Confined Scale-Invariant Photonic Structures on a Planar Platform | 10.1364/cleo_at.2026.atu2d.7 |
| 389 | ACP | 8 | Passive components | Ultra-Low-Loss Silicon Nitride Tunable Photonic Delay Line with Nanosecond-Scale Delay | 10.1109/acp70761.2026.11823155 |
| 390 | CLEO | 8 | Platforms and materials | Photonic waveguides on a 99.99% reflectivity dielectric mirror | 10.1364/cleo_at.2026.jw1.37 |
| 391 | OFC | 8 | Passive components | Silicon Photonic S-Bent Directional Coupler with Low Wavelength-Dependent Coupling Variation | 10.1364/ofc.2026.w2a.9 |
| 392 | CLEO | 8 | Passive components | Integrated photonic waveguide and microring resonator polarizers with 2D reduced graphene oxide | 10.1364/cleo_at.2026.jtu.194 |
| 393 | CLEO | 8 | Modulators | A Mach–Zehnder Modulator with Graphene Transparent Electrode on Z-cut Thin-Film Lithium Niobate | 10.1364/cleo_at.2026.jtu.20 |
| 394 | Silicon Photonics Conference | 8 | Lasers and sources | Electrically Injected 1.55 μm InAs/InP QD Lasers on On-Axis (001) Si Using a Ge-Based Buffer | 10.1109/siphotonics68911.2026.11520779 |
| 395 | OFC | 8 | Switches | Novel Photonic Integrated Beam Steering Switch for Optical Wireless Data Center Networks | 10.1364/ofc.2026.th2a.30 |
| 396 | ACP | 8 | Modulators | High-Efficiency Silicon Mach-Zehnder Modulator Enhanced by Micro-Ring and Slow-Light | 10.1109/acp70761.2026.11823505 |
| 397 | ECOC | 8 | Passive components | Efficient Fiber-Chip Optical Coupling in Silicon Nitride Photonics Using Amorphous Silicon Grating Overlays | 10.1364/eceoc.2026.mo4_p_134 |
| 398 | ACP | 8 | Switches | High Extinction Ratio 2 × 2 Silicon MZI Switch Using a Chamfered MMI Coupler | 10.1109/acp70761.2026.11823497 |
| 399 | ACP | 8 | Lasers and sources | Electrically Tuned High-Performance III-V/Lithium Tantalate External-Cavity Laser | 10.1109/acp70761.2026.11823584 |
| 400 | OFC | 8 | Lasers and sources | Low-power and Short-distance Wireless Optical Interconnection System Based on 1.6 GHz Bandwidth Red Micro-LED | 10.1364/ofc.2026.th1g.3 |
| 401 | CLEO | 8 | Modulators | Ultra-Compact Electro-Optic Modulator on Thin-Film Lithium Niobate by Coupling Modulation | 10.1364/cleo_at.2026.am2d.7 |
| 402 | CLEO | 8 | Modulators | Low VπL Thin-Film Lithium Niobate Modulator with IHO/Au Dual-Material Electrodes | 10.1364/cleo_si.2026.stu1c.4 |
| 403 | CLEO | 8 | Modulators | 5-Vpp Silicon Microring Modulator using High Mobility Transparent Conductive Oxide | 10.1364/cleo_si.2026.stu1c.5 |
| 404 | OFC | 8 | Passive components | Silicon Optical 90° Hybrid Utilizing Widened Waveguides for Mitigating Phase Errors | 10.1364/ofc.2026.w2a.8 |
| 405 | CLEO | 8 | Lasers and sources | High-Power, Narrow-Linewidth Apodized Extended DBR Lasers on Thin-Film Lithium Niobate | 10.1364/cleo_si.2026.sm3c.4 |
| 406 | OFC | 8 | Passive components | Silicon Vector Optical Phased Array with Polarization Multiplexing and Wavelength Selectivity for 100 Gbps Free Space Coherent Optical Communication | 10.1364/ofc.2026.m1h.5 |
| 407 | CLEO-PR | 8 | Modulators | Integrated Thin-Film Lithium Niobate Platform for SHG and Visible-Band Modulation | 10.1109/cleo-pr70283.2026.11764595 |
| 408 | CLEO | 8 | Lasers and sources | Mode Manipulation in InAs-QD DFB Laser using an integrated MMIR | 10.1364/cleo_si.2026.sm2b.2 |
| 409 | CLEO-PR | 8 | Lasers and sources | Ultrafast and Widely-Tunable Hybrid External-Cavity Laser Based on Lead Zirconate Titanate Photonics | 10.1109/cleo-pr70283.2026.11765477 |
| 410 | CLEO | 8 | Passive components | An Easy-to-Fabricate Thin-Film Lithium Niobate Edge Coupler for Single-Mode Fiber Connection | 10.1364/cleo_at.2026.am2d.4 |
| 411 | ACP | 8 | Passive components | Low-Loss Wafer-Scale 3D Polymer Photonic Inline Monitoring Chip for 7-Core Fiber Transmission | 10.1109/acp70761.2026.11823184 |
| 412 | CLEO | 8 | Lasers and sources | Wide-tunable, High-performance 850 nm III-V/Si3N4 External Cavity Laser | 10.1364/cleo_si.2026.sm3c.6 |
| 413 | CLEO | 8 | Lasers and sources | On-chip Erbium-doped Silicon Nitride Distributed Feedback Lasers | 10.1364/cleo_si.2026.sth4e.2 |
| 414 | ACP | 8 | Lasers and sources | Self-Injection-Locked Laser Based on a CMOS-Compatible Compact Spiral Resonator | 10.1109/acp70761.2026.11823411 |
| 415 | ACP | 8 | Passive components | PIN Diode-Integrated Silicon Microring Resonators for Reconstructive Optical Spectrum Analyzers | 10.1109/acp70761.2026.11823624 |
| 416 | ACP | 8 | Passive components | Low-Loss Directional Couplers Based on Femtosecond-Laser-Written Three-Dimensional Glass Waveguides | 10.1109/acp70761.2026.11823395 |
| 417 | ACP | 8 | Switches | Wafer-Scale Manufacturable Single-Drive Ultrahigh Extinction Ratio Electro-Optic Switch | 10.1109/acp70761.2026.11823258 |
| 418 | ACP | 8 | Passive components | Inverse-Designed Dual-Polarization Silicon Nitride Waveguide Crossing | 10.1109/acp70761.2026.11823157 |
| 419 | CLEO-PR | 8 | Passive components | Ultra-Compact Silicon Mode (De)Multiplexer with 500-nm Bandwidth via Inverse-Designed Subwavelength Gratings | 10.1109/cleo-pr70283.2026.11765851 |
| 420 | CLEO | 8 | Passive components | Ultracompact Polarization Beam Splitter for O-and S+C+L Band on Silicon Nitride | 10.1364/cleo_si.2026.sth1f.5 |
| 421 | CLEO | 8 | Switches | CMOS-Compatible Thermo-Optic Switch with Undercut Resistive Heater | 10.1364/cleo_at.2026.jtu.63 |
| 422 | CLEO | 8 | Modulators | An ultralow-Vπ lithium tantalate electro-optic modulator | 10.1364/cleo_si.2026.sm4k.1 |
| 423 | CLEO-PR | 8 | Passive components | Advanced Multi-Mode Optical Interconnects Via Multi-Algorithm Design and Phase-Change Materials | 10.1109/cleo-pr70283.2026.11764702 |
| 424 | OFC | 8 | Passive components | Broadband Dual-Mode Splitter Based on a Slotted-MMI Coupler Using Subwavelength-Grating Structures | 10.1364/ofc.2026.th2a.4 |
| 425 | CLEO | 8 | Lasers and sources | Self-seeding an S-band DFBLD for stable kHz-linewidth lasing bi-wavelength dual equalized modes | 10.1364/cleo_at.2026.jw1.18 |
| 426 | CLEO | 8 | Lasers and sources | Ultralow-noise Integrated Laser with Mode-hop-free Tunability | 10.1364/cleo_at.2026.am4b.4 |
| 427 | Advanced Photonics Congress | 8 | Platforms and materials | Mid-Infrared Waveguide Fabrication in Heavy Oxide Germanate Glass via Femtosecond Laser Direct Writing | 10.1364/bgpp.2026.bm4a.3 |
| 428 | CLEO | 8 | Passive components | Micro-Scale Photonic Lantern for 19 input source × 6-mode = 114 Mode Multiplexer 3D-Printed on MM VCSEL Array | 10.1364/cleo_si.2026.sw1e.2 |
| 429 | ACP | 8 | Lasers and sources | Erbium-Doped Silicon Nitride Waveguide Amplifiers Under Bidirectional Pumping at 980 and 1480 nm | 10.1109/acp70761.2026.11823241 |
| 430 | ECOC | 8 | Lasers and sources | High-Gain Sub-3 dB Noise Figure Chip-Based Phase Sensitive Preamplifier with Pulsed Pumping | 10.1364/eceoc.2026.tu1_d2 |
| 431 | ACP | 8 | Passive components | High-Q Fabry-Pérot Cavity with Retroreflector on AlGaAs-on-Insulator Platform | 10.1109/acp70761.2026.11823337 |
| 432 | CLEO | 8 | Lasers and sources | Dynamically Controllable Emission in MoTe2 Light-Emitting Transistor for Optimized Silicon Waveguide Coupling | 10.1364/cleo_si.2026.sth2c.3 |
| 433 | Silicon Photonics Conference | 8 | Lasers and sources | Zero-PDG Silicon Photonic Amplifier with High Gain, High Saturation Power and Low Noise Figure | 10.1109/siphotonics68911.2026.11520754 |
| 434 | ACP | 8 | Passive components | Six-Channel Silicon Photonics Wavelength Beam Combiner for the $2 \mu \mathrm{m}$ and $2.3 \mu \mathrm{m}$ Wavebands | 10.1109/acp70761.2026.11823159 |
| 435 | CLEO-PR | 8 | Lasers and sources | 1550 nm Quantum Dot Ultrafast Pulse Mode-Locked Laser | 10.1109/cleo-pr70283.2026.11765645 |
| 436 | CLEO | 8 | Modulators | SiN Ring on AlN Piezo Platform for Resonance-Enhanced Optical Modulation | 10.1364/cleo_at.2026.jtu.214 |
| 437 | CLEO | 8 | Switches | Compact Multiport Photonic Switch Based on Lithium Niobate Photonic Crystal Cavities | 10.1364/cleo_fs.2026.fm2a.6 |
| 438 | CLEO-PR | 8 | Lasers and sources | O-Band Integrated Optical Frequency Comb Based on Normal Dispersion Silicon Nitride Grating Micro-Resonator | 10.1109/cleo-pr70283.2026.11765706 |
| 439 | ECOC | 8 | Lasers and sources | Hybrid Integrated Tunable Laser with SiN Ring Resonators for Wide Wavelength Tuning and Locking | 10.1364/eceoc.2026.mo4_p_18 |
| 440 | CLEO | 8 | Lasers and sources | Over 100mW, Wavelength-Tunable, Singe-Mode Monolithic Blue Diode Laser Based on Heterogeneous integration of GaN/SiON waveguide. | 10.1364/cleo_si.2026.stu2g.4 |
| 441 | CLEO | 8 | Other | Hybrid SiN-Liquid Crystal Platform for Scalable Quantum Optical Circuits | 10.1364/cleo_si.2026.sth3a.7 |
| 442 | CLEO-PR | 8 | Photodetectors | Bilateral Absorption Design of High-Power Ge-on-Si Photodetector Enhanced by Optical Field Manipulation | 10.1109/cleo-pr70283.2026.11764630 |
| 443 | ACP | 8 | Passive components | Polymer-Loaded LNOI Long-Period Waveguide Grating with Tunable Wavelength and Contrast for Reconfigurable Optical Filtering | 10.1109/acp70761.2026.11823328 |
| 444 | CLEO | 8 | Modulators | Dynamic Control of Polarization States with Barium Titanate Integrated Photonic Devices | 10.1364/cleo_si.2026.sth3c.2 |
| 445 | ACP | 8 | Modulators | Impact of Residual Amplitude Modulation in Depletion-Mode Silicon-Photonic Phase Modulators on Fiber-Optic Gyroscopes | 10.1109/acp70761.2026.11823487 |
| 446 | CLEO | 8 | Modulators | High Efficiency Electro-Optic Modulation Using an Ultra-Compact Si-ITO Heterojunction Microring | 10.1364/cleo_at.2026.am1c.6 |
| 447 | OFC | 7 | Circuits for optical links | Over-8000-GHzΩ/mW-FoM Transimpedance Amplifier for Processor Interconnection | 10.1364/ofc.2026.th2a.2 |
| 448 | ACP | 7 | Transceivers and links | Record 200-Gbps PAM6 Transmission Over 200-M MMF Enabled by an 850-nm Single-Mode Multiaperture VCSEL | 10.1109/acp70761.2026.11823288 |
| 449 | VLSI Symposia | 7 | Transceivers and links | A Monolithic Optical IQ Coherent Receiver in Unmodified Bulk CMOS | 10.1109/vlsitechnologyandcir65830.2026.11577598 |
| 450 | ECOC | 7 | Packaging | First Statistical 2,000-hour Reliability and Reflow Compatibility Results of Silicon-Ferroelectric Nematic Glass (Si-FNG) Electro-Optic Modulators | 10.1364/eceoc.2026.we4_p19 |
| 451 | ECTC | 7 | Packaging | V-groove Based Edge Coupling Enabled by Optical Glass Coupler Attach for Co-packaged Optics | 10.1109/ectc51846.2026.00178 |
| 452 | ECTC | 7 | Packaging | Optical Engine (OE) Integration Challenges for Next-Generation CPO on Networking and HPC Application | 10.1109/ectc51846.2026.00116 |
| 453 | Advanced Photonics Congress | 7 | Lasers and sources | High-Performance Datacom Quantum Dot Lasers by Production-Ready 300mm MOCVD | 10.1364/networks.2026.nem3c.5 |
| 454 | OFC | 7 | Transceivers and links | A Linear MRM-based Coherent Optical Link Architecture with Integrated Closed-loop Carrier Phase Recovery | 10.1364/ofc.2026.th3j.2 |
| 455 | Silicon Photonics Conference | 7 | Photodetectors | Dual-Wavelength SiN-Waveguide Coupled High-Speed Ge Photodiodes in a Photonic BiCMOS Process | 10.1109/siphotonics68911.2026.11520759 |
| 456 | ECTC | 7 | Packaging | Laser Assisted Transfer (LAT) of Coupon of III-V Epitaxial Layer on Silicon Photonics devices | 10.1109/ectc51846.2026.00296 |
| 457 | ECTC | 7 | Packaging | Laser Cleaning of Optical Couplers on Photonic Integrated Circuits | 10.1109/ectc51846.2026.00108 |
| 458 | ECTC | 7 | Packaging | Integrated Assembly Process For Pluggable Fiber Connector For Co-Packaged Optics | 10.1109/ectc51846.2026.00112 |
| 459 | ECTC | 7 | Packaging | Multi-channel and multi-scale Optical Performance for a Detachable Edge-Coupling Connector with a Glass Coupler and Expanded Beam in CPO | 10.1109/ectc51846.2026.00304 |
| 460 | ECTC | 7 | Packaging | Optical Multi-Chip Interconnect Bridge (OMIB) Interposer Demonstration to Enable High-density Photonic Interconnects for High-Performance Computing Applications | 10.1109/ectc51846.2026.00311 |
| 461 | ECOC | 7 | Lasers and sources | Performance, Reliability and Manufacturability of 1060nm VCSEL Arrays for AI Data Center Scale-Up | 10.1364/eceoc.2026.we5_i5 |
| 462 | ECOC | 7 | Modulators | Resonant Plasmonic Optical DAC for Low-Power IM/DD Links | 10.1364/eceoc.2026.we3_d2 |
| 463 | ECOC | 7 | Packaging | Laser-Induced Forward Transfer of Photonic Integrated Circuits | 10.1364/eceoc.2026.mo5_e2 |
| 464 | OFC | 7 | Circuits for optical links | A 0.6 pJ/bit Analog Equalizer ASIC for Nonlinearity Compensation in IM/DD Links | 10.1364/ofc.2026.w2a.44 |
| 465 | ECOC | 7 | Transceivers and links | AI-core Enabled Real-time 2.0-Tbit/s Coherent Transceiver Operating at 234 Gbaud | 10.1364/eceoc.2026.we2_i4 |
| 466 | ECOC | 7 | Modulators | Demonstration of 310 Gb/s PAM4 Operation for a Dual-modulator Differential Electro-Absorption Integrated Laser Diode on an AC-terminated Sub-mount | 10.1364/eceoc.2026.we1_c4 |
| 467 | CLEO | 7 | Lasers and sources | Reconfigurable Kerr-Comb for Enhanced Link Margins in >1 Tb/s Direct-Drive DWDM Links | 10.1364/cleo_si.2026.sth4a.1 |
| 468 | CLEO | 7 | Lasers and sources | Single Microcomb for Ultra-Scalable Data Centers | 10.1364/cleo_si.2026.sth4a.2 |
| 469 | CLEO-PR | 7 | Modulators | A Single Microring Modulator for 100 Gb/s OOK and 30 Gb/s OOK Transmission over 10 km Fiber | 10.1109/cleo-pr70283.2026.11764791 |
| 470 | OFC | 7 | Switches | A 4,096×4,096 Strictly Non-Blocking Optical Circuit Switch Delivering 819.2 Tb/s via Space-and-Wavelength Routing | 10.1364/ofc.2026.m3f.3 |
| 471 | ACP | 7 | Modulators | Impact of Wavelength Detuning on 100-Gb/s-PAM4 EML Performance and Its Systematic Operating-Point Search | 10.1109/acp70761.2026.11823563 |
| 472 | OFC | 7 | Switches | 1024x1024 All-to-All Interconnect Thin-CLOS-LION system using 64 lambda routing on athermal 64x64 ULCF AWGRs | 10.1364/ofc.2026.m4f.1 |
| 473 | ACP | 7 | Transceivers and links | A TIR Concentrator Based High-Efficiency Micro-LED Array Optical Interconnect System | 10.1109/acp70761.2026.11823799 |
| 474 | ECOC | 8 | Passive components | Multi-mode Microring Spectrometer without Photodetector | 10.1364/eceoc.2026.mo4_p_28 |
| 475 | ACP | 8 | Passive components | Inverse-Designed Waveguide Enables Sub-Picometer Resolution Spectrometer Over 700nm Bandwidth | 10.1109/acp70761.2026.11823368 |
| 476 | CLEO | 8 | Passive components | Quantum squeezing in a doubly resonant periodically poled lithium niobate microresonator | 10.1364/cleo_fs.2026.fw1d.3 |
| 477 | OFC | 8 | Other | Programmable optical nonlinear activation function device for photonic neural networks | 10.1364/ofc.2026.th2a.3 |
| 478 | ACP | 8 | Other | Properties of ${ }^{167}\text{Er}^{3+}: \text{LiNbO}_{3}$ Photonic Quantum Memory | 10.1109/acp70761.2026.11823162 |
| 479 | CLEO | 8 | Lasers and sources | 20 THz of voltage-tuned mid-infrared emission from an integrated optical parametric oscillator | 10.1364/cleo_si.2026.sw2a.5 |
| 480 | CLEO | 8 | Other | Bidirectional Millimeter-Wave–Optical Transduction in a Triply Resonant Cavity Electro-Optic System | 10.1364/cleo_si.2026.sm1c.7 |
| 481 | ECOC | 8 | Other | Ultra-Compact and High-Bandwidth Silicon Photonic Chip for Fully Integrated CV-QKD Systems | 10.1364/eceoc.2026.we5_f4 |
| 482 | CLEO | 8 | Passive components | Phase-Matching Condition of TFLN/SiN-Hybrid Structure Originating from Fluctuations in 6-Inch Wafers | 10.1364/cleo_si.2026.stu1g.2 |
| 483 | CLEO-PR | 8 | Other | All-Optical XNOR Logic Gate Based on Topological Waveguide Arrays | 10.1109/cleo-pr70283.2026.11764734 |
| 484 | OFC | 8 | Lasers and sources | Monolithic Integration of Metasurface with Photonic-Crystal Surface-Emitting Laser (PCSEL) for Beam Manipulation in Free Space Optical Communication | 10.1364/ofc.2026.w2a.61 |
| 485 | CLEO | 8 | Other | Silicon Photonic Sensors for Aerospace-grade Composite Manufacturing using self-heating Composite tools | 10.1364/cleo_at.2026.am2b.2 |
| 486 | CLEO | 8 | Other | A Solid-State Platform for Multiqubit Cavity Quantum Electrodynamics | 10.1364/cleo_fs.2026.fm3d.1 |
| 487 | CLEO | 8 | Lasers and sources | Net-Gain Brillouin Amplifier and Dynamic Gratings in a Scalable Silicon Nitride Platform | 10.1364/cleo_si.2026.sm2a.2 |
| 488 | CLEO-PR | 8 | Passive components | Integrated Silicon Photonic Multichannel Optical Hybrid for Broadband Signal Image-Reject | 10.1109/cleo-pr70283.2026.11764609 |
| 489 | CLEO | 8 | Passive components | Colossal photorefractive resonance tuning in a diamond photonic cavity | 10.1364/cleo_fs.2026.fm2g.4 |
| 490 | CLEO | 8 | Other | High-Speed 2D Beam Steering Using a Compact Thin-Film Lithium Niobate Optical Phased Array with a Large Field of View | 10.1364/cleo_at.2026.ath2d.4 |
| 491 | CLEO-PR | 8 | Lasers and sources | High Conversion Efficiency Integrated Soliton Microcombs | 10.1109/cleo-pr70283.2026.11765603 |
| 492 | CLEO | 8 | Passive components | A CO2Sensor Based on Packaged on-chip Microtoroid Cavity | 10.1364/cleo_at.2026.jw1.193 |
| 493 | Silicon Photonics Conference | 8 | Other | Thermally Stabilized Three-Axis Silicon Photonic Interferometric Fiber-Optic Gyroscope | 10.1109/siphotonics68911.2026.11520776 |
| 494 | CLEO | 8 | Other | Efficient second harmonic generation in InGaP-on-Insulator microring resonators | 10.1364/cleo_fs.2026.fth4b.1 |
| 495 | CLEO | 8 | Photodetectors | Monolithic room-temperature mid-infrared detector based on thin-film lithium niobate optomechanical resonator | 10.1364/cleo_si.2026.sth4c.6 |
| 496 | CLEO | 8 | Passive components | Experimental Demonstration of Generating a Longitudinally Rotating-Petal Optical Beam Using Two Integrated Circular Antenna Arrays | 10.1364/cleo_at.2026.jtu.57 |
| 497 | CLEO | 8 | Passive components | Nanophotonic nonlinear waveguides with programmable quasi-phase matching | 10.1364/cleo_si.2026.sm4e.6 |
| 498 | VLSI Symposia | 8 | Circuits for optical links | A $28 \mathrm{nm} 0.7$ pJ/Bit Optically-Programmable, Fully-Digital Sram-Based Receiver Array with on-Chip Skew Calibration for Energy-Efficient Wireless Data Transfer | 10.1109/vlsitechnologyandcir65830.2026.11577355 |
| 499 | CLEO | 8 | Circuits for optical links | Co-design of Low-Noise Optical Receivers for Quantum-limited Applications | 10.1364/cleo_at.2026.aw2d.1 |
| 500 | ECTC | 6 | Packaging | Proposal of a Novel Design Method for Inter-Channel Crosstalk in High-Density Optical Interconnects toward Massively Parallel Co-Packaged Optics | 10.1109/ectc51846.2026.00337 |

## Industry and invited talks for the talk-ingest route (not in the selection)

| Conference | Score | Title | Id |
|---|---|---|---|
| ECTC | 0 | Photonic Fabric™ Chiplets for Co-Packaged Optics in AI Data Centers | 10.1109/ectc51846.2026.00177 |
| OFC | 0 | 200G LPO: Design Challenges and Latest Test Data | 10.1364/ofc.2026.m2b.1 |
| OFC | 0 | Integrated Optical I/O Chiplets for Bandwidth Scaling in AI Infrastructure | 10.1364/ofc.2026.m4b.1 |
| OFC | 2 | Field Operation Data Analysis of Optical Interconnects in AI Computing Networks | 10.1364/ofc.2026.th3b.1 |
| OFC | 0 | 3D Hybrid Bonded EIC-PIC Integration and Packaging Technologies | 10.1364/ofc.2026.tu2d.2 |
