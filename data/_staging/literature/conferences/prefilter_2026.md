# Conference prefilter 2026 (DevLog-043)

Written by `scripts/conf_prefilter.py --year 2026` from the git-ignored pool `cache/literature/pool/conferences_<key>_2026.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component rows); candidates go to LLM scoring.

| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |
|---|---|---|---|---|---|---|---|---|
| OFC | whole | 793 | 0 | 2 | 0 | 145 | 646 | 2 |
| ECOC | whole | 673 | 0 | 0 | 0 | 2 | 671 | 0 |
| CLEO | whole | 1574 | 1 | 0 | 0 | 1 | 1572 | 1 |
| CLEO-PR | whole | 508 | 0 | 1 | 0 | 0 | 507 | 13 |
| ACP | whole | 651 | 1 | 0 | 0 | 0 | 650 | 107 |
| Advanced Photonics Congress | whole | 189 | 0 | 0 | 0 | 0 | 189 | 0 |
| Silicon Photonics Conference | whole | 74 | 0 | 0 | 0 | 0 | 74 | 0 |
| ISSCC | topic | 343 | 0 | 74 | 249 | 1 | 19 | 0 |
| IEDM | topic | 279 | 0 | 3 | 246 | 0 | 30 | 0 |
| VLSI Symposia | topic | 255 | 0 | 0 | 237 | 1 | 17 | 0 |
| ECTC | topic | 424 | 0 | 9 | 350 | 11 | 54 | 0 |
| Total | | 5763 | 2 | 89 | 1082 | 161 | 4429 | 123 |

Scoring batches: 30 (target size 150, conferences interleaved), `cache/literature/conf_scoring/2026/batch_NN.jsonl`.

Pool units read: `acp_2026`, `apc_2026`, `cleo_2026`, `cleopr_2026`, `ecoc_2026`, `ectc`, `iedm_2026_program`, `isscc`, `ofc_2026`, `siphotonics_2026`, `vlsi_2025on`.

## In atlas (161; not scored)

| Conference | Id | Title | Match |
|---|---|---|---|
| CLEO | 10.1364/cleo_si.2026.sth1f.2 | A 1.6 Tbit/s WDM Integrated Photonic IMDD Transmitter on Thin-Film Lithium Tantalate | title:eo:hulyal2026 |
| ECOC | 10.1364/eceoc.2026.mo3_h3 | Sputtered AlN buffer layer for low loss crystalline AlN on sapphire integrated photonics | title:lit:brunetta2026 |
| ECOC | 10.1364/eceoc.2026.th1_d1 | Silicon Photonic CWDM Filter with Compact Footprint, Low Loss, Flat-Top Transmission and High Yield | title:lit:deng2026a |
| ECTC | 10.1109/ectc51846.2026.00016 | High-Density, Energy-Efficient CPO Platform with PIC-in-Mold Interposer Architecture for AI/ML Data Centers | doi:pk:ectc51846.2026.00016 |
| ECTC | 10.1109/ectc51846.2026.00019 | High-Density Integration of III-V Devices and EICs using Vertical-Coupled Photonic Packages with Glass-IP and Redistribution Layers | doi:pk:ectc51846.2026.00019 |
| ECTC | 10.1109/ectc51846.2026.00021 | Design and Packaging of a DWDM CW-DFB Laser Array for Co-Integrated Optical Interconnects | doi:lit:mehta2026 |
| ECTC | 10.1109/ectc51846.2026.00050 | Direct Bridge Multi-die (DBrM) Package: A Novel Silicon Bridge Chiplet Packaging Technology Using Die-Edge Gluing Technique for Chip Reconstitution | doi:pk:ectc51846.2026.00050 |
| ECTC | 10.1109/ectc51846.2026.00106 | Low-Loss Optical Interconnect Designs in Optimized Glass for Co-Packaged Optics | doi:pk:ectc51846.2026.00106 |
| ECTC | 10.1109/ectc51846.2026.00110 | High-Density Polymer Waveguide Integration on Glass Substrate for CPO | doi:pk:ectc51846.2026.00110 |
| ECTC | 10.1109/ectc51846.2026.00134 | Glass Core Substrates – Next Generation Advanced Packaging Platform for AI and HPC | doi:pk:ectc51846.2026.00134 |
| ECTC | 10.1109/ectc51846.2026.00153 | Novel Temporary Bonding Film and Debonding Method Adapted for the Fabrication Process of Large Size Panel Packages | doi:pk:ectc51846.2026.00153 |
| ECTC | 10.1109/ectc51846.2026.00176 | Advancing Interconnect Performance and Reliability with Innovations in 3D Photonic Integration Packaging and Fiber Coupling | doi:pk:ectc51846.2026.00176 |
| ECTC | 10.1109/ectc51846.2026.00302 | Monolithic Passive Low-Loss Fiber Coupling to Photonic Glass Core Substrates using Ion-Exchanged Waveguides and SLE-Fabricated V-Grooves | doi:pk:ectc51846.2026.00302 |
| ECTC | 10.1109/ectc51846.2026.00346 | A Low-Cost 2.5D Photonic Silicon Interposer Assembly Process for HPC Applications | doi:pk:ectc51846.2026.00346 |
| ISSCC | 10.1109/isscc49663.2026.11409081 | A 32 Gb/s/λ 256Gb/S/Fiber Half-Rate Bandpass-Filtered Clock-Forwarding DWDM Optical Link in a 3D-Stacked 7nm EIC/65nm PIC Technology | doi:eo:song2026 |
| OFC | 10.1364/ofc.2026.m1b.1 | 9dB link margin gain using a Quantum Dot SOA in an 8-wavelength DWDM 50Gbps NRZ CPO link | components:ofc2026:M1B.1 |
| OFC | 10.1364/ofc.2026.m1b.2 | An 8×256 Gbps DWDM Silicon Photonic Microring Transmitter Using a 200 GHz Spaced Quantum-Dot Comb Laser | components:ofc2026:M1B.2 |
| OFC | 10.1364/ofc.2026.m1b.3 | Super-Channel Transmission with Ultra-Compact Microring Modulators Achieving Net 612.9 Gbps per Polarization | doi:eo:weckenmann2026 |
| OFC | 10.1364/ofc.2026.m1c.4 | Broadband Long-haul Weakly-coupled 3-LP-mode FMF Transmission only Using Single-mode Transceivers | components:ofc2026:M1C.4 |
| OFC | 10.1364/ofc.2026.m1d.2 | High-Linearity Directly-Modulated DFB Laser for Pre-Distortion-Free FMCW LiDAR | components:ofc2026:M1D.2 |
| OFC | 10.1364/ofc.2026.m1d.4 | Wafer-scale heterogeneously integrated self-injection-locked lasers | components:ofc2026:M1D.4 |
| OFC | 10.1364/ofc.2026.m1e.1 | Super linewidth broadening based on heater-free Mach–Zehnder-Interferometer-Coupled Microring Resonator | components:ofc2026:M1E.1 |
| OFC | 10.1364/ofc.2026.m1e.2 | Silicon Flat-Top MZI Based O-Band CWDM (De) Multiplexer with Arbitrary Coupling Ratio MMI Couplers | components:ofc2026:M1E.2 |
| OFC | 10.1364/ofc.2026.m1e.4 | On-Chip Programmable MZI-Based Fourier Synthesizer for Ultra-Broadband Kerr Comb Equalization | components:ofc2026:M1E.4 |
| OFC | 10.1364/ofc.2026.m1e.6 | Linear Spectral Analysis under Nonlinear Laser Frequency Sweeps | components:ofc2026:M1E.6 |
| OFC | 10.1364/ofc.2026.m1g.3 | A Non-Volatile Heterogeneous Quantum Dot III-V/Si DFB Laser with Optical Memristive Behavior | components:ofc2026:M1G.3 |
| OFC | 10.1364/ofc.2026.m2a.1 | A 256 Gb/s Silicon Euler Microring Modulator with 3 THz FSR and >67 GHz Bandwidth | doi:eo:yin2026 |
| OFC | 10.1364/ofc.2026.m2a.2 | Ultra-High Bandwidth Silicon Microring Modulator with T-Coil Inductive Peaking for >400 Gbps Transmission | doi:eo:bao2026a |
| OFC | 10.1364/ofc.2026.m2a.3 | An O-band Silicon Micro Ring Modulator for 200G/λ Applications with 1.6THz FSR | doi:eo:rakowski2026 |
| OFC | 10.1364/ofc.2026.m2a.4 | A 16×128 Gbps DWDM Wavelength-Locked Silicon Photonic Microring Transmitter Enabled by a Quantum-Dot Comb Laser | components:ofc2026:M2A.4 |
| OFC | 10.1364/ofc.2026.m2a.5 | Low-Voltage, Complex-DSP-Free 200G PAM4 / 140G OOK Operation of Si Photonic Crystal Slow-Light Modulator with Built-in EO Equalizer | doi:eo:kawahara2026 |
| OFC | 10.1364/ofc.2026.m2a.6 | A Compact Mach-Zehnder Modulator in 300 mm Silicon Photonic Platform towards 400Gbps/lane Transmission | doi:eo:yang2026 |
| OFC | 10.1364/ofc.2026.m2a.7 | Si Microring Resonator Modulators at >200Gb/s | doi:eo:patel2026 |
| OFC | 10.1364/ofc.2026.m2b.2 | A 280 Gbps Optical Transceiver with Monolithically Integrated 110 GHz Silicon Microring Modulators and 110 GHz Germanium Photodetectors | doi:eo:liu2026a |
| OFC | 10.1364/ofc.2026.m2b.3 | A 336Gb/s/lane 2.47pJ/b Integrated Transmitter with Silicon Photonic TW-MZM and BW-Boost High-Linearity Driver | doi:eo:deng2026a |
| OFC | 10.1364/ofc.2026.m2b.4 | Ferroelectric Nematic Glass-Based Silicon Photonics Modulator for Net 400 Gbps IM/DD Transmission | doi:eo:zhang2026a |
| OFC | 10.1364/ofc.2026.m2b.5 | O-Band Silicon-Plasmonic Resonant Ring Modulator Demonstrating Net-Rates of 400 Gbps | doi:eo:hess2026 |
| OFC | 10.1364/ofc.2026.m2b.6 | Scaling IM/DD Interconnects to 400 Gb/s per Lane: Component and System-Level Tradeoffs | doi:eo:tatarczak2026 |
| OFC | 10.1364/ofc.2026.m2d.1 | Waveguide Superlattices with Artificial Gauge Field for High-performance Thermo-Optic Switching | components:ofc2026:M2D.1 |
| OFC | 10.1364/ofc.2026.m2d.2 | Curved Tunable Directional Couplers Empower Ultralow-Crosstalk, Low-Loss Optical Switch Fabrics | components:ofc2026:M2D.2 |
| OFC | 10.1364/ofc.2026.m2d.6 | O-band SiPh 2x2x2λ Polarization Diversity Optical Switch with PDL ≤0.5dB | components:ofc2026:M2D.6 |
| OFC | 10.1364/ofc.2026.m2e.4 | One-to-Ten Multicast of Self-injection Locking Laser with Sub-kHz Linewidth Enabled by Cross Phase Modulation | components:ofc2026:M2E.4 |
| OFC | 10.1364/ofc.2026.m2e.5 | A 4×40 GBaud Femtojoule Kerr All-Optical Switch based on Silicon-Organic Hybrid Nanocavities | components:ofc2026:M2E.5 |
| OFC | 10.1364/ofc.2026.m4b.2 | A 256 Gb/s DWDM Optical I/O in a 3D-stacked EIC/PIC Silicon Photonics Platform | components:ofc2026:M4B.2 |
| OFC | 10.1364/ofc.2026.m4d.2 | IQ Modulators with Two Segments using InP/SOI Chip-on-Wafer Bonding Process for Optical DAC | doi:eo:tanaka2026 |
| OFC | 10.1364/ofc.2026.m4d.3 | High L-band Responsivity of Compact InP-on-Si Coherent-Receiver PICs via Chip-on-Wafer Bonding | components:ofc2026:M4D.3 |
| OFC | 10.1364/ofc.2026.m4d.4 | Truly-Differential Drive of TFLN TWE-MZM by Linear SiGe Driver in a Codesigned Hybrid Integrated Assembly | doi:eo:aimone2026 |
| OFC | 10.1364/ofc.2026.m4d.5 | 82-mm-long Optical Link using Micro-transfer-printed Directly Modulated Membrane Laser and Photodetector on SiN Waveguide: Toward Wafer-scale Optical Interconnects | components:ofc2026:M4D.5 |
| OFC | 10.1364/ofc.2026.th1a.3 | 180 Gb/s PAM-4 Optical Link by Cryogenic VCSEL | components:ofc2026:Th1A.3 |
| OFC | 10.1364/ofc.2026.th1a.4 | Record 91-mW Cryogenic VCSEL Enabling 140-Gb/s PAM-4 Transmission from 3 K to 40 K for Quantum Optical Interconnects | components:ofc2026:Th1A.4 |
| OFC | 10.1364/ofc.2026.th1c.3 | 400G/lane for Linear-drive Optics Applications | doi:eo:zhou2026 |
| OFC | 10.1364/ofc.2026.th1c.4 | 1.6 Tb/s Monolithic InP Transmitter PIC with DFB, MZM, and SOA Arrays | doi:eo:porto2026 |
| OFC | 10.1364/ofc.2026.th1d.1 | Photonics Heterogeneous Integration (PHI) of Thin-Film Lithium Niobate and Hydrogen-Free Silicon Nitride on a 200-mm Silicon Photonics Platform | doi:eo:tobing2026 |
| OFC | 10.1364/ofc.2026.th1d.3 | Glass Waveguides with 0.01 dB/cm Bend Loss for High-Speed, High-Density Optical Fan-Out for Co-Packaged Optics | components:ofc2026:Th1D.3 |
| OFC | 10.1364/ofc.2026.th1d.4 | Low Loss and Mass Producible Multi-Core Fiber Fan-In/Fan-Out Device Based on Laser Direct Writting Glass Waveguides | components:ofc2026:Th1D.4 |
| OFC | 10.1364/ofc.2026.th1d.5 | Post Fabrication Permanent Tuning of Double Ring Filters for Narrow Linewidth Integrated Laser | components:ofc2026:Th1D.5 |
| OFC | 10.1364/ofc.2026.th1d.6 | Bridging ultrahigh-Q integrated microresonators with optical fiber manufacturing | components:ofc2026:Th1D.6 |
| OFC | 10.1364/ofc.2026.th1d.7 | Towards fiber-like-loss for photonic integration from violet to near-IR | components:ofc2026:Th1D.7 |
| OFC | 10.1364/ofc.2026.th1f.5 | High-Power Kerr Comb Source for Data Communications | components:ofc2026:Th1F.5 |
| OFC | 10.1364/ofc.2026.th1f.6 | A photonic integrated mode-locked laser based on dispersion-managed mode-locking architecture | components:ofc2026:Th1F.6 |
| OFC | 10.1364/ofc.2026.th1g.2 | Three-Mode Reconfigurable Optical Add-Drop Multiplexer | components:ofc2026:Th1G.2 |
| OFC | 10.1364/ofc.2026.th1g.4 | Multicore Fiber Coupled Backside-Emitting VCSEL/PD Arrays for High-Bandwidth Optical Interconnects in Data Center | components:ofc2026:Th1G.4 |
| OFC | 10.1364/ofc.2026.th1h.1 | Low Threshold and RIN in 100-kHz-class Linewidth Monolithic Dual-Mode DFB Laser with 300-GHz Frequency Spacing for sub-THz Transmission | components:ofc2026:Th1H.1 |
| OFC | 10.1364/ofc.2026.th1h.2 | Silicon-Organic Hybrid (SOH) Racetrack Modulators for 200 Gbit/s PAM4 Signaling with Ultra-low Drive Voltages | doi:eo:kholeif2026 |
| OFC | 10.1364/ofc.2026.th1h.3 | DC-to-GHz Modulators in Ferroelectric Nematic Liquid Crystal-on-Si Platforms | doi:eo:taghavi2026a |
| OFC | 10.1364/ofc.2026.th1h.4 | High Efficiency and High Speed Electro-Optical Modulator Based on Hybrid Calcium Titanate and Lithium Niobate | doi:eo:su2026 |
| OFC | 10.1364/ofc.2026.th1k.2 | Cost-Effective 228-Gb/s Extended-Reach SC-PON using a Dithered Uncooled DFB Laser and Hybrid Integrated Stokes Receiver | components:ofc2026:Th1K.2 |
| OFC | 10.1364/ofc.2026.th2a.1 | Hybrid Integration of O-band InP SOA array and PLC using PLC/SiN Spot-Size Converter | components:ofc2026:Th2A.1 |
| OFC | 10.1364/ofc.2026.th2a.10 | DFB Laser Stabilization Against On-Chip Parasitic Reflections Using Controlled Feedback from a Silicon Ring Resonator | components:ofc2026:Th2A.10 |
| OFC | 10.1364/ofc.2026.th2a.11 | A 280 Gbps PAM6 Silicon Photonic Tabbed-Electrode Mach-Zehnder Modulator with Co-Optimized Modulation Efficiency and Electro-Optic Bandwidth | doi:eo:liu2026c |
| OFC | 10.1364/ofc.2026.th2a.12 | 67 GHz graphene electro-absorption modulators on silicon with 80 Gb/s C-band and 40 Gb/s O-band NRZ data rates | doi:eo:tiberi2026 |
| OFC | 10.1364/ofc.2026.th2a.14 | Record-High 90-GHz Silicon Microring Modulator with Compact RLC Modeling and 224-Gb/s PAM4 Operation toward Co-Packaged Optics Integrations | doi:eo:lin2026 |
| OFC | 10.1364/ofc.2026.th2a.15 | SiGe Photodetector Using a Tapered Ge Design for 400 Gbps Optical Links | components:ofc2026:Th2A.15 |
| OFC | 10.1364/ofc.2026.th2a.20 | High-efficiency cladding-pumped C+L-band uncoupled 4-core EDFA with integrated multicore isolators and FWDMs | components:ofc2026:Th2A.20 |
| OFC | 10.1364/ofc.2026.th2a.21 | Evaluation of an Erbium Doped Waveguide Amplifier RF performance in Microwave Photonics Applications | components:ofc2026:Th2A.21 |
| OFC | 10.1364/ofc.2026.th2a.29 | Ultra-compact Quantum Dot Micro-Ring Laser Neuron for Photonic Spiking Neural Networks | components:ofc2026:Th2A.29 |
| OFC | 10.1364/ofc.2026.th2a.37 | Enhancing coherent PON power budget through SOA boosting and DSP compensation | components:ofc2026:Th2A.37 |
| OFC | 10.1364/ofc.2026.th2a.46 | Net 5.8 Tbps IM/DD Transmission over 2 km using 25 Simultaneous 100 GHz Comb Channels and a Single SOA | components:ofc2026:Th2A.46 |
| OFC | 10.1364/ofc.2026.th2a.6 | Energy-Efficient Non-volatile Si Optical Phase Shifter using Charge-Trap Flash MOS Stack with Graphene Electrode | components:ofc2026:Th2A.6 |
| OFC | 10.1364/ofc.2026.th2a.7 | Leveraging a Nonvolatile MEMS Switch for Sub-Lithography Silicon Photonics | components:ofc2026:Th2A.7 |
| OFC | 10.1364/ofc.2026.th2a.8 | Meta-lens for co-package optics and fiber array unit coupling | components:ofc2026:Th2A.8 |
| OFC | 10.1364/ofc.2026.th2a.9 | Demonstration of A Low-Loss Ultra-Compact Silicon-Based Arrayed Waveguide Grating with 1.6 nm Channel Spacing | components:ofc2026:Th2A.9 |
| OFC | 10.1364/ofc.2026.th3a.5 | A Monolithic CMOS 28Gb/s PAM-4 Optical Receiver Front-End with Lateral-Enhanced P-Well/N-Well APD for VCSEL-Based Links | components:ofc2026:Th3A.5 |
| OFC | 10.1364/ofc.2026.th3c.1 | Chiplet-to-Chiplet All-to-All Interconnecting Photonic Interposer Using AWGRs with 3D Ultrafast-Laser-Inscription | components:ofc2026:Th3C.1 |
| OFC | 10.1364/ofc.2026.th3c.3 | Vertical Optical Coupling Tapers for Co-Packaged Optics with Multimode Fiber and High-Speed Photodetectors | components:ofc2026:Th3C.3 |
| OFC | 10.1364/ofc.2026.th3c.5 | Ultra-Low Loss Compact SiP Polarization Compensator for CPO with an ELS | components:ofc2026:Th3C.5 |
| OFC | 10.1364/ofc.2026.th3f.1 | Germanium Photodetectors with >100 GHz Bandwidth and >1.1 A/W Responsivity on 200-mm Silicon Photonics Platform | components:ofc2026:Th3F.1 |
| OFC | 10.1364/ofc.2026.th3f.2 | 360 Gbps Ge-on-Si Avalanche Photodiodes Operating in the O- and C-Band | components:ofc2026:Th3F.2 |
| OFC | 10.1364/ofc.2026.th3f.3 | A Ge/Si photodiode exceeding 110 GHz with 0.9 A/W, low capacitance and operating at -0.5 V for O and C-band applications | components:ofc2026:Th3F.3 |
| OFC | 10.1364/ofc.2026.th3f.4 | 92 GHz Bandwidth and High Power Ge PD with distributed absorption regions and interdigitated electrode | components:ofc2026:Th3F.4 |
| OFC | 10.1364/ofc.2026.th3f.5 | Uniformly Absorbed Waveguide-integrated Germanium Photodetector for High-power and High-speed Receiver | components:ofc2026:Th3F.5 |
| OFC | 10.1364/ofc.2026.th3f.6 | Low-voltage microring-assisted Ge avalanche photodiodes with 56 Gbaud on a 300-mm wafer | components:ofc2026:Th3F.6 |
| OFC | 10.1364/ofc.2026.th3f.7 | 260 Gbit/s PAM-4 Waveguide-Integrated Graphene Photodetector with >110 GHz Bandwidth based on Hybrid Plasmonic Slot Structure | components:ofc2026:Th3F.7 |
| OFC | 10.1364/ofc.2026.th3f.8 | 61-port fan-shaped Ge-on-Si photodetector for waveguide-multiplexed photonic matrix-vector multiplication | components:ofc2026:Th3F.8 |
| OFC | 10.1364/ofc.2026.th3h.4 | Hyperspectral Photonic Tensor Core Driven by III-V/Si Membrane Laser Modulators and Programmable Photonics | components:ofc2026:Th3H.4 |
| OFC | 10.1364/ofc.2026.th3j.4 | Barium Titanate DP-IQM Enabling Net 1 Tbps/λ ZR and Coherent-Lite Data Center Networks | doi:eo:qiu2026a |
| OFC | 10.1364/ofc.2026.th3j.5 | Silicon-Organic Hybrid (SOH) IQ Modulators with Sub-1 V π-Voltages Operating at 200 GBd 16QAM and 144 GBd 64QAM | doi:eo:kotz2026 |
| OFC | 10.1364/ofc.2026.th4a.1 | 4-ch × 400-Gbps PAM4 O-band Membrane InGaAlAs EA-DFB Laser Array on a Si Photonics Platform | doi:eo:aihara2026 |
| OFC | 10.1364/ofc.2026.th4a.2 | C-band 110-GHz-Bandwidth Thin-Film Lithium Tantalate Modulator Enabling 768 (536) Gbit/s Line (Net) Data Rates | doi:eo:xu2026b |
| OFC | 10.1364/ofc.2026.th4a.3 | High Temperature >35GHz Bandwidth Oxide-Confined VCSELs for 200G-PAM4 Links | components:ofc2026:Th4A.3 |
| OFC | 10.1364/ofc.2026.th4a.4 | 400G/lane PAM4 Modulation Using Silicon Mach-Zehnder Modulators | doi:eo:dong2026 |
| OFC | 10.1364/ofc.2026.th4a.5 | Fully Integrated 1064 nm Transmitters with Widely Tunable GaAs Lasers and > 100-GHz Thin-Film LiNbO3 Modulators | doi:eo:shen2026 |
| OFC | 10.1364/ofc.2026.th4a.6 | TFLN-based Wafer-Level Co-Packaged Optics Engine for Ultrahigh-Bandwidth Electro-Optical Modulation | doi:eo:huang2026 |
| OFC | 10.1364/ofc.2026.th4a.7 | 1.6T (8×200Gb/s) 2×FR4 Silicon Photonic IMDD Transceiver with Monolithically Integrated Ultra-Low Crosstalk and Wideband Multiplexer | components:ofc2026:Th4A.7 |
| OFC | 10.1364/ofc.2026.th4b.2 | Driver-less 448 Gbps PAM4 and 1.2 Tbps 16-QAM IMDD/Coherent-lite transmission using TFLN optical DACs | doi:eo:starnault2026 |
| OFC | 10.1364/ofc.2026.th4b.3 | Barium Titanate Enabling Net 1.6T (4x448 Gbps PAM4) On a Silicon Photonics Platform | doi:eo:qiu2026 |
| OFC | 10.1364/ofc.2026.tu2d.3 | Samsung Foundry 300-mm Silicon Photonics Platform for HPC/AI Applications | components:ofc2026:Tu2D.3 |
| OFC | 10.1364/ofc.2026.tu2d.4 | An Innovative 300mm Back Side Integrated Silicon Photonics Platform for 200Gbits/s/lane Applications | components:ofc2026:Tu2D.4 |
| OFC | 10.1364/ofc.2026.tu2j.2 | Adjoint-optimized Dual-Layer Grating Couplers for Low-Loss, High-Bandwidth Optical Interconnects | components:ofc2026:Tu2J.2 |
| OFC | 10.1364/ofc.2026.tu2j.3 | Inverse-Designed Etch-Stable Ring Modulators | doi:eo:sun2026 |
| OFC | 10.1364/ofc.2026.tu2j.4 | Ultrasmall SCL-band Wavelength Multiplexers Using Mosaic-Based Digital Metamaterial | components:ofc2026:Tu2J.4 |
| OFC | 10.1364/ofc.2026.tu2j.5 | Inverse-Designed Edge Couplers for Multimode Silicon Nitride Photonics | components:ofc2026:Tu2J.5 |
| OFC | 10.1364/ofc.2026.tu3c.1 | Crosstalk-Resilient Wavelength Locking for Si Micro-Ring-Resonator-Based Ultra-Dense WDM Receivers | components:ofc2026:Tu3C.1 |
| OFC | 10.1364/ofc.2026.tu3c.2 | Ring resonator-based dynamic controller for precise wavelength separation of a DWDM laser source | components:ofc2026:Tu3C.2 |
| OFC | 10.1364/ofc.2026.tu3c.4 | Silicon Ring-Based WDM Filter with a Low Tuning Power of 3.80 mW/π per Channel | components:ofc2026:Tu3C.4 |
| OFC | 10.1364/ofc.2026.tu3c.5 | Piezoelectrically tunable athermal Mach-Zehnder interferometer based on a tantalum pentoxide platform | components:ofc2026:Tu3C.5 |
| OFC | 10.1364/ofc.2026.tu3j.1 | High-Speed EMLs for AI/ML Applications | doi:eo:ohata2026 |
| OFC | 10.1364/ofc.2026.tu3j.2 | Low Loss Electro-absorption Modulator with Extrapolated Bandwidth of 180 GHz Enabled by Ultra-thin Ge Process | doi:eo:cai2026 |
| OFC | 10.1364/ofc.2026.tu3j.3 | High-Bandwidth-Density Uncooled EML Array for up to 770 Gb/s/mm and 11 km Fiber Reach | doi:eo:theurer2026 |
| OFC | 10.1364/ofc.2026.tu3j.4 | Differential Drive EML with Tandem Modulator Structure for 200G/Lane and Beyond Applications | doi:eo:oe2026 |
| OFC | 10.1364/ofc.2026.tu3j.5 | 360 Gbps PAM4 Differentially Driven EML with 100 GHz 3-dB Bandwidth Dual Series-Connected EAMs for Next-Generation 3.2 Tbps Data Center Transceivers | doi:eo:okuda2026 |
| OFC | 10.1364/ofc.2026.tu3j.6 | 400G per lane Differential Drive Electroabsorption Modulated Lasers (EML) with 99GHz 6-dB EO BW for next generation 3.2T IM-DD Applications | doi:eo:bhasker2026 |
| OFC | 10.1364/ofc.2026.tu3j.7 | 4λ x 226 Gbps PAM4 Transmission Over 2-km SSMF with Differential Drive EA-DFB Lasers Under 1.5-Vppd Low Swing Voltage | components:ofc2026:Tu3J.7 |
| OFC | 10.1364/ofc.2026.w1a.1 | Integrated Electro-Optic Frequency-Domain Equalizer for Ultra-Broadband Optical Modulator | doi:eo:yamaguchi2026 |
| OFC | 10.1364/ofc.2026.w1a.2 | A 60 GHz EO Bandwidth Mach-Zehnder Modulator for 200G/λ O-band Datacom in 300-mm Monolithic CMOS Silicon Photonics Foundry | doi:eo:gong2026 |
| OFC | 10.1364/ofc.2026.w1a.3 | Thin-Film Lithium Niobate Modulators with 110 GHz Bandwidth and 1.9 V·cm Efficiency on 200-mm Silicon Substrate | doi:eo:zhang2026b |
| OFC | 10.1364/ofc.2026.w1a.4 | Sub-V-driven 110-GHz O-band Electro-optic Modulator on Thin-film Litihum Tantalate | doi:eo:xu2026a |
| OFC | 10.1364/ofc.2026.w1a.5 | Lithium-Tantalate-on-Fused Silica Mach-Zehnder Modulators | doi:eo:li2026a |
| OFC | 10.1364/ofc.2026.w1a.6 | High-Efficiency Ring-Assisted Mach-Zehnder Modulator on a Lithium Tantalate-on-Silicon Nitride Platform | doi:eo:valdez2026 |
| OFC | 10.1364/ofc.2026.w1a.7 | A 1.6 Tbit/s WDM Integrated Photonic IMDD Transmitter on Thin-Film Lithium Tantalate | doi:eo:hulyal2026 |
| OFC | 10.1364/ofc.2026.w1b.3 | >+25-dBm × 8-Channel SOA-Integrated DFB-LD-based TOSA for CPO External Laser Sources | components:ofc2026:W1B.3 |
| OFC | 10.1364/ofc.2026.w1b.4 | A 53-Gbaud NRZ/PAM4 × 8-Channel 1060-nm Single-Mode VCSEL-Based Ultra-Compact and High-Energy-Efficient CPO Transceiver for Full-Reach Datacenter Links | components:ofc2026:W1B.4 |
| OFC | 10.1364/ofc.2026.w1b.5 | 106-Gbps 940-nm Flip-Chip Back-Emitting VCSEL with Metalens for NPO/CPO Applications | components:ofc2026:W1B.5 |
| OFC | 10.1364/ofc.2026.w2a.1 | Broadband MUTC-PD Based Photonic THz Transmitter for Multiband Wireless Communications | components:ofc2026:W2A.1 |
| OFC | 10.1364/ofc.2026.w2a.10 | Reliability and Output Power Improvement of GaAs Nano-Ridge Lasers Integrated on 300 mm Silicon | components:ofc2026:W2A.10 |
| OFC | 10.1364/ofc.2026.w2a.11 | High Thermal Efficiency Tunable Laser with Wide wavelength range and Frequency-Sweep Bandwidth | components:ofc2026:W2A.11 |
| OFC | 10.1364/ofc.2026.w2a.12 | A 4 Tbps 16-Channel DWDM Transmitter Using Extended-Depletion Silicon Photonic Microdisk Modulator Array | doi:eo:bao2026b |
| OFC | 10.1364/ofc.2026.w2a.14 | High-Bandwidth Serpentine Segmented Silicon Photonic Mach-Zehnder Modulator for 192 Gbaud Transmission | doi:eo:liu2026b |
| OFC | 10.1364/ofc.2026.w2a.15 | Greater than 100mW Coupled Power from O-band Quantum Dot Laser to Silicon Nitride Waveguides through Micro-Transfer Print Integration | components:ofc2026:W2A.15 |
| OFC | 10.1364/ofc.2026.w2a.2 | On-Chip Wavelength Monitoring in a Widely Tunable Hybrid InP/Polymer Photonic THz Source | components:ofc2026:W2A.2 |
| OFC | 10.1364/ofc.2026.w2a.42 | 300-Gb/s/λ PAM4 IM/DD Link Enabled by GeSi Electro-absorption Modulator and BU-GRU Equalization | doi:eo:li2026b |
| OFC | 10.1364/ofc.2026.w2a.5 | Ultracompact High-Speed Surface-Reflective Modulator with Organic Electro-Optic Thin Film | doi:eo:karakida2026 |
| OFC | 10.1364/ofc.2026.w3e.1 | Ultra-High Optical Output Power External Laser Sources for Co-Packaged Optics | components:ofc2026:W3E.1 |
| OFC | 10.1364/ofc.2026.w3e.2 | DFB laser array based on two-dimensional sampling structure and tilted Bragg grating | components:ofc2026:W3E.2 |
| OFC | 10.1364/ofc.2026.w3e.3 | Athermally Fixed-Wavelength Operation of Twin Electro-Optically Tunable RTF Laser for Cost-Effective Scale-Out in Coherent Network | components:ofc2026:W3E.3 |
| OFC | 10.1364/ofc.2026.w3e.4 | A 6.4 Tbps Optical Transmitter with Low-loss and High-Uniformity Inverse-Designed Multiplexer on a 300-mm CMOS Platform | components:ofc2026:W3E.4 |
| OFC | 10.1364/ofc.2026.w3e.5 | Toward 400 G/Lane Silicon Differential-Drive Mach-Zehnder Modulator with > 80 GHz Bandwidth for Optical Interconnects | doi:eo:wang2026a |
| OFC | 10.1364/ofc.2026.w3e.6 | 180 GBaud PAM4 Driver-Modulator Engine for IM/DD Transmissions in the O-Band | doi:eo:tran2026 |
| OFC | 10.1364/ofc.2026.w3e.7 | Highly Reliable 210-GHz Vertical-illumination Photodiode with Interference-based Enhanced Absorption in O-band | components:ofc2026:W3E.7 |
| OFC | 10.1364/ofc.2026.w3f.4 | High Speed and Low Power Consumption Optical DAC Transmitter Using Fully Integrated CMOS and Silicon Segmented Modulator | doi:eo:sobu2026 |
| OFC | 10.1364/ofc.2026.w4b.1 | Low Loss Optical Coupling to Photonic Integrated Circuits via Adaptive-Facet-Attached Microlenses | components:ofc2026:W4B.1 |
| OFC | 10.1364/ofc.2026.w4b.2 | All-dielectric integrated microlens coupler for scalable and efficient photonic I/Os | components:ofc2026:W4B.2 |
| OFC | 10.1364/ofc.2026.w4b.5 | Efficient Spatial and Polarization Mode Multiplexer for Few-Mode Fibers Using Silicon-Based Grating Couplers | components:ofc2026:W4B.5 |
| OFC | 10.1364/ofc.2026.w4b.6 | Broadband Dual-Mode Grating Coupler for Efficient Fiber to Chip Interface in Mode Division Multiplexing Systems | components:ofc2026:W4B.6 |
| OFC | 10.1364/ofc.2026.w4e.2 | 500 mW O-Band Photonic-Crystal Surface-Emitting Lasers and Scalable 2D Arrays for Multi-Channel CPO Applications | components:ofc2026:W4E.2 |
| OFC | 10.1364/ofc.2026.w4e.3 | 200-Gb/s 1060-nm Single-Mode Coupled-Cavity VCSEL Enabling Modal-dispersion Free >50-GHz Bandwidth over 500-m Multimode Fiber | components:ofc2026:W4E.3 |
| OFC | 10.1364/ofc.2026.w4e.4 | High-Performance, Cost-Effective SWIR VCSELs: A New Source for Optical Interconnects | components:ofc2026:W4E.4 |
| OFC | 10.1364/ofc.2026.w4e.5 | O-band Membrane Surface-Emitting Laser on a Si Substrate Demonstrating 100-Gbps PAM-4 Operation | components:ofc2026:W4E.5 |
| OFC | 10.1364/ofc.2026.w4j.4 | A 420 Gb/s/lane O-Band PAM-4 TOSA Based on Thin-Film Lithium Niobate for IM-DD Applications | doi:eo:yu2026 |
| OFC | 10.1364/ofc.2026.w4k.3 | High-Performance Laser Written Heterodyne Receiver for Photonic Quantum Information Processing | components:ofc2026:W4K.3 |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577543 | An 800 Gbps/Fiber Silicon Photonic Microring-Based DWDM Transceiver in an Open-Cavity Package | doi:eo:levy2026 |

## Topic-filtered conferences: candidates

Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.

| Conference | Id | Title | Hits |
|---|---|---|---|
| ECTC | 10.1109/ectc51846.2026.00015 | Proposal of a Novel Opto-Electronic Fan-Out Wafer-Level Packaging Based on Optical RDL and Opto-Chiplets | photonic, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51846.2026.00017 | Photonic-Electronic Integration on Glass Substrate with Temperature-Stabilized Vertical Optical Coupling by Resin-Encapsulated Collimation Mirror | photonic, optical_link, optical_other, waveguide |
| ECTC | 10.1109/ectc51846.2026.00018 | Thin-Film Lithium Niobate Hybrid Integration for Co-packaged Optics | photonic, optical_link, cpo_lpo, modulator, nanophotonic_misc |
| ECTC | 10.1109/ectc51846.2026.00020 | A 106-Gb/s × 8-Channel 1060-nm Single-Mode VCSEL-Based Ultra-Compact CPO Transceiver enabling 2-km Parallel-Optical Links | optical_link, cpo_lpo, laser, fiber |
| ECTC | 10.1109/ectc51846.2026.00028 | Scalable Low-Temperature Bonding for Packages Targeting Large-Format Interposers: High Throughput and High Reliability | photonic |
| ECTC | 10.1109/ectc51846.2026.00036 | Developments of Polymer Microwave Fiber Coupler in eWLB Package for Ultra-High-Speed Communication at D- and Y-Band | fiber |
| ECTC | 10.1109/ectc51846.2026.00046 | Thermal Stress Reliability Optimization of TGV Density, Size, and Material Engineering for Glass based Advanced Substrate Technology | cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00053 | Demonstration of an Optical Packaged Substrate with Embedded Silicon Photonic Transceiver for High Performance Chiplet Packaging | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00054 | Process Integration Challenges in Heterogeneous Integration of XPU, HBM and Photonic Chiplets for AI/HPC Applications | photonic |
| ECTC | 10.1109/ectc51846.2026.00063 | Next-Generation Optical-Electrical Co-Design Interconnect Using Low-Temperature Hybrid Bonding Technology | optical_other, waveguide |
| ECTC | 10.1109/ectc51846.2026.00068 | In-Situ Cure Monitoring of EMC by Fiber Bragg Grating and Dielectric Sensors with Molecular Dynamics Validation for Accurate Warpage Prediction | fiber |
| ECTC | 10.1109/ectc51846.2026.00102 | Influence of Metal Surface Characteristics on Auto Focus Reference Position and Pattern Fidelity in Fine-Pitch RDL Applications | optical_link |
| ECTC | 10.1109/ectc51846.2026.00107 | Detachable Glass Waveguide Connector for Co-Packaged Optics on Silicon Photonics platform with <1.5 dB/Facet Passive Coupling and 280 mW Power Handling | photonic, optical_link, optical_other, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51846.2026.00108 | Laser Cleaning of Optical Couplers on Photonic Integrated Circuits | photonic, optical_link |
| ECTC | 10.1109/ectc51846.2026.00109 | Development of a High-Efficiency, Wide-Temperature-Range Optical Coupling Structure for CPO Modules | photonic, optical_link, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51846.2026.00111 | Low-Loss Polymer Waveguide Device for Fiber-to-Chip and Chip-to-Chip Connection | cpo_lpo, waveguide, fiber |
| ECTC | 10.1109/ectc51846.2026.00112 | Integrated Assembly Process For Pluggable Fiber Connector For Co-Packaged Optics | photonic, optical_link, optical_other, cpo_lpo, modulator, fiber |
| ECTC | 10.1109/ectc51846.2026.00116 | Optical Engine (OE) Integration Challenges for Next-Generation CPO on Networking and HPC Application | photonic, optical_link, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51846.2026.00132 | Near-IR Excited Upconversion Nanoparticles for Optical Wafer-to-Wafer Bonding | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00144 | Vertical Interconnects Characterization for 448 Gbps/lane Co-Packaged Optics using Double-Sided Probing Method | optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00145 | Photonic Interconnects in Glass Core for AI Data Center Applications | photonic, optical_other, laser |
| ECTC | 10.1109/ectc51846.2026.00146 | Photonic Fabric™ Interconnect for a Scale-up Network Solution in Accelerated Computing | photonic, optical_link, modulator |
| ECTC | 10.1109/ectc51846.2026.00147 | Advanced 3D Packaging Optics Engine with Integrated Micro-VCSEL Array for Ultra-High Bandwidth Optical Interconnect | photonic, optical_link, cpo_lpo, laser |
| ECTC | 10.1109/ectc51846.2026.00148 | Fabrication and transfer of fine pitch RDL using Si temporary carrier combined with IR laser release approach | session |
| ECTC | 10.1109/ectc51846.2026.00149 | IR Laser Debond Process Modeling | session |
| ECTC | 10.1109/ectc51846.2026.00150 | Novel Organic Temporary Bonding Material for High-Temperature Semiconductor Processing Applications | session |
| ECTC | 10.1109/ectc51846.2026.00151 | Study of Sn Damascene Process for Novel Fine Pitch Micro-Bump Formation and Bonding | session |
| ECTC | 10.1109/ectc51846.2026.00152 | Thin cleanable organic laser release layer with ultralow laser transmittance below 360 nm wavelength for TBDB | cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00154 | Electroplated Indium Micro-Bumps: Toward Scalable Low Temperature Ultra-Fine Pitch Interconnects | session |
| ECTC | 10.1109/ectc51846.2026.00170 | Physics-Informed Neural Network Approach for Fast Prediction of Temperature Distribution and Hot Spots in Co-Packaged Optics | photonic, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00177 | Photonic Fabric™ Chiplets for Co-Packaged Optics in AI Data Centers | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00178 | V-groove Based Edge Coupling Enabled by Optical Glass Coupler Attach for Co-packaged Optics | photonic, optical_link, cpo_lpo, fiber |
| ECTC | 10.1109/ectc51846.2026.00190 | Non-Destructive Characterization of Laser-Induced Molecular Modification in Glass for Selective Etching to fabricate Through-Glass Vias (TGV) in Advanced Packaging | photonic |
| ECTC | 10.1109/ectc51846.2026.00232 | Optical RDL Interposer Technology using Polymeric Hybrid Bonding and Waveguide for Integrated CPO | optical_other, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51846.2026.00233 | Multi-Mode Polymer Waveguides for Co-Packaged Optics | photonic, optical_link, optical_other, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51846.2026.00258 | Warpage Prediction of PCB in Multi-Laminating Processes Considering Cure Shrinkage and Anisotropic Visco-Elastic Properties of Prepreg Core | fiber |
| ECTC | 10.1109/ectc51846.2026.00295 | Low-Loss Polymer Waveguides Based Architecture for Co-packaged Optics | photonic, optical_link, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51846.2026.00296 | Laser Assisted Transfer (LAT) of Coupon of III-V Epitaxial Layer on Silicon Photonics devices | photonic, laser, detector |
| ECTC | 10.1109/ectc51846.2026.00300 | Ultra-High Optical Power ELSFP Modules for CPO SiPh-Based Transceivers | optical_link, optical_other, cpo_lpo, laser, fiber |
| ECTC | 10.1109/ectc51846.2026.00304 | Multi-channel and multi-scale Optical Performance for a Detachable Edge-Coupling Connector with a Glass Coupler and Expanded Beam in CPO | optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00307 | Inverse Design for Ion-Exchanged Waveguides in Photonic Glass Core Substrates | photonic, cpo_lpo, wdm, waveguide |
| ECTC | 10.1109/ectc51846.2026.00311 | Optical Multi-Chip Interconnect Bridge (OMIB) Interposer Demonstration to Enable High-density Photonic Interconnects for High-Performance Computing Applications | photonic, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00315 | Low-Temperature Ultrathin Al2O3-SiO2 Direct Bonding: Development and Optimization for Heterogeneous Integration of All-Optical Neuromorphic Chips | photonic, optical_other, laser |
| ECTC | 10.1109/ectc51846.2026.00316 | Piezo-Magnetostrictive Transducer-Powered Wireless Implanted Sensors for Monitoring Hemodynamics | photonic, detector |
| ECTC | 10.1109/ectc51846.2026.00325 | Unit Level Die-to-die Attach with Low Thermal Input Thermo-compression Bonding towards Co-packaged Optics Applications | photonic, optical_link, cpo_lpo, nanophotonic_misc |
| ECTC | 10.1109/ectc51846.2026.00337 | Proposal of a Novel Design Method for Inter-Channel Crosstalk in High-Density Optical Interconnects toward Massively Parallel Co-Packaged Optics | optical_link, optical_other, cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51846.2026.00342 | Through-Glass Via and Substrate Recess Technologies: Enabling Embedded Devices and Co Packaged Optics in Advanced Glass Packaging | photonic, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00358 | A Compact Optical Engine With Novel 2D Thin Film Micro-VCSEL Array Architecture for CPO and LPO Application at 3.2 Tbps | photonic, optical_link, optical_other, cpo_lpo, laser, fiber, nanophotonic_misc |
| ECTC | 10.1109/ectc51846.2026.00371 | A study of lithography process comparison for Co-Package Optics | cpo_lpo, waveguide |
| ECTC | 10.1109/ectc51846.2026.00373 | Overcoming BEOL Thermal Constraints Via Low-Temperature Cu–Cu and Cu–Oxide Bonding of α-Ga2O3 UV-C Photodetectors | detector |
| ECTC | 10.1109/ectc51846.2026.00379 | Sub-Millimeter GaN-on-Si Dielet Fabrication in Advanced Packaging Substrates Using Femtosecond Laser for 3D Heterogeneous Integration Applications | photonic |
| ECTC | 10.1109/ectc51846.2026.00384 | Assembly Process Development for Ultra-large 88x52mm size Fan-Out Interposer with Bridge Chips to integrate Multi-HPC, HBM, and Photonic Optical Engine Chiplets | photonic, optical_link, cpo_lpo |
| ECTC | 10.1109/ectc51846.2026.00399 | Thermal Distribution Analysis of a 2.5D CPO Structure Integrated with a DFB Laser | photonic, cpo_lpo, laser |
| ECTC | 10.1109/ectc51846.2026.00419 | Photonic Dielet Integration into Electrically Active FlexTrate™ for High Bandwdith Connectors | photonic, optical_link, fiber |
| IEDM | program:iedm2026:13-2 | FlexCMOS: Single-die Flexible Electronics Enabled by XeF₂-etched SOI CMOS | photonic |
| IEDM | program:iedm2026:17-4 | Type II InAs/GaSb heterostructures a promising material platform for quantum computing | modulator |
| IEDM | program:iedm2026:17-5 | Programmable Electro-Optic Quantum Photonic Circuits for Hybrid Quantum Simulation | photonic, fiber |
| IEDM | program:iedm2026:19-3 | AlN/GaN/AlN XHEMTs on 100-mm Bulk AlN Substrates by MOCVD | photonic |
| IEDM | program:iedm2026:21-8 | Promising Superlattice-Engineered Hf1-xZrxO2 with Record-High Pyroelectric Energy Harvesting and Electrocaloric Cooling for On-Chip Thermal Management | detector |
| IEDM | program:iedm2026:22-1 | Backside-Etch Enabled 4× Sensitivity Enhancement of Optical Ultrasound Sensors in a 45-nm Electronic-Photonic CMOS Process | photonic |
| IEDM | program:iedm2026:26-1 | A 5-μm-Pixel Filter-Free Micro-Spectrometer Array via Asymmetric Dual PN Junctions for Multispectral Imaging from Deep Ultraviolet to Visible Band | optical_other, detector |
| IEDM | program:iedm2026:26-2 | Reconfigurable Thin-Film Imager with 3T + 2PD Active Pixel Structure | detector |
| IEDM | program:iedm2026:26-3 | The First Optical-Electrical Co-Encoded Photodiode Array Integrated with On-Chip Bragg-pair Filter for Miniaturized Hyperspectral Ultraviolet Imaging Sensor | detector |
| IEDM | program:iedm2026:26-4 | First Demonstration of Thermally Robust Wafer-Scale AlGaN/InGaN QD Micro-LEDs with 1.3-GHz Bandwidth at 100 A/cm⊃2] for Optical Interconnects | optical_link, microled_link |
| IEDM | program:iedm2026:26-5 | Optoelectronic Neurons and Synapses on a GaN Platform for Free-Space Photonically Interconnected Neuromorphic Computing | photonic, detector |
| IEDM | program:iedm2026:26-6 | A Symmetry-Broken Semiconductor Drift Chamber with 0.1 e⁻ Noise Charge Enabling Pixel-Free In- Sensor Spatial Computing and 25-ns Shot Imaging | session |
| IEDM | program:iedm2026:26-7 | Mg-Engineered β-Ga2O3 Photoconductive Switches with >11 kV Breakdown, ~1012 Off/On Ratio and Sub-ns Response under Sub-Bandgap Excitation | detector |
| IEDM | program:iedm2026:28-2 | Complementary Optically Triggered 1200-V Lateral GaN Switch with RSP-BV Performance Comparable to Electrically Driven Switches | optical_control |
| IEDM | program:iedm2026:30-2 | Isolated Optically-Addressable Control of GaN Non-Volatile RF Switch for Reconfigurable RF FEMs | optical_control |
| IEDM | program:iedm2026:36-6 | 8-Memory Charge-Domain Global Shutter CMOS Image Sensor Architecture for Smooth High- Dynamic-Range Video Capture | detector |
| IEDM | program:iedm2026:39-4 | Photonic Interconnect for Scalable Memory in Accelerated Computing | photonic, optical_link |
| IEDM | program:iedm2026:4-1 | A Monolithically Integrated Sn-Pb Perovskite/CMOS Visible-to-Near-Infrared Image Sensor Achieving 17.79 lp/mm Spatial Resolution | detector |
| IEDM | program:iedm2026:4-3 | W2W-Integrated Intelligent Image Sensor with Reconfigurable In-Pixel Signed MAC and Direct Spike Encoding | detector |
| IEDM | program:iedm2026:4-6 | Monolithic 3D Integration of Optical Filter, Phototransistor and RRAM for In-/Near-Sensor Computing in Diamond NV Quantum Sensing | optical_other, detector |
| IEDM | program:iedm2026:42-1 | Dual-Mode AlGaN/GaN Double-Channel Soft X-Ray Detector With Back-to-Back Schottky Contacts and an Interelectrode Trench for Self-Powered Monitoring and High-Contrast Imaging | detector |
| IEDM | program:iedm2026:42-2 | An Amphibious Multidimensional Polarization Photosensor for 360° Omnidirectional Underwater Full-Stokes Imaging in Turbid Water Environment | detector |
| IEDM | program:iedm2026:6-4 | WSe₂/Lithium Niobate Dual-Type Electro-Optic Modulator Array for Bipolar Weight Encoding, Bidirectional Propagation in MRM-Based PNNs | photonic, modulator, detector |
| IEDM | program:iedm2026:8-1 | 10-μm Ge-on-Si SPAD with Record Low DCR of 0.60 Mcps, NEP 1.61×10-15 W-Hz-1/2 at 1310nm under Room Temperature with Good Wafer Uniformity | detector |
| IEDM | program:iedm2026:8-2 | Metasurface-SPAD Array Enabling Compact Polarization-Resolving Quantum Receivers | photonic, optical_other, detector, nanophotonic_misc |
| IEDM | program:iedm2026:8-3 | Achieving Tens-of-Hz-Level Dark Count Rate in SiC UV SPADs at Room and Elevated Temperatures | detector |
| IEDM | program:iedm2026:8-4 | A 32-Gb/s/λ, 8-λ Fully Integrated DWDM Optical Engine for Co-Packaged Optics | photonic, optical_link, cpo_lpo, wdm, modulator, detector |
| IEDM | program:iedm2026:8-5 | Wafer-Scale TFLN-on-Silicon Photonics Heterogeneous Integration Platform Featuring 110- GHz TFLN Modulators and Ge Photodetectors for 400 G/Lane Optical Interconnects | photonic, optical_link, modulator, detector |
| IEDM | program:iedm2026:8-6 | First Demonstration of Wafer-Scale Integration of Phase-Change Material (PCM) with Silicon Photonics for Photonics Functional Diversification | photonic |
| IEDM | program:iedm2026:8-7 | First Demonstration of a SISCAP-Based Vernier Ring Laser for High-Speed Wavelength Tuning | wdm, laser, lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11408982 | 7.7 A Fully Reconfigurable Hybrid SPAD Vision Sensor with 134dB Dynamic Range Using Time-Coded Dual Exposures | detector |
| ISSCC | 10.1109/isscc49663.2026.11409040 | 14.1 THz-TSI: A 0.33pJ/b 264Gb/s Through-Silicon Interconnect Module for 3D Integration Utilizing Terahertz Coupling | session |
| ISSCC | 10.1109/isscc49663.2026.11409067 | A 3.19pJ/b Electro-Optical Router with 18ns Setup Frame-Level Routing and 1-to-6 Wavelength-Flexible Link Capacity for Photonic Interposers | photonic, optical_link |
| ISSCC | 10.1109/isscc49663.2026.11409070 | 23.4 A 6.4Tb/s 4.2pJ/b Co-Packaged Optics ASIC with Direct-Drive Integrated TIA and Retimed Segmented Mach-Zehnder Modulator Driver in 7nm FinFET | photonic, cpo_lpo, modulator |
| ISSCC | 10.1109/isscc49663.2026.11409086 | A 2×500Gb/s Monolithic Silicon-Photonic DWDM PAM-4 Transceiver in 45nm CMOS SOI | photonic, wdm, modulator |
| ISSCC | 10.1109/isscc49663.2026.11409159 | 22.1 A Cryo-CMOS Color-Center Quantum Controller with Diamond Waveguide Micro-Chiplet Integration | photonic |
| ISSCC | 10.1109/isscc49663.2026.11409168 | A Single-Chip Laser Diode Driver with Built-In Frequency-Sweep Linearization for FMCW LiDAR | laser, lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11409176 | 23.2 A 2-Channel 800Gb/s Transceiver for Coherent-Lite Applications with <300ns Latency in 5nm FinFET | optical_link |
| ISSCC | 10.1109/isscc49663.2026.11409182 | VoxCAD: A 0.82-to-81.0mW Intelligent 3D-Perception dToF SoC with Sector-Wise Voxelization and High-Density Tri-Mode eDRAM CIM Macro | lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11409221 | 7.1 54×42 LiDAR 3D-Stacked System-On-Chip with On-Chip Point Cloud Processing and Hybrid On-Chip/Package-Embedded 25V Boost Generation | detector, lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11409229 | A Multi-Range, Multi-Resolution LiDAR Sensor with 2,880-Channel Modular Survival Histogramming TDC and Delay Compensation Using Double Histogram Sampling | lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11409240 | A 480×320 CMOS LiDAR Sensor with Tapering 1-Step Histogramming TDCs and Sub-Pixel Echo Resolvers | detector, lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11409243 | 7.5 a 26.0mW 30fps 400X300-Pixel SWIR Ge-SPAD dToF Range Sensor with Programmable Macro-Pixels and Integrated Histogram Processing for Low-Power AR/VR Applications | detector, lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11409254 | 14.2 An $8\lambda\times 38\text{Gb}/\mathrm{s}/\lambda$ 106fJ/b Optical WDM Transmitter in 45nm CMOS SOI | photonic, wdm, modulator |
| ISSCC | 10.1109/isscc49663.2026.11409263 | A CMOS Neural Probe with 1280 Electrodes and 88 Emission Sites Featuring Thermo-Optic Switching and on-Chip Calibration for Dual-Wavelength Optogenetics | photonic, detector |
| ISSCC | 10.1109/isscc49663.2026.11409273 | A 212Gb/s/λ 0.91pJ/b Direct-Drive O-Band Monolithic Coherent Transmitter Based on Carrier-Injection-Mode Mach-Zehnder Modulator | optical_link, modulator |
| ISSCC | 10.1109/isscc49663.2026.11409325 | A 128×96 Multimodal Flash LiDAR SPAD Imager with Object Segmentation Latency of 18μs Based on Compute-Near-Sensor Ising Annealing Machine | detector, lidar_ranging |
| ISSCC | 10.1109/isscc49663.2026.11409355 | 23.6 A 112Gb/s NRZ Heterodyne Detection 23ns Settled Burst-Mode RX with CD Suppression and Envelope Demodulation for 100G PON | photonic, fiber |
| ISSCC | 10.1109/isscc49663.2026.11409357 | A 40Gb/s 8mW-OMA 1-to-N VCSEL Driver for Parallel and Wireless Optical Links Using 150nm GaN HEMT | optical_link, laser |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577250 | A $\mathbf{3 2 G b} / \mathbf{s}$ Optical Receiver Utilizing a Differential TIA with $- 1 7. 3 d B m$ Sensitivity in a 3D-Stacked Silicon Photonics Platform | photonic, optical_link, detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577285 | A 90.6 pJ/pixel 1280×800 65 fps cm-Scale Fully Integrated Video Encoder System Utilizing a 2×2 Microlens Array | nanophotonic_misc |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577286 | First Demonstration of High-Precision (15 Bits) Photonic-Electronic Hybrid Compute-in-Memory System Based on FeFET Pockels Photonic Memory | photonic |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577289 | Membrane III-V Photonic Devices on Silicon Photonics Platform for Short-Distance Optical Interconnections | photonic, optical_link, optical_other, laser, modulator |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577327 | A 3.86 TOPS/W TTFS-Based Neuromorphic Image Sensor Featuring Clocked-Recharging SPAD Pixels and Sub-Pixel-Array-Level Processing | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577350 | A 3-nm FinFET CMOS PAM-4 Retimer for $\mathbf{8 0 0 - Gb} / \mathbf{s}$ and $\mathbf{1. 6 - T b} / \mathbf{s}$ Optical Modules | optical_link |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577355 | A $28 \mathrm{nm} 0.7$ pJ/Bit Optically-Programmable, Fully-Digital Sram-Based Receiver Array with on-Chip Skew Calibration for Energy-Efficient Wireless Data Transfer | optical_control |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577356 | Monolithic Photonic BiCMOS Technology with 400-GHz SiGe-HBTs and Germanium-Fin Photodiodes | photonic, detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577383 | Depletion-Mode Iii-V/Si SISCAP Mach-Zehnder Modulator Breaking the Efficiency-Bandwidth Trade-off for Co-Packaged Optics | photonic, cpo_lpo, modulator |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577385 | A 0.69-pJ/b 4x80-Gb/s MRM-Based Coherent Optical Transmitter with Time-Multiplexed Thermal Tuning | photonic, optical_link, cpo_lpo, modulator |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577397 | A Hybrid Processing-In-Sensor Architecture With a Computational Mosaic Array and Residual-Enhanced Analog Skip Connections for Robust Color Vision | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577413 | A SPAD-Based iToF Flash LiDAR Sensor with a Coarse-Fine Operation Scheme Robust Against Strong Background Light | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577415 | A 300-Channel Photometry Neural Probe with In-Pixel Adaptive-Noise $\boldsymbol{\Delta} \boldsymbol{\Sigma}$ Modulators Achieving $\mathbf{1 6. 8 ~ f A} / \sqrt{ } \mathbf{H z}$ Noise for High-Sensitivity Fluorescence Recording | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577483 | All-Digital Event-Based Vision Sensor with Scene Adaptive Power-Saving Pixels and Three-Layer Neural Network for Object Detection | detector |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577496 | A 0.416-pJ/b, 32-Gb/s 3D-Stacked Optical NRZ Receiver with −18.5-dBm OMA Sensitivity Using Self-Timed Decision Feedback Equalization | photonic |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577590 | Back-Illuminated CMOS-SPAD with Full-Surround Anode Structure Achieving Sub-50 ps Timing Jitter for High-Precision Physical-AI Sensors | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnologyandcir65830.2026.11577598 | A Monolithic Optical IQ Coherent Receiver in Unmodified Bulk CMOS | photonic, detector, waveguide |

## Non-paper rule counts

| Rule | Records |
|---|---|
| session | 3 |
| title | 86 |
