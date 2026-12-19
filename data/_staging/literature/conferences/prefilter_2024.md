# Conference prefilter 2024 (DevLog-043)

Written by `scripts/conf_prefilter.py --year 2024` from the git-ignored pool `cache/literature/pool/conferences_<key>_2024.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component rows); candidates go to LLM scoring.

| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |
|---|---|---|---|---|---|---|---|---|
| OFC | whole | 765 | 0 | 0 | 0 | 5 | 760 | 1 |
| ECOC | whole | 516 | 0 | 0 | 0 | 1 | 515 | 515 |
| CLEO | whole | 1907 | 0 | 0 | 0 | 4 | 1903 | 1 |
| CLEO-PR | whole | 547 | 2 | 4 | 0 | 1 | 540 | 1 |
| ACP | whole | 637 | 0 | 0 | 0 | 2 | 635 | 0 |
| Advanced Photonics Congress | whole | 361 | 0 | 1 | 0 | 0 | 360 | 13 |
| IPC | whole | 305 | 0 | 5 | 0 | 1 | 299 | 0 |
| Silicon Photonics Conference | whole | 129 | 0 | 1 | 0 | 1 | 127 | 0 |
| ISSCC | topic | 319 | 0 | 37 | 259 | 0 | 23 | 0 |
| IEDM | topic | 277 | 0 | 0 | 248 | 2 | 27 | 0 |
| VLSI Symposia | topic | 249 | 0 | 0 | 234 | 0 | 15 | 0 |
| ECTC | topic | 391 | 1 | 9 | 339 | 5 | 37 | 0 |
| Total | | 6403 | 3 | 57 | 1080 | 22 | 5241 | 531 |

Scoring batches: 35 (target size 150, conferences interleaved), `cache/literature/conf_scoring/2024/batch_NN.jsonl`.

Pool units read: `acp_ieee_cr`, `apc_cr`, `cleo_cr`, `cleopr`, `ecoc_toc2024`, `ectc`, `iedm`, `ipc`, `isscc`, `isscc_cr`, `ofc_cr`, `siphotonics`, `vlsi`.

## In atlas (22; not scored)

| Conference | Id | Title | Match |
|---|---|---|---|
| ACP | 10.1109/acp/ipoc63121.2024.10809892 | Ultralow-Loss Micro-Transfer Printed Thin-Film Lithium Niobate on Silicon Nitride Coupler | doi:lit:su2024 |
| ACP | 10.1109/acp/ipoc63121.2024.10809894 | The Demonstration of 100 Gb/s per Lane Optical Switching Network Enhanced with an Adaptive Time-Slot Allocation Mechanism | doi:lit:yang2024d |
| CLEO | 10.1364/cleo_at.2024.am4j.4 | 110-GHz bandwidth integrated lithium niobate modulator without direct lithium niobate etching | doi:eo:qi2024 |
| CLEO | 10.1364/cleo_at.2024.jw2a.21 | Backward wave optical parametric oscillation in a waveguide | title:lit:mutter2024 |
| CLEO | 10.1364/cleo_si.2024.sf1m.2 | Foundry-fabricated Visible-Wavelength Polarization Splitter and Rotator on a Silicon Nitride-on-Insulator Platform | doi:lit:sundaram2024 |
| CLEO | 10.1364/cleo_si.2024.sm2d.2 | A sub-volt near-IR lithium tantalate electro-optic modulator | doi:eo:powell2024 |
| CLEO-PR | 10.1109/cleo-pr60912.2024.10676772 | Photonic Neural Network Fabricated on Thin Film Lithium Niobate for High-Fidelity and Power-Efficient Matrix Computation | title:lit:zheng2024 |
| ECOC | ecoc-toc:2024:p0214 | Integrated passive nonlinear optical isolators | title:lit:white2022 |
| ECTC | 10.1109/ectc51529.2024.00022 | High Density Integration of Silicon Photonic Chiplets for 51.2T Co-packaged Optics | doi:lit:kannan2024 |
| ECTC | 10.1109/ectc51529.2024.00023 | Ultra Low-Loss Ion-Exchange Waveguides in Optimized Alkali Glass for Co-Packaged Optics | doi:pk:ectc51529.2024.00023 |
| ECTC | 10.1109/ectc51529.2024.00144 | High Bandwidth and Energy Efficient Electrical-Optical System Integration Using COUPE Technology | doi:pk:ectc51529.2024.00144 |
| ECTC | 10.1109/ectc51529.2024.00227 | Collective die-to-wafer assembly process for optically interconnected System-on-wafer | doi:pk:ectc51529.2024.00227 |
| ECTC | 10.1109/ectc51529.2024.00229 | Scalable Fabrication of 3D Optical Re-distribution for Co-Packaged Optics using an Developed Nanoimprint Stepper | doi:pk:ectc51529.2024.00229 |
| IEDM | 10.1109/iedm50854.2024.10873369 | Silicon Photonics Platform for Next Generation Data Communication Technologies | doi:lit:yeh2024 |
| IEDM | 10.1109/iedm50854.2024.10873440 | Ultra-Low Temperature Characterization of Fully-Integrated III-V Photodetectors for Quantum Networks | doi:lit:iadanza2024 |
| IPC | 10.1109/ipc60965.2024.10799745 | Optical Hybrids using 3×3 and 4×4 MMIs with Low Phase Errors at Wavelengths around 850 nm | doi:lit:kandil2024 |
| OFC | 10.1364/ofc.2024.m1d.1 | CW-WDM MSA compatible 100-mW (up to 50°C), 400-GHz spacing highly-reliable CW-DFB 8-channel laser array | doi:lit:hatai2024 |
| OFC | 10.1364/ofc.2024.m1d.3 | Development of High-Power DFB Lasers with High Reliability | doi:lit:mao2024 |
| OFC | 10.1364/ofc.2024.m1j.5 | Low-loss and broadband adiabatic polarization splitter rotator on a CMOS-integrated silicon photonics platform | doi:lit:lee2024 |
| OFC | 10.1364/ofc.2024.m3b.1 | Photonic Lanterns, 3-D Waveguides, Multiplane Light Conversion, and Other Components That Enable Space-Division Multiplexing | title:lit:fontaine2022 |
| OFC | 10.1364/ofc.2024.tu2d.7 | High Speed InP Modulator for Beyond 200 Gbaud | doi:eo:ogiso2024 |
| Silicon Photonics Conference | 10.1109/siphotonics60897.2024.10543289 | On-Chip Monolithic Integration of QD Lasers Coupled to Foundry-Processed SiN Waveguides on 300 mm SOI Wafer | doi:lit:feng2024 |

## Topic-filtered conferences: candidates

Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.

| Conference | Id | Title | Hits |
|---|---|---|---|
| ECTC | 10.1109/ectc51529.2024.00024 | A surface-mount photonic package with a photonic-wire-bonded glass interposer as a hybrid integration platform for co-packaged optics | photonic, optical_link, optical_other, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51529.2024.00025 | Development of all-photonics-function embedded package substrate using 2.3D RDL interposer for co-packaged optics | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51529.2024.00026 | Advanced 3D Packaging of 3.2Tbs Optical Engine for Co-packaged Optics (CPO) in Hyperscale Data Center Networks | photonic, optical_link, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51529.2024.00027 | 3D-printed Beam Expanding Lens for Chip to Fiber Vertical Coupling | photonic, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51529.2024.00028 | Characterization of QSFP and OSFP CPO ELS modules employing an 8-channel CWDM TOSA in practical air-cooling conditions | optical_link, cpo_lpo, wdm, laser |
| ECTC | 10.1109/ectc51529.2024.00037 | Ferrite-Based NFC Antenna and Sensor Package Module Development for Implantable Continuous Glucose Monitor | optical_other, detector |
| ECTC | 10.1109/ectc51529.2024.00041 | Using Flexible Hybrid Electronics on a Miniaturized Non-invasive Bio-optical Sensor For Hemoglobin Detection | optical_other, fiber |
| ECTC | 10.1109/ectc51529.2024.00066 | IR Laser Debond From Silicon Carrier Wafers With Inorganic Thin Film Release Layers for High-Density 2.5D and 3D Integration | optical_other |
| ECTC | 10.1109/ectc51529.2024.00099 | Zero-misalignment Technology Achieves 333 IO/mm/layer on Mold | photonic |
| ECTC | 10.1109/ectc51529.2024.00122 | High-Performance Polymer Microwave Fiber Coupler in eWLB Package for Sub-THz Communication | fiber |
| ECTC | 10.1109/ectc51529.2024.00160 | Simulation and Metrological Applications for RDL Patterning Development of Glass Substrate | cpo_lpo |
| ECTC | 10.1109/ectc51529.2024.00185 | Fiber array attach for co-packaged optics: high volume production process control and performance | photonic, optical_link, optical_other, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51529.2024.00186 | Photonic building blocks for board-level disaggregation in hyperscale systems | photonic, optical_link, optical_other, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51529.2024.00187 | Interfacing silicon photonics for CPO | photonic, optical_link, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51529.2024.00188 | High Power Performance Assessment of Low-Loss Spot Size Converter based on Self-aligned Passive Fiber Attach Process | fiber |
| ECTC | 10.1109/ectc51529.2024.00189 | A Compact, High Performance Passive Optical Network Transceiver Integration Approach | optical_link, optical_other, fiber |
| ECTC | 10.1109/ectc51529.2024.00190 | Hybrid Integrated Chip-Scale Laser Systems Based on Automated Assembly | photonic, laser, nanophotonic_misc |
| ECTC | 10.1109/ectc51529.2024.00201 | Fan-Out Embedded Bridge Structure for CoPackaged Optics Characterization and Evaluation | photonic, cpo_lpo |
| ECTC | 10.1109/ectc51529.2024.00211 | A study about direct laser reflow for forming stable and reliable C4 bump interfaces on semiconductor substrates for Flip Chip applications | optical_other, fiber |
| ECTC | 10.1109/ectc51529.2024.00226 | Packaged Tunable Single Mode III-V Laser Hybrid Integrated on a Silicon Photonic Integrated Chip using Photonic Wire Bonding | photonic, laser, fiber |
| ECTC | 10.1109/ectc51529.2024.00228 | A Compact Wafer-Level Heterogeneously Integrated Scalable Optical Transceiver for Data Centers | photonic, optical_link, nanophotonic_misc |
| ECTC | 10.1109/ectc51529.2024.00230 | Laser Attach Process Development and Material Selection | photonic, laser |
| ECTC | 10.1109/ectc51529.2024.00231 | Ultra-Compact Computing at the Edge Involving Unobtrusively Small Sub-millimeter Heterogeneous Integration Packaging | session |
| ECTC | 10.1109/ectc51529.2024.00278 | Polymer Waveguides for Co-Packaged Optics | optical_other, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51529.2024.00280 | Development of robust and cost-effective electrical & optical interconnect solution for high performance silicon photonic applications | photonic, optical_link |
| ECTC | 10.1109/ectc51529.2024.00286 | Power Supply Design and Power Management in Complex System Design: Co-Packaged Optics-FPGA 3D SIP Module | optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51529.2024.00287 | On-package Additively Manufactured Chemiresistive Sensors for Smart Agriculture: Detection of Airborne Sex Pheromone of Domestic Silk Moths | fiber |
| ECTC | 10.1109/ectc51529.2024.00297 | Ultimate Wafer-level Lens Integration and Optimization for High-end Active Pixel Sensor Application | nanophotonic_misc |
| ECTC | 10.1109/ectc51529.2024.00298 | Microprinting process development enabling cost effective, high density and flexible electro-optical integration | photonic, optical_link |
| ECTC | 10.1109/ectc51529.2024.00300 | Additive manufacturing of high-density (2.5 micrometer L/S) Ag-Cu stacked interconnects on organic substrates | photonic |
| ECTC | 10.1109/ectc51529.2024.00303 | Influence of Stiffener Design on Co-Packaged Optics (CPO) 2.5D Heterogeneous Packages | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51529.2024.00316 | Characterization of 224 Gbps/lambda Interconnects in Co-Packaged Optics for Hyperscale Data Centers and AI/ML Clusters | optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51529.2024.00319 | Room Temperature Bonding of CVD Polycrystalline Diamond Wafers to Semiconductor and Piezo-electric Single Crystalline Wafers | modulator |
| ECTC | 10.1109/ectc51529.2024.00366 | Packaging of Photonic Neural Network Accelerators | photonic |
| ECTC | 10.1109/ectc51529.2024.00376 | Fabrication and Packaging of a Heterogeneously Integrated, Flexible Micro-display and Optical Modeling for Quantum Dot Integration | optical_other |
| ECTC | 10.1109/ectc51529.2024.00379 | Hybrid Interconnect Infrastructure for Inter-Chiplet Communication in Wafer-Scale Systems | photonic |
| ECTC | 10.1109/ectc51529.2024.00389 | Effective heat dissipation of white laser diodes by welding metallized phosphor-sapphire | laser |
| IEDM | 10.1109/iedm50854.2024.10873000 | Pseudo-Direct LiDAR by Deep-Learning-Assisted High-Speed Multi-Tap Charge Modulators | lidar_ranging |
| IEDM | 10.1109/iedm50854.2024.10873320 | Highly-Sensitive Free-Standing Waveguide-Integrated Bolometer on Germanium-on-Insulator Platform for Mid-Infrared on-Chip Spectroscopy | optical_other |
| IEDM | 10.1109/iedm50854.2024.10873329 | Quantum-Confined-Traps-Assisted Carrier-Multiplication-Enabled Photodetector and Arrays for Smart Visualization and High-Quality Imaging | photonic, detector |
| IEDM | 10.1109/iedm50854.2024.10873341 | 2D PtSe2 Enabled Self-Powered Wireless All-in-One Transceiver-Sensor Devices | detector |
| IEDM | 10.1109/iedm50854.2024.10873371 | Low Dark Noise and 8.5k e− Full Well Capacity in a 2-Layer Transistor Stacked 0.8μ m Dual Pixel CIS with Intermediate Poly-Si Wiring | detector |
| IEDM | 10.1109/iedm50854.2024.10873380 | Advanced Metal-Assisted Chemical Etching Using HF Vapor and Ozone for MEMS Process | detector |
| IEDM | 10.1109/iedm50854.2024.10873395 | Lead-Free Quantum Dot Photodiodes for Next Generation Short Wave Infrared Optical Sensors | optical_other, detector |
| IEDM | 10.1109/iedm50854.2024.10873429 | Neuropixels Probe: A 130nm/55nm CMOS-Based Integrated Multimodal Microsystems Technology Platform for Large Scale Brain Wide Recording | photonic |
| IEDM | 10.1109/iedm50854.2024.10873444 | Scintillator-Free Electron Detection and Counting Using Single-Photon Avalanche Diodes | detector |
| IEDM | 10.1109/iedm50854.2024.10873445 | Integrated Quantum Dot Lasers and High Capacity Silicon Photonic Integrated Circuits | photonic, optical_link, laser, waveguide |
| IEDM | 10.1109/iedm50854.2024.10873455 | Predefined Novel Piezo-On-Insulator (PN-POI) Substrates for 5G/6G Acoustic Devices | modulator |
| IEDM | 10.1109/iedm50854.2024.10873462 | A 2.1-ns Dead Time 5-μm Single Photon Avalanche Diode with 2-Layer Transistor Pixel Technology | detector, lidar_ranging |
| IEDM | 10.1109/iedm50854.2024.10873463 | A High-Performance 2.2μm 1-Layer Pixel Global Shutter CMOS Image Sensor for Near-Infrared Applications | optical_other |
| IEDM | 10.1109/iedm50854.2024.10873466 | Parallel In-Memory Dot Product Engine Using Non-Volatile Ferroelectric Microring Resonator Weight Bank for High-Throughput Parallel Photonic Convolutional Accelerator | photonic, wdm |
| IEDM | 10.1109/iedm50854.2024.10873484 | Semiconductor Industry Outlook and New Technology Frontiers | photonic |
| IEDM | 10.1109/iedm50854.2024.10873486 | A Color Image Sensor Using $1.0-\mu \mathrm{m}$ Organic Photoconductive Film Pixels Stacked on $4.0-\mu \mathrm{m}$ Si Pixels for Near-Infrared Time-of-Flight Depth Sensing | detector, lidar_ranging |
| IEDM | 10.1109/iedm50854.2024.10873489 | Multi-Modal Full-Area High-Resolution Human-Machine Interactive Surface with 3D Stacking of IGZO TFT Active-Matrix Capacitive and Optical Sensing Arrays | detector |
| IEDM | 10.1109/iedm50854.2024.10873506 | Polarization Enhanced GaN Complementary Logic Circuits with Short Propagation Delay | photonic |
| IEDM | 10.1109/iedm50854.2024.10873527 | Exploration and Analysis of Metallic, Optical, and Superconducting Cryo-Interconnects for Large-Scale Quantum Computers | fiber |
| IEDM | 10.1109/iedm50854.2024.10873529 | Scalable Classical and Quantum Photonics | photonic, optical_link |
| IEDM | 10.1109/iedm50854.2024.10873542 | Non-Intrusive and Precise Electric Field Sensing of High-Field Electron Devices by Franz-Keldysh Effect | photonic |
| IEDM | 10.1109/iedm50854.2024.10873544 | First Photon-Trapping InGaAs Avalanche Photodiode and its Integration on the SOI Platform | photonic, detector, nanophotonic_misc |
| IEDM | 10.1109/iedm50854.2024.10873551 | Achieving Over 2800% Superadditive Visual-Audio Multisensory Integration in-Situ Ferroelectric-Semiconducting Transistor for Fuzzy Subject Detection | detector |
| IEDM | 10.1109/iedm50854.2024.10873552 | Novel Parallel Digital Optical Computing System (DOC) for Generative A.I | photonic, optical_link |
| IEDM | 10.1109/iedm50854.2024.10873558 | A 58×60 π/2-Resolved Integrated Phase Modulator and Sensor with Intra-Pixel Processing | optical_other |
| IEDM | 10.1109/iedm50854.2024.10873587 | Performance Optimization of GaN Based Optically Triggered Transistors | optical_control, detector |
| IEDM | 10.1109/iedm50854.2024.10873589 | EPIC-BOE: An Electronic-Photonic Chiplet Integration Technology with IC Processes for Broadband Optical Engine Applications | photonic, optical_link, cpo_lpo, waveguide, fiber |
| ISSCC | 10.1109/isscc49657.2024.10454268 | 24.1 A 90-to-180GHz APD-Integrated Transmitter Achieving 18dBm Psat in 28nm CMOS | detector |
| ISSCC | 10.1109/isscc49657.2024.10454275 | 7.1 A 2.69pJ/b 212Gb/s DSP-Based PAM-4 Transceiver for Optical Direct-Detect Application in 5nm FinFET | optical_link |
| ISSCC | 10.1109/isscc49657.2024.10454359 | 31.7 A 3.6W 16V-Output 180ns-Response-Time 94%-Efficiency SC Sigma Converter with Output Impedance Compensation and Ripple Mitigation for LiDAR Driver Applications | detector, lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454370 | 24.4 Sub-THz Ruler: Spectral Bistability in a 235GHz Self-Injection-Locked Oscillator for Agile and Unambiguous Ranging | lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454374 | 20.6 LSPU: A Fully Integrated Real-Time LiDAR-SLAM SoC with Point-Neural-Network Segmentation and Multi-Level kNN Acceleration | lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454379 | 17.7 Droplet Microfluidics Co-Designed with Real-Time CMOS Luminescence Sensing and Impedance Spectroscopy of 4nL Droplets at a 67mm/s Velocity | optical_other |
| ISSCC | 10.1109/isscc49657.2024.10454400 | 25.1 Short-Reach Silicon Photonic Interconnects with Quantum Dot Mode Locked Laser Comb Sources | photonic, optical_link, optical_other, wdm, laser, modulator, detector, fiber |
| ISSCC | 10.1109/isscc49657.2024.10454418 | 7.7 A 2.16pJ/b 112Gb/s PAM-4 Transceiver with Time-Interleaved 2b/3b ADCs and Unbalanced Baud-Rate CDR for XSR Applications in 28nm CMOS | optical_link, cpo_lpo |
| ISSCC | 10.1109/isscc49657.2024.10454435 | 8.5 A 6nA Fully-Autonomous Triple-Input Hybrid-Inductor-Capacitor Multi-Output Power Management System with Multi-Rail Energy Sharing, All-Rail Cold Startup, and Adaptive Conversion Control for mm-scale Distributed Systems | fiber |
| ISSCC | 10.1109/isscc49657.2024.10454444 | 25.2 Extreme Wave-Based Metastructures | photonic, optical_link |
| ISSCC | 10.1109/isscc49657.2024.10454448 | 6.10 A 1/1.56-inch 50Mpixel CMOS Image Sensor with 0.5μm pitch Quad Photodiode Separated by Front Deep Trench Isolation | optical_other, detector |
| ISSCC | 10.1109/isscc49657.2024.10454449 | 6.11 A 320x240 CMOS LiDAR Sensor with 6-Transistor nMOS-Only SPAD Analog Front-End and Area-Efficient Priority Histogram Memory | laser, detector, lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454455 | 18.2 A 4x64Gb/s NRZ 1.3pJ/b Co-Packaged and Fiber-Terminated 4-Ch VCSEL-Based Optical Transmitter | optical_link, optical_other, cpo_lpo, laser, fiber |
| ISSCC | 10.1109/isscc49657.2024.10454456 | ISSCC 2024 Session 18 Overview: High-Performance Optical Transceivers | optical_link, cpo_lpo, laser, fiber |
| ISSCC | 10.1109/isscc49657.2024.10454461 | 6.8 A 256×192-Pixel 30fps Automotive Direct Time-of-Flight LiDAR Using 8× Current-Integrating-Based TIA, Hybrid Pulse Position/Width Converter, and Intensity/CNN-Guided 3D Inpainting | lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454469 | 6.5 A 0.5° - Resolution Hybrid Dual-Band Ultrasound Imaging SoC for UAV Applications | lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454470 | 6.7 A 160×120 Flash LiDAR Sensor with Fully Analog-Assisted In- Pixel Histogramming TDC Based on Self-Referenced SAR ADC | detector, lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454479 | 6.9 A 0.35V 0.367TOPS/W Image Sensor with 3-Layer Optical-Electronic Hybrid Convolutional Neural Network | optical_link |
| ISSCC | 10.1109/isscc49657.2024.10454480 | 18.3 An 8b 160GS/s 57GHz Bandwidth Time-Interleaved DAC and Driver-Based Transmitter with Adaptive Calibration for 800Gb/s Coherent Optical Applications in 5nm | optical_link |
| ISSCC | 10.1109/isscc49657.2024.10454486 | 33.10 A 2.7ps-ToF-Resolution and 12.5mW Frequency-domain NIRS Readout IC with Dynamic Light Sensing Frontend and Cross-Coupling-Free Inter-Stabilized Data Converter | lidar_ranging |
| ISSCC | 10.1109/isscc49657.2024.10454488 | ISSCC 2024 Session 12 Overview: Electromagnetic Interface ICs for Information and Power Transfer | photonic |
| ISSCC | 10.1109/isscc49657.2024.10454499 | 18.1 A 600Gb/s DP-QAM64 Coherent Optical Transceiver Frontend with 4x105GS/s 8b ADC/DAC in 16nm CMOS | optical_link |
| ISSCC | 10.1109/isscc49657.2024.10454519 | 12.1 Monolithically Integrated Sub-63 fJ/b 8-Channel 256Gb/s Optical Transmitter with Autonomous Wavelength Locking in 45nm CMOS SOI | photonic, optical_link, wdm |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631325 | A 30fps $\mathbf{64}\times \mathbf{64}$ CMOS Flash LiDAR Sensor with Push-Pull Analog Counter Achieving 0.1% Depth Uncertainty at 70m Detection Range | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631327 | A 4×50Gb/s NRZ 1.5pJ/b Co-Packaged and Fiber-Terminated 4-Channel Optical RX | cpo_lpo, laser, fiber |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631357 | Photonics-Electronics Convergence Technology to Accelerate IOWN | photonic, optical_link |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631388 | High-Resolution and Compact Integrated FMCW-LiDAR Chip with 128 Channels of Slow Light Grating Antennas | photonic, optical_other, lidar_ranging, nanophotonic_misc |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631424 | 3D-Stacked 1Megapixel Time-Gated SPAD Image Sensor with 2D Interactive Gating Network for Image Alignment-Free Sensor Fusion | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631452 | A 76×55 X-Ray Energy Binning Dosimeter for Closed-Loop Cancer Radiotherapy | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631458 | A 336 x 240 Backside-Illuminated 3D-Stacked 7μm SPAD for LiDAR Sensor with PDE 28% at 940nm and under 0.4% Depth Accuracy Up to 10m | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631473 | An 11.4mm2 40.2Gbps 17.4pJ/b/Iteration Soft-Decision Open Forward Error Correction Decoder for Optical Communications | optical_link |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631475 | Mobility Evolution: Electrification and Automation | lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631499 | A Digital Dynamic Vision Sensor with SPAD Pixels and Multi-Event Generation for Motion/Vibration-Adaptive Detection | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631502 | A 48-Gb/s Half-Rate PAM4 Optical Receiver with 0.27-pJ/bit TIA Efficiency, 1.28-pJ/bit RX Efficiency, and 0.06-mm2 area in 28-nm CMOS | optical_link, detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631519 | A 7.2inch 5.5Mpixel 600mW SPAD X-Ray Detector with 116.7 dB Dynamic Range | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631547 | A 256Gbps Microring-Based WDM Transceiver with Error-Free Wide Temperature Operation for Co-Packaged Optical I/O Chiplets | optical_link, optical_other, cpo_lpo, wdm, fiber |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631549 | A 800Gb/s Transceiver for PAM-4 Optical Direct-Detection Applications in 5nm FinFet Process | photonic, optical_link, laser |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46783.2024.10631557 | A 512×512 SPAD Laser Speckle Autocorrelation Imager in Stacked 65/40nm CMOS | detector |

## Non-paper rule counts

| Rule | Records |
|---|---|
| no_author_no_abstract | 24 |
| title | 33 |
