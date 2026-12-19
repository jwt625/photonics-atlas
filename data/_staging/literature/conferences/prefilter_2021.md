# Conference prefilter 2021 (DevLog-043)

Written by `scripts/conf_prefilter.py --year 2021` from the git-ignored pool `cache/literature/pool/conferences_<key>_2021.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component rows); candidates go to LLM scoring.

| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |
|---|---|---|---|---|---|---|---|---|
| OFC | whole | 624 | 0 | 2 | 0 | 2 | 620 | 0 |
| ECOC | whole | 278 | 0 | 0 | 0 | 3 | 275 | 4 |
| CLEO | whole | 1770 | 0 | 0 | 0 | 5 | 1765 | 2 |
| ACP | whole | 497 | 0 | 0 | 0 | 1 | 496 | 0 |
| Advanced Photonics Congress | whole | 261 | 1 | 0 | 0 | 1 | 259 | 0 |
| IPC | whole | 254 | 0 | 5 | 0 | 3 | 246 | 1 |
| Group IV Photonics | whole | 93 | 0 | 4 | 0 | 2 | 87 | 0 |
| ISSCC | topic | 280 | 1 | 60 | 199 | 0 | 20 | 0 |
| IEDM | topic | 223 | 0 | 7 | 193 | 0 | 23 | 0 |
| VLSI Symposia | topic | 300 | 85 | 9 | 194 | 0 | 12 | 0 |
| ECTC | topic | 366 | 0 | 10 | 326 | 0 | 30 | 0 |
| Total | | 4946 | 87 | 97 | 912 | 17 | 3833 | 7 |

Scoring batches: 26 (target size 150, conferences interleaved), `cache/literature/conf_scoring/2021/batch_NN.jsonl`.

Pool units read: `acp_cr`, `apc_cr`, `cleo_cr`, `ecoc`, `ectc`, `gfp`, `iedm`, `ipc`, `isscc`, `ofc_cr`, `vlsic_cr`, `vlsit_toc2021`.

## In atlas (17; not scored)

| Conference | Id | Title | Match |
|---|---|---|---|
| ACP | 10.1364/acpc.2021.t4a.130 | Compact Silicon Photonic Waveguide Crossings with Sub- 10-mdB Loss | doi:lit:peng2021 |
| Advanced Photonics Congress | 10.1364/iprsn.2021.im1a.2 | Integrated Avalanche Photodetectors for Visible Light | title:lit:yanikgonul2021 |
| CLEO | 10.1364/cleo_si.2021.sm3j.1 | Mid-infrared nonlinear optics in thin-film lithium niobate on sapphire | doi:lit:mishra2021 |
| CLEO | 10.1364/cleo_si.2021.sm4c.1 | Design principles of apodized grating couplers | title:lit:zhao2020a |
| CLEO | 10.1364/cleo_si.2021.stu2c.4 | On-chip erbium-doped lithium-niobate microring lasers | title:lit:luo2021a |
| CLEO | 10.1364/cleo_si.2021.stu2q.2 | High-yield, wafer-scale fabrication of ultralow-loss, dispersion-engineered silicon nitride photonic circuits | title:lit:liu2021a |
| CLEO | 10.1364/cleo_si.2021.sw2h.1 | Gain-switched semiconductor laser driven soliton microcombs | title:lit:weng2021 |
| ECOC | 10.1109/ecoc52684.2021.9606063 | Temperature-Tolerant Crosstalk-Free WDM Demultiplexing Using Controller-Integrated Cascaded AMZ Triplet (CAT) on Si Nano-Waveguide PIC Platform | doi:lit:akiyama2021a |
| ECOC | 10.1109/ecoc52684.2021.9606076 | Ultra Compact High responsivity Photodiodes for >100 Gbaud Applications | doi:lit:caillaud2021 |
| ECOC | 10.1109/ecoc52684.2021.9606091 | Very High-Speed Waveguide Integrated Germanium Photo Detectors | doi:lit:lischke2021 |
| Group IV Photonics | 10.1109/gfp51802.2021.9673874 | Low-loss, low-temperature PVD SiN waveguides | doi:lit:golshani2021 |
| Group IV Photonics | 10.1109/gfp51802.2021.9674021 | Silicon-based broadband metalens for wide-angle optical beam steering | doi:lit:liu2021b |
| IPC | 10.1109/ipc48725.2021.9592855 | U-Groove Assisted Passive Assembly of 30x Single-Mode Fiber Array to Edge Couplers for Silicon Photonics | doi:lit:he2021 |
| IPC | 10.1109/ipc48725.2021.9592858 | Broadband multimode interference coupler on InP substrate with flat wavelength response over the whole O-band | doi:lit:hazan2021 |
| IPC | 10.1109/ipc48725.2021.9592859 | Waveguide-Integrated Blue Light Detector | doi:lit:morgan2021 |
| OFC | 10.1364/ofc.2021.tu1c.3 | Demonstration of an Integrated Photonic Magic T – a Robust Beam Splitter and Novel Polarization Diversity Building Block | doi:lit:singh2021 |
| OFC | 10.1364/ofc.2021.tu5b.4 | Demonstration and Fabrication Tolerance Study of a Low-Loss, Ultra-broadband Rapid Adiabatic 3-dB Coupler in a Next- Generation 45 nm Monolithic Electronic-Photonic Platform | doi:lit:cabanillas2021 |

## Topic-filtered conferences: candidates

Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.

| Conference | Id | Title | Hits |
|---|---|---|---|
| ECTC | 10.1109/ectc32696.2021.00014 | Reliability of 3D-Opto-MID Packages for Asymmetric Optical Bus Couplers | optical_link |
| ECTC | 10.1109/ectc32696.2021.00046 | Self-assembly and mass reflow of copper bumps for flip-chip hybridization in photonic applications | photonic, optical_link, optical_other |
| ECTC | 10.1109/ectc32696.2021.00047 | High Density Multi-Chip Module for Photonic Reservoir Computing | photonic, optical_link, laser, detector, waveguide |
| ECTC | 10.1109/ectc32696.2021.00048 | Integrated Laser Attach Technology on a Monolithic Silicon Photonics Platform | photonic, optical_other, laser |
| ECTC | 10.1109/ectc32696.2021.00049 | Packaging High-Power Photodiodes for Microwave Photonic Applications | photonic, optical_other, detector, fiber |
| ECTC | 10.1109/ectc32696.2021.00050 | FOWLP and Si-Interposer for High-Speed Photonic Packaging | photonic, optical_link, cpo_lpo, fiber |
| ECTC | 10.1109/ectc32696.2021.00051 | Low ESL High Voltage Si-IPD as Enabler for 140 W LD Output and Less 1 ns FWHM LiDAR Module | laser, lidar_ranging |
| ECTC | 10.1109/ectc32696.2021.00052 | Heterogeneous Integration of a Compact Universal Photonic Engine for Silicon Photonics Applications in HPC | photonic |
| ECTC | 10.1109/ectc32696.2021.00053 | Integrated Connector for Silicon Photonic Co-package Optics with Strain Relief Accommodation Through Fiber Bending | photonic, optical_link, fiber |
| ECTC | 10.1109/ectc32696.2021.00099 | Progression in a Novel Low Loss Photodielectric for Wafer Level Packaging (WLP) | photonic |
| ECTC | 10.1109/ectc32696.2021.00110 | The Study of Packaging Substrate Effect in FCBGA by Laser Assisted Bonding | laser |
| ECTC | 10.1109/ectc32696.2021.00145 | Hardware reliability in robo-taxi | lidar_ranging |
| ECTC | 10.1109/ectc32696.2021.00162 | Simulation of moisture-induced plasticization in transfer-molded optical sensor packages using a time - temperature - moisture concentration superposition | optical_other |
| ECTC | 10.1109/ectc32696.2021.00197 | High-frequency electrical circuit model for integrated capacitors utilizing lossy nanostructures | fiber |
| ECTC | 10.1109/ectc32696.2021.00199 | Chipscale Piezo-Magnetostrictive Interfaces - A new simplified and microminiaturized telemetry paradigm for Medical Device Packages | photonic |
| ECTC | 10.1109/ectc32696.2021.00214 | A PCB Packaging Platform Enabling 100+ Gbaud Optoelectronic Device Testing | photonic |
| ECTC | 10.1109/ectc32696.2021.00223 | Optimizing Die Corner and Optical Groove Corner Crackstop Support Structures for Mitigating Dicing and CPI Risks | optical_other, fiber |
| ECTC | 10.1109/ectc32696.2021.00244 | Assembly Development of a Highly Flexible and Biocompatible Optoelectronic Neural Stimulator for Implantable Retinal Prosthesis | photonic |
| ECTC | 10.1109/ectc32696.2021.00246 | Wireless Photonic Sensors with Flex Fan-Out Packaged Devices and Enhanced Power Telemetry | photonic |
| ECTC | 10.1109/ectc32696.2021.00251 | Quantum Fiber Optic Interconnect for Quantum Networks | optical_link, fiber |
| ECTC | 10.1109/ectc32696.2021.00258 | Reliability, solderability and electrical performance of high density ultra thin capacitors based on carbon nanofibers | fiber |
| ECTC | 10.1109/ectc32696.2021.00264 | Backside cavities for thermal tuning optimization of silicon ring resonators | photonic |
| ECTC | 10.1109/ectc32696.2021.00266 | Multiplexing Coupler Realized with Y-branched GI Core Polymer Optical Waveguide for Mode Division Multiplexing in a $50-\mu \mathrm{m}$ Multimode Fiber | optical_other, waveguide, fiber |
| ECTC | 10.1109/ectc32696.2021.00267 | Highly reliable polymer waveguide platform for multi-port photonic chip-packaging | photonic, optical_link, optical_other, waveguide, fiber |
| ECTC | 10.1109/ectc32696.2021.00269 | Characterizations for 25G/100G High Speed Fiber Optical Communication Applications with Hermetic eWLB (Embedded Wafer Level Ball Grid Array) Technology | optical_link, laser, fiber |
| ECTC | 10.1109/ectc32696.2021.00280 | Mechanical Characterization of Benzene cyclobutene (BCB) Used in Cu/polymer Hybrid Bonding | fiber |
| ECTC | 10.1109/ectc32696.2021.00319 | Surface Activated Bonding of Glass Wafers using Oxide Intermediate Layer | optical_other |
| ECTC | 10.1109/ectc32696.2021.00341 | Multiscale Modeling on the Enhanced Heat Transfer Behavior of Thermal Interface Materials Based on Graphene | photonic |
| ECTC | 10.1109/ectc32696.2021.00350 | Flip chip interconnects based on carbon nanofibers-solder composites | fiber |
| ECTC | 10.1109/ectc32696.2021.00357 | 3D silicon photonic interconnects and integrated circuits based on phase matching | photonic, optical_link, modulator, lidar_ranging |
| IEDM | 10.1109/iedm19574.2021.9720504 | Silicon Photonics Beyond Optical Interconnects | photonic, optical_link, optical_other |
| IEDM | 10.1109/iedm19574.2021.9720521 | Enabling Device Technologies for Photonics-assisted Millimeter and Terahertz Wave Applications | photonic |
| IEDM | 10.1109/iedm19574.2021.9720552 | 3D Integration Technology for Quantum Computer based on Diamond Spin Qubits | photonic, optical_link |
| IEDM | 10.1109/iedm19574.2021.9720558 | Human Retinal Photoreceptor-Inspired Sensor with Adjustable Gain from 0.1–106 and Wide Dynamic Range Over 140dB | detector |
| IEDM | 10.1109/iedm19574.2021.9720559 | InGaAs/InP SPAD detecting single photons at 1550 nm with up to 50% efficiency and low noise | detector, fiber |
| IEDM | 10.1109/iedm19574.2021.9720560 | $1.62\mu \mathrm{m}$ Global Shutter Quantum Dot Image Sensor Optimized for Near and Shortwave Infrared | detector |
| IEDM | 10.1109/iedm19574.2021.9720563 | 3D Sequential Process Integration for CMOS Image Sensor | detector |
| IEDM | 10.1109/iedm19574.2021.9720568 | Foundry Perspectives on 2.5D/3D Integration and Roadmap | photonic |
| IEDM | 10.1109/iedm19574.2021.9720580 | Reconfigurable Si-based Active Metasurface with Ultra Low Loss and Crosstalk for LiDAR | lidar_ranging, nanophotonic_misc |
| IEDM | 10.1109/iedm19574.2021.9720592 | Highly Efficient Color Separation and Focusing in the Sub-micron CMOS Image Sensor | photonic |
| IEDM | 10.1109/iedm19574.2021.9720594 | TiOx/Ti/TiOx Film-based Waveguide Bolometric Detector for On-Chip Si Photonic Sensors | photonic, optical_other, waveguide |
| IEDM | 10.1109/iedm19574.2021.9720605 | 3.2 Megapixel 3D-Stacked Charge Focusing SPAD for Low-Light Imaging and Depth Sensing | detector, lidar_ranging |
| IEDM | 10.1109/iedm19574.2021.9720626 | Nanolasers: towards large-scale phase-locked laser arrays | laser |
| IEDM | 10.1109/iedm19574.2021.9720634 | Symmetry-Enabled New Microlasers | photonic, laser |
| IEDM | 10.1109/iedm19574.2021.9720639 | A Back Illuminated 6 µm SPAD Pixel Array with High PDE and Timing Jitter Performance | detector, lidar_ranging |
| IEDM | 10.1109/iedm19574.2021.9720650 | High Stretchability Ultralow-Power All-Printed Thin Film Transistor Amplifier on Strip-Helix-Fiber | fiber |
| IEDM | 10.1109/iedm19574.2021.9720654 | 3D Stackable Broadband Photoresponsive InGaAs Biristor Neuron for a Neuromorphic Visual System with Near 1 V Operation | optical_link |
| IEDM | 10.1109/iedm19574.2021.9720661 | Single-Chip Beam Scanner LiDAR Module for 20-m Imaging | optical_other, laser, lidar_ranging |
| IEDM | 10.1109/iedm19574.2021.9720663 | AR Glasses: Fatigue-free Optical Engines and Energy-efficient SLAM Sensors | optical_link, cpo_lpo |
| IEDM | 10.1109/iedm19574.2021.9720694 | Macroscopic-Assembled-Graphene Nanofilms/Germanium Broadband Photodetectors | optical_link, detector |
| IEDM | 10.1109/iedm19574.2021.9720697 | Quantum Photonics with SnV Centers in Diamond | photonic, optical_other, waveguide |
| IEDM | 10.1109/iedm19574.2021.9720709 | First Demonstration of Monolithic Waveguide-Integrated Group IV Multiple-Quantum-Well Photodetectors on 300 mm Si Substrate for $2\ \mu \mathrm{m}$ Optoelectronic Integrated Circuits | photonic, detector, waveguide |
| IEDM | 10.1109/iedm19574.2021.9720716 | Semiconductor Topological Nanophotonics | photonic, laser |
| ISSCC | 10.1109/isscc42613.2021.9365740 | 7.8 A 1-inch 17Mpixel 1000fps Block-Controlled Coded-Exposure Back-Illuminated Stacked CMOS Image Sensor for Computational Imaging and Adaptive Dynamic Range Control | optical_link |
| ISSCC | 10.1109/isscc42613.2021.9365746 | 8.6 A Highly Reconfigurable 40-97GS/s DAC and ADC with 40GHz AFE Bandwidth and Sub-35fJ/conv-step for 400Gb/s Coherent Optical Applications in 7nm FinFET | optical_link |
| ISSCC | 10.1109/isscc42613.2021.9365750 | 18.1 An Optically-Addressed Nanowire-Based Retinal Prosthesis with 73% RF-to-Stimulation Power Efficiency and 20nC-to-3μC Wireless Charge Telemetering | optical_control |
| ISSCC | 10.1109/isscc42613.2021.9365751 | 7.9 1/2.74-inch 32Mpixel-Prototype CMOS Image Sensor with 0.64μ m Unit Pixels Separated by Full-Depth Deep-Trench Isolation | detector |
| ISSCC | 10.1109/isscc42613.2021.9365752 | 11.1 A 1.7pJ/b 112Gb/s XSR Transceiver for Intra-Package Communication in 7nm FinFET Technology | photonic |
| ISSCC | 10.1109/isscc42613.2021.9365756 | 14.2 An Early Fusion Complementary RADAR-LiDAR TRX in 65nm CMOS Supporting Gear-Shifting Sub-cm Resolution for Smart Sensing and Imaging | lidar_ranging |
| ISSCC | 10.1109/isscc42613.2021.9365757 | 28.3 A 28μW 134dB DR 2 nd -Order Noise-Shaping Slope Light-to-Digital Converter for Chest PPG Monitoring | detector |
| ISSCC | 10.1109/isscc42613.2021.9365792 | 19.3 A MEMS-Based Dynamic Light Focusing System for Single-Cell Precision in optogenetics | optical_other, fiber |
| ISSCC | 10.1109/isscc42613.2021.9365802 | 11.6 A 100Gb/s-8.3dBm-Sensitivity PAM-4 Optical Receiver with Integrated TIA, FFE and Direct-Feedback DFE in 28nm CMOS | photonic, optical_link |
| ISSCC | 10.1109/isscc42613.2021.9365854 | 7.1 A 4-tap 3.5 μm 1.2 Mpixel Indirect Time-of-Flight CMOS Image Sensor with Peak Current Mitigation and Multi-User Interference Cancellation | lidar_ranging |
| ISSCC | 10.1109/isscc42613.2021.9365857 | 11.9 A 105Gb/s Dielectric-Waveguide Link in 130nm BiCMOS Using Channelized 220-to-335GHz Signal and Integrated Waveguide Coupler | fiber |
| ISSCC | 10.1109/isscc42613.2021.9365929 | 8.7 A 112Gb/s ADC-DSP-Based PAM-4 Transceiver for Long-Reach Applications with >40dB Channel Loss in 7nm FinFET | optical_link |
| ISSCC | 10.1109/isscc42613.2021.9365961 | 7.3 A 189×600 Back-Illuminated Stacked SPAD Direct Time-of-Flight Depth Sensor for Automotive LiDAR Systems | detector, lidar_ranging |
| ISSCC | 10.1109/isscc42613.2021.9365975 | 11.2 A 26.5625-to-106.25Gb/s XSR SerDes with 1.55pJ/b Efficiency in 7nm CMOS | optical_link, cpo_lpo |
| ISSCC | 10.1109/isscc42613.2021.9365977 | 7.5 A 250fps 124dB Dynamic-Range SPAD Image Sensor Stacked with Pixel-Parallel Photon Counter Employing Sub-Frame Extrapolating Architecture for Motion Artifact Suppression | detector |
| ISSCC | 10.1109/isscc42613.2021.9366004 | 19.1 Optical Phased-Array FMCW LiDAR with On-Chip Calibration | optical_other, lidar_ranging |
| ISSCC | 10.1109/isscc42613.2021.9366010 | 7.4 A 256×128 3D-Stacked (45nm) SPAD FLASH LiDAR with 7-Level Coincidence Detection and Progressive Gating for 100m Range and 10klux Background Light | detector, lidar_ranging |
| ISSCC | 10.1109/isscc42613.2021.9366022 | 7.2 A 48×40 13.5mm Depth Resolution Flash LiDAR Sensor with In-Pixel Zoom Histogramming Time-to-Digital Converter | detector, lidar_ranging |
| ISSCC | 10.1109/isscc42613.2021.9366035 | 28.2 A 400-to-1000nm 24μ W Monolithic PPG Sensor with 0.3A/W Spectral Responsivity for Miniature Wearables | detector |
| ISSCC | 10.1109/isscc42613.2021.9366060 | 1.1 Unleashing the Future of Innovation | photonic |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492328 | A CMOS LiDAR Sensor with Pre-Post Weighted-Histogramming for Sunlight Immunity Over 105 klx and SPAD-based Infinite Interference Canceling | detector, lidar_ranging |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492337 | First InGaAs/InAlAs Single-Photon Avalanche Diodes (SPADs) Heterogeneously Integrated with Si Photonics on SOI Platform for 1550 nm Detection | photonic, detector |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492339 | Development of Advanced Inter-Color-Filter Grid on Sub-Micron-Pixel CMOS Image Sensor for Mobile Cameras with High Sensitivity and High Resolution | optical_other |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492349 | 106 Gb/s PAM-4 Transmitter With 2.1 Vppd Swing in 7nm FinFET Process | laser |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492356 | On-Silicon Photonic Integrated Circuit toward On-chip Interconnection and Distributed Computing | photonic |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492371 | First Demonstration of Waveguide-Coupled Ge0.92Sn0.08/Ge Multiple-Quantum-Well Photodetector on the SOI Platform for 2-μm Wavelength Optoelectronic Integrated Circuit | photonic, detector |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492373 | Bandgap-tunable III‐V‐OI Photonics Platform with Quantum Well Intermixing for Versatile Active-passive Integration of Chip-scale Photonic Integrated Circuits | photonic, optical_other |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492382 | Monolithic Microring-based WDM Optical I/O for Heterogeneous Computing | optical_link, cpo_lpo, wdm |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492412 | Fully Integrated Electronic-Photonic Ultrasound Receiver Array for Endoscopic Imaging Applications in a Zero-Change 45nm CMOS-SOI Process | photonic, wdm, fiber |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492486 | Silicon Photonic Micro-Ring Modulator-based 4 x 112 Gb/s O-band WDM Transmitter with Ring Photocurrent-based Thermal Control in 28nm CMOS | photonic, cpo_lpo, wdm, modulator |
| VLSI Symposia | 10.23919/vlsicircuits52068.2021.9492495 | Graphene electro-absorption modulators integrated at wafer-scale in a CMOS fab | photonic, modulator |
| VLSI Symposia | vlsit-toc:2021:p0033 | FIRST INGAAS/INALAS SINGLE-PHOTON AVALANCHE DIODES (SPADS) HETERO INTEGRATED WITH SI PHOTONICS ON SOI PLATFORM FOR 1550 NM DETECTION | photonic, detector |

## Non-paper rule counts

| Rule | Records |
|---|---|
| no_author_no_abstract | 21 |
| title | 76 |
