# Conference prefilter 2023 (DevLog-043)

Written by `scripts/conf_prefilter.py --year 2023` from the git-ignored pool `cache/literature/pool/conferences_<key>_2023.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component rows); candidates go to LLM scoring.

| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |
|---|---|---|---|---|---|---|---|---|
| OFC | whole | 651 | 0 | 1 | 0 | 4 | 646 | 0 |
| ECOC | whole | 451 | 0 | 0 | 0 | 5 | 446 | 2 |
| CLEO | whole | 1704 | 1 | 0 | 0 | 6 | 1697 | 1 |
| ACP | whole | 616 | 0 | 0 | 0 | 1 | 615 | 0 |
| Advanced Photonics Congress | whole | 155 | 0 | 0 | 0 | 0 | 155 | 0 |
| IPC | whole | 295 | 0 | 2 | 0 | 3 | 290 | 0 |
| Silicon Photonics Conference | whole | 77 | 0 | 3 | 0 | 2 | 72 | 0 |
| ISSCC | topic | 281 | 1 | 70 | 195 | 0 | 15 | 0 |
| IEDM | topic | 231 | 0 | 0 | 213 | 0 | 18 | 0 |
| VLSI Symposia | topic | 239 | 1 | 8 | 218 | 0 | 12 | 0 |
| ECTC | topic | 376 | 0 | 8 | 332 | 6 | 30 | 0 |
| Total | | 5076 | 3 | 92 | 958 | 27 | 3996 | 3 |

Scoring batches: 27 (target size 150, conferences interleaved), `cache/literature/conf_scoring/2023/batch_NN.jsonl`.

Pool units read: `acp_ieee_cr`, `apc_cr`, `cleo_cr`, `ecoc_iet2023`, `ectc`, `iedm`, `ipc`, `isscc`, `ofc_cr`, `siphotonics`, `vlsi`.

## In atlas (27; not scored)

| Conference | Id | Title | Match |
|---|---|---|---|
| ACP | 10.1109/acp/poem59049.2023.10368970 | Waveguide Ge/Si Avalanche Photodetector with Ultra-High Gain-Bandwidth Product of 1440GHz | doi:lit:cao2023 |
| CLEO | 10.1364/cleo_at.2023.jw2a.86 | Low-loss SiN 2×2 MMI 50/50 Couplers for Monolithically Integrated Silicon Photonics | doi:lit:xu2023a |
| CLEO | 10.1364/cleo_si.2023.sf2q.1 | Frequency agile photonic integrated external cavity laser | title:lit:lihachev2024 |
| CLEO | 10.1364/cleo_si.2023.sf3k.2 | Full-spectrum visible electro-optic modulator | title:eo:xue2023 |
| CLEO | 10.1364/cleo_si.2023.sm4p.1 | Intermodal strong coupling and wideband, low-loss isolation in silicon | title:lit:zhou2023a |
| CLEO | 10.1364/cleo_si.2023.sth3o.2 | A heterogeneously integrated lithium niobate-on-silicon nitride photonic platform | title:eo:churaev2023 |
| CLEO | 10.1364/cleo_si.2023.sth5c.7 | First Demonstration of a cryogenic Silicon Organic Hybrid (SOH) Mach-Zehnder Modulator with a Sub-1V π-Voltage | doi:eo:schwarzenberger2023a |
| ECOC | 10.1049/icp.2023.2072 | Fast and high-port-count optical switch using electro-optic silicon-photonic switch and filter circuit | doi:lit:matsumoto2023a |
| ECOC | 10.1049/icp.2023.2357 | First demonstration of a silicon-organic hybrid (SOH) modulator based on a long-term-stable crosslinked electro-optic material | doi:eo:schwarzenberger2023 |
| ECOC | 10.1049/icp.2023.2463 | NbN waveguide-integrated superconducting nanowire single-photon detectors on 200 mm SOI wafers | doi:lit:brisson2023 |
| ECOC | 10.1049/icp.2023.2622 | A heterogeneously integrated lithium niobate-on-silicon nitride photonic platform | title:eo:churaev2023 |
| ECOC | 10.1049/icp.2023.2662 | Micro-transfer-printed InP-based membrane photonic devices on thin-film lithium niobate platform | title:lit:maeda2024 |
| ECTC | 10.1109/ectc51909.2023.00009 | Process Integration of Photonic Interposer for Chiplet-based 3D Systems | doi:pk:ectc51909.2023.00009 |
| ECTC | 10.1109/ectc51909.2023.00048 | AIM Photonics Demonstration of a 300 mm Si Photonics Interposer | doi:pk:ectc51909.2023.00048 |
| ECTC | 10.1109/ectc51909.2023.00091 | Supercarrier Redistribution Layers to Realize Ultra Large 2.5D Wafer Scale Packaging by CoWoS | doi:pk:ectc51909.2023.00091 |
| ECTC | 10.1109/ectc51909.2023.00108 | Integrated Optical Interconnect Systems (iOIS) for Silicon Photonics Applications in HPC | doi:pk:ectc51909.2023.00108 |
| ECTC | 10.1109/ectc51909.2023.00230 | 3D silicon interposer for terabit/s transceivers based on high-speed TSVs | doi:pk:ectc51909.2023.00230 |
| ECTC | 10.1109/ectc51909.2023.00324 | Self-aligned optical connector assembly on polymer waveguide integrated package substrate for co-packaged optics | doi:pk:ectc51909.2023.00324 |
| IPC | 10.1109/ipc57732.2023.10360482 | Passive Alignment of Fiber Array to InP Photonic Integrated Circuit using Suspended Waveguides | doi:lit:tian2023 |
| IPC | 10.1109/ipc57732.2023.10360633 | Topology Optimized Integrated SiN Mode Converters | doi:lit:probst2023 |
| IPC | 10.1109/ipc57732.2023.10360679 | SiN-based integrated optical phased array for 2D beam steering at 905nm | doi:lit:fowler2023 |
| OFC | 10.1364/ofc.2023.th4a.2 | Thin-film BTO-based modulators enabling 200 Gb/s data rates with sub 1 Vpp drive signal | doi:eo:eltes2023 |
| OFC | 10.1364/ofc.2023.w1a.1 | High-Speed Photodetectors | title:lit:anderson1966 |
| OFC | 10.1364/ofc.2023.w2b.1 | Thin-film Lithium Niobate Photonic Devices on 8-inch Silicon Substrates | title:lit:wang2023d |
| OFC | 10.1364/ofc.2023.w4b.1 | 8-Channel CWDM TOSA for CPO External Laser Sources Employing a Blind Mate Optical Connector | title:lit:sawamura2023 |
| Silicon Photonics Conference | 10.1109/siphotonics55903.2023.10141916 | Micro-Transfer-Printed III-V-on-Si Semiconductor Optical Amplifier with 15 dBm Output Saturation Power | doi:lit:soltanian2023 |
| Silicon Photonics Conference | 10.1109/siphotonics55903.2023.10141928 | Low-Phase-Error Silicon 90° Optical Hybrid with Large Fabrication Tolerance | doi:lit:oka2023 |

## Topic-filtered conferences: candidates

Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.

| Conference | Id | Title | Hits |
|---|---|---|---|
| ECTC | 10.1109/ectc51909.2023.00037 | Addressing sub-micron thermal warpage: Industrial application on semiconductor devices | optical_link |
| ECTC | 10.1109/ectc51909.2023.00043 | A Heterogeneously Integrated Wafer-level Processed Co-Packaged Optical Engine for Hyper-scale Data Centres | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51909.2023.00044 | High Density Integration Technologies for SiPh Based Optical I/Os | optical_link, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51909.2023.00045 | Photonic system integration by applying microelectronic packaging approaches using glass substrates | photonic, optical_other, laser |
| ECTC | 10.1109/ectc51909.2023.00046 | Co-packaged Optics on Glass Substrates for 102.4 Tb/s Data Center Switches | photonic, optical_other, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51909.2023.00047 | Innovative Fan-Out Embedded Bridge Structure for Co-Packaged Optics | photonic, optical_other, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51909.2023.00049 | Advanced 3D integration TSV and flip chip technologies evaluation for the packaging of a mobile LiDAR 256 channels beam steering device designed for autonomous driving application | photonic, lidar_ranging |
| ECTC | 10.1109/ectc51909.2023.00050 | 3D Freeform Antenna-in-Package Approach for FOWLP | lidar_ranging |
| ECTC | 10.1109/ectc51909.2023.00061 | Experimental Identification of the Failure Modes and Failure Mechanisms of Fiber to Waveguide Couplings Under Cyclic Tensile Loading | photonic, optical_other, fiber |
| ECTC | 10.1109/ectc51909.2023.00083 | Evaluation of Screen Printing Process in Fabrication of Small Profile Conductive Ink-based Contact Force Sensor | fiber |
| ECTC | 10.1109/ectc51909.2023.00086 | A Low-Cost Antenna-in-Package (AiP) for D-Band Application | fiber |
| ECTC | 10.1109/ectc51909.2023.00126 | Backside Optical Coupler : A Novel I/O for Mechanically Stable High Efficiency Fiber Coupling | optical_link, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51909.2023.00127 | QPSK Transmitter Photonics Integrated Circuit (PIC) with Integrated Micro-Transfer-Printed EAMs and Custom Driver Compatible with 3D Integration | photonic, modulator |
| ECTC | 10.1109/ectc51909.2023.00128 | Low-Cost, HVM Singulation of Silicon Photonic ICs for Low-Loss Waveguide- To-Fiber Array Edge Coupling | photonic, optical_other, fiber |
| ECTC | 10.1109/ectc51909.2023.00129 | Packaging of Ultra-dynamic Photonic Switches and Transceivers for Integration into 5G Radio Access Network and Datacenter Sub-systems | photonic, optical_other |
| ECTC | 10.1109/ectc51909.2023.00130 | Scalable Fiber-Array-to-Chip Interconnections with Sub-Micron Alignment Accuracy | optical_other, fiber |
| ECTC | 10.1109/ectc51909.2023.00131 | Realization, multi-field coupled simulation and characterization of a thermo-mechanically robust LiDAR front end on a copper coated glass substrate | optical_other, laser, lidar_ranging |
| ECTC | 10.1109/ectc51909.2023.00132 | Cavity-Resonator-Integrated Guided-Mode-Resonance Mirrors for Hybrid Integration of Wavelength-Multiplexed Light Source | wdm |
| ECTC | 10.1109/ectc51909.2023.00165 | Cryogenic Integration for Quantum Computer Using Diamond Color Center Spin Qubits | photonic |
| ECTC | 10.1109/ectc51909.2023.00259 | Doping-selective etching of silicon for wafer thinning in the fabrication of backside-illuminated stacked CMOS image sensors | detector, lidar_ranging |
| ECTC | 10.1109/ectc51909.2023.00300 | Robust Edge Coupling Probe Applied in Wafer-Level Optical Testing | optical_other, waveguide, fiber |
| ECTC | 10.1109/ectc51909.2023.00306 | Comparison of Sintering Methodologies for 3D Printed High-Density Interconnects (2.3 L/S) on Organic Substrates for High-Performance Computing Applications | photonic |
| ECTC | 10.1109/ectc51909.2023.00309 | Polymer Optical Waveguide Type 3-D MUX device for Mode Division Multiplexing Links | optical_other, waveguide, fiber |
| ECTC | 10.1109/ectc51909.2023.00311 | Silicon photonic co-packaging: Adhesive dispense challenge and control | photonic, fiber |
| ECTC | 10.1109/ectc51909.2023.00321 | High Density Photonic Reservoir Computing using Optical Fiber and Polymer Waveguide | photonic, optical_link, optical_other, laser, detector, waveguide, fiber |
| ECTC | 10.1109/ectc51909.2023.00322 | Laser integration on a photonic integrated circuit with high alignment accuracy for data transmission | photonic, optical_link, laser |
| ECTC | 10.1109/ectc51909.2023.00325 | 2.5D Silicon Photonics Interposer Flip Chip Attach | photonic, optical_link |
| ECTC | 10.1109/ectc51909.2023.00327 | Development of Electronic-Photonic 3D System in Package: Architecture, Integration, and Scaling | photonic, optical_link |
| ECTC | 10.1109/ectc51909.2023.00372 | Reference Thermal Chips for 2D and 3D Co-packaging Process Development | photonic, optical_link |
| ECTC | 10.1109/ectc51909.2023.00386 | Characterization of Packaging, Electronic, and Photonic Materials at Cryogenic Temperatures Using a Multi-Angle Backscattering Mueller-Matrix Ellipsometer | photonic |
| IEDM | 10.1109/iedm45741.2023.10413666 | Organic Active-Matrix Imager with Ultra-low Illumination Detection Capacity for Lens-Free Optical Analysis | detector |
| IEDM | 10.1109/iedm45741.2023.10413677 | Photonic BiCMOS Technology with 80 GHz Ge Photo Detectors and 100 GHz Ge Electro-Absorption Modulators | photonic, modulator, detector |
| IEDM | 10.1109/iedm45741.2023.10413683 | A silicon photonic 8λ, x 32Gbps/λ, WDM transceiver with integrated laser array and SOA for optical I/O | photonic, optical_link, cpo_lpo, wdm, laser, modulator, detector |
| IEDM | 10.1109/iedm45741.2023.10413695 | Back-Illuminated SPAD in 40 nm CIS Technology Achieving 56 ps Timing Jitter With 15 V Breakdown Voltage for Short/Mid-Range LiDAR Applications | detector, lidar_ranging |
| IEDM | 10.1109/iedm45741.2023.10413709 | Simulation in action: the application of modelling to SPAD architecture design | detector |
| IEDM | 10.1109/iedm45741.2023.10413739 | Cross Dual-Pixel Twisted-Photodiode Image Sensor for All-Directional Auto Focus | detector |
| IEDM | 10.1109/iedm45741.2023.10413740 | Miniaturized Dual-Mode SAW Filters using 6-inch LiNbO3-on-SiC for 5GNR and WiFi 6 | modulator |
| IEDM | 10.1109/iedm45741.2023.10413743 | Advances in Organic Photodetectors | photonic, detector |
| IEDM | 10.1109/iedm45741.2023.10413751 | Ab initio quantum transport simulations of InAs avalanche photo-diodes within the GW approximation | detector |
| IEDM | 10.1109/iedm45741.2023.10413766 | 3D Monolithically Integrated Device of Si CMOS Logic, IGZO DRAM-like, and 2D MoS2 Phototransistor for Smart Image Sensing | detector |
| IEDM | 10.1109/iedm45741.2023.10413806 | 1-Phototransistor-1-Threshold Switching Optoelectronic Neuron for In-Sensor Compression via Spiking Neuron Network | photonic, detector |
| IEDM | 10.1109/iedm45741.2023.10413812 | First Demonstration of HZO-LNOI Integrated Ferroelectric Electro-Optic Modulator and Memory to Enable Reconfigurable Photonic Systems | photonic, optical_link, modulator |
| IEDM | 10.1109/iedm45741.2023.10413814 | Optical design of dispersive metasurface nano-prism structure for high sensitivity CMOS image sensor | photonic |
| IEDM | 10.1109/iedm45741.2023.10413822 | Highly Responsive Broadband (250~1000 nm) DUV-NIR Photodetector and Tunable Emitter Enabled by III-V Nanowire on Silicon for Integrated Photonics | photonic, detector |
| IEDM | 10.1109/iedm45741.2023.10413839 | Dual-wavelength neural probe for simultaneous opto-stimulation and recording fabricated in a monolithically integrated CMOS/photonics technology platform | photonic |
| IEDM | 10.1109/iedm45741.2023.10413858 | Ultrasensitive Retinomorphic Dim-Light Vision with In-Sensor Convolutional Processing Based on Reconfigurable Perovskite-Bi2O2Se Heterotransistors | detector |
| IEDM | 10.1109/iedm45741.2023.10413863 | Wavelength – Tunable Grating – Resonance InGaAs Narrowband Photodetector with Infrared Optical PCM, Antimony Triselenide (Sb2Se3) | wdm, detector |
| IEDM | 10.1109/iedm45741.2023.10413868 | Fully CMOS-Compatible Room-Temperature Waveguide-Integrated Bolometer Based on Germanium-on-Insulator Platform at Mid-Infrared Operating Beyond 4 μm | photonic |
| ISSCC | 10.1109/isscc42615.2023.10067265 | 15.1 A Self-Powered SoC with Distributed Cooperative Energy Harvesting and Multi-Chip Power Management for System-in-Fiber | fiber |
| ISSCC | 10.1109/isscc42615.2023.10067291 | 20.4 Multiple-Phase Accelerated Current Control in Bidirectional Energy Transfer of Automotive High-Voltage and Low-Voltage Batteries | lidar_ranging |
| ISSCC | 10.1109/isscc42615.2023.10067317 | 18.1 A W-Band Transceiver Array with 2.4GHz LO Synchronization Enabling Full Scalability for FMCW Radar | lidar_ranging |
| ISSCC | 10.1109/isscc42615.2023.10067325 | 21.1 A 65nm CMOS Living-Cell Dynamic Fluorescence Sensor with 1.05fA Sensitivity at 600/700nm Wavelengths | optical_other |
| ISSCC | 10.1109/isscc42615.2023.10067344 | 5.6 A 400 $\times$ 200 600fps 117.7dB-DR SPAD X-Ray Detector with Seamless Global Shutter and Time-Encoded Extrapolation Counter | detector |
| ISSCC | 10.1109/isscc42615.2023.10067387 | 32.2 A Stimulus-Scattering-Free Pixel-Sharing Sub-Retinal Prosthesis SoC with 35.8dB Dynamic Range Time-Based Photodiode Sensing and Per-Pixel Dynamic Voltage Scaling | detector |
| ISSCC | 10.1109/isscc42615.2023.10067445 | 34.1 THz Cryo-CMOS Backscatter Transceiver: A Contactless 4 Kelvin-300 Kelvin Data Interface | photonic, optical_other, laser, detector, fiber |
| ISSCC | 10.1109/isscc42615.2023.10067466 | 27.4 Inverse Designed, Densely Integrated Classical and Quantum Photonics | photonic |
| ISSCC | 10.1109/isscc42615.2023.10067483 | A 7 pA/$\surd\text{Hz}$ Asymmetric Differential TIA for 100Gb/s PAM-4 links with −14dBm Optical Sensitivity in 16nm CMOS | optical_link, detector |
| ISSCC | 10.1109/isscc42615.2023.10067602 | 12.3 A Carrier-Phase-Recovery Loop for a 3.2pJ/b 24Gb/s QPSK Coherent Optical Receiver | optical_link, laser |
| ISSCC | 10.1109/isscc42615.2023.10067613 | A 4.63pJ/b 112Gb/s DSP-Based PAM-4 Transceiver for a Large-Scale Switch in 5nm FinFET | cpo_lpo, fiber |
| ISSCC | 10.1109/isscc42615.2023.10067617 | A O.96pJ/b 7 × 50Gb/s-per-Fiber WDM Receiver with Stacked 7nm CMOS and 45nm Silicon Photonic Dies | photonic, optical_link, wdm, fiber |
| ISSCC | 10.1109/isscc42615.2023.10067633 | A Silicon Photonic Reconfigurable Optical Analog Processor (SiROAP) with a 4x4 Optical Mesh | photonic |
| ISSCC | 10.1109/isscc42615.2023.10067724 | 13.5 Subtractive Photonic Waveguide-Coupled Photodetectors in 180nm Bulk CMOS | photonic, optical_link, detector, waveguide |
| ISSCC | 10.1109/isscc42615.2023.10067732 | A 0.64μm 4-Photodiode 1.28μm 50Mpixel CMOS Image Sensor with 0.98e- Temporal Noise and 20Ke- Full-Well Capacity Employing Quarter-Ring Source-Follower | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185161 | A 2048-channel, 125μW/ch DAC Controlling a 9,216-element Optical Phased Array Coherent Solid-State LiDAR | photonic, optical_other, lidar_ranging |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185229 | Doping-Optimized Back-illuminated Single-Photon Avalanche Diode in Stacked 40 nm CIS Technology Achieving 60% PDP at 905 nm | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185238 | An Integrated System Scaling Solution for Future High Performance Computing | photonic |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185241 | A 3.36 µm-pitch SPAD photon-counting image sensor using clustered multi-cycle clocked recharging technique with intermediate most-significant-bit readout | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185246 | A Sub-500fJ/bit 3D Direct Bond Silicon Photonic Transceiver in 12nm FinFET | photonic, optical_link, wdm |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185251 | A back-illuminated 6 μm SPAD depth sensor with PDE 36.5% at 940 nm via combination of dual diffraction structure and 2×2 on-chip lens | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185271 | A 16-channel Active-Matrix Mini-LED Driver with an USI-B for EMI noise reduction | photonic |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185280 | A 256 Gbps Heterogeneously Integrated Silicon Photonic Microring-based DWDM Receiver Suitable for In-Package Optical I/O | photonic, optical_link, optical_other, cpo_lpo, wdm, laser |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185291 | A 3.96μm, 124dB Dynamic Range, 6.2mW Stacked Digital Pixel Sensor with Monochrome and Near-Infrared Dual-Channel Global Shutter Capture | nanophotonic_misc |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185332 | 216 fps 672 × 512 pixel 3 μm Indirect Time-of-Flight Image Sensor with 1-Frame Depth Acquisition for Motion Artifact Suppression | lidar_ranging |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185378 | A 0.32pJ/b 90Gbps PAM4 Optical Receiver Front-End with Automatic Gain Control in 12nm CMOS FinFET | optical_link, detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir57934.2023.10185418 | An Indirect Time-of-Flight CMOS Image Sensor Achieving Sub-ms Motion Lagging and 60fps Depth Image from On-chip ISP | lidar_ranging |

## Non-paper rule counts

| Rule | Records |
|---|---|
| no_author_no_abstract | 14 |
| title | 78 |
