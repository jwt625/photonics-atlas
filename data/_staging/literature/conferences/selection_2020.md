# Conference selection 2020 (DevLog-043)

Written by `scripts/conf_prefilter.py select --year 2020 --top 500` from the scored batches (git-ignored `cache/literature/conf_scoring/2020/`). Rule: score 7+ eligible (8+ for records without an abstract, 6+ for core interconnect and packaging records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated conditions, stated numbers; floors of 45 packaging and 25 link-circuit papers measured with optics, up to the eligible supply; at most 30 % per topic; 4 per last author per topic below score 9. Papers already in the atlas are not candidates (counted below). Rerunning overwrites this file.

Selected 500 of 4659 scored records; lowest selected score 7.

| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |
|---|---|---|---|---|---|
| CLEO | 1836 | 170 | 216 | 176 | 6 |
| OFC | 660 | 116 | 149 | 126 | 3 |
| IPC | 332 | 50 | 57 | 54 | 4 |
| ACP | 523 | 34 | 51 | 40 | 0 |
| ECOC | 293 | 33 | 48 | 38 | 5 |
| Advanced Photonics Congress | 464 | 24 | 34 | 26 | 0 |
| CLEO-PR | 487 | 23 | 36 | 26 | 0 |
| ECTC | 20 | 4 | 4 | 4 | 0 |
| VLSI Symposia | 12 | 4 | 4 | 4 | 0 |
| IEDM | 18 | 2 | 4 | 3 | 1 |
| ISSCC | 14 | 3 | 3 | 3 | 0 |
| Total | 4659 | 463 | 606 | 500 | 19 |

| Topic | Eligible | Selected |
|---|---|---|
| Passive components | 129 | 121 |
| Lasers and sources | 159 | 119 |
| Modulators | 55 | 55 |
| Transceivers and links | 45 | 44 |
| Photodetectors | 42 | 42 |
| Other | 86 | 32 |
| Switches | 32 | 32 |
| Platforms and materials | 28 | 25 |
| Packaging | 17 | 17 |
| Circuits for optical links | 13 | 13 |

## Selected papers

| # | Conference | Score | Topic | Title | Id |
|---|---|---|---|---|---|
| 1 | ECOC | 10 | Transceivers and links | $2\times 800$ Gbps/wave Coherent Optical Module Using a Monolithic InP Transceiver PIC | 10.1109/ecoc48923.2020.9333354 |
| 2 | VLSI Symposia | 10 | Switches | A Monolithically Integrated Silicon Photonics 8×8 Switch in 90nm SOI CMOS | 10.1109/vlsicircuits18222.2020.9162996 |
| 3 | ECOC | 10 | Circuits for optical links | A 25G Burst-mode Receiver with −27.7-dBm Sensitivity and 150-ns Response-Time for 50G-EPON Systems | 10.1109/ecoc48923.2020.9333406 |
| 4 | IPC | 10 | Photodetectors | High-Speed Heterogeneous Quantum Dot Avalanche Photodiodes with Polarization Dependent Gain | 10.1109/ipc47351.2020.9252355 |
| 5 | Advanced Photonics Congress | 10 | Lasers and sources | Sampled-Grating Distributed Bragg Reflector Laser based on a Generic Photonic Integration Platform | 10.1364/iprsn.2020.jth2a.6 |
| 6 | CLEO | 10 | Passive components | Low-Power SiN Thermo-Optic Phase Modulator Operating in Red Visible Wavelength Range | 10.1364/cleo_at.2020.jth2b.7 |
| 7 | OFC | 10 | Passive components | Ultra-high Q Resonators and Sub-GHz Bandwidth Second Order Filters in an SOI Foundry Platform | 10.1364/ofc.2020.w1a.4 |
| 8 | ECOC | 10 | Lasers and sources | Laser Array Covering 155 nm Wide Spectral Band Achieved by Selective Area Growth on Silicon Wafer | 10.1109/ecoc48923.2020.9333230 |
| 9 | OFC | 9 | Switches | Integrated SiPh Flex-LIONS Module for All-to-All Optical Interconnects with Bandwidth Steering | 10.1364/ofc.2020.th3b.3 |
| 10 | OFC | 9 | Lasers and sources | Isolator-free > 67-GHz bandwidth DFB+R laser with suppressed chirp | 10.1364/ofc.2020.th4a.1 |
| 11 | OFC | 9 | Lasers and sources | Analysis of TDECQ Dependence on Skew and Extinction Ratio with 106-Gb/s PAM-4 modulation of Directly Modulated Submicron Ridge Localized Buried Heterostructure Lasers | 10.1364/ofc.2020.t3c.2 |
| 12 | OFC | 9 | Photodetectors | Broadband 145GHz Photodetector Module Targeting 200GBaud Applications | 10.1364/ofc.2020.m2a.1 |
| 13 | ECOC | 9 | Switches | Modularly and Hybrid Integrated SiPh/InP Wavelength Blocker Switch for Metro Networks | 10.1109/ecoc48923.2020.9333290 |
| 14 | OFC | 9 | Switches | Experimental Demonstration of PAM-4 Transmission through Microring Silicon Photonic Clos Switch Fabric | 10.1364/ofc.2020.m1h.3 |
| 15 | OFC | 9 | Circuits for optical links | 5.2dB Sensitivity Enhancement in 25Gbps APD-Based Optical Receiver Using Dynamic Biasing | 10.1364/ofc.2020.th3j.2 |
| 16 | OFC | 9 | Lasers and sources | Net 321.24-Gb/s IMDD Transmission Based on a >100-GHz Bandwidth Directly-Modulated Laser | 10.1364/ofc.2020.th4c.1 |
| 17 | ECTC | 9 | Packaging | Integrated optical single-mode waveguide structures in thin glass for flip-chip PIC assembly and fiber coupling | 10.1109/ectc32862.2020.00036 |
| 18 | OFC | 9 | Photodetectors | High Linearity and Uniform Characteristics of InP-based 8-CH Waveguide Avalanche Photodiode Array for 400 GbE | 10.1364/ofc.2020.th3c.2 |
| 19 | ACP | 9 | Modulators | Beyond 200G Single Sideband Transmission over 80km with a Silicon IQ Modulator | 10.1364/acpc.2020.m4d.3 |
| 20 | OFC | 9 | Photodetectors | 106 Gb/s Normal-Incidence Ge/Si Avalanche Photodiode with High Sensitivity | 10.1364/ofc.2020.m3d.2 |
| 21 | OFC | 9 | Transceivers and links | High Output Power and Compact LAN-WDM EADFB Laser TOSA for 4 × 100-Gbit/s/λ 40-km Fiber-AmplifierLess Transmission | 10.1364/ofc.2020.m1f.2 |
| 22 | ECOC | 9 | Modulators | Wide-temperature-range 100-Gbaud Operation of a Lumped-electrode-type EA-DFB for an 800-Gb/s Optical Transceiver | 10.1109/ecoc48923.2020.9333150 |
| 23 | ISSCC | 9 | Transceivers and links | 12.2 A 4-Channel 200Gb/s PAM-4 BiCMOS Transceiver with Silicon Photonics Front-Ends for Gigabit Ethernet Applications | 10.1109/isscc19947.2020.9062992 |
| 24 | ECOC | 9 | Packaging | Self-Aligned Polymeric Fiber Interface with 20/mm Port Density and 1.1 dB O-Band Loss | 10.1109/ecoc48923.2020.9333198 |
| 25 | ACP | 9 | Transceivers and links | 100 Gb/s PSM-4 Silicon Photonics Transceiver for Intra-Datacenter on a 200-mm Wafer | 10.1364/acpc.2020.s3d.3 |
| 26 | OFC | 9 | Transceivers and links | A Fully Integrated 25 Gb/s Si Ring Modulator Transmitter with a Temperature Controller | 10.1364/ofc.2020.t3h.7 |
| 27 | IPC | 9 | Transceivers and links | 160Gb/s optical link using Quantum-Dot comb laser source and SiGe APD | 10.1109/ipc47351.2020.9252392 |
| 28 | ISSCC | 9 | Circuits for optical links | 12.3 A 48GHz BW 225mW/ch Linear Driver IC with Stacked Current-Reuse Architecture in 65nm CMOS for Beyond-400Gb/s Coherent Optical Transmitters | 10.1109/isscc19947.2020.9063027 |
| 29 | ECOC | 9 | Transceivers and links | 50Gb/s Hybrid Integrated Si-Photonic Optical Link in 16nm FinFET | 10.1109/ecoc48923.2020.9333134 |
| 30 | ECOC | 9 | Packaging | A Cost Effective Hermetically Sealed 106 Gbit/s PAM4 EML TO-CAN For Beyond-5G Mobile Fronthaul | 10.1109/ecoc48923.2020.9333316 |
| 31 | VLSI Symposia | 9 | Modulators | O-Band GeSi Quantum-Confined Stark Effect Electro-Absorption Modulator Integrated in a 220nm Silicon Photonics Platform | 10.1109/vlsitechnology18217.2020.9265082 |
| 32 | ECOC | 9 | Circuits for optical links | Ultra-wideband Optical Receiver Using Electrical Spectrum Decomposition Technique | 10.1109/ecoc48923.2020.9333144 |
| 33 | ECOC | 9 | Lasers and sources | Heterogeneously Integrated Membrane DFB Laser and Si Mach-Zehnder Modulator on Si Photonics Platform | 10.1109/ecoc48923.2020.9333389 |
| 34 | ECOC | 9 | Transceivers and links | High Density Silicon Photonic Integrated Circuits and Photonic Engine for Optical Co-packaged Ethernet Switch | 10.1109/ecoc48923.2020.9333374 |
| 35 | VLSI Symposia | 9 | Transceivers and links | TeraPHY: An O-Band WDM Electro-Optic Platform for Low Power, Terabit/s Optical I/O | 10.1109/vlsitechnology18217.2020.9265012 |
| 36 | IPC | 9 | Packaging | 3D Integrated Laser Attach Technology on 300-mm Monolithic Silicon Photonics Platform | 10.1109/ipc47351.2020.9252280 |
| 37 | ECOC | 9 | Switches | Large-Scale and Fast Optical Circuit Switch for Coherent Detection Using Tunable Local Oscillators Formed with Wavelength Bank and Widely-Tunable Silicon Ring Filters | 10.1109/ecoc48923.2020.9333235 |
| 38 | Advanced Photonics Congress | 9 | Switches | Fast 2 × 2 Mach-Zehnder Switch for Optical Interconnect Applications | 10.1364/psc.2020.psth2f.5 |
| 39 | ECOC | 9 | Lasers and sources | Net 113-Gbps PAM-4 Transmission Using Membrane DML-on-Si with 0.34 pJ/bit at 50 °C | 10.1109/ecoc48923.2020.9333393 |
| 40 | ECOC | 9 | Transceivers and links | 56 GBaud O-Band Transmission using a Photonic BiCMOS Coherent Receiver | 10.1109/ecoc48923.2020.9333218 |
| 41 | ISSCC | 9 | Transceivers and links | 12.1 A 3D-Integrated Microring-Based 112Gb/s PAM-4 Silicon-Photonic Transmitter with Integrated Nonlinear Equalization and Thermal Control | 10.1109/isscc19947.2020.9063122 |
| 42 | IPC | 9 | Modulators | High-Speed, Multi-Level Operation of All-Silicon Segmented Modulator for Optical DAC Transmitter | 10.1109/ipc47351.2020.9252254 |
| 43 | OFC | 9 | Transceivers and links | Terabit Transmitters Using Heterogeneous III-V/Si Photonic Integrated Circuits | 10.1364/ofc.2020.w3f.1 |
| 44 | OFC | 9 | Lasers and sources | Optical Interconnects Using Single-Mode and Multi-Mode VCSEL and Multi-Mode Fiber | 10.1364/ofc.2020.m3d.1 |
| 45 | ECOC | 9 | Packaging | Demonstration of Optical Re-Distribution on Silicon Photonics Die Using Polymer Waveguide and Micro Mirrors | 10.1109/ecoc48923.2020.9333180 |
| 46 | ECOC | 9 | Modulators | 50-GHz-bandwidth Electro-absorption Modulator with Membrane InGaAsP Lateral p-i-n Diode on Si Platform | 10.1109/ecoc48923.2020.9333206 |
| 47 | ECOC | 9 | Modulators | High-speed silicon photonic modulator based on forward-biased PIN diodes and passive equalizers | 10.1109/ecoc48923.2020.9333260 |
| 48 | IEDM | 9 | Lasers and sources | Low Voltage, High Brightness CMOS LEDs | 10.1109/iedm13553.2020.9371911 |
| 49 | VLSI Symposia | 9 | Transceivers and links | High-Temperature Operation of Chip-Scale Silicon-Photonic Transceiver | 10.1109/vlsitechnology18217.2020.9265051 |
| 50 | CLEO | 9 | Passive components | Fabrication of waveguide-integrated suspended chalcogenide glass microdisk resonator | 10.1364/cleo_at.2020.jtu2b.11 |
| 51 | Advanced Photonics Congress | 9 | Platforms and materials | Direct 213 nm UV written Bragg gratings and waveguides in planar silica without hydrogen loading | 10.1364/iprsn.2020.iw2a.4 |
| 52 | CLEO | 9 | Passive components | High Q Microresonators Based on Epitaxial GaN Film | 10.1364/cleo_si.2020.sm4r.2 |
| 53 | OFC | 9 | Transceivers and links | Generation and Coherent Detection of 2-µm-band WDM-QPSK Signals by On-chip Spectral Translation | 10.1364/ofc.2020.m1i.4 |
| 54 | CLEO | 9 | Passive components | On-chip Q-factor greater than 1 billion | 10.1364/cleo_si.2020.sw3j.7 |
| 55 | CLEO | 9 | Platforms and materials | Demonstration of Low Loss β-Ga2O3 Optical Waveguides in the UV-NIR Spectra | 10.1364/cleo_at.2020.jth2f.26 |
| 56 | CLEO | 9 | Modulators | Hybrid Silicon and Lithium Niobate Mach-Zehnder Modulators with High Bandwidth Operating at C-band and O-band | 10.1364/cleo_si.2020.sth1f.4 |
| 57 | IPC | 9 | Lasers and sources | Electrically pumped CW Lasing of 1.5 µm QDash lasers grown on (001) Si | 10.1109/ipc47351.2020.9252311 |
| 58 | CLEO | 9 | Photodetectors | Very-Fast Timing Performance of InGaAs/InAlAs Single Photon Avalanche Diode with Dual Multiplication Layers | 10.1364/cleo_at.2020.af1i.8 |
| 59 | CLEO | 9 | Modulators | High-speed optical modulation based on Pockels effect in strained silicon waveguides | 10.1364/cleo_si.2020.sm2j.1 |
| 60 | OFC | 9 | Photodetectors | Packaged Graphene Photodetectors with 50 GHz RF bandwidth operating at 1550 nm and 2 µm wavelength | 10.1364/ofc.2020.m3z.8 |
| 61 | ACP | 9 | Lasers and sources | A 1766 nm Micro-Ring Laser with InGaAs/InGaAsP Quantum Wells for Potential Gas Sensing | 10.1364/acpc.2020.m4a.34 |
| 62 | CLEO | 9 | Platforms and materials | Ultra-Low Loss 698 nm and 450 nm Silicon Nitride Visible Wavelength Waveguides for Strontium Atomic Clock Applications | 10.1364/cleo_si.2020.sth1j.2 |
| 63 | IPC | 9 | Lasers and sources | Power-bandwidth-efficiency trade-offs of septuple VCSEL arrays | 10.1109/ipc47351.2020.9252476 |
| 64 | ACP | 9 | Passive components | Efficient Silicon Nitride Grating Coupler with Silicon Reflector at Near-Infrared Wavelengths | 10.1364/acpc.2020.m4a.166 |
| 65 | IPC | 9 | Passive components | Ultra-High-Efficiency Fiber-to-Chip Coupler Based on a Waveguide Array | 10.1109/ipc47351.2020.9252245 |
| 66 | ACP | 9 | Switches | Mech-Zehnder switch with low random phase errors | 10.1364/acpc.2020.s3i.6 |
| 67 | CLEO | 9 | Lasers and sources | Widely Tunable, Narrow Linewidth Quantum Dot Lasers Heterogeneously Integrated on Silicon | 10.1364/cleo_at.2020.jth4a.5 |
| 68 | OFC | 9 | Photodetectors | Ultra-Thin III-V Photodetectors Epitaxially Integrated on Si with Bandwidth Exceeding 25 GHz | 10.1364/ofc.2020.m3d.3 |
| 69 | ACP | 9 | Modulators | The first demonstration of high-speed LiNbO3 thin-film optical modulators operating at the wavelength of 2 μm | 10.1364/acpc.2020.m4d.7 |
| 70 | OFC | 9 | Passive components | Demonstration of 3±0.12 dB power splitting over 145 nm optical bandwidth in a 31-µm long 3-dB rapid adiabatic coupler | 10.1364/ofc.2020.th1a.2 |
| 71 | CLEO | 9 | Passive components | Liquid Crystal Based Active Phase Modulator for Silicon Nitride Photonics Circuits at Near-Infrared | 10.1364/cleo_si.2020.sf2o.5 |
| 72 | OFC | 9 | Platforms and materials | Heterogeneous Co-Integration of BTO/Si and III-V technology on a Silicon Photonics Platform | 10.1364/ofc.2020.t3b.3 |
| 73 | CLEO | 9 | Lasers and sources | 1.3 qm tunable quantum dot lasers | 10.1364/cleo_si.2020.sf2e.1 |
| 74 | CLEO | 9 | Modulators | LiNbO3 Photonic Crystal Optical Modulator | 10.1364/cleo_si.2020.stu4j.3 |
| 75 | CLEO | 9 | Platforms and materials | Low-loss Thin Film Lithium Niobate Bonded on Silicon Nitride Waveguides | 10.1364/cleo_si.2020.sth1f.1 |
| 76 | OFC | 9 | Photodetectors | Heterogeneous Photodiodes on Silicon Nitride Waveguides with 20 GHz Bandwidth | 10.1364/ofc.2020.w4g.1 |
| 77 | CLEO | 9 | Other | Kerr frequency comb generation in photonic integrated Ge-As-S chalcogenide microresonators | 10.1364/cleo_si.2020.sw4j.2 |
| 78 | CLEO | 9 | Modulators | 2D Material based Electro-Absorption Modulator in Si Photonics | 10.1364/cleo_at.2020.af2i.3 |
| 79 | IPC | 9 | Platforms and materials | Monolithic Plasmonic Transceiver Architecture | 10.1109/ipc47351.2020.9252328 |
| 80 | OFC | 9 | Lasers and sources | High power integrated laser for microwave photonics | 10.1364/ofc.2020.th2a.2 |
| 81 | ACP | 9 | Lasers and sources | 27W world-record continuous power at room temperature from a 190μm-wide 808nm semiconductor broad-area laser | 10.1364/acpc.2020.t2g.4 |
| 82 | CLEO | 9 | Lasers and sources | Optical Frequency Comb Generation in Silicon by Recursive Electro-Optic Modulation | 10.1364/cleo_si.2020.sf3o.5 |
| 83 | IPC | 9 | Lasers and sources | Surface-emitting Quantum Cascade Laser with Photonic Crystal at 4 μm | 10.1109/ipc47351.2020.9252551 |
| 84 | CLEO | 9 | Lasers and sources | High-power continuously tunable terahertz beat note generation based on a generic photonic integration platform | 10.1364/cleo_at.2020.aw4m.2 |
| 85 | IPC | 9 | Lasers and sources | High-power operation of beam-quality-improved InGaN lasers with lateral corrugated waveguides | 10.1109/ipc47351.2020.9252291 |
| 86 | IPC | 9 | Modulators | Vertical GeSn electro-absorption modulators grown on Silicon for the mid-infrared | 10.1109/ipc47351.2020.9252483 |
| 87 | ECOC | 9 | Photodetectors | 0.3pA Dark Current and 0.65A/W Responsivity 1020nm InGaAs/GaAs Nano-Ridge Waveguide Photodetector Monolithically Integrated on a 300-mm Si Wafer | 10.1109/ecoc48923.2020.9333310 |
| 88 | ACP | 9 | Modulators | 50 Gb/s Silicon Optical Modulators for Intra-Datacenter and On-Chip Optical Interconnect | 10.1364/acpc.2020.m4a.179 |
| 89 | IPC | 9 | Lasers and sources | AlGaN-based ultraviolet-B laser diode at 298 nm with threshold current density of 25 kA/cm2 | 10.1109/ipc47351.2020.9252390 |
| 90 | CLEO | 9 | Platforms and materials | Low-loss Photonic Crystal Platform by Foundry Processing | 10.1364/cleo_at.2020.jtu2d.28 |
| 91 | ECOC | 9 | Circuits for optical links | 60 GHz Resonant Photoreceiver with an Integrated SiGe HBT Amplifier for Analog Radio-over-Fiber Links | 10.1109/ecoc48923.2020.9333334 |
| 92 | Advanced Photonics Congress | 9 | Passive components | Ultra-Compact Waveguide Crossings using Cosine Tapers on a Monolithic Silicon Photonics Platform | 10.1364/iprsn.2020.ith3a.4 |
| 93 | IPC | 9 | Photodetectors | Foundry-Enabled Ge Photodiode Arrays on Si on Insulator (SOI) with On-Chip Biasing Circuit | 10.1109/ipc47351.2020.9252473 |
| 94 | IPC | 9 | Passive components | Low-loss, Low-crosstalk Silicon Nitirde Array Waveguide Grating using Multimode Waveguide at 850nm | 10.1109/ipc47351.2020.9252540 |
| 95 | OFC | 8 | Lasers and sources | In-Phase/Quadrature Modulation by Directly Reflectivity Modulated Laser | 10.1364/ofc.2020.m2b.2 |
| 96 | OFC | 8 | Circuits for optical links | 25.78-Gbit/s Burst-mode Receiver for 50G-EPON OLT | 10.1364/ofc.2020.m1f.5 |
| 97 | OFC | 8 | Switches | 5.7-dB Fiber-to-Fiber Loss 8 × 8 Silicon Photonics Switch with Port-Alternated Switch-and-Select Architecture | 10.1364/ofc.2020.th3b.6 |
| 98 | OFC | 8 | Photodetectors | 128 Gbps NRZ and 224 Gbps PAM-4 Signals Reception in Graphene Plasmonic PDM Receiver | 10.1364/ofc.2020.m1d.2 |
| 99 | OFC | 8 | Photodetectors | Large-optical-aperture Top-illuminated 50-Gbaud PIN-PD with High 3-dB Bandwidth at a Low Bias of 1.5 V | 10.1364/ofc.2020.m3d.4 |
| 100 | OFC | 8 | Modulators | Silicon Photonics for 100Gbaud | 10.1364/ofc.2020.t3h.4 |
| 101 | IPC | 8 | Transceivers and links | Low Cost Six-Channel CWDM Transceiver Module for All Optical Interconnection | 10.1109/ipc47351.2020.9252310 |
| 102 | IPC | 8 | Lasers and sources | Three-channel Multiplexed Communication over Mid L-band InAs/InP Quantum Dash Laser | 10.1109/ipc47351.2020.9252459 |
| 103 | OFC | 8 | Modulators | Low-Power Data Center Transponders Enabled by Micrometer-scale Plasmonic Modulators | 10.1364/ofc.2020.w1d.1 |
| 104 | Advanced Photonics Congress | 8 | Transceivers and links | 224 Gb/s Transmission over 10 km of SMF at 1550 nm Enabled by a SiN Optical Dispersion Compensator and Stokes Vector Direct Detect Receiver | 10.1364/sppcom.2020.spm4i.5 |
| 105 | OFC | 8 | Lasers and sources | InP/Silicon Hybrid External-Cavity Lasers (ECL) Using Photonic Wirebonds as Coupling Elements | 10.1364/ofc.2020.m4h.6 |
| 106 | CLEO | 8 | Passive components | Ultra-Broadband Silicon Photonic Interleaver for Massive Channel Count Frequency Combs | 10.1364/cleo_si.2020.sth1o.1 |
| 107 | OFC | 8 | Lasers and sources | Direct Modulation of a 54-GHz Distributed Bragg Reflector Laser with 100-GBaud PAM-4 and 80-GBaud PAM-8 | 10.1364/ofc.2020.th3c.1 |
| 108 | OFC | 8 | Circuits for optical links | A 0.57-mW/Gbps, 2ch x 53-Gbps Low-Power PAM4 Transmitter Front-End Flip-Chip-Bonded 1.3-μm LD-Array-on-Si | 10.1364/ofc.2020.w3g.4 |
| 109 | OFC | 8 | Transceivers and links | Polarization-diverse silicon photonics WDM receiver with a reduced number of OADMs and balanced group delays | 10.1364/ofc.2020.m4h.2 |
| 110 | IPC | 8 | Packaging | Multiple I/O photonic chip to fiber array packaging using fusion splicing in a single shot | 10.1109/ipc47351.2020.9252227 |
| 111 | OFC | 8 | Modulators | SOH Mach-Zehnder Modulators for 100 GBd PAM4 Signaling With Sub-1 dB Phase-Shifter Loss | 10.1364/ofc.2020.th3c.3 |
| 112 | ECTC | 8 | Transceivers and links | Design of 4-Channel 25 Gbaud/s PAM-4 Optical Transmitter Module for Short Reach Applications | 10.1109/ectc32862.2020.00354 |
| 113 | OFC | 8 | Lasers and sources | High Efficiency, High Gain and High Saturation Output Power Quantum Dot SOAs Grown on Si and applications | 10.1364/ofc.2020.t4h.3 |
| 114 | OFC | 8 | Lasers and sources | 10-nm-wide Tunable In-series Laser Array with High single-mode Stability | 10.1364/ofc.2020.th2a.15 |
| 115 | ECOC | 8 | Modulators | 200 Gbit/s Optical PAM4 Modulation Based on Silicon Microring Modulator | 10.1109/ecoc48923.2020.9333187 |
| 116 | OFC | 8 | Modulators | High-Speed Plasmonic Modulator for Simultaneous C- and O-Band Modulation with Simplified Fabrication | 10.1364/ofc.2020.m1d.3 |
| 117 | OFC | 8 | Transceivers and links | 1.6Tbps Coherent 2-Channel Transceiver Using a Monolithic Tx/Rx InP PIC and Single SiGe ASIC | 10.1364/ofc.2020.m3a.2 |
| 118 | OFC | 8 | Switches | O-Band Strictly Non-Blocking 8 × 8 Silicon-Photonics Switch | 10.1364/ofc.2020.th3b.4 |
| 119 | CLEO | 8 | Modulators | Low fiber-to-fiber loss, large bandwidth and low drive voltage lithium niobate on insulator modulators | 10.1364/cleo_at.2020.jth2b.10 |
| 120 | ECTC | 8 | Packaging | Electro-optical co-integration of chip-components in optical transceivers for optical inter-chip communication | 10.1109/ectc32862.2020.00035 |
| 121 | OFC | 8 | Transceivers and links | Real-Time Demonstration of Silicon-Photonics-Based QSFP-DD 400GBASE-DR4 Transceivers for Datacenter Applications | 10.1364/ofc.2020.t3h.5 |
| 122 | OFC | 8 | Circuits for optical links | Beyond 100-Gb/s Direct-detection Transmission using an Optical Receiver Co-integrated with a 28-nm CMOS Gain-tunable Fully-differential TIA | 10.1364/ofc.2020.th3j.4 |
| 123 | CLEO | 8 | Modulators | GFDM Data Encoded Si Waveguide Mach-Zehnder Modulator Beyond 150 Gbit/s | 10.1364/cleo_si.2020.sth3o.4 |
| 124 | ECTC | 8 | Transceivers and links | Design of Optical Transmitter Module for O-band Silicon Photonic Engine | 10.1109/ectc32862.2020.00344 |
| 125 | OFC | 8 | Photodetectors | A 112 Gb/s all-silicon micro-ring photodetector for datacom applications | 10.1364/ofc.2020.th4a.2 |
| 126 | OFC | 8 | Lasers and sources | Grating Coupled Laser (GCL) for Si Photonics | 10.1364/ofc.2020.m4h.5 |
| 127 | OFC | 8 | Transceivers and links | 168Gbps PAM-4 Multimode Fiber Transmission through 50m using 28GHz 850nm Multimode VCSELs | 10.1364/ofc.2020.w1d.3 |
| 128 | IPC | 8 | Switches | Scalable SOA-Based Lossless Photonic Switch in InP Platform | 10.1109/ipc47351.2020.9252395 |
| 129 | OFC | 8 | Lasers and sources | Timing Jitter from Optical Phase Noise in Quantum Dot Coherent Comb Laser at C-Band | 10.1364/ofc.2020.th2a.13 |
| 130 | OFC | 8 | Transceivers and links | A Hybrid-Integrated 400G TROSA Module Using Chip-to-Chip Optical Butt-Coupling | 10.1364/ofc.2020.m1f.3 |
| 131 | OFC | 8 | Lasers and sources | High performance BH InAs/InP QD and InGaAsP/InP QW mode-locked lasers as comb and pulse sources | 10.1364/ofc.2020.t3c.4 |
| 132 | OFC | 8 | Transceivers and links | Silicon Photonics Coherent Optical Subassembly with EO and OE Bandwidths of Over 50 GHz | 10.1364/ofc.2020.th4a.4 |
| 133 | OFC | 8 | Lasers and sources | High Power External Pluggable Laser Bank with Simultaneous Single Mode Optical & Electrical Connection | 10.1364/ofc.2020.th2a.4 |
| 134 | OFC | 8 | Passive components | Ultra-low loss and fabrication tolerant silicon nitride (Si3N4) (de-)muxes for 1-μm CWDM optical interconnects | 10.1364/ofc.2020.m3f.6 |
| 135 | OFC | 8 | Modulators | Scalable Arrays of 107 Gbit/s Surface-Normal Electroabsorption Modulators | 10.1364/ofc.2020.m3d.6 |
| 136 | OFC | 8 | Transceivers and links | 1.6Tbps Silicon Photonics Integrated Circuit for Co-Packaged Optical-IO Switch Applications | 10.1364/ofc.2020.t3h.1 |
| 137 | OFC | 8 | Lasers and sources | Kerr Soliton Microcomb Pumped by an Integrated SBS Laser for Ultra-Low Linewidth WDM Sources | 10.1364/ofc.2020.t4g.6 |
| 138 | OFC | 8 | Packaging | 2-dimentional fiber array with reflow compatibility for high-density optical interconnection | 10.1364/ofc.2020.w2a.3 |
| 139 | CLEO | 8 | Lasers and sources | 45 GHz VCSEL with Multiple Transverse-Coupled-Cavities | 10.1364/cleo_at.2020.jth2d.5 |
| 140 | CLEO | 8 | Lasers and sources | High temperature operation of quantum dot semiconductor optical amplifier for uncooled 80 Gbps data transmission | 10.1364/cleo_at.2020.aw3m.2 |
| 141 | OFC | 8 | Packaging | High Durability Molded Lens Connector for SMFs | 10.1364/ofc.2020.th3i.3 |
| 142 | IPC | 8 | Modulators | Ultra High Speed Silicon and Polymer Hybrid Modulator 100 Gbaud Transmission | 10.1109/ipc47351.2020.9252333 |
| 143 | CLEO | 8 | Lasers and sources | Generation of Kerr frequency comb aligned with ITU-T DWDM grid for telecom applications | 10.1364/cleo_at.2020.jtu2c.7 |
| 144 | OFC | 8 | Photodetectors | Uni-Traveling Carrier Photodiodes with Type-II GaAs0.5Sb0.5/In0.53Ga0.47As Hybrid Absorbers Integrated with Substrate Lens in 400 Gbit/sec DR-4 System | 10.1364/ofc.2020.w4g.5 |
| 145 | OFC | 8 | Transceivers and links | 4×56-GBaud PAM-4 SDM Transmission Over 5.9-km 125-μm-Cladding MCF Using III-V-on-Si DMLs | 10.1364/ofc.2020.w1d.4 |
| 146 | OFC | 8 | Lasers and sources | Bandwidth Enhancement of Directly Modulated Lasers Butt-coupled with Silica-Based AWG by External Optical Feedback Effect | 10.1364/ofc.2020.m2a.7 |
| 147 | OFC | 8 | Packaging | Vertical Optical Fiber Assembly on Silicon Photonic Chips Using 3D-Curved Silicon Waveguide Couplers | 10.1364/ofc.2020.w1a.3 |
| 148 | OFC | 8 | Modulators | 120 Gb s-1 Hybrid Silicon and Lithium Niobate Modulators with On-Chip Termination Resistor | 10.1364/ofc.2020.m2b.7 |
| 149 | IPC | 8 | Transceivers and links | Silicon photonic-based transceivers and subsystems for on-board and inter-DC interconnects | 10.1109/ipc47351.2020.9252536 |
| 150 | ACP | 8 | Transceivers and links | Single-lane 200-Gbps PAM-4 transmission for Datacenter Intra-Connections employing 850-nm VCSEL | 10.1364/acpc.2020.s3h.2 |
| 151 | ECOC | 8 | Modulators | 100 Gbit/s NRZ Data Modulation in Plasmonic Racetrack Modulators on the Silicon Photonic Platform | 10.1109/ecoc48923.2020.9333272 |
| 152 | OFC | 8 | Modulators | High-Speed and 16 λ-WDM Operation of Ge/Si Electro-Absorption Modulator for C-band Spectral Regime | 10.1364/ofc.2020.th3c.4 |
| 153 | OFC | 8 | Modulators | High-Speed-Operation of Compact All-Silicon Segmented Mach-Zehnder Modulator Integrated with Passive RC Equalizer for Optical DAC Transmitter | 10.1364/ofc.2020.m2b.8 |
| 154 | OFC | 8 | Switches | High-Performance Microring-Assisted Space-and-Wavelength Selective Switch | 10.1364/ofc.2020.th2a.7 |
| 155 | CLEO | 8 | Lasers and sources | Multimode VCSEL Enables Multi-Data-Format Encoding up to 124 Gbit/s | 10.1364/cleo_si.2020.stu4m.5 |
| 156 | OFC | 8 | Transceivers and links | 300 Gb/s Net-Rate Intra-Datacenter Interconnects with a Silicon Integrated Optical Frequency Comb Modulator | 10.1364/ofc.2020.w2a.1 |
| 157 | OFC | 8 | Photodetectors | Highly Sensitive 56 Gbps NRZ O-band BiCMOS-Silicon Photonics Receiver using a Ge/Si Avalanche Photodiode | 10.1364/ofc.2020.w4g.7 |
| 158 | OFC | 8 | Switches | Fast Switching of 84 μs for Silica-based PLC Switch | 10.1364/ofc.2020.th3b.5 |
| 159 | CLEO | 8 | Packaging | 3D Vertical Coupler Array for 4-Way Multi-Core Fiber-To- Chip Coupling by Two-Photon Lithography | 10.1364/cleo_si.2020.sm2o.4 |
| 160 | ECOC | 8 | Circuits for optical links | 100 GSa/s BiCMOS Analog Multiplexer Based 100 GBd PAM Transmission over 20 km Single-Mode Fiber in the C-Band | 10.1109/ecoc48923.2020.9333158 |
| 161 | OFC | 8 | Lasers and sources | A passively mode-locked quantum dot laser with 10.8 Tbit/s transmission over 100-km SSMF | 10.1364/ofc.2020.w2a.2 |
| 162 | OFC | 8 | Switches | An 8×8 silicon photonic switch module with nanosecond-scale reconfigurability | 10.1364/ofc.2020.th4a.6 |
| 163 | OFC | 8 | Transceivers and links | 400Gbps Fully Integrated DR4 Silicon Photonics Transmitter for Data Center Applications | 10.1364/ofc.2020.t3h.6 |
| 164 | Advanced Photonics Congress | 8 | Switches | Improved Power Budget in an 8 × 8 Lossless SOA-based Photonic Switch in InP Platform | 10.1364/psc.2020.psth2f.4 |
| 165 | OFC | 8 | Transceivers and links | 400G Silicon Photonics Integrated Circuit Transceiver Chipsets for CPO, OBO, and Pluggable Modules | 10.1364/ofc.2020.t3h.2 |
| 166 | OFC | 8 | Photodetectors | Zero-Bias High-Speed Evanescently Coupled Waveguide Type-II UTC Photodiode | 10.1364/ofc.2020.w4g.6 |
| 167 | OFC | 8 | Circuits for optical links | Real-Time 28 Gb/s NRZ over 80 km SSMF in C-band using Analog Electronic Precompensation | 10.1364/ofc.2020.th3j.5 |
| 168 | CLEO | 8 | Transceivers and links | Demonstration of 160 Gb/s On-chip Mode-division Multiplexing Transmission | 10.1364/cleo_si.2020.sth1l.7 |
| 169 | OFC | 8 | Transceivers and links | A 400 Gb/s O-band WDM (8×50 Gb/s) Silicon Photonic Ring Modulator-based Transceiver | 10.1364/ofc.2020.m4h.3 |
| 170 | IPC | 8 | Packaging | Polarization-Diversity Evanescent Coupler on Silicon with Integrated Polarization Splitter | 10.1109/ipc47351.2020.9252558 |
| 171 | OFC | 8 | Switches | 24 1×12 Wavelength-Selective Switches Using a 312-port 3D Waveguide and a Single 4k LCoS | 10.1364/ofc.2020.m3f.2 |
| 172 | OFC | 8 | Transceivers and links | 4×112 Gbps/fiber CWDM VCSEL Arrays for Co-Packaged Interconnects | 10.1364/ofc.2020.m2a.4 |
| 173 | OFC | 8 | Lasers and sources | Uncooled Operation of 53-Gbaud PAM4 EA-DFB Lasers in the Wavelength Range of 1510-1570 nm for 800-GbE Applications | 10.1364/ofc.2020.m2b.3 |
| 174 | IPC | 8 | Transceivers and links | 800 Gb/s Silicon Photonic Transmitter for CoPackaged Optics | 10.1109/ipc47351.2020.9252336 |
| 175 | IPC | 8 | Switches | Low Loss 8 × 8 Silicon Photonic Banyan Switch | 10.1109/ipc47351.2020.9252474 |
| 176 | ECOC | 8 | Switches | S-, C- and L-Band Photonic Integrated Wavelength Selective Switch | 10.1109/ecoc48923.2020.9333314 |
| 177 | IPC | 8 | Transceivers and links | 280 Gb/s Dual-Polarization Transmitter using Ge-on-Si EAMs for Short-Reach Interconnects | 10.1109/ipc47351.2020.9252460 |
| 178 | CLEO | 8 | Lasers and sources | Single Dark-Pulse Kerr Comb Supporting 1.84 Pbit/s Transmission over 37-Core Fiber | 10.1364/cleo_at.2020.jth4a.7 |
| 179 | OFC | 8 | Switches | Scalable and Fast Optical Circuit Switch Created with Silicon-Photonic Tunable-Filter-based Local Oscillator Bank and Colorless Coherent Detection | 10.1364/ofc.2020.w2a.36 |
| 180 | OFC | 8 | Transceivers and links | Automated Thermal Drift Compensation in WDM-based Silicon Photonic Multi-Socket Interconnect Systems | 10.1364/ofc.2020.w3g.2 |
| 181 | OFC | 8 | Modulators | Net 212.5 Gbit/s Transmission in O-band With a SiP MZM, One Driver and Linear Equalization | 10.1364/ofc.2020.th4a.3 |
| 182 | Advanced Photonics Congress | 8 | Transceivers and links | InP-based Transceivers for Generation and Transmission of 800 Gbit/s Signals | 10.1364/sppcom.2020.spm3i.6 |
| 183 | OFC | 8 | Switches | Polarization-Diversity Microring-Based Optical Switch Fabric in a Switch-and-Select Architecture | 10.1364/ofc.2020.th3b.2 |
| 184 | ECOC | 8 | Photodetectors | Multi Format High Speed linear Preamplified Receiver Operating at 100 Gbit/s NRZ-OOK | 10.1109/ecoc48923.2020.9333319 |
| 185 | OFC | 8 | Transceivers and links | PAM-X™: A 25Gb/s-PAM4 Optical Transceiver Chipset for 5G Optical Front-Haul | 10.1364/ofc.2020.m1f.6 |
| 186 | CLEO-PR | 9 | Passive components | Integrated Ge-Sb-S chalcogenide microresonator on chip for nonlinear photonics | 10.1364/cleopr.2020.c3c_1 |
| 187 | ACP | 9 | Lasers and sources | Sodium-based plasmonic nanolaser with a record-low threshold at near-infrared | 10.1364/acpc.2020.s3i.8 |
| 188 | CLEO-PR | 9 | Other | Mid-Infrared Supercontinuum Generation in Germanium-on-Silicon Waveguides | 10.1364/cleopr.2020.pdp_3 |
| 189 | CLEO | 9 | Other | Efficient second harmonic generation in a Si3 N4 microring | 10.1364/cleo_si.2020.sth1j.6 |
| 190 | CLEO | 9 | Lasers and sources | Laser Self-Injection Locked Frequency Combs in a Normal GVD Integrated Microresonator | 10.1364/cleo_si.2020.sth1o.3 |
| 191 | CLEO | 9 | Platforms and materials | Record-High Continuous-Wave Nonlinear Performance of Amorphous Silicon Waveguides | 10.1364/cleo_si.2020.sw3n.5 |
| 192 | CLEO | 9 | Lasers and sources | Efficient DFG via Large Effective x2 in Monolithic Diode Lasers | 10.1364/cleo_si.2020.sf3r.1 |
| 193 | CLEO | 9 | Platforms and materials | Supercontinuum Generation in Dispersion Engineered 4H-SiC-on-insulator Waveguides at Telecom Wavelengths | 10.1364/cleo_si.2020.sm4r.7 |
| 194 | IPC | 9 | Lasers and sources | Passively mode-locked Bragg lasers with ~ 200 fs near transform-limited pulses at 64 GHz | 10.1109/ipc47351.2020.9252260 |
| 195 | ACP | 9 | Passive components | Chaos-assisted two-octave-spanning microcombs | 10.1364/acpc.2020.s3f.3 |
| 196 | CLEO | 9 | Lasers and sources | High-resolution dual-comb gas-phase spectroscopy with a mode-locked laser on a photonic chip | 10.1364/cleo_at.2020.jth4a.8 |
| 197 | Advanced Photonics Congress | 9 | Passive components | Ultrabroadband Nonlinear Optics in Nanophotonic Lithium Niobate Waveguides | 10.1364/np.2020.npm4d.3 |
| 198 | Advanced Photonics Congress | 9 | Platforms and materials | Experimental Mid-Infrared Supercontinuum Generation in a Germanium on Silicon Waveguide | 10.1364/iprsn.2020.jtu3a.3 |
| 199 | IPC | 9 | Platforms and materials | Broadband supercontinuum generation on an industrial platform | 10.1109/ipc47351.2020.9252485 |
| 200 | IPC | 8 | Photodetectors | Optical Generation of Pulsed Microwave Signals with High-Power Photodiodes | 10.1109/ipc47351.2020.9252350 |
| 201 | OFC | 8 | Transceivers and links | Maximizing Throughput via Vertical Optimization of the Coherent MODEM | 10.1364/ofc.2020.th3e.3 |
| 202 | CLEO | 8 | Photodetectors | Fractal superconducting nanowire avalanche photodetector with 60% system efficiency and 1.05 polarization sensitivity | 10.1364/cleo_si.2020.sm3r.1 |
| 203 | OFC | 8 | Other | Wideband Inline-amplified WDM Transmission Using PPLN-based OPA with Over-10-THz Bandwidth | 10.1364/ofc.2020.th4c.7 |
| 204 | OFC | 8 | Lasers and sources | 50-GHz Gain Switching and Period Doubling Using an Optical Injection Locked Cavity-enhanced DFB Laser | 10.1364/ofc.2020.t3c.1 |
| 205 | OFC | 8 | Lasers and sources | 850 nm single-mode surface-emitting DFB lasers with surface grating and large-area oxidized-aperture | 10.1364/ofc.2020.t3c.6 |
| 206 | CLEO | 8 | Lasers and sources | Slaving a Highly Multi-Mode Laser to an On-Chip Single Mode Microresonator | 10.1364/cleo_si.2020.stu3o.4 |
| 207 | CLEO | 8 | Lasers and sources | Easily Manufacturable GaAs/AlGaAs DFB Lasers with Shallow Surface Gratings and Oxide Aperture | 10.1364/cleo_si.2020.stu3m.7 |
| 208 | ACP | 8 | Lasers and sources | Demonstration of Corrugation Pitch Modulated (CPM) DFB Lasers Based on Surface Grating and Oxide Aperture | 10.1364/acpc.2020.m4a.180 |
| 209 | CLEO | 8 | Modulators | Integrated Graphene Electro-Optic Modulator on Si3N4 with Increasing Bandwidth at Cryogenic Temperatures | 10.1364/cleo_si.2020.stu4o.3 |
| 210 | CLEO | 8 | Passive components | Bandwidth- and wavelength-tunable optical filter based on cascaded waveguide gratings on silicon-on-insulator | 10.1364/cleo_at.2020.jth2f.32 |
| 211 | OFC | 8 | Passive components | Ultra-Compact Silicon TM-pass Polarizer with a Photonic Crystal Nanobeam Structure | 10.1364/ofc.2020.w2a.8 |
| 212 | CLEO-PR | 8 | Platforms and materials | High-resolution polymer waveguide devices fabricated using three-dimensional multiphoton lithography | 10.1364/cleopr.2020.c5c_2 |
| 213 | IPC | 8 | Lasers and sources | 1.55 μm Quantum Dash CW Lasers on Planar (001) Si | 10.1109/ipc47351.2020.9252290 |
| 214 | OFC | 8 | Modulators | Analysis and Demonstration of Ultra-Broadband Mach-Zehnder Hybrid Polymer/Sol-Gel Waveguide Modulators | 10.1364/ofc.2020.m3a.5 |
| 215 | ACP | 8 | Passive components | Waveguide Integrated Magneto-Optical Isolators on Silicon Nitride Platforms | 10.1364/acpc.2020.s3d.1 |
| 216 | CLEO-PR | 8 | Passive components | Tunable microwave photonic filter based on ultra-high-Q silicon racetrack-resonator with a large free-spectral range | 10.1364/cleopr.2020.c10h_2 |
| 217 | CLEO | 8 | Lasers and sources | Narrow Linewidth Distributed Feedback Diode Lasers for Cooling in Cold Atom Systems | 10.1364/cleo_at.2020.af3i.5 |
| 218 | CLEO | 8 | Passive components | High-Q Ge-As-S Microring Resonators based on improved fabrication process for optical parametric amplifier | 10.1364/cleo_at.2020.jtu2b.22 |
| 219 | CLEO | 8 | Passive components | Overcoming the Trade-Off Between Loss and Dispersion in Microresonators | 10.1364/cleo_si.2020.sth1j.1 |
| 220 | ACP | 8 | Passive components | High-Q chalcogenide Ge28Sb12Se60 photonic crystal nanobeam cavities | 10.1364/acpc.2020.m4a.160 |
| 221 | IPC | 8 | Passive components | A broadband polarization splitter directional coupler based on tilted subwavelengh grating metamaterials | 10.1109/ipc47351.2020.9252323 |
| 222 | CLEO | 8 | Passive components | High-Q Dispersion-Engineered Si3N4 Microresonators Based on a Subtractive Processing Technique | 10.1364/cleo_at.2020.jth2f.24 |
| 223 | ECOC | 8 | Passive components | Scalable Metasurface Building Blocks for Arbitrary On-chip High-order Mode Manipulation | 10.1109/ecoc48923.2020.9333193 |
| 224 | CLEO | 8 | Lasers and sources | High-brightness wavelength stabilized diode lasers for sensor systems and non-linear frequency conversion | 10.1364/cleo_at.2020.af3i.1 |
| 225 | CLEO | 8 | Passive components | A Nitride Ring Isolator | 10.1364/cleo_si.2020.stu4o.2 |
| 226 | OFC | 8 | Passive components | Multilayer Silicon Nitride-based Coupler Integrated into a Silicon Photonics Platform with <1 dB Coupling Loss to a Standard SMF over O, S, C and L optical bands | 10.1364/ofc.2020.th2a.10 |
| 227 | CLEO-PR | 8 | Modulators | Acousto-optic Interactions in Silicon Photonics | 10.1364/cleopr.2020.c8d_4 |
| 228 | IPC | 8 | Passive components | Silicon micro-ring resonators with dual-metamaterial waveguides | 10.1109/ipc47351.2020.9252423 |
| 229 | CLEO | 8 | Platforms and materials | Low-loss D-shape Silicon Nitride Waveguides Using a Dielectric Lift-off Fabrication Process | 10.1364/cleo_si.2020.sth1j.3 |
| 230 | CLEO | 8 | Passive components | Non-volatile Integrated Photonics enabled by Broadband Transparent Phase Change Material | 10.1364/cleo_at.2020.jth2b.3 |
| 231 | CLEO | 8 | Lasers and sources | Hybrid mode-locked 20 GHz colliding pulse Si/III-V laser with 890 fs pulsewidth | 10.1364/cleo_si.2020.sth3e.4 |
| 232 | CLEO | 8 | Passive components | Tunable Matched-Pair High-Order Vernier Multi-Ring Filters with >100 nm FSR | 10.1364/cleo_si.2020.sm3j.3 |
| 233 | CLEO | 8 | Photodetectors | High Gain-Bandwidth Waveguide Coupled Silicon Germanium Avalanche Photodiode | 10.1364/cleo_si.2020.sth4o.3 |
| 234 | OFC | 8 | Lasers and sources | Compact Tunable DBR/Ring Laser Module Integrated with Extremely-high- Δ PLC Wavelength Locker | 10.1364/ofc.2020.m2a.6 |
| 235 | CLEO | 8 | Passive components | Compact micro-ring resonator using low-loss silicon waveguide bends | 10.1364/cleo_at.2020.jth2f.37 |
| 236 | CLEO | 8 | Passive components | Nanobenders: efficient piezoelectric actuators for widely tunable nanophotonics at CMOS-level voltages | 10.1364/cleo_si.2020.stu4j.1 |
| 237 | CLEO | 8 | Passive components | Efficient, narrow profile waveguide crossings based on rapid adiabatic coupling | 10.1364/cleo_si.2020.sm4j.4 |
| 238 | CLEO | 8 | Modulators | Broadband, Waveguide-integrated Mid-Infrared Black Phosphorus Modulator with High Modulation Depth | 10.1364/cleo_si.2020.sth4l.2 |
| 239 | Advanced Photonics Congress | 8 | Passive components | Heterogeneous Integration of Diamond Disk Resonators with Gallium Nitride Photonics | 10.1364/iprsn.2020.itu2a.5 |
| 240 | ECOC | 8 | Lasers and sources | Monolithic $2\mu\mathrm{m}$ GaSb-based passively mode-locked laser | 10.1109/ecoc48923.2020.9333333 |
| 241 | ACP | 8 | Passive components | Low Loss, High Extinction Ratio Plasmonic Spot Size Converter | 10.1364/acpc.2020.m4a.31 |
| 242 | CLEO | 8 | Other | Optical Data Stream Wavelength Conversion by a Dual-Active-Cavity Silicon Microring Wavelength Converter | 10.1364/cleo_si.2020.sth4j.6 |
| 243 | IPC | 8 | Lasers and sources | Efficient Coupling of an Optical Antenna-LED to a Single-Mode Waveguide | 10.1109/ipc47351.2020.9252248 |
| 244 | CLEO | 8 | Lasers and sources | High-Brightness and High-Speed Coherent VCSEL Array | 10.1364/cleo_at.2020.ath1k.4 |
| 245 | CLEO | 8 | Passive components | High Extinction Pump Rejection Bragg Filters for Silicon Quantum Photonic Devices | 10.1364/cleo_at.2020.ath1i.2 |
| 246 | CLEO | 8 | Photodetectors | Graphene-silicon nitride photodetector with bound state in the continuum | 10.1364/cleo_si.2020.stu4o.4 |
| 247 | CLEO | 8 | Lasers and sources | Erbium-Doped Tellurium-Oxide-Coated Silicon Nitride Waveguide Amplifiers | 10.1364/cleo_si.2020.sw3f.2 |
| 248 | ACP | 8 | Modulators | Optical single-sideband modulation based on a silicon dual-parallel Mach-Zehnder modulator | 10.1364/acpc.2020.m3d.3 |
| 249 | OFC | 8 | Modulators | Mach-Zehnder Modulator using Membrane InGaAsP Phase Shifters and SOAs inside Interferometer Arms on Si Photonics Platform | 10.1364/ofc.2020.m2b.5 |
| 250 | CLEO | 8 | Photodetectors | High-Speed Low-Voltage Waveguide-Integrated Ge-on-Si Avalanche Photodiodes | 10.1364/cleo_si.2020.sth3o.2 |
| 251 | CLEO | 8 | Lasers and sources | Robust Hybrid III-V/Si3N4 Laser with kHz-Linewidth and GHz-Pulling Range | 10.1364/cleo_si.2020.stu3m.4 |
| 252 | CLEO | 8 | Passive components | High-Q suspended optical resonators in 3C-SiC obtained by thermal annealing | 10.1364/cleo_si.2020.stu3p.3 |
| 253 | CLEO | 8 | Passive components | An Isotropic Lithium Niobate Microring Resonator with a 1.38-nm Wide Continuous Tuning Range using 80 V | 10.1364/cleo_at.2020.jth2f.27 |
| 254 | CLEO | 8 | Photodetectors | High-Speed InGaAs/InAlGaAs Waveguide Photodiodes Grown on Silicon by Heteroepitaxy | 10.1364/cleo_si.2020.sm3r.3 |
| 255 | CLEO | 8 | Lasers and sources | Demonstration of 1300 nm Directly Modulated DBR Lasers Based on V-shaped High-Order Slotted Surface-Grating | 10.1364/cleo_at.2020.jth2d.11 |
| 256 | CLEO | 8 | Passive components | Electro-optic frequency shifting using coupled lithium-niobate microring resonators | 10.1364/cleo_si.2020.stu4j.4 |
| 257 | OFC | 8 | Lasers and sources | Micro-transfer-printed III-V-on-silicon distributed feedback lasers | 10.1364/ofc.2020.t3c.7 |
| 258 | OFC | 8 | Modulators | 50 Gbit/s silicon modulator operated at 1950 nm | 10.1364/ofc.2020.m1d.4 |
| 259 | OFC | 8 | Passive components | Ultra-Compact and Broadband Silicon Two-Mode Multiplexer based on Asymmetric Shallow Etching on a Multi-Mode Interferometer | 10.1364/ofc.2020.w4c.2 |
| 260 | IPC | 8 | Passive components | A tunable optical notch filter on SOI platform | 10.1109/ipc47351.2020.9252300 |
| 261 | CLEO | 8 | Lasers and sources | Low-repetition-rate Integrated Electro-optic Frequency Comb Sources | 10.1364/cleo_si.2020.sth1o.2 |
| 262 | CLEO | 8 | Modulators | High-Speed Broadband Plasmonic-Silicon Modulator Integrated with Epsilon-near-zero Conductive Oxide | 10.1364/cleo_si.2020.sth3o.5 |
| 263 | CLEO-PR | 8 | Passive components | Ultra-Broadband Compact Polarization Beam Splitter Based on Asymmetric Etched Directional Coupler | 10.1364/cleopr.2020.c12h_1 |
| 264 | OFC | 8 | Photodetectors | 64Gbps PAM4 Modulation for a Low Energy Si-Ge Waveguide APD with Distributed Bragg Reflectors | 10.1364/ofc.2020.w4g.8 |
| 265 | CLEO | 8 | Passive components | Large thermal tuning of polymer-embedded silicon nitride nanobeam cavity | 10.1364/cleo_qels.2020.fm2r.7 |
| 266 | CLEO | 8 | Platforms and materials | Hybrid Si3N4-LiNbO3 integrated platform for electro-optic conversion | 10.1364/cleo_si.2020.sth1f.3 |
| 267 | CLEO-PR | 8 | Passive components | Fabrication of High-Q Photonic Crystal Cavities with a Bosch Etch Process | 10.1364/cleopr.2020.c7e_2 |
| 268 | CLEO | 8 | Passive components | Low-power thermo-optic silicon modulator geometrically optimized for photonic integrated circuits | 10.1364/cleo_si.2020.sth4o.8 |
| 269 | CLEO | 8 | Lasers and sources | Athermal Operation of Multi-Section Surface Grating Lasers for Applications including Burst-Mode for TWDM-PONs | 10.1364/cleo_si.2020.stu4m.1 |
| 270 | CLEO | 8 | Photodetectors | Strain-Engineered MoTe2 Photodetector in Silicon Photonics at 1550 nm | 10.1364/cleo_si.2020.sm3r.6 |
| 271 | CLEO | 8 | Lasers and sources | Ultra-Narrow Linewidth Chip-Scale Heterogeneously Integrated Silicon/III-V Tunable Laser Pumped Si/Si3N4 SBS Laser | 10.1364/cleo_si.2020.stu3m.5 |
| 272 | ACP | 8 | Lasers and sources | InAs/GaAs quantum dot single-section mode-locked lasers monolithically grown on Si (001) substrate with resonant optical feedback | 10.1364/acpc.2020.t3d.3 |
| 273 | CLEO | 8 | Platforms and materials | Laser Inscribed Fe:LiNbO3 Photorefractive Waveguides | 10.1364/cleo_at.2020.jth4a.2 |
| 274 | CLEO | 8 | Photodetectors | High-Linearity V-Band InGaAs/InP Photodiodes Working at 1064 nm | 10.1364/cleo_si.2020.sm3r.4 |
| 275 | OFC | 8 | Photodetectors | Superior Temperature Performance of Si-Ge Waveguide Avalanche Photodiodes at 64Gbps PAM4 Operation | 10.1364/ofc.2020.m2a.2 |
| 276 | OFC | 8 | Lasers and sources | 10-Gbit/s Sky-Blue Distributed Feedback Laser Diode-Based Visible Light Communication | 10.1364/ofc.2020.t3c.3 |
| 277 | CLEO | 8 | Modulators | Si-photonic integrated PZT thin film for acousto-optic modulation | 10.1364/cleo_at.2020.jth2b.24 |
| 278 | CLEO | 8 | Switches | Nonvolatile Electrically Reconfigurable Integrated Photonic Switches Using Phase-Change Materials | 10.1364/cleo_si.2020.sf2o.6 |
| 279 | OFC | 8 | Modulators | O-band Reflective Electroabsorption Modulator for 50 Gb/s NRZ and PAM-4 Colorless Transmission | 10.1364/ofc.2020.m2b.1 |
| 280 | ACP | 8 | Lasers and sources | High Efficiency and Low Voltage Actively Q-Switched Yb-doped Waveguide Lasers Using a Liquid Crystal Modulator | 10.1364/acpc.2020.m4d.8 |
| 281 | CLEO | 8 | Modulators | Integrated Lithium Niobate Acousto-optic Frequency Shifter | 10.1364/cleo_si.2020.sth1f.5 |
| 282 | OFC | 8 | Modulators | Electro-Optic Frequency Response Shaping in High Speed Mach-Zehnder Modulators | 10.1364/ofc.2020.th2a.11 |
| 283 | CLEO | 8 | Passive components | Sub-micron Plasmonic Waveguide Resonator | 10.1364/cleo_qels.2020.fm2r.3 |
| 284 | ACP | 8 | Passive components | Optical 90° Hybrid Based on a 2×4 MMI coupler Integrated with a Parrallel 2×2 MMI Coupler | 10.1364/acpc.2020.m4a.165 |
| 285 | OFC | 8 | Passive components | Ultra-broadband and Low-loss Polarization Beam Splitter on Silicon | 10.1364/ofc.2020.th1a.4 |
| 286 | CLEO | 8 | Passive components | GSST-based photonic memory multilevel perceptron | 10.1364/cleo_at.2020.jf3a.2 |
| 287 | ECOC | 8 | Passive components | Mid-infrared Non-volatile Compact Optical Phase Shifter Based on Ge2Sb2 Te5 | 10.1109/ecoc48923.2020.9333300 |
| 288 | Advanced Photonics Congress | 8 | Modulators | Traveling Wave GaAs/AlGaAs Electro-optic Modulators Directly Grown on Silicon | 10.1364/iprsn.2020.itu1a.3 |
| 289 | IPC | 8 | Modulators | Silicon Microring Resonator Driven by High-Mobility Conductive Oxide Capacitor | 10.1109/ipc47351.2020.9252403 |
| 290 | Advanced Photonics Congress | 8 | Lasers and sources | Compact soliton generation based on the butt-coupling between a Si3N4 microresonator and a DFB laser | 10.1364/iprsn.2020.jtu2d.6 |
| 291 | CLEO | 8 | Lasers and sources | Hybrid external cavity laser with a 160-nm tuning range | 10.1364/cleo_si.2020.stu3m.2 |
| 292 | ACP | 8 | Passive components | Flat-top CWDM Using Narrow Straight Directional Couplers on LN Thin Film | 10.1364/acpc.2020.m4a.172 |
| 293 | IPC | 8 | Switches | Integrated all-optical VO2/Si waveguide switch | 10.1109/ipc47351.2020.9252428 |
| 294 | OFC | 8 | Passive components | Silicon-based Integrated Broadband Wavelength-meter with Low Temperature Sensitivity | 10.1364/ofc.2020.m1c.3 |
| 295 | IPC | 8 | Switches | A broadband MZI-based thermal-optic mode insensitive switch in Silicon-on-Insulator | 10.1109/ipc47351.2020.9252539 |
| 296 | CLEO-PR | 8 | Platforms and materials | Chromatic dispersion characterization for meter-long CMOS compatible spiral waveguides | 10.1364/cleopr.2020.c11h_5 |
| 297 | CLEO | 8 | Modulators | Silicon Microring Modulator Driven by Transparent Conductive Oxide Capacitor | 10.1364/cleo_si.2020.sm2j.2 |
| 298 | CLEO | 8 | Lasers and sources | Generation of Flat Optical Frequency Comb Using Integrated Cascaded Lithium Niobate Modulators | 10.1364/cleo_si.2020.sth1o.5 |
| 299 | CLEO | 8 | Platforms and materials | Integrated ScAlN Photonic Circuits on Silicon Substrate | 10.1364/cleo_si.2020.stu3p.5 |
| 300 | OFC | 8 | Passive components | Dual-band Optical Filters Using Integrated Multimode Bragg Gratings | 10.1364/ofc.2020.w2a.7 |
| 301 | CLEO-PR | 8 | Lasers and sources | Spectral Linewidth of a Distributed Feedback Interband Cascade Laser | 10.1364/cleopr.2020.p2_26 |
| 302 | OFC | 8 | Lasers and sources | High Performance 1.3 μm Aluminum-Free Quantum Dot Lasers Grown by MOCVD | 10.1364/ofc.2020.t4h.2 |
| 303 | CLEO | 8 | Passive components | Hybrid Integration of High-Q Chalcogenide Microring Resonators on Silicon-on-insulator | 10.1364/cleo_si.2020.sth3o.3 |
| 304 | CLEO | 8 | Modulators | Electrically-driven Acousto-optic Modulators in Silicon Photonics | 10.1364/cleo_at.2020.jth4a.4 |
| 305 | OFC | 8 | Photodetectors | Monolithic Germanium PIN Waveguide Photodetector Operating at 2 μm Wavelengths | 10.1364/ofc.2020.w4g.3 |
| 306 | IPC | 8 | Lasers and sources | 25 Gb/s at 200 mW via 19-Element 980 nm VCSEL Arrays | 10.1109/ipc47351.2020.9252559 |
| 307 | IPC | 8 | Passive components | High Coupling Efficiency Vertical Hybrid Integration Device by Selectively Defining Underneath Si Waveguide | 10.1109/ipc47351.2020.9252259 |
| 308 | IPC | 8 | Passive components | Vertically Coupled Wedge Disks for a Coupled-Resonator Optical Waveguide | 10.1109/ipc47351.2020.9252406 |
| 309 | CLEO | 8 | Passive components | Electro-optic polarisation conversion at 0.8 K in titanium in-diffused lithium niobate waveguides | 10.1364/cleo_si.2020.sth1f.2 |
| 310 | CLEO | 8 | Lasers and sources | 30-nm Consecutive Discrete Tuning Range Semiconductor Laser with 100-GHz Channel Spacing Based on Slotted Structures Fabricated by Standard Contact Lithography | 10.1364/cleo_at.2020.jth2d.12 |
| 311 | Advanced Photonics Congress | 8 | Passive components | A novel silicon nitride polarization beam splitter based on polarization-insensitive MMIs and apodized Bragg gratings | 10.1364/iprsn.2020.jth2a.4 |
| 312 | ACP | 8 | Passive components | Fabrication of high-Q Ge28Sb12Se60 chalcogenide microring resonators in telecommunication band | 10.1364/acpc.2020.m4a.155 |
| 313 | CLEO | 8 | Passive components | Silicon Nitride Arrayed Waveguide Grating with a Waveguide Superlattice | 10.1364/cleo_at.2020.aw3m.6 |
| 314 | ECOC | 8 | Switches | Virtually Imaged Phase Array (VIPA)-Based Wavelength Selective Switch with High Spectral Resolution | 10.1109/ecoc48923.2020.9333359 |
| 315 | CLEO | 8 | Lasers and sources | Mid-Infrared GeSn/SiGeSn Lasers and Photodetectors Monolithically Integrated on Silicon | 10.1364/cleo_at.2020.jm2e.1 |
| 316 | CLEO | 8 | Platforms and materials | Monolithic integration of GaP on superconducting circuits for applications in quantum computing | 10.1364/cleo_si.2020.sm3o.6 |
| 317 | CLEO | 8 | Lasers and sources | Single/Multi-wavelength green laser diode system | 10.1364/cleo_at.2020.af1i.5 |
| 318 | Advanced Photonics Congress | 8 | Modulators | Silicon photonic modulator loaded by a combination of lateral and interleaved p-n junctions | 10.1364/iprsn.2020.jth2a.3 |
| 319 | OFC | 8 | Modulators | A high linear silicon Mach-Zehnder modulator by the dual-series architecture | 10.1364/ofc.2020.th2a.12 |
| 320 | CLEO | 8 | Lasers and sources | Parametric Conversion in Compact Ring Diode Lasers | 10.1364/cleo_si.2020.sth3e.1 |
| 321 | CLEO | 8 | Lasers and sources | Lasing up to T = 339 K in Subwavelength Nanowire-Induced Photonic Crystal Nanocavities | 10.1364/cleo_si.2020.sm1j.6 |
| 322 | CLEO | 8 | Lasers and sources | Photonic crystal lasers grown on CMOS-compatible on-axis Si(001) | 10.1364/cleo_si.2020.stu4m.7 |
| 323 | CLEO | 8 | Photodetectors | WS2 Monolayer Integrated Photodetector | 10.1364/cleo_at.2020.jth2b.21 |
| 324 | ECOC | 8 | Passive components | Ultra-Compact Silicon Mode (De)Multiplexer Based on Single Dielectric Slot | 10.1109/ecoc48923.2020.9333165 |
| 325 | CLEO | 8 | Platforms and materials | Active-passive Integration on III-V-OI Platform using Quantum Well Intermixing | 10.1364/cleo_si.2020.stu3o.5 |
| 326 | CLEO-PR | 8 | Platforms and materials | Silicon nitride integrated photonic platform at 780 nm wavelength | 10.1364/cleopr.2020.c3c_3 |
| 327 | CLEO | 8 | Passive components | Energy-Efficient Thermo-Optic Phase Shifter with a Small Footprint Based on a Silicon Spiral Waveguide | 10.1364/cleo_si.2020.sth4o.2 |
| 328 | IPC | 8 | Modulators | High-speed 45Gb/s SiGe reflected-electroabsorption modulator for downstream/upstream detection by integrating a monitoring SiGe PD | 10.1109/ipc47351.2020.9252240 |
| 329 | CLEO | 8 | Modulators | Broadband, Integrated, Micron-Scale, All-Optical Si3N4/VO2 Modulators with pJ Switching Energy | 10.1364/cleo_si.2020.sth3r.3 |
| 330 | CLEO | 8 | Lasers and sources | Two-dimensional Plasmonic Crystal Surface Emitting Lasers with Gain Medium of InGaAs/GaAs Quantum Wells | 10.1364/cleo_si.2020.stu4m.6 |
| 331 | Advanced Photonics Congress | 8 | Passive components | Ultra-narrowband Bragg grating filters in LiNbO3 on insulator photonic wires | 10.1364/iprsn.2020.iw2a.5 |
| 332 | CLEO | 8 | Platforms and materials | High Quality Factor Aluminum Nitride on Sapphire Resonators at Infrared and Near Infrared Wavelengths | 10.1364/cleo_si.2020.stu4o.7 |
| 333 | CLEO | 8 | Passive components | Demonstration of hexagonal boron nitride optical microcavities with Q > 200,000 | 10.1364/cleo_si.2020.sm4r.1 |
| 334 | CLEO | 8 | Photodetectors | Shallow-Mesa InP Avalanche Photodiode with Ultralow Dark Current | 10.1364/cleo_at.2020.jth2d.18 |
| 335 | IPC | 8 | Lasers and sources | 1.6 µm continuous-wave lasing from InAs/AlGaInAs quantum dash micro-disk lasers grown on (001) silicon | 10.1109/ipc47351.2020.9252532 |
| 336 | CLEO-PR | 8 | Modulators | Optical Resistive Switch with High Extinction Ratio Using Plasmonic Amplification | 10.1364/cleopr.2020.p2_20 |
| 337 | CLEO | 8 | Passive components | 1.4 Million Q-Factor 780 nm Wavelength Si3N4 Micro-rings for Chip-Scale Atomic Systems | 10.1364/cleo_si.2020.stu4o.8 |
| 338 | IPC | 8 | Photodetectors | Transfer-print integration of GaAs p-i-n photodiodes onto silicon nitride photonic integrated circuits | 10.1109/ipc47351.2020.9252495 |
| 339 | OFC | 8 | Passive components | Four-channel, Silicon Photonic, Wavelength Multiplexer-Demultiplexer With High Channel Isolations | 10.1364/ofc.2020.m3f.5 |
| 340 | ACP | 8 | Photodetectors | High-speed partial-depleted-absorber photodiode based on GaAs/AlGaAs at 850nm wavelength | 10.1364/acpc.2020.t3g.2 |
| 341 | IPC | 8 | Lasers and sources | Defects management in the gain media of GeSn micro-disk lasers | 10.1109/ipc47351.2020.9252527 |
| 342 | CLEO | 8 | Passive components | Low-loss and Ultra-broadband Silicon Nitride Angled MMI Polarization Splitter | 10.1364/cleo_si.2020.sth1j.5 |
| 343 | IPC | 8 | Lasers and sources | Low threshold current single mode 894 nm VCSELs with SiO2/Si3N4 dielectric DBRs | 10.1109/ipc47351.2020.9252267 |
| 344 | OFC | 8 | Circuits for optical links | 1.52 Tb/s single carrier transmission supported by a 128 GSa/s SiGe DAC | 10.1364/ofc.2020.th4c.2 |
| 345 | IPC | 8 | Passive components | Demonstration of High Quality Factor Aluminum Nitride on Sapphire Microring Resonators at Near Infrared and Green Wavelengths | 10.1109/ipc47351.2020.9252488 |
| 346 | CLEO | 8 | Lasers and sources | Tunable Repetition Rates in Compound Cavity Mode Locked Laser Diodes using External Reflector | 10.1364/cleo_si.2020.sth3e.6 |
| 347 | Advanced Photonics Congress | 8 | Lasers and sources | Electro-Optic Frequency Comb Generation Using Cascaded Silicon Microring Modulators | 10.1364/iprsn.2020.im3a.6 |
| 348 | ECOC | 8 | Photodetectors | Strainoptronics: A New Degree of Freedom for 2D Material Device Engineering | 10.1109/ecoc48923.2020.9333295 |
| 349 | CLEO | 8 | Lasers and sources | III-V-on-silicon mode-locked lasers with 1-GHz line spacing for dual-comb spectroscopy | 10.1364/cleo_si.2020.sf1g.5 |
| 350 | Advanced Photonics Congress | 8 | Modulators | Broadband Sub-λ GHz ITO Plasmonic Mach-Zehnder Modulator in Silicon Photonics | 10.1364/iprsn.2020.itu1a.5 |
| 351 | OFC | 8 | Passive components | Design and Characterization of Arbitrary Filters with an Integrated Spiral Si3N4/SiO2 Waveguide | 10.1364/ofc.2020.w1a.5 |
| 352 | CLEO | 8 | Transceivers and links | PAM4 Receiver based on Quantum-dot SOA Preamplifier for Short-Reach Applications | 10.1364/cleo_at.2020.jtu2e.18 |
| 353 | CLEO | 8 | Passive components | Ge-on-Si Waveguide Polarization Rotator Operating in the 8-14 µm Atmospheric Transmission Window | 10.1364/cleo_si.2020.sth4l.8 |
| 354 | Advanced Photonics Congress | 8 | Modulators | A Strong Pockels PZT/Si Modulator for Efficient Electro-Optic Tuning | 10.1364/iprsn.2020.itu1a.6 |
| 355 | CLEO | 8 | Passive components | Integrated Spiral Waveguide Filter with 55 Arbitrary Notches: Design and Fabrication | 10.1364/cleo_si.2020.sf2o.3 |
| 356 | CLEO | 8 | Platforms and materials | Nanophotonic tantalum pentoxide devices for integrated quantum technology | 10.1364/cleo_si.2020.sm3o.4 |
| 357 | CLEO | 8 | Modulators | 44 Gb/s PAM-4 Transmission with a Polarization- Independent Surface-Normal Electroabsorption Modulator | 10.1364/cleo_si.2020.sf3l.2 |
| 358 | Advanced Photonics Congress | 8 | Passive components | Novel Polarization Rotator Based on Side Cladding Removal | 10.1364/iprsn.2020.itu4a.6 |
| 359 | ACP | 8 | Photodetectors | High-Speed InGaAs/InAlAs Avalanche Photodiode with Low Dark Current | 10.1364/acpc.2020.m4a.153 |
| 360 | OFC | 8 | Lasers and sources | Thermal Impedance and Gain Switching of 1550 nm Room Temperature Continuous-wave Electrically Pumped Laser Diode Monolithically Grown on Silicon | 10.1364/ofc.2020.t4h.1 |
| 361 | CLEO | 8 | Lasers and sources | High performance quantum cascade laser frequency combs at λ ~ 6 pm | 10.1364/cleo_si.2020.sth4e.4 |
| 362 | ACP | 8 | Photodetectors | High performance germanium photodetectors for O-band silicon photonics | 10.1364/acpc.2020.t3d.2 |
| 363 | CLEO | 8 | Passive components | Tunable Bragg Grating Filters and Resonators in Lithium Niobate-on-Insulator Waveguides | 10.1364/cleo_si.2020.stu4j.5 |
| 364 | IPC | 8 | Lasers and sources | Amplitude noise and RF response analysis of 1 GHz mode-locked pulses from an InP-based laser chip at 1550 nm | 10.1109/ipc47351.2020.9252313 |
| 365 | CLEO-PR | 8 | Lasers and sources | Femtosecond RMS timing jitter from 1 GHz InP on-chip mode-locked laser at 1550 nm | 10.1364/cleopr.2020.c4c_2 |
| 366 | CLEO-PR | 8 | Passive components | High-efficiency broadband grating coupler in SiN/a-Si/SiN sandwich hybrid waveguide | 10.1364/cleopr.2020.c9h_5 |
| 367 | ACP | 8 | Passive components | A Low-Loss High-Directionality Grating Coupler for Integration of An Injection-Locked VCSEL on Silicon Photonics | 10.1364/acpc.2020.m4a.157 |
| 368 | OFC | 8 | Passive components | Integrable Magnetless Thin Film Waveguide Optical Isolator based on Bismuth Iron Garnet Material | 10.1364/ofc.2020.t3b.2 |
| 369 | ACP | 8 | Passive components | Magneto-optical Devices for Silicon Photonics | 10.1364/acpc.2020.t3d.4 |
| 370 | ECOC | 8 | Lasers and sources | Ultra-Dense III-V-on-Silicon Nitride Frequency Comb Laser | 10.1109/ecoc48923.2020.9333402 |
| 371 | OFC | 8 | Passive components | Vertically-Curved Si Surface Optical Coupler for Coupling with Standard Single-Mode Optical Fibers | 10.1364/ofc.2020.w2a.6 |
| 372 | CLEO | 8 | Passive components | Wideband nonmagnetic linear optical isolator in thin-film lithium niobate | 10.1364/cleo_qels.2020.fth4a.3 |
| 373 | OFC | 8 | Modulators | 25 Gbit/s silicon based modulators for the 2 µm wavelength band | 10.1364/ofc.2020.m2b.4 |
| 374 | CLEO | 8 | Passive components | Experimental Evolutionary Optimization of an Active Multimode Interferometer | 10.1364/cleo_at.2020.jth2b.17 |
| 375 | CLEO | 8 | Passive components | Integrated Opto-Electronic Circulator for Radio-over-Fiber Links | 10.1364/cleo_si.2020.sw3o.1 |
| 376 | CLEO | 8 | Lasers and sources | High Power (> 300 mW) 1550 nm On-Chip Laser Realized Using Passively Aligned Hybrid Integration | 10.1364/cleo_si.2020.stu3m.3 |
| 377 | CLEO | 8 | Platforms and materials | Efficient four wave mixing and low-loss adiabatic incoupling in hybrid gap plasmonic waveguides | 10.1364/cleo_qels.2020.fm2d.4 |
| 378 | ACP | 8 | Modulators | High Performance Electro-Optic Modulator Based on Silicon-Organic Hybrid Integration Platform | 10.1364/acpc.2020.m4a.143 |
| 379 | CLEO | 8 | Lasers and sources | Single mode laser diodes with 150nm tuning range at 2100nm and 2300nm | 10.1364/cleo_at.2020.am4k.1 |
| 380 | ACP | 8 | Passive components | A SiN-Si Dual-layer Directional Coupler | 10.1364/acpc.2020.m4a.141 |
| 381 | OFC | 8 | Lasers and sources | 10 GHz, 6.2 ps Transform-limited Coherent Optical Pulse Generation from a 1.55μm, Self-injection Gain-switched DFB-LD | 10.1364/ofc.2020.th2a.14 |
| 382 | Advanced Photonics Congress | 8 | Lasers and sources | High-Power (>13 W) Quantum-Cascade Lasers for Long Wavelength Infrared Range | 10.1364/noma.2020.noth1e.5 |
| 383 | OFC | 8 | Passive components | On-chip Optical Isolators | 10.1364/ofc.2020.t3b.1 |
| 384 | Advanced Photonics Congress | 8 | Passive components | Monolithically Integrated InP-Based Polarization Rotator-Splitter with Simplified Fabrication Process | 10.1364/iprsn.2020.jth2a.5 |
| 385 | ACP | 8 | Photodetectors | High-speed and high-responsivity germanium p-i-n photodetectors | 10.1364/acpc.2020.m4a.181 |
| 386 | IPC | 8 | Passive components | Broadband 2×2 Adiabatic 3-dB Coupler with Inversely-Tapered Mode-Evolution Region for the Silicon-on-Insulator Platform | 10.1109/ipc47351.2020.9252331 |
| 387 | CLEO | 8 | Lasers and sources | Evaluation of Lasing Temperature Characteristics of 1550nm QD-based-LDs by IID-QDI Technique with Ar and B Ions and High Temperature Stability | 10.1364/cleo_at.2020.jth2d.6 |
| 388 | CLEO-PR | 8 | Passive components | Integrated waveguide and micro-ring resonator polarizers with 2D layered graphene oxide films | 10.1364/cleopr.2020.p4_14 |
| 389 | CLEO-PR | 8 | Passive components | High-dimensional communication on etchless lithium niobate platform with photonic bound states in the continuum | 10.1364/cleopr.2020.pdp_5 |
| 390 | CLEO | 8 | Modulators | Integrated Lithium Niobate Modulator and Frequency Comb Generator Based on Fabry-Perot Resonators | 10.1364/cleo_at.2020.jth2b.27 |
| 391 | Advanced Photonics Congress | 8 | Passive components | FSR-free filter with hitless tunability across C+L telecom band | 10.1364/iprsn.2020.im3a.5 |
| 392 | CLEO | 8 | Passive components | Demonstration of compact high-Q Ge11.5As24Se64.5 chalcogenide microring resonators in telecom band | 10.1364/cleo_si.2020.sth4j.7 |
| 393 | CLEO | 8 | Passive components | Ultraflat bandpass high extinction silicon photonic filters | 10.1364/cleo_si.2020.sth4o.4 |
| 394 | CLEO | 8 | Passive components | Phase-sensitive Amplification in Nanophotonic Periodically Poled Lithium Niobate Waveguides | 10.1364/cleo_si.2020.sm3l.5 |
| 395 | IPC | 8 | Lasers and sources | Continuous wave lasing in strained germanium microbridge | 10.1109/ipc47351.2020.9252547 |
| 396 | OFC | 8 | Photodetectors | Si-waveguide-coupled Membrane InGaAsP-multiple-quantum-well Photodetector with Large Bandwidth at High Optical Input Power | 10.1364/ofc.2020.w4g.2 |
| 397 | CLEO | 8 | Passive components | Soliton Comb Generation in Air-Clad AlN Microresonators | 10.1364/cleo_si.2020.sw4j.3 |
| 398 | ACP | 8 | Lasers and sources | Low relative intensity noise InAs/GaAs quantum dot laser emitted at 1.3 μm | 10.1364/acpc.2020.m3f.1 |
| 399 | ACP | 8 | Photodetectors | 80 Gbit/s NRZ Lateral PIN Germanium Photodetector with 4-Directional Light Input Silicon Waveguides | 10.1364/acpc.2020.m3d.4 |
| 400 | CLEO | 8 | Lasers and sources | Coherent Frequency Comb with 100 GHz Spacing Generated by an Asymmetric MQW Mode-Locked Laser | 10.1364/cleo_si.2020.sth3e.7 |
| 401 | ACP | 8 | Passive components | A Low-loss 4-channel Arrayed Waveguide Grating Using Parabolic Tapered Waveguides | 10.1364/acpc.2020.m4a.83 |
| 402 | CLEO | 8 | Passive components | On-Chip Compact Silicon-Based Polarizer with Ultra-Broad Bandwidth (>340 nm) by Sputtering Cadmium Oxide layers | 10.1364/cleo_at.2020.jth2f.14 |
| 403 | CLEO | 8 | Photodetectors | 1.5-Gbit/s Filter-free Optical Communication Link based on Wavelength-selective Semipolar ( 20 21 ¯ ) InGaN/GaN Micro-photodetector | 10.1364/cleo_si.2020.sm3r.5 |
| 404 | CLEO | 8 | Passive components | Low-back-reflection grating coupler on silicon-on- insulator for on-chip gyroscope application | 10.1364/cleo_si.2020.sf1j.2 |
| 405 | ACP | 8 | Passive components | Novel silicon polarization beam splitter at 2 μm | 10.1364/acpc.2020.m4a.173 |
| 406 | CLEO | 8 | Lasers and sources | Electrically Pumped Light-emitting Device Based on MoTe2 Directly Integrated with Doped Silicon | 10.1364/cleo_at.2020.jth2f.19 |
| 407 | OFC | 8 | Passive components | Demonstration of an ultra-compact bend for four modes based on pixelated meta-structure | 10.1364/ofc.2020.w4c.4 |
| 408 | CLEO | 8 | Passive components | Compact low loss MEMS phase shifters for scalable field-programmable silicon photonics | 10.1364/cleo_si.2020.sm3j.2 |
| 409 | ACP | 8 | Photodetectors | The Influence of Incident-Light Field Distribution on High-Speed Response Characteristic of UTC Photodetector | 10.1364/acpc.2020.m4a.126 |
| 410 | OFC | 8 | Photodetectors | Femto-farad nanophotonic devices for fJ/bit signal conversion | 10.1364/ofc.2020.w1h.2 |
| 411 | ECOC | 8 | Switches | Si Microring Resonator Switch Based on III-V/Si Hybrid MOS Optical Phase Shifter Using Ultrathin InP Membrane | 10.1109/ecoc48923.2020.9333173 |
| 412 | ECOC | 8 | Lasers and sources | Burst-Tolerant $\lambda$-Switching of Electro-Optically Tunable Reflection-type Transversal Filter Laser with Single Active Region | 10.1109/ecoc48923.2020.9333390 |
| 413 | OFC | 7 | Packaging | Simple-Structure LC-Type Multi-Core Fiber Connector with Low Insertion Loss | 10.1364/ofc.2020.th3i.2 |
| 414 | ECOC | 7 | Switches | Polarization-insensitive low-crosstalk $8\times 8$ silicon photonics switch with $9\times 13.5\ \text{cm}^{2}$ control board | 10.1109/ecoc48923.2020.9333196 |
| 415 | IPC | 7 | Circuits for optical links | A novel optical receiver for PAM-4 transmission | 10.1109/ipc47351.2020.9252330 |
| 416 | OFC | 7 | Transceivers and links | Chip-Scale, Optical-Frequency-Stabilized PLL for DSP-Free, Low-Power Coherent QAM in the DCI | 10.1364/ofc.2020.m3a.6 |
| 417 | ECOC | 7 | Switches | Demonstration of Low-Latency ETH-switched DataCenter and 5G Fronthaul Networks Using the 1024-port $\text{Hipo}\lambda\text{aos}$ Optical Packet Switch | 10.1109/ecoc48923.2020.9333177 |
| 418 | IPC | 7 | Transceivers and links | A Chip-level Optical Interconnect for CPU | 10.1109/ipc47351.2020.9252321 |
| 419 | OFC | 7 | Switches | High-Throughput Optical Circuit Switch for Intra-Datacenter Networks Based on Spatial Super-Channels | 10.1364/ofc.2020.w1f.2 |
| 420 | OFC | 7 | Switches | Sub-nanosecond Optical Switching Using Chip-Based Soliton Microcombs | 10.1364/ofc.2020.w2a.4 |
| 421 | OFC | 7 | Switches | A 25.6 Tbps capacity 1024-port Hipoλaos Optical Packet Switch Architecture for disaggregated datacenters | 10.1364/ofc.2020.w1f.4 |
| 422 | CLEO | 7 | Packaging | Single-shot, Multiple I/O Photonic Chip to Fiber Array Packaging Using Fusion Splicing | 10.1364/cleo_at.2020.jth2b.9 |
| 423 | ECOC | 7 | Switches | End-to-end optical packet switching with burst-mode reception at 25 Gb/s through a 1024-port 25.6 Tb/s capacity $\text{Hipo}\lambda\text{aos}$ Optical Packet Switch | 10.1109/ecoc48923.2020.9333040 |
| 424 | OFC | 7 | Passive components | Fabrication-insensitive CWDM (De)multiplexer based on Cascaded Mach-Zehnder Interferometers | 10.1364/ofc.2020.m3f.7 |
| 425 | CLEO | 8 | Passive components | Ultra-Low Threshold Broadband Soliton Frequency Comb Generation | 10.1364/cleo_si.2020.sw3j.6 |
| 426 | CLEO | 8 | Other | 8192-Element Optical Phased Array with 100° Steering Range and Flip-Chip CMOS | 10.1364/cleo_at.2020.jth4a.3 |
| 427 | CLEO | 8 | Other | A Cylindrical Lens-based Integrated 2D Beam-steering Device Using Staircase Grating Emitters | 10.1364/cleo_at.2020.jth2b.16 |
| 428 | CLEO-PR | 8 | Other | EDFA-band Coverage Broadband SBS Filter for Optical Carrier Recovery | 10.1364/cleopr.2020.c9g_3 |
| 429 | CLEO | 8 | Other | Broadband Quasi-Phase-Matching in All-Optically Poled Stoichiometric Silicon Nitride Waveguides | 10.1364/cleo_si.2020.sth1j.7 |
| 430 | CLEO | 8 | Platforms and materials | Stimulated Brillouin Scattering in AlGaAs on insulator waveguides | 10.1364/cleo_si.2020.sm4l.7 |
| 431 | CLEO | 8 | Lasers and sources | Boardband Coherent Comb Generation in an All-NormalDispersion AlGaAs-on-Sapphire Waveguide | 10.1364/cleo_at.2020.jtu2f.22 |
| 432 | CLEO | 8 | Passive components | Enhanced four-wave mixing in micro-ring resonators integrated with layered graphene oxide films | 10.1364/cleo_si.2020.sm4l.5 |
| 433 | Advanced Photonics Congress | 8 | Other | Second Harmonic Generation in Gallium Phosphide Nano-Waveguides | 10.1364/iprsn.2020.itu2a.3 |
| 434 | Advanced Photonics Congress | 8 | Passive components | Low-loss SiN waveguides for efficient and broadly tunable nonlinear frequency conversion | 10.1364/iprsn.2020.jtu3a.4 |
| 435 | CLEO | 8 | Other | Broadband SBS Filter for Optical Carrier Recovery Applications in Telecommunication Systems | 10.1364/cleo_si.2020.sm1p.4 |
| 436 | CLEO | 8 | Other | Frequency Comb Offset Stabilization via Integrated Lithium Niobate f-2f Interferometer | 10.1364/cleo_si.2020.sf1g.6 |
| 437 | CLEO | 8 | Lasers and sources | Adjustable repetition rate Kerr frequency combs in an integrated silica microring | 10.1364/cleo_si.2020.stu3h.2 |
| 438 | CLEO-PR | 8 | Passive components | Electro-optical tuning of phase matching wavelength in Lithium Niobate on Insulator (LNOI) | 10.1364/cleopr.2020.c4b_3 |
| 439 | CLEO | 8 | Passive components | Ultraviolet to Mid-Infrared Supercontinuum Generation in Lithium-Niobate Waveguides | 10.1364/cleo_si.2020.stu4h.1 |
| 440 | CLEO | 8 | Passive components | Optical Parametric Oscillation Using 4H-SiC-on-Insulator Nanophotonics | 10.1364/cleo_qels.2020.fth3j.7 |
| 441 | CLEO | 8 | Other | Efficient Second Harmonic Generation in GaAs-on-Insulator Waveguides | 10.1364/cleo_si.2020.sm4l.2 |
| 442 | CLEO | 8 | Lasers and sources | Optical frequency comb generation using low stress reactive sputtered silicon nitride waveguides | 10.1364/cleo_at.2020.jth2f.17 |
| 443 | CLEO | 8 | Passive components | Highly Efficient Broadband Frequency Entangled Photon Pair Sources for Optical Quantum Applications | 10.1364/cleo_si.2020.sth4g.4 |
| 444 | CLEO | 8 | Other | Nanophotonic Phased Arrays with Compact and Low Power Silicon Resonator Phased Shifters | 10.1364/cleo_si.2020.sth3o.1 |
| 445 | OFC | 8 | Circuits for optical links | A Co-integrated Silicon-Based Electronic-Photonic Wideband, High-Power Signal Source | 10.1364/ofc.2020.m2i.2 |
| 446 | CLEO-PR | 8 | Passive components | Parametric wavelength conversion of 30Gbps NRZ data in ultra-silicon-rich nitride waveguides | 10.1364/cleopr.2020.c5c_4 |
| 447 | CLEO | 8 | Lasers and sources | Dynamics of Soliton Microcomb Self-Injection Locking in a Silicon Nitride Microresonator | 10.1364/cleo_si.2020.sw3j.4 |
| 448 | CLEO | 8 | Lasers and sources | High Power VCSEL Amplifier for 3D Sensing | 10.1364/cleo_si.2020.stu4m.3 |
| 449 | CLEO | 8 | Passive components | Photonics-to-Free-Space Interface in Lithium Niobate-on-Sapphire | 10.1364/cleo_si.2020.stu4j.6 |
| 450 | CLEO | 8 | Lasers and sources | Ultrafast Laser Inscribed Waveguide Lasers in Tm3+:SrF2 | 10.1364/cleo_si.2020.sm3e.7 |
| 451 | CLEO | 8 | Other | Continuous-wave 6-dB-squeezed vacuum state of light from optical parametric amplifier with THz-order bandwidth | 10.1364/cleo_qels.2020.fm2c.1 |
| 452 | CLEO | 8 | Other | Spectral Broadening by Saturated Second Harmonic Generation in Nanophotonic Lithium Niobate Waveguides | 10.1364/cleo_si.2020.stu4h.3 |
| 453 | CLEO | 8 | Passive components | Tailoring the phase-matching condition of four-wave mixing via Brillouin scattering in a chalcogenide waveguide | 10.1364/cleo_si.2020.sm4l.4 |
| 454 | CLEO-PR | 8 | Lasers and sources | Optical frequency comb generation using low stress reactive sputtered silicon nitride waveguides | 10.1364/cleopr.2020.c2c_3 |
| 455 | CLEO | 8 | Other | On-chip High-efficiency Channel-selective Wavelength Multicasting of PAM3/PAM4 Signals Using an AlGaAsOI Waveguide | 10.1364/cleo_si.2020.sm4l.6 |
| 456 | CLEO | 8 | Lasers and sources | 25 GHz soliton microcombs in high-Q Si3N4 racetrack-shaped microresonators | 10.1364/cleo_at.2020.jth2f.29 |
| 457 | IPC | 8 | Other | GHz-rate positive conversion efficiency via FWM in multi-layer SiNx/a-Si:H waveguides | 10.1109/ipc47351.2020.9252422 |
| 458 | IPC | 8 | Passive components | Nanophotonic quantum network nodes based on epitaxial rare-earth on silicon heterostructures | 10.1109/ipc47351.2020.9252356 |
| 459 | CLEO | 8 | Other | Ion-exchanged Waveguides in Periodically Poled Rb-doped KTiOPO4 for Efficient Second Harmonic Generation | 10.1364/cleo_at.2020.jtu2f.16 |
| 460 | CLEO | 8 | Platforms and materials | EO Integration of Planar Ion Trap and Silicon Photonics for Optical Addressing in Quantum Computing | 10.1364/cleo_at.2020.ath1i.3 |
| 461 | CLEO | 8 | Other | Biperiodically Poled Lithium Niobate Microcavities for Multiple Nonlinear Optical Processes | 10.1364/cleo_at.2020.jth2e.17 |
| 462 | CLEO-PR | 8 | Other | Enhanced FWM in SiN nanowires integrated with 2D graphene oxide films | 10.1364/cleopr.2020.p4_15 |
| 463 | CLEO | 8 | Passive components | Octave-spanning frequency comb generation in all-normal-dispersion silicon-rich silicon nitride waveguide | 10.1364/cleo_si.2020.stu3h.7 |
| 464 | CLEO | 8 | Other | Combining silicon photonics and micro-electronics for high bandwidth squeezed light detection | 10.1364/cleo_qels.2020.ff2d.4 |
| 465 | CLEO | 8 | Lasers and sources | Resonant dissipative Kerr soliton supercontinuum in the normal dispersion regime | 10.1364/cleo_qels.2020.fth3j.2 |
| 466 | CLEO | 8 | Other | Ultra-efficient and highly tunable frequency conversion in Z-cut periodically poled lithium niobate nanowaveguides | 10.1364/cleo_si.2020.sm4l.3 |
| 467 | CLEO | 8 | Lasers and sources | Dark-pulse Kerr combs in linearly coupled microring structures | 10.1364/cleo_si.2020.stu3h.5 |
| 468 | CLEO | 8 | Other | Integrated Photon-Pair Generation and ~112 dB Pump Rejection Filters for Silicon Quantum Photonics | 10.1364/cleo_si.2020.sm3o.2 |
| 469 | CLEO-PR | 8 | Passive components | High efficiency wavelength conversion via four-wave mixing in amorphous silicon carbide ring resonators | 10.1364/cleopr.2020.c5c_3 |
| 470 | IPC | 8 | Switches | All-Optical 40-GHz to 40-GHz Switching by Cascade Second-Order Nonlinearities in a QPM-PPLN Device | 10.1109/ipc47351.2020.9252404 |
| 471 | CLEO | 8 | Passive components | Self improvement of Q-factor in a lithium tantalite microcavity with high optical damage threshold | 10.1364/cleo_at.2020.jth2f.28 |
| 472 | CLEO-PR | 8 | Passive components | Enhanced four-wave mixing in micro-ring resonators with integrated 2D layered graphene oxide films | 10.1364/cleopr.2020.c11e_4 |
| 473 | CLEO-PR | 8 | Lasers and sources | High-power High-brightness Photonic Crystal Diode Laser Based on Ion Implantation | 10.1364/cleopr.2020.p1_5 |
| 474 | OFC | 7 | Switches | Low Loss Optical Switch with Precisely Rotationally-aligned Multi-core fiber Array | 10.1364/ofc.2020.th3b.7 |
| 475 | OFC | 7 | Other | Gain and Temporal Equalizer for Multi-Mode Systems | 10.1364/ofc.2020.th4b.6 |
| 476 | ACP | 7 | Passive components | Four-channel Optical Add-drop Multiplexer Based on Traveling Wave-like Fabry–Perot Nanocavities | 10.1364/acpc.2020.m4a.167 |
| 477 | CLEO | 7 | Passive components | Azimuthally Apodized Focusing Gratings | 10.1364/cleo_at.2020.jth2b.11 |
| 478 | CLEO | 7 | Modulators | All-optical micro-ring modulator with phosphorene film | 10.1364/cleo_at.2020.jth2f.4 |
| 479 | ACP | 7 | Passive components | Adiabatic slot-to-strip waveguide mode converters based on self-imaging effect of MMI structures | 10.1364/acpc.2020.m4a.146 |
| 480 | CLEO | 7 | Passive components | Tandem Mach-Zehnder Based Directional Coupler to Enhance Signal-to-Noise Ratio of Optical Coherence Tomography | 10.1364/cleo_at.2020.am1i.6 |
| 481 | CLEO | 7 | Lasers and sources | Integrated optical pulse generator based on hybrid modulation induced by Franz-Keldysh effect | 10.1364/cleo_at.2020.jth2f.13 |
| 482 | IPC | 7 | Lasers and sources | Enabling Modulation-Instability Combs in Kerr Microresonators for a PAM-4 Communication Link | 10.1109/ipc47351.2020.9252297 |
| 483 | CLEO | 7 | Lasers and sources | One-Picosecond High-Energy Pulses in Edge-Emitting Laser Devices | 10.1364/cleo_at.2020.ath1k.3 |
| 484 | CLEO-PR | 7 | Passive components | Integrated-optic spectrum synthesizer with loop-back paths for processing 10 GHz-spaced frequency comb | 10.1364/cleopr.2020.c1h_2 |
| 485 | ACP | 7 | Photodetectors | Monolithically Integrated Linear-Cascade Modified Uni-traveling-carrier Photodiodes | 10.1364/acpc.2020.t4g.5 |
| 486 | ACP | 7 | Lasers and sources | All-optical Amplitude Noise Suppression in a Nonlinear Semiconductor Optical Amplifier (SOA) | 10.1364/acpc.2020.m4a.298 |
| 487 | CLEO-PR | 7 | Passive components | Suppressing Intrinsic Backscattering in Ultra-High-Q Optical Microresonators | 10.1364/cleopr.2020.c5b_4 |
| 488 | IEDM | 6 | Transceivers and links | Plasmonics: breaking the barriers of silicon photonics for high-performance chip-to-chip interconnects | 10.1109/iedm13553.2020.9372034 |
| 489 | IEDM | 8 | Other | Single-Chip Beam Scanner with Integrated Light Source for Real-Time Light Detection and Ranging | 10.1109/iedm13553.2020.9371987 |
| 490 | ECOC | 7 | Other | High Spatial Density 6-Mode 7-Core Fibre Amplifier for C-band Operation | 10.1109/ecoc48923.2020.9333247 |
| 491 | Advanced Photonics Congress | 7 | Other | Anti-Resonant, Mid-Infrared Silica Hollow-Core Fiber | 10.1364/sof.2020.sow1h.7 |
| 492 | CLEO | 7 | Other | Experimental Demonstration of Mid-Infrared Spontaneous Four-wave Mixing with A Tellurite All-solid Hybrid Microstructured Fiber | 10.1364/cleo_at.2020.jth2e.10 |
| 493 | ECOC | 7 | Lasers and sources | Record Gain, Low Noise Figure, C+L Band Lumped Raman Amplifier | 10.1109/ecoc48923.2020.9333376 |
| 494 | IPC | 7 | Other | Supercontinuum Generation in Suspended Core As2S3 Tapered Fiber | 10.1109/ipc47351.2020.9252353 |
| 495 | ACP | 7 | Lasers and sources | 1.7 µm all-fiber gas Raman laser source | 10.1364/acpc.2020.m3g.5 |
| 496 | OFC | 7 | Other | Tetrahedral-Cr Enhancement Employing Dielectric Coating for Higher Gain of Broadband Cr-Doped Fiber Amplifiers | 10.1364/ofc.2020.w1c.6 |
| 497 | Advanced Photonics Congress | 7 | Other | Advances in Hollow Core Fiber for the 1μm and Visible Wavelength Regions | 10.1364/sof.2020.sow1h.5 |
| 498 | ACP | 7 | Packaging | Optical fiber concave cavity lens fabricated by facet etching and high-index epoxy curing | 10.1364/acpc.2020.m4a.107 |
| 499 | OFC | 7 | Packaging | A Simple and Compact Fiber Modal Adapter for Upgrading 850 nm Multimode Fibers for Fundamental Mode Transmission at 1310 nm | 10.1364/ofc.2020.w2a.13 |
| 500 | CLEO-PR | 7 | Packaging | Using Additive Manufacturing to Package and Chirp Fibre Bragg gratings | 10.1364/cleopr.2020.c5d_1 |

## Industry and invited talks for the talk-ingest route (not in the selection)

| Conference | Score | Title | Id |
|---|---|---|---|
| Advanced Photonics Congress | 0 | Super-PON: technology and standards for simplifying FTTH deployment | 10.1364/networks.2020.netu2b.1 |
| Advanced Photonics Congress | 0 | Toward a More Energy Efficient Data Center – Photonics Role | 10.1364/psc.2020.psw1f.1 |
| ECOC | 0 | Co-packaged Optics for Data Center Switching | 10.1109/ecoc48923.2020.9333175 |
| ECOC | 0 | Disruption Cycles for Optical Networks: How Point to Multi-Point Coherent Optics can Transform the Cost and Complexity of the Optical Network | 10.1109/ecoc48923.2020.9333407 |
| IPC | 0 | Development of On-Board Optics Blade for Hyper-Scale Data Center Fabric Switches | 10.1109/ipc47351.2020.9252235 |
| OFC | 0 | Data Analytics Practice for Reliability Management of Optical Transceivers in Hyperscale Data Centers | 10.1364/ofc.2020.t3k.6 |
