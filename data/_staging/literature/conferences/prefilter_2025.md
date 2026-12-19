# Conference prefilter 2025 (DevLog-043)

Written by `scripts/conf_prefilter.py --year 2025` from the git-ignored pool `cache/literature/pool/conferences_<key>_2025.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component rows); candidates go to LLM scoring.

| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |
|---|---|---|---|---|---|---|---|---|
| OFC | whole | 785 | 0 | 1 | 0 | 2 | 782 | 6 |
| ECOC | whole | 533 | 0 | 2 | 0 | 2 | 529 | 0 |
| CLEO | whole | 1553 | 2 | 0 | 0 | 7 | 1544 | 0 |
| ACP | whole | 669 | 0 | 0 | 0 | 1 | 668 | 1 |
| Advanced Photonics Congress | whole | 264 | 0 | 0 | 0 | 0 | 264 | 2 |
| IPC | whole | 345 | 0 | 3 | 0 | 1 | 341 | 1 |
| Silicon Photonics Conference | whole | 84 | 0 | 1 | 0 | 0 | 83 | 2 |
| ISSCC | topic | 328 | 0 | 70 | 238 | 0 | 20 | 0 |
| IEDM | topic | 298 | 0 | 0 | 260 | 1 | 37 | 0 |
| VLSI Symposia | topic | 272 | 0 | 5 | 250 | 0 | 17 | 0 |
| ECTC | topic | 389 | 0 | 9 | 343 | 9 | 28 | 0 |
| Total | | 5520 | 2 | 91 | 1091 | 23 | 4313 | 12 |

Scoring batches: 29 (target size 150, conferences interleaved), `cache/literature/conf_scoring/2025/batch_NN.jsonl`.

Pool units read: `acp_ieee`, `apc_cr`, `cleo_cr`, `ecoc`, `ectc`, `iedm`, `ipc`, `isscc`, `ofc_cr`, `siphotonics`, `vlsi_2025on`, `vlsi_2025on_cr`.

## In atlas (23; not scored)

| Conference | Id | Title | Match |
|---|---|---|---|
| ACP | 10.1109/acp66871.2025.11349987 | Monolithically SOA-Integrated DFB Laser for High-Power, Sub-15 GHz Optical Modules in CPO and RoF Systems | doi:lit:liang2025 |
| CLEO | 10.1364/cleo_at.2025.pd103_6 | Copper Damascene Process-Based High-Performance Thin Film Lithium Tantalate Modulators | title:eo:lin2025 |
| CLEO | 10.1364/cleo_at.2025.pd104_7 | Ultra-fast high-power Ge PIN photodetectors with record-high bandwidth responsivity product of 130 GHz·A/W in 300-mm monolithic CMOS silicon photonics foundry | doi:lit:bian2025 |
| CLEO | 10.1364/cleo_si.2025.pd102_1 | A Scalable Quadratic Nonlinear Silicon Photonics Platform with Printable Entangled Photon-pair Sources | title:lit:vandekerckhove2025 |
| CLEO | 10.1364/cleo_si.2025.ss165_3 | Zero-change foundry compatible silicon photonics MEMS optical switch | title:lit:roy2026 |
| CLEO | 10.1364/cleo_si.2025.ss166_2 | Scalable-manufactured erbium-doped silicon nitride amplifiers with high output power | doi:lit:qiu2025 |
| CLEO | 10.1364/cleo_si.2025.ss167_7 | Highly-Efficient Visible-Wavelength Compact Silicon-Nitride Thermo-Optic Phase Shifter using Undercut TiN Heater | doi:lit:gebregiorgis2025 |
| CLEO | 10.1364/cleo_si.2025.ss185_2 | Ultrabroadband Integrated Electro-Optic Frequency Comb in Lithium Tantalate | title:lit:zhang2025h |
| ECOC | 10.1109/ecoc66593.2025.11263207 | Transmitter-Aware Fast FFE Coefficients Distribution for PAM4 Links in Sub-Microsecond Optical Switching Networks | doi:lit:zheng2025 |
| ECOC | 10.1109/ecoc66593.2025.11263261 | Compact Detachable Optical Connector with Low Loss and High Stability for Co-Packaged Optics | doi:lit:watanabe2025 |
| ECTC | 10.1109/ectc51687.2025.00012 | Heterogeneous Integration of Fiber-Based Copackaged Optics with EMIB Technology: Assembly, Performance, and Reliability | doi:pk:ectc51687.2025.00012 |
| ECTC | 10.1109/ectc51687.2025.00014 | Flip-Chip Photonic-Electronic Integration Platform for Co-Packaged Optics Using a Glass Substrate with Vertically-Coupled Beam Expanding Lens | doi:pk:ectc51687.2025.00014 |
| ECTC | 10.1109/ectc51687.2025.00015 | Optical and Electrical Characterization of a Compact Universal Photonic Engine | doi:pk:ectc51687.2025.00015 |
| ECTC | 10.1109/ectc51687.2025.00052 | Co-Packaged Optics (CPO) Technology Full Module Test Vehicle Demonstrations | doi:pk:ectc51687.2025.00052 |
| ECTC | 10.1109/ectc51687.2025.00061 | Demonstration of Co-Packaged Optics Assembly for Fiber-Based Optical Interconnect | doi:pk:ectc51687.2025.00061 |
| ECTC | 10.1109/ectc51687.2025.00062 | Optical Multi-Chip Interconnect Bridge (OMIB™) Interposer Assembly Process to Enable High-Density Photonic Interconnects for High-Performance Computing Applications | doi:pk:ectc51687.2025.00062 |
| ECTC | 10.1109/ectc51687.2025.00063 | Advanced Glass Substrate Fabrication and Metallization Process Technology for Co-Packaged Optics | doi:pk:ectc51687.2025.00063 |
| ECTC | 10.1109/ectc51687.2025.00097 | Advanced Memory Wafer-to-Wafer Bonding with Support of Recyclable Carrier Systems | doi:pk:ectc51687.2025.00097 |
| ECTC | 10.1109/ectc51687.2025.00284 | Broadband Optical Engine System Integration by Wafer Level Process in HPC/AI Era | doi:pk:ectc51687.2025.00284 |
| IEDM | 10.1109/iedm50572.2025.11353491 | Co-packaged Optics Module with Single-Mode Polymer Waveguide | doi:pk:iedm50572.2025.11353491 |
| IPC | 10.1109/ipc65510.2025.11282178 | Scalable, Low-Loss, High-Precision-Alignment 3D Photonic Interposer Fabricated Using 3D Ultrafast Laser Inscription on Multilayer Silicon Photonics | doi:lit:lee2025 |
| OFC | 10.1364/ofc.2025.th1g.2 | Low-loss High-uniformity Silicon Nitride Optical Building Blocks Integrated on Silicon Photonics Platform | doi:lit:lu2025a |
| OFC | 10.1364/ofc.2025.th3h.1 | High-density Evanescent Chip Coupling with Detachable Fiber Connector for Co-packaged Optics | doi:lit:brusberg2025 |

## Topic-filtered conferences: candidates

Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.

| Conference | Id | Title | Hits |
|---|---|---|---|
| ECTC | 10.1109/ectc51687.2025.00013 | 6.4Tbps, 224Gbps/Lane Co-Packaged Optical Engines With Fine Pitch Through-Package Interconnects: Powering AI/ML and Next-Gen Data Centers | optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51687.2025.00016 | Large-Scale Glass Waveguide Circuit for Board-Level Optical Interconnects Between Faceplate and Co-Packaged Optical Transceivers | optical_link, optical_other, cpo_lpo, waveguide, fiber |
| ECTC | 10.1109/ectc51687.2025.00017 | All-SMF Arrays for Co-Packaged Optics: Optimizing Cost, Complexity and Performance | photonic, optical_link, cpo_lpo, laser, fiber |
| ECTC | 10.1109/ectc51687.2025.00018 | A +21-dBm Per Channel Operation of a 16-Channel CWDM ELSFP Module in Practical Air-Cooling Conditions | optical_link, wdm, laser, fiber |
| ECTC | 10.1109/ectc51687.2025.00064 | Self-formed Barrier using Cu-Mn Alloy Seed applied to a 400nm Pitch Wafer-to-Wafer Hybrid Bonding Technology | session |
| ECTC | 10.1109/ectc51687.2025.00065 | SiCN CMP Integration for Hybrid Bonding Application | session |
| ECTC | 10.1109/ectc51687.2025.00066 | Inter-Die Hybrid Cu/Diamond Microbump Bonding for 3D Heterogenous Integration | session |
| ECTC | 10.1109/ectc51687.2025.00067 | First Demonstration of Superior Characteristics of Co-Co Bonding with Passivation Structure at Low Thermal Budget for Advanced Packaging and Ultrafine Pitch Applications | session |
| ECTC | 10.1109/ectc51687.2025.00073 | The Role of Polymer Shrinkage and Oxidation in Thermal Aging Induced Crack Formation in Glass Fiber Reinforced Printed Circuit Boards | fiber |
| ECTC | 10.1109/ectc51687.2025.00103 | Functional Demonstrator of a 256 Channels Beam Steering Device of a Lidar for Autonomous Driving Including Silicon Photonics, 3D and Advanced Packaging Features : TSV and Fine Pitch Flip Chip | photonic, lidar_ranging |
| ECTC | 10.1109/ectc51687.2025.00104 | An Ultra-Compact 8-Channel Linear-Drive VCSEL-based CPO Transceiver for Networks and AI/ML Applications in a Data Center | optical_link, cpo_lpo, laser, fiber |
| ECTC | 10.1109/ectc51687.2025.00105 | InP/Si Integrated Laser With High-Tolerance-Multi-Step-Long-Period Diffraction Grating | optical_link, laser |
| ECTC | 10.1109/ectc51687.2025.00106 | Development of Transfer-Printed III-V C-Band Lasers on Silicon Photonic Integrated Circuits for Multi-Project Wafer Offering | photonic, optical_other |
| ECTC | 10.1109/ectc51687.2025.00107 | Low-Cost Transceiver Integration for Next Generation Passive Optical Network | photonic, optical_link, optical_other, laser |
| ECTC | 10.1109/ectc51687.2025.00108 | Stress, Thermal and Optical Performance (STOP) Analysis of Co-Packaged Optical Processor with FPGA-Memory-Opticspower Integration | optical_link, optical_other, cpo_lpo, laser |
| ECTC | 10.1109/ectc51687.2025.00109 | Direct Flip-Chip on Board (FCOB) Assembly for Optical Transceivers | photonic, optical_link |
| ECTC | 10.1109/ectc51687.2025.00121 | Power Integrity Design of a 56Gb/s Si-Photonic Optical Link for Memory Applications | photonic, optical_link, optical_other |
| ECTC | 10.1109/ectc51687.2025.00156 | Ultra-Thin Wafer Handling Process for Advanced Packaging Using Novel Temporary Bonding Film and De-Bonding Method | photonic |
| ECTC | 10.1109/ectc51687.2025.00171 | Physics-Based Modeling with Nanoindentation on the Mechanical Reliability of TGV Substrates Under Annealing Effects | cpo_lpo |
| ECTC | 10.1109/ectc51687.2025.00180 | Deep via and Trench Etching of Low CTE Glass Package Substrate Using SF6, NF3 and H2O Based NLD Plasma Process | optical_other, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51687.2025.00210 | Tailoring Sintering Pressure to Optimize Nanoparticle Connectivity and Mechanical Strength in Cu-Based Interconnects | modulator |
| ECTC | 10.1109/ectc51687.2025.00225 | Study of High-Density Optical Redistribution Layer Enabling Advanced Chiplet Edge Bandwidth Density on Active Optical Package Substrate | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51687.2025.00239 | Low Temperature Solder Reliability Study for Photonics Packages | photonic |
| ECTC | 10.1109/ectc51687.2025.00281 | Flexible Glass Electrical Characterization Using Aerosol Jet Printing | photonic |
| ECTC | 10.1109/ectc51687.2025.00289 | Packaging and Integration of Multifunctional Brain Computer Interface | optical_other, waveguide |
| ECTC | 10.1109/ectc51687.2025.00306 | Novel Optical Chiplet Structure Based on MCeP® | optical_link, optical_other |
| ECTC | 10.1109/ectc51687.2025.00307 | Die-to-Die Bonding Development Employing Atomic Layer Deposition to Enable Heterogeneous Integration of Optoelectronic Integrated Circuits | photonic, optical_other, laser |
| ECTC | 10.1109/ectc51687.2025.00389 | Imaging Assisted Dual Sided Light Coupling Technique for Propagation Loss Estimation of Waveguide Interconnects | optical_other, fiber |
| IEDM | 10.1109/iedm50572.2025.11353504 | Radiation-Hardened 35-μm Silicon Carbide Film-Type Lateral Drift Detector for Single-Photon X-ray Spectroscopy and High-Energy Transients Profiling | detector |
| IEDM | 10.1109/iedm50572.2025.11353517 | Ultralow-power, High-speed Integrated Si Photonic Switch Enabled by III–V/Si Hybrid MOS Optical Phase Shifters | photonic, optical_other |
| IEDM | 10.1109/iedm50572.2025.11353519 | 10 μm Pitch Ge-on-Si SPAD Pixel Array with PDE of 33.8% at 1300 nm and 23.3% at 1550 nm under Room Temperature Environment | detector, lidar_ranging |
| IEDM | 10.1109/iedm50572.2025.11353562 | Achieving in-situ Optical Perception Probabilistic Computing with Optoelectronic IGZO TFTs | photonic, optical_other |
| IEDM | 10.1109/iedm50572.2025.11353564 | Scalable Integrated Photonics for Enhanced Connectivity | photonic |
| IEDM | 10.1109/iedm50572.2025.11353570 | Using CMOS-compatible optical modulators to solve I/O challenges in trapped-ion quantum computing | optical_link, modulator |
| IEDM | 10.1109/iedm50572.2025.11353584 | What’s Next for Optical Switching? | optical_other |
| IEDM | 10.1109/iedm50572.2025.11353607 | Heterogeneously Integrated Membrane Lasers and EAMs on Si Platform for Energy-Efficient Optical Link | photonic, optical_link, laser, modulator, detector |
| IEDM | 10.1109/iedm50572.2025.11353611 | UWBG Ga 2 O 3 /AlN DUV Phototransistors on Si Platform for In-sensor Memory and Computing based on Polarization-Induced Carrier Separation Strategy | detector |
| IEDM | 10.1109/iedm50572.2025.11353616 | A 2-layer, 0.7μm-pitch Dual Photodiode Pixel CMOS Image Sensors with Metaphotonic Color Router | photonic, detector |
| IEDM | 10.1109/iedm50572.2025.11353658 | Gate Stack Engineering and Carrier Dynamics of Optically Triggered GaN Transistors on 650V GaN-on-Si Power Platform | optical_control, detector |
| IEDM | 10.1109/iedm50572.2025.11353665 | A 0.43µm Quad-Photodiode CMOS Image Sensor by 3-Wafer-Stacking and Dual-Backside Deep Trench Isolation Technologies | detector |
| IEDM | 10.1109/iedm50572.2025.11353674 | First Demonstration of GaN Fast Avalanche Device | detector |
| IEDM | 10.1109/iedm50572.2025.11353701 | Cost-Effective Frequency Scaling of Acoustic Devices from Sub-6 GHz to X-Band on Pizeo-on-SiC | modulator |
| IEDM | 10.1109/iedm50572.2025.11353702 | Simultaneously Improving Power Consumption and Linearity of Digital-to-Optical Converters (DOCs) for Energy-Efficient Optical Data Transmission | photonic, optical_link, optical_other, modulator |
| IEDM | 10.1109/iedm50572.2025.11353704 | A Back-to-Back Photodiode for Miniaturized Ultraviolet Hyperspectral Imager and Optical Logic Gates | optical_link, optical_control, detector |
| IEDM | 10.1109/iedm50572.2025.11353710 | A Novel Double Cathode SPAD for Drastic Reduction of Charge per Event and Dark Noise | detector |
| IEDM | 10.1109/iedm50572.2025.11353715 | Photonic Interconnect for Next-Generation AI Systems | photonic |
| IEDM | 10.1109/iedm50572.2025.11353717 | SPAD ToF Array for High-Performance Non-contact Vibration Sensing | detector, lidar_ranging |
| IEDM | 10.1109/iedm50572.2025.11353722 | A global shutter burst CMOS image sensor with 6-Tpixel/s readout speed, 256-recording frames and -170dB parasitic light sensitivity | detector |
| IEDM | 10.1109/iedm50572.2025.11353723 | 3D FMCW wide-angle flash Lidar: towards system integration and in-pixel frequency measurement | lidar_ranging |
| IEDM | 10.1109/iedm50572.2025.11353726 | First Demonstration of Monolithic 3D Integrated Si PICs and BEOL Oxide Semiconductor EICs for Electronic-Photonic Compute-in-Memory (CiM) | photonic |
| IEDM | 10.1109/iedm50572.2025.11353731 | Heterogeneous Integration of Performant Lithium Niobate-On-Silicon Micro-Ring Modulator by High-Precision Micro-Transfer Printing | photonic, optical_link, modulator, waveguide |
| IEDM | 10.1109/iedm50572.2025.11353749 | Metasurface Cointegration with Colloidal Quantum Dot Photodiodes Enabling Facile Spectral Sensors | optical_other, detector |
| IEDM | 10.1109/iedm50572.2025.11353787 | Drift-diffusion Monte Carlo simulation for predictive Photon Detection Probability in FSI SPADs across UV–VIS–IR | optical_other, detector |
| IEDM | 10.1109/iedm50572.2025.11353814 | Demonstration of a Cross-Coupled Differential Regenerative Photonic Latch for Integrated Ultra-fast On-Chip Memory | photonic, laser |
| IEDM | 10.1109/iedm50572.2025.11353821 | Monolithically Integrated One-Supercapacitor-One-Optoelectronic Memristor Array for Energy-Autonomous In-Sensor Image Processing | photonic |
| IEDM | 10.1109/iedm50572.2025.11353829 | On-Chip Tamper-Resistant Quantum Entropy Source Enabled by Monolithic Emitter–Detector Integration | photonic, laser, detector |
| IEDM | 10.1109/iedm50572.2025.11353833 | Silicon Photonics Modulators and Photodetectors for Next-Generation CPO and Optical I/O | photonic, optical_link, cpo_lpo, modulator, detector |
| IEDM | 10.1109/iedm50572.2025.11353850 | Large-scale Silicon Photonic Integrated Circuits for Sustainable AI Infrastructure | photonic |
| IEDM | 10.1109/iedm50572.2025.11353863 | CMOS-Compatible Oxide TFT-Based 2T-2C Near-Pixel Analog Compute Cell with ADC/DAC-Free Sensor Interface for Energy-Efficient Feature Extraction | detector |
| IEDM | 10.1109/iedm50572.2025.11353864 | Monolithically Integrated Photodiode–Spiking Circuit for Neuromorphic Vision with In-Sensor Feature Extraction | detector |
| IEDM | 10.1109/iedm50572.2025.11353865 | A Monolithic 3D-Integrated (M3D) Photoelectric Sensor Featuring 8-bit Storage and Biomimetic Multi-modal Fusion for Spatial Depth Estimation | photonic |
| IEDM | 10.1109/iedm50572.2025.11353885 | Novel Lateral p-i-n SPAD With High and Broad Spectral Response for Pixel Miniaturization | detector |
| IEDM | 10.1109/iedm50572.2025.11353891 | Direct Atomic Layer Processing TiO 2 RRAM Gas Sensor for Real-time All-RRAM Intelligent Gas Perception | detector |
| IEDM | 10.1109/iedm50572.2025.11353894 | Essential Semiconductors - Innovation and Impact | photonic |
| IEDM | 10.1109/iedm50572.2025.11353897 | GeSnOI Lasers for Laser-Integrated Photonic Chips | photonic, optical_link, cpo_lpo, laser |
| ISSCC | 10.1109/isscc49661.2025.10904510 | A 100Gbaud 4Vppd Distributed Linear Driver with Cross-Folded Transmission Lines and Cross-Coupled Gm Cells for Built-in 5-Tap FFE in 0.13µm SiGe BiCMOS | optical_link, cpo_lpo, modulator, fiber |
| ISSCC | 10.1109/isscc49661.2025.10904515 | A 212Gb/s PAM-4 Retimer with Integrated High-Swing Optical Driver and Chip-to-Module Long Reach Capability of 40dB in 5nm FinFET | laser |
| ISSCC | 10.1109/isscc49661.2025.10904520 | 33.3 A 125-to-170GHz Power-Efficient Phase Shifter in SiGe BiCMOS with Outphasing Gain and Phase Corrections | fiber |
| ISSCC | 10.1109/isscc49661.2025.10904530 | A 50Gb/s Burst-Mode NRZ Receiver with 5-Tap FFE, 7-Tap DFE and 15ns Lock Time in 28nm CMOS for Symmetric 50G-PON | photonic, optical_link, optical_other, detector |
| ISSCC | 10.1109/isscc49661.2025.10904545 | 7.9 A 60Gb/s NRZ Burst-Mode CDR with Cross-Injection Locking and Flash Phase Detector Achieving 0.13ns Reconfiguration Time in 28nm CMOS | photonic |
| ISSCC | 10.1109/isscc49661.2025.10904575 | 36.6 A 112Gb/s 0.61pJ/b PAM-4 Linear TIA Supporting Extended PD-TIA Reach in 28nm CMOS | optical_link |
| ISSCC | 10.1109/isscc49661.2025.10904623 | SPAD Flash LiDAR with Chopped Analog Counter for 76m Range and 120klx Background Light | detector, lidar_ranging |
| ISSCC | 10.1109/isscc49661.2025.10904624 | An Asynchronous 160×90 Flash LiDAR Sensor with Dynamic Frame Rates of 5 to 250fps Based on Pixelwise ToF Validation via a Background-Light-Adaptive Threshold | optical_other, detector, lidar_ranging |
| ISSCC | 10.1109/isscc49661.2025.10904635 | A 0.9pJ/b 108Gb/s PAM-4 VCSEL-Based Direct-Drive Optical Engine | optical_link, optical_other, cpo_lpo, laser, detector, waveguide, fiber |
| ISSCC | 10.1109/isscc49661.2025.10904643 | 36.5 A Low-Latency 200Gb/s PAM-4 Heterogeneous Transceiver in 0.13μm SiGe BiCMOS and 28nm CMOS for Retimed Pluggable Optics | cpo_lpo |
| ISSCC | 10.1109/isscc49661.2025.10904665 | 36.7 A 1.54pJ/b 64Gb/s 16-QAM Intradyne Coherent Optical Receiver in 28nm CMOS | optical_link |
| ISSCC | 10.1109/isscc49661.2025.10904669 | 9.10 A 93%-Peak-Efficiency Battery-Input 12-to-36V-Output Inductor-in-the-Middle Hybrid Boost Converter with Continuous Input and Output Currents and Fast Transient with No RHP Zero | lidar_ranging |
| ISSCC | 10.1109/isscc49661.2025.10904672 | 24.5 A 72GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3dB SFDR at 20GHz/Nyquist Inputs in 16nm FinFET | optical_link |
| ISSCC | 10.1109/isscc49661.2025.10904685 | 6.6 A 320×256 6.9mW 2.2mK-NETD 120.4dB-DR LW-IRFPA with Pixel-Paralleled Light-Driven 20b Current-to-Phase ADC | detector |
| ISSCC | 10.1109/isscc49661.2025.10904717 | 6.4 A 400×400 3.24µm 117dB-Dynamic-Range 3-Layer Stacked Digital Pixel Sensor | fiber |
| ISSCC | 10.1109/isscc49661.2025.10904728 | 16.1 Tomahawk5: 51.2Tb/s 5nm Monolithic Switch Chip for AI/ML Networking | cpo_lpo |
| ISSCC | 10.1109/isscc49661.2025.10904757 | Reversing Scattering to Perform Deep-Tissue Optical Imaging and the Current Need for a Suitable Optoelectronic Solution | photonic, optical_link |
| ISSCC | 10.1109/isscc49661.2025.10904767 | 36.1 A 32Gb/s 10.5Tb/s/mm 0.6pJ/b UCIe-Compliant Low-Latency Interface in 3nm Featuring Matched-Delay for Dynamic Clock Gating | session |
| ISSCC | 10.1109/isscc49661.2025.10904771 | 37.2 A 2-Dimensional mm-Scale Network-on-Textiles (kNOTs) for Wearable Computing with Direct Die-to-Yarn Integration of 0.6×2.15mm2 SoC and bySPI Chiplets | fiber |
| ISSCC | 10.1109/isscc49661.2025.10904816 | 10.1 A 77GHz Hybrid TDMA-MIMO Phased-Array Radar with 186m Detection Range and 3cm Range Resolution | lidar_ranging |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074800 | 2/3-Inch 2.1Megapixel Spad Image Sensor with 156dB Single-Shot Dynamic Range and Led Flicker Mitigation Based on Weighted Photon Counting Technique | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074804 | Monolithic Optical Clock Distribution in Bulk CMOS Using I-Beam Waveguides | photonic, optical_link, detector, waveguide |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074807 | Differences in Operational Mechanisms of As- and Sb-Based Selector Only Memory for Emerging 3DXP Architecture | photonic |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074826 | A Monolithic $\mathbf{400Gbps}$ Electro-Optical Retimer with Integrated TIA and Class-AB Silicon-Photonics/VCSEL Driver in 5nm FinFET | photonic, optical_link, laser, modulator, fiber |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074898 | A 1.22 e-rms Temporal Random Noise, 110 dB High Dynamic Range, 2.988 \mu\mathrm{m}$ Pixel-Pitch 3-Stacked Digital Pixel Sensor with On-Chip HDR Merger | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074902 | A ${4} \times \text{112-Gb}/\mathrm{s}$, 3.51-pJ/Bit Monolithically Integrated Silicon-Photonic Transceiver for High-Density Co-Packaged Optics | photonic, cpo_lpo, modulator, detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074925 | Back-Illuminated U-Shape p-i-n SPAD with High PDE and Broad Spectral Response Fabricated in 110nm CIS Foundry Technology | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11074976 | Digital-To-Optical Converters (DOCs) With Improved Nonlinearity for Energy-Efficient Optical Data Transmission | photonic, optical_link, optical_other, modulator |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075014 | A Back-Illuminated 10 μm-Pitch SPAD Depth Sensor with 42.5% PDE at 940 nm using an Optimized Doping Design | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075016 | Optimization of a 3.5 μm Pitch 3D-Stacked Back-Illuminated SPAD in 40 nm CIS Technology: Achieving 37% PDP at 940 nm | detector |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075020 | A 2-Transistor-1-Modulator (2T1m) Electronic-Photonic Hybrid Memory Architecture for Deep Neural Network Cim and Very Large-Scale Transformers | photonic, optical_link, modulator, waveguide |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075035 | Adaptive Metasurface Microlens Array for Ultra-Wide-Angle CMOS Image Sensors | nanophotonic_misc |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075044 | Key Technologies and Performance Aspects for Electrical and Optical Interconnects | photonic, optical_link, modulator, detector, fiber |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075065 | A 1.2Mp 2.8 um 4-tap Indirect Time-of-Flight Sensor with 42% Quantum Efficiency at 940 nm Wavelength with Enhanced Angular Response | laser, detector, lidar_ranging |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075078 | A 25M Points/s Back-Illuminated Stacked SPAD Direct Time-of-Flight Depth Sensor with Equivalent Time Sampling for Automotive LiDAR | detector, lidar_ranging |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075134 | A 3D-Integrated 56 Gb/s Silicon Photonic Transceiver with 5nm CMOS Electronics for Optical Compute Interconnects | photonic, optical_link, modulator, fiber |
| VLSI Symposia | 10.23919/vlsitechnologyandcir65189.2025.11075198 | A 6.2mm2 56.6Gbps 18.2pJ/b oFEC Decoder for Optical Communications | optical_link |

## Non-paper rule counts

| Rule | Records |
|---|---|
| title | 91 |
