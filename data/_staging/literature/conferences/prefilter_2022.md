# Conference prefilter 2022 (DevLog-043)

Written by `scripts/conf_prefilter.py --year 2022` from the git-ignored pool `cache/literature/pool/conferences_<key>_2022.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component rows); candidates go to LLM scoring.

| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |
|---|---|---|---|---|---|---|---|---|
| OFC | whole | 531 | 0 | 1 | 0 | 5 | 525 | 0 |
| ECOC | whole | 456 | 0 | 0 | 0 | 3 | 453 | 453 |
| CLEO | whole | 1899 | 1 | 0 | 0 | 5 | 1893 | 2 |
| CLEO-PR | whole | 1465 | 642 | 6 | 0 | 0 | 817 | 0 |
| ACP | whole | 562 | 0 | 2 | 0 | 0 | 560 | 1 |
| Advanced Photonics Congress | whole | 693 | 0 | 0 | 0 | 0 | 693 | 0 |
| IPC | whole | 297 | 0 | 4 | 0 | 1 | 292 | 0 |
| ISSCC | topic | 283 | 1 | 57 | 205 | 0 | 20 | 0 |
| IEDM | topic | 229 | 0 | 3 | 210 | 0 | 16 | 0 |
| VLSI Symposia | topic | 214 | 0 | 3 | 193 | 3 | 15 | 0 |
| ECTC | topic | 369 | 0 | 10 | 337 | 1 | 21 | 0 |
| Total | | 6998 | 644 | 86 | 945 | 18 | 5305 | 456 |

Scoring batches: 36 (target size 150, conferences interleaved), `cache/literature/conf_scoring/2022/batch_NN.jsonl`.

Pool units read: `acp_ieee`, `apc_cr`, `cleo_cr`, `cleopr`, `ecoc_toc2022`, `ectc`, `iedm`, `ipc`, `isscc`, `ofc_cr`, `vlsi`.

## In atlas (18; not scored)

| Conference | Id | Title | Match |
|---|---|---|---|
| CLEO | 10.1364/cleo_qels.2022.ff4j.4 | Ultra-broadband quadrature squeezing with thin-film lithium niobate nanophotonics | title:lit:chen2022j |
| CLEO | 10.1364/cleo_si.2022.sf1c.2 | Compact, spatial-mode-interaction-free, ultralow-loss, nonlinear photonic integrated circuits | title:lit:ji2022a |
| CLEO | 10.1364/cleo_si.2022.sm5k.1 | Integrated Passive Nonlinear Optical Isolators | title:lit:white2022 |
| CLEO | 10.1364/cleo_si.2022.ss2d.3 | High Power CW Laser for Co-Packaged Optics | doi:lit:zhou2022b |
| CLEO | 10.1364/cleo_si.2022.sth4g.3 | Fully Tunable Sagnac Loop Reflector with 0.1 µW Static Power Silicon Photonic MEMS | doi:lit:her2022 |
| ECOC | ecoc-toc:2022:p0421 | Demonstration of a Single-Mode Expanded-Beam Connectorized Module for Photonic Integrated Circuits | title:lit:gradkowski2023 |
| ECOC | ecoc-toc:2022:p1335 | Design and Fabrication of Three-Dimensional Polymer Optical Waveguide-based Fan-in/out Device for Multicore Fibers | title:lit:yamaguchi2022 |
| ECOC | ecoc-toc:2022:p1410 | Compact, Spatial-Mode-interaction-free, Ultralow-loss, Nonlinear Photonic Integrated Circuits | title:lit:ji2022a |
| ECTC | 10.1109/ectc51906.2022.00072 | Optical performance and reliability assessment from self-aligned single mode fiber attach for O-band silicon photonics platform | doi:pk:ectc51906.2022.00072 |
| IPC | 10.1109/ipc53466.2022.9975711 | Compact Inverse Designed Integrated 1 x 3 Silicon Nitride Balanced Optical Power Splitter | doi:lit:slaby2022 |
| OFC | 10.1364/ofc.2022.m3z.6 | Optical Field Characterization using Off-axis Digital Holography | doi:lit:heide2022 |
| OFC | 10.1364/ofc.2022.m4d.3 | Over 100 mW Uncooled Operation of SOA-integrated 1.3-µm Highly Reliable CW-DFB Laser | doi:lit:yokokawa2022 |
| OFC | 10.1364/ofc.2022.th1e.4 | Fully Integrated Solid-State LiDAR Transmitter on a Multi-Layer Silicon-Nitride-on-Silicon Photonic Platform | title:lit:xu2022a |
| OFC | 10.1364/ofc.2022.tu2e.5 | Demonstration of a hybrid III-V/Si multi-wavelength DFB laser for high-bandwidth density I/O applications | doi:lit:kumar2022a |
| OFC | 10.1364/ofc.2022.w3d.1 | High Performance Avalanche Photodiode in a Monolithic Silicon Photonics Technology | doi:lit:chowdhury2022 |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830262 | First Demonstration of Fully CMOS-compatible Non-volatile Programmable Photonic Switch Enabled by Ferroelectric-SOI Waveguide for Next Generation Photonic Integrated Circuit | doi:lit:chen2022 |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830294 | First Monolithic Integration of Group IV Waveguide Photodetectors and Modulators on 300 mm Si Substrates for 2-μm Wavelength Optoelectronic Integrated Circuit | doi:lit:wang2022a |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830481 | First Si-Waveguide-Integrated InGaAs/InAlAs Avalanche Photodiodes on SOI Platform | doi:lit:zhang2022e |

## Topic-filtered conferences: candidates

Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.

| Conference | Id | Title | Hits |
|---|---|---|---|
| ECTC | 10.1109/ectc51906.2022.00014 | Advanced Packaging Technologies for Copackaged Optics | optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51906.2022.00037 | Collective Die-to-Wafer Self-Assembly for High Alignment Accuracy and High Throughput 3D Integration | photonic |
| ECTC | 10.1109/ectc51906.2022.00071 | Demonstration of Fan-out Silicon Photonics Module for Next Generation Co-Packaged Optics (CPO) Application | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51906.2022.00073 | Optical fiber pigtails integration in co-package | photonic, optical_other, fiber |
| ECTC | 10.1109/ectc51906.2022.00074 | A Novel Packaging Platform for High-Performance Optical Engines in Hyperscale Data Center Applications | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51906.2022.00075 | Advanced 2.5D and 3D packaging technologies for next generation Silicon Photonics in high performance networking applications | photonic, cpo_lpo |
| ECTC | 10.1109/ectc51906.2022.00076 | 90-degree bent core polymer optical waveguide coupler for low loss lens-less light coupling between laser / photodetector and fiber | optical_link, optical_other, cpo_lpo, laser, detector, waveguide, fiber |
| ECTC | 10.1109/ectc51906.2022.00077 | Lossless High-speed Silicon Photonic MZI switch with a Micro-Transfer-Printed III-V amplifier | photonic, optical_other |
| ECTC | 10.1109/ectc51906.2022.00102 | Heterogeneous Integration by the 3D Stacking of Thin Silicon Die | optical_other, detector |
| ECTC | 10.1109/ectc51906.2022.00123 | Investigation Of Stress Generated By Interconnection Processes With Micro-Raman Spectroscopy (μRS) | photonic |
| ECTC | 10.1109/ectc51906.2022.00189 | Process-Reliability Relationships of SnBiAg and SnIn Solders for Component Attachment on Flexible Direct-Write Additive Circuits in Wearable Applications | photonic |
| ECTC | 10.1109/ectc51906.2022.00207 | Photonic Debond: Scalability and Advancements | photonic |
| ECTC | 10.1109/ectc51906.2022.00216 | Package Design and Measurements for Radar Emulator using Accelerators and Photonics | photonic, optical_other, fiber |
| ECTC | 10.1109/ectc51906.2022.00225 | Room-Temperature Cu Direct Bonding Technology Enabling 3D Integration with Micro-LEDs | microled_link |
| ECTC | 10.1109/ectc51906.2022.00248 | Self-healing of Interconnect Cracks for Reliable and Defect-Free Smart Manufacturing of Flexible Packages | photonic |
| ECTC | 10.1109/ectc51906.2022.00270 | Low cost copper based sintered interconnect material for optoelectronics packaging | photonic |
| ECTC | 10.1109/ectc51906.2022.00294 | Heterogeneously Integrated Quantum Chip Interposer Packaging | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51906.2022.00295 | System-level verification of a packaged silicon photonics-based transceiver | photonic, optical_link, optical_other, detector |
| ECTC | 10.1109/ectc51906.2022.00298 | New Packaging Technology for Disruptive 1- and 2- Dimensional VCSEL Arrays and Their Electro- Optical Performance and Applications | photonic, laser |
| ECTC | 10.1109/ectc51906.2022.00316 | Plasma Chamber Environment Control to Enhance Bonding Strength for Wafer-to-Wafer Bonding Processing | lidar_ranging |
| ECTC | 10.1109/ectc51906.2022.00333 | Integration of high performance GaN LEDs for communication systems and smart society | optical_other |
| IEDM | 10.1109/iedm45625.2022.10019350 | A 2T2R1C vision cell with 140 dB dynamic range and event-driven characteristics for in-sensor spiking neural network | detector |
| IEDM | 10.1109/iedm45625.2022.10019351 | Biochemical spectroscopy based on germanium-on-insulator platform for mid-infrared optical sensor | optical_other |
| IEDM | 10.1109/iedm45625.2022.10019379 | Optogenetic Neural Probes: Fiberless, High-Density, Artifact-Free Neuromodulation : (Invited) | optical_other, fiber |
| IEDM | 10.1109/iedm45625.2022.10019389 | Alleviating the Responsivity-Speed Dilemma of Photodetectors via Opposite Photogating Engineering with an Auxiliary Light Source beyond the Chip | detector |
| IEDM | 10.1109/iedm45625.2022.10019391 | 57 GHz Acoustic Resonator with k 2 of 7.3 % and Q of 56 in Thin-Film Lithium Niobate | modulator |
| IEDM | 10.1109/iedm45625.2022.10019407 | Monolithic Integration of Top Si3N4 - Waveguided Germanium Quantum-Dots Microdisk Light Emitters and PIN Photodetectors for On-chip Ultrafine Sensing | photonic, optical_control, laser, detector |
| IEDM | 10.1109/iedm45625.2022.10019408 | ITO Schottky Diode wth Record fT Beyond 400 GHz: Exploring Thickness Depdendant Film Property and Novel Heterogeneous Design | detector |
| IEDM | 10.1109/iedm45625.2022.10019414 | A SPAD Depth Sensor Robust Against Ambient Light: The Importance of Pixel Scaling and Demonstration of a 2.5μm Pixel with 21.8% PDE at 940nm | detector |
| IEDM | 10.1109/iedm45625.2022.10019420 | Record-low Loss Non-volatile Mid-infrared PCM Optical Phase Shifter based on Ge2 Sb2 Te3 S2 | photonic, optical_other, waveguide |
| IEDM | 10.1109/iedm45625.2022.10019463 | Grating – Resonance InGaAs Narrowband Photodetector for Multispectral Detection in NIR – SWIR Region | detector |
| IEDM | 10.1109/iedm45625.2022.10019500 | Scaling Surface Acoustic Wave Filters on LNOI platform for 5G communication | modulator |
| IEDM | 10.1109/iedm45625.2022.10019523 | Near-Infrared Sensitivity Enhancement of Image Sensor by 2ND-Order Plasmonic Diffraction and the Concept of Resonant-Chamber-Like Pixel | nanophotonic_misc |
| IEDM | 10.1109/iedm45625.2022.10019530 | Experimental evaluation of simulated quantum annealing with MTJ-augmented p-bits | photonic |
| IEDM | 10.1109/iedm45625.2022.10019531 | Experimental Demonstration of the Small Pixel Effect in an Amorphous Photoconductor using a Monolithic Spectral Single Photon Counting Capable CMOS-Integrated Amorphous-Selenium Sensor | detector |
| IEDM | 10.1109/iedm45625.2022.10019541 | Coherent Silicon Photonics for Imaging and Ranging | photonic, optical_other |
| IEDM | 10.1109/iedm45625.2022.10019558 | A 140 dB Single-Exposure Dynamic-Range CMOS Image Sensor with In-Pixel DRAM Capacitor | detector |
| ISSCC | 10.1109/isscc42614.2022.9731112 | An 80×60 Flash LiDAR Sensor with In-Pixel Histogramming TDC Based on Quaternary Search and Time-Gated Δ-Intensity Phase Detection for 45m Detectable Range and Background Light Cancellation | detector, lidar_ranging |
| ISSCC | 10.1109/isscc42614.2022.9731113 | An SpO2 Sensor Using Reconstruction-Free Sparse Sampling for 70% System Power Reduction | detector |
| ISSCC | 10.1109/isscc42614.2022.9731563 | A 2.4pJ/b 100Gb/s 3D-integrated PAM-4 Optical Transmitter with Segmented SiP MOSCAP Modulators and a 2-Channel 28nm CMOS Driver | photonic, optical_link, modulator |
| ISSCC | 10.1109/isscc42614.2022.9731567 | A 1/1.57-inch 50Mpixel CMOS Image Sensor With 1.0μm All-Directional Dual Pixel by 0.5μm-Pitch Full-Depth Deep-Trench Isolation Technology | detector |
| ISSCC | 10.1109/isscc42614.2022.9731583 | A 10Gb/s Digital Isolator Using Coupled Split-Ring Resonators with 24kVpk Surge Capability and 100kV/μS Common-Mode Transient Immunity | fiber |
| ISSCC | 10.1109/isscc42614.2022.9731591 | A 2.29pJ/b 112Gb/s Wireline Transceiver with RX 4-Tap FFE for Medium-Reach Applications in 28nm CMOS | optical_link |
| ISSCC | 10.1109/isscc42614.2022.9731608 | A 1.66Gb/s and 5.8pJ/b Transcutaneous IR-UWB Telemetry System with Hybrid Impulse Modulation for Intracortical Brain-Computer Interfaces | laser |
| ISSCC | 10.1109/isscc42614.2022.9731617 | A 38µm Range Precision Time-of-Flight CMOS Range Line Imager with Gating Driver Jitter Reduction Using Charge-Injection Pseudo Photocurrent Reference | optical_other, lidar_ranging |
| ISSCC | 10.1109/isscc42614.2022.9731622 | A $64\times 64$-Pixel Flash LiDAR SPAD Imager with Distributed Pixel-to-Pixel Correlation for Background Rejection, Tunable Automatic Pixel Sensitivity and First-Last Event Detection Strategies for Space Applications | detector, lidar_ranging |
| ISSCC | 10.1109/isscc42614.2022.9731644 | A 0.37W 143dB-Dynamic-Range 1Mpixel Backside-Illuminated Charge-Focusing SPAD Image Sensor with Pixel-Wise Exposure Control and Adaptive Clocked Recharging | detector |
| ISSCC | 10.1109/isscc42614.2022.9731648 | An Electronically Tunable Multi-Frequency Air-Coupled CMUT Receiver Array with sub-100µPa Minimum Detectable Pressure Achieving a 28kb/s Wireless Uplink Across a Water-Air Interface | optical_link |
| ISSCC | 10.1109/isscc42614.2022.9731685 | A 200 x 256 Image Sensor Heterogeneously Integrating a 2D Nanomaterial-Based Photo-FET Array and CMOS Time-to-Digital Converters | photonic, detector |
| ISSCC | 10.1109/isscc42614.2022.9731698 | A 430GHz CMOS Concurrent Transceiver Pixel Array for High Angular Resolution Reflection-Mode Active Imaging | lidar_ranging |
| ISSCC | 10.1109/isscc42614.2022.9731699 | DSPU: A 281.6mW Real-Time Depth Signal Processing Unit for Deep Learning-Based Dense RGB-D Data Acquisition with Depth Fusion and 3D Bounding Box Extraction in Mobile Platforms | lidar_ranging |
| ISSCC | 10.1109/isscc42614.2022.9731707 | A 50Gb/s PAM-4 Bi-Directional Plastic Waveguide Link with Carrier Synchronization Using PI-Based Costas Loop | optical_link, fiber |
| ISSCC | 10.1109/isscc42614.2022.9731750 | A 64Mpixel CMOS Image Sensor with 0.56μm Unit Pixels Separated by Front Deep-Trench Isolation | detector |
| ISSCC | 10.1109/isscc42614.2022.9731751 | SE6: Next Trillion Dollar Market | photonic |
| ISSCC | 10.1109/isscc42614.2022.9731797 | A 4.6pJ/b 200Gb/s Analog DP-QPSK Coherent Optical Receiver in 28nm CMOS | optical_link |
| ISSCC | 10.1109/isscc42614.2022.9731798 | BatDrone: A 9.83M-focal-points/s 7.76µs-Latency Ultrasound Imaging System with On-Chip Per-Voxel RX Beamfocusing for 7m-Range Drone Applications | lidar_ranging |
| ISSCC | 10.1109/isscc42614.2022.9731799 | F4: Paving the Way to 200Gb/s Transceivers | photonic, optical_link |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830139 | A Hybrid Indirect ToF Image Sensor for Long-Range 3D Depth Measurement under High Ambient Light Conditions | lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830144 | On-Chip Laser Voltage Probing Attack Detection with 100% Area Coverage at Above/Below the Bandgap Wavelength and Fully-Automated Design | laser |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830204 | Low-capacitance Ultrathin InGaAs Membrane Photodetector on Si Slot Waveguide towards Receiver-less System | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830221 | 5.12 Tbps Co-Packaged FPGA and Silicon Photonics Interconnect I/O | photonic, optical_link, cpo_lpo |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830305 | A 100×80 CMOS Flash LiDAR Sensor with 0.0011mm2 In-Pixel Histogramming TDC Based on Analog Counter and Self-Calibrated Single-Slope ADC | lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830334 | Wafer Level Pixelation of Colloidal Quantum Dot Image Sensors | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830361 | A 25.78125Gbps Bi-directional Transceiver with Framed-Pulsewidth Modulation (FPWM) for Extended Reach Optical Links in 28nm CMOS | optical_link |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830372 | A 2-Layer Transistor Pixel Stacked CMOS Image Sensor with Oxide-Based Full Trench Isolation for Large Full Well Capacity and High Quantum Efficiency | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830388 | A sub-micron-thick InGaAs broadband (400-1700 nm) photodetectors with a high external quantum efficiency (>70%) | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830414 | 1200x84-pixels 30fps 64cc Solid-State LiDAR RX with an HV/LV transistors Hybrid Active-Quenching-SPAD Array and Background Digital PT Compensation | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830420 | A 4-Tap CMOS Time-of-Flight Image Sensor with In-pixel Analog Memory Array Achieving 10Kfps High-Speed Range Imaging and Depth Precision Enhancement | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830432 | A Wafer Scale Hybrid Integration Platform for Co-packaged Photonics using a CMOS based Optical InterposerTM | photonic, optical_link, cpo_lpo, laser |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830467 | Palm-sized LiDAR module with III/V-on-Si optical phased array | optical_other, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830477 | A 640×480 Indirect Time-of-Flight Image Sensor with Tetra Pixel Architecture for Tap Mismatch Calibration and Motion Artifact Suppression | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir46769.2022.9830520 | First Demonstration of High-Sensitivity (NEP<1fW•Hz-1/2) Back-Illuminated Active-Matrix Deep UV Image Sensor by Monolithic Integration of Ga2O3 Photodetectors and Oxide Thin-Film-Transistors | detector |

## Non-paper rule counts

| Rule | Records |
|---|---|
| no_author_no_abstract | 9 |
| title | 77 |
