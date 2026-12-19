# Conference prefilter 2020 (DevLog-043)

Written by `scripts/conf_prefilter.py --year 2020` from the git-ignored pool `cache/literature/pool/conferences_<key>_2020.jsonl`; rules in `config/literature/buckets_conferences.yaml`. Rerunning overwrites this file. Columns: pool = records in the pool files; duplicates = same uid or same normalized title within the conference (incl. IEEE copies of Optica papers and superseded partial harvests); non-paper = front matter, session overviews, tutorials, short courses, forums, panels, keynotes without a paper, records with neither authors nor abstract; off-topic = ISSCC / IEDM / VLSI / ECTC records without an optics term (after process-laser, inspection and RF phrases are blanked) and outside an optics session; in atlas = DOI or title already in `data/registry/sources.csv` (OFC 2026: presentation has component rows); candidates go to LLM scoring.

| Conference | Filter | Pool | Duplicates | Non-paper | Off-topic | In atlas | Candidates | Candidates without abstract |
|---|---|---|---|---|---|---|---|---|
| OFC | whole | 666 | 1 | 2 | 0 | 3 | 660 | 2 |
| ECOC | whole | 303 | 0 | 5 | 0 | 5 | 293 | 1 |
| CLEO | whole | 1844 | 2 | 0 | 0 | 6 | 1836 | 1 |
| CLEO-PR | whole | 487 | 0 | 0 | 0 | 0 | 487 | 0 |
| ACP | whole | 524 | 1 | 0 | 0 | 0 | 523 | 0 |
| Advanced Photonics Congress | whole | 465 | 1 | 0 | 0 | 0 | 464 | 1 |
| IPC | whole | 340 | 0 | 4 | 0 | 4 | 332 | 0 |
| ISSCC | topic | 276 | 2 | 61 | 199 | 0 | 14 | 0 |
| IEDM | topic | 232 | 0 | 1 | 212 | 1 | 18 | 0 |
| VLSI Symposia | topic | 229 | 1 | 12 | 204 | 0 | 12 | 0 |
| ECTC | topic | 360 | 0 | 14 | 326 | 0 | 20 | 0 |
| Total | | 5726 | 8 | 99 | 941 | 19 | 4659 | 5 |

Scoring batches: 32 (target size 150, conferences interleaved), `cache/literature/conf_scoring/2020/batch_NN.jsonl`.

Pool units read: `acp_cr`, `apc_cr`, `cleo_cr`, `cleopr_cr`, `ecoc`, `ectc`, `iedm`, `ipc`, `isscc`, `ofc_cr`, `vlsi`, `vlsic_cr`.

## In atlas (19; not scored)

| Conference | Id | Title | Match |
|---|---|---|---|
| CLEO | 10.1364/cleo_at.2020.af3k.4 | Efficient bidirectional piezo-optomechanical transduction between microwave and optical frequency | title:lit:jiang2020a |
| CLEO | 10.1364/cleo_si.2020.sm2o.5 | Low-loss, high-bandwidth fiber-to-chip coupling using capped adiabatic tapered fibers | title:lit:khan2020 |
| CLEO | 10.1364/cleo_si.2020.sm4j.2 | Monolithically Fabricated Subwavelength Grating Filters for O-band MUX/DEMUX Applications | doi:lit:afzal2020 |
| CLEO | 10.1364/cleo_si.2020.stu3h.6 | Turn-Key, High-Efficiency Kerr Comb Source | title:lit:kim2019a |
| CLEO | 10.1364/cleo_si.2020.stu3h.8 | Ultra-efficient frequency comb generation in AlGaAs-on-insulator microresonators | title:lit:chang2020a |
| CLEO | 10.1364/cleo_si.2020.stu4o.1 | Observation of stimulated Brillouin scattering in silicon nitride integrated waveguides | title:lit:gyger2020 |
| ECOC | 10.1109/ecoc48923.2020.9333221 | Heterogeneous SISCAP Microring Modulator for High-Speed Optical Communication | doi:lit:srinivasan2020b |
| ECOC | 10.1109/ecoc48923.2020.9333367 | Ultra-Fast Tunable Laser Enabling 4 ns Coherent Slot Switching Beyond 100 Gbit/s | doi:lit:verolet2020 |
| ECOC | 10.1109/ecoc48923.2020.9333388 | Inverted p-down pin photodiode exceeding 70-GHz bandwidth featuring low operating bias voltage of 2 V | doi:lit:nada2020 |
| ECOC | 10.1109/ecoc48923.2020.9333392 | Silicon Photonic MEMS Add-Drop Filter | doi:lit:sattari2020 |
| ECOC | 10.1109/ecoc48923.2020.9333415 | Micro-Transfer Printing of Lithium Niobate on Silicon Nitride | doi:lit:vanackere2020 |
| IEDM | 10.1109/iedm13553.2020.9372033 | Ge Photodiode with -3 dB OE Bandwidth of 110 GHz for PIC and ePIC Platforms | doi:lit:lischke2020 |
| IPC | 10.1109/ipc47351.2020.9252262 | InGaAs/GaAs Multi-Quantum Well Nano-Ridge Waveguide Photodetector Epitaxially Grown on a 300-mm Si Wafer | doi:lit:ozdemir2020 |
| IPC | 10.1109/ipc47351.2020.9252266 | Cryogenic 50 GHz VCSEL for sub-100 fJ/bit Optical Link | doi:lit:fu2020 |
| IPC | 10.1109/ipc47351.2020.9252496 | 18 GHz 3 dB bandwidth SiGe resonant photodetector in 45 nm SOI CMOS | doi:lit:de2020 |
| IPC | 10.1109/ipc47351.2020.9252499 | Wafer-scale low-loss lithium niobate photonic integrated circuits | title:lit:luke2020 |
| OFC | 10.1364/ofc.2020.t3h.3 | 45nm CMOS - Silicon Photonics Monolithic Technology (45CLO) for next-generation, low power and high speed optical interconnects | doi:lit:rakowski2020 |
| OFC | 10.1364/ofc.2020.th3i.4 | A CMOS Compatible Monolithic Fiber Attach Solution with Reliable Performance and Self-alignment | doi:lit:peng2020a |
| OFC | 10.1364/ofc.2020.th4b.4 | Hollow Core NANF with 0.28 dB/km Attenuation in the C and L Bands | doi:lit:jasion2020 |

## Topic-filtered conferences: candidates

Precision check for the regex step. Hits = `topic.terms` labels; `session` = passed by session name only.

| Conference | Id | Title | Hits |
|---|---|---|---|
| ECTC | 10.1109/ectc32862.2020.00034 | Automated Assembly of High Port Count Silicon Photonic Switches | photonic, optical_link, optical_other, fiber |
| ECTC | 10.1109/ectc32862.2020.00035 | Electro-optical co-integration of chip-components in optical transceivers for optical inter-chip communication | photonic, optical_link, optical_other, laser, waveguide |
| ECTC | 10.1109/ectc32862.2020.00036 | Integrated optical single-mode waveguide structures in thin glass for flip-chip PIC assembly and fiber coupling | photonic, fiber, nanophotonic_misc |
| ECTC | 10.1109/ectc32862.2020.00037 | Multi-Channel Single-mode Polymer Waveguide Fabricated by the Mosquito Method Realizing Low Connection Loss with Single-mode Optical Fiber Arrays | optical_other, detector, waveguide, fiber |
| ECTC | 10.1109/ectc32862.2020.00038 | Integrated silicon photonic true-time delay beam-former for wide-band phased-array antenna | photonic |
| ECTC | 10.1109/ectc32862.2020.00039 | Hybrid vanadate silicon nanophotonic platform for extreme light management at telecom bands | photonic |
| ECTC | 10.1109/ectc32862.2020.00159 | Smart and Connected Physiological Monitoring Enabled by Stretchable Bioelectronics and Deep-Learning Algorithm | photonic |
| ECTC | 10.1109/ectc32862.2020.00165 | Laser-assisted bonding (LAB) and de-bonding (LAdB) as an advanced process solution for selective repair of 3D and multi-die chip packages | optical_other |
| ECTC | 10.1109/ectc32862.2020.00176 | Mechanical Characterization of Dual Curable Adhesives | fiber |
| ECTC | 10.1109/ectc32862.2020.00206 | An Additive Production approach for Microvias and Multilayered polymer substrate patterning of 2.5μm feature sizes | laser |
| ECTC | 10.1109/ectc32862.2020.00253 | Integrated and Discrete Ultra-Thin Capacitors Based on Carbon Nanofibers with High Capacitance Density | fiber |
| ECTC | 10.1109/ectc32862.2020.00288 | 3D Composite Glass-silicon Interposer Integrated With Polymer Arrayed Waveguide Grating | photonic, optical_link, optical_other, wdm, waveguide |
| ECTC | 10.1109/ectc32862.2020.00301 | A study on laser-assisted bonding (LAB) and its influence on luminescence characteristics of blue and YAG phosphor encapsulated InGaN LEDs | laser |
| ECTC | 10.1109/ectc32862.2020.00302 | Study of solder interconnect configurations and performance of vertical laser assisted assembled “3.5D” packages | photonic, optical_link |
| ECTC | 10.1109/ectc32862.2020.00324 | Constant Poisson’s Ratio of Thermosetting Polymers: Is It Reasonable for Accurate Thermal Stress Analysis? | fiber |
| ECTC | 10.1109/ectc32862.2020.00332 | Robustness of carbon nanofiber-based MIM capacitors with ultra-high capacitance density to electrical and thermal stress | fiber |
| ECTC | 10.1109/ectc32862.2020.00337 | Effects of Process Parameters and Isothermal Fatigue Cycling on Electromechanical Properties of Screen-printed Interconnect on Nonwovens for Wearable Electronics | fiber |
| ECTC | 10.1109/ectc32862.2020.00341 | Optical Platform for Highly Precise Optical Components | optical_other, waveguide |
| ECTC | 10.1109/ectc32862.2020.00344 | Design of Optical Transmitter Module for O-band Silicon Photonic Engine | photonic, optical_link, laser, modulator, fiber |
| ECTC | 10.1109/ectc32862.2020.00354 | Design of 4-Channel 25 Gbaud/s PAM-4 Optical Transmitter Module for Short Reach Applications | optical_link, laser, fiber |
| IEDM | 10.1109/iedm13553.2020.9371896 | Sub-10mK-Resolution Thermal-Bolometric Integrated FET-Type Sensors Based on Layered Bi2O2Se Semiconductor Nanosheets | detector |
| IEDM | 10.1109/iedm13553.2020.9371911 | Low Voltage, High Brightness CMOS LEDs | photonic, optical_link |
| IEDM | 10.1109/iedm13553.2020.9371915 | Prospects for photonic implementations of neuromorphic devices and systems | photonic |
| IEDM | 10.1109/iedm13553.2020.9371944 | A Back Illuminated 10μm SPAD Pixel Array Comprising Full Trench Isolation and Cu-Cu Bonding with Over 14% PDE at 940nm | detector, lidar_ranging |
| IEDM | 10.1109/iedm13553.2020.9371950 | A 2.8 μm Pixel for Time of Flight CMOS Image Sensor with 20 ke-Full-Well Capacity in a Tap and 36 % Quantum Efficiency at 940 nm Wavelength | detector, lidar_ranging |
| IEDM | 10.1109/iedm13553.2020.9371987 | Single-Chip Beam Scanner with Integrated Light Source for Real-Time Light Detection and Ranging | optical_other, laser, lidar_ranging |
| IEDM | 10.1109/iedm13553.2020.9371989 | The Memristor Laser | laser |
| IEDM | 10.1109/iedm13553.2020.9372016 | Nanophotonic sensor implants with 3D hybrid periodic-amorphous photonic crystals for wide-angle monitoring of long-term in-vivo intraocular pressure | photonic, optical_other, nanophotonic_misc |
| IEDM | 10.1109/iedm13553.2020.9372018 | Imaging in Short-Wave Infrared with 1.82 μm Pixel Pitch Quantum Dot Image Sensor | detector |
| IEDM | 10.1109/iedm13553.2020.9372027 | The Wonderful World of Designer Ge Quantum Dots | photonic, detector |
| IEDM | 10.1109/iedm13553.2020.9372034 | Plasmonics: breaking the barriers of silicon photonics for high-performance chip-to-chip interconnects | photonic, nanophotonic_misc |
| IEDM | 10.1109/iedm13553.2020.9372052 | On-chip Phase Change Optical Matrix Multiplication Core | photonic, optical_link |
| IEDM | 10.1109/iedm13553.2020.9372059 | Electrically Reconfigurable Active Metasurface for 3D Distance Ranging | nanophotonic_misc |
| IEDM | 10.1109/iedm13553.2020.9372100 | Silicon compatible optical interconnect and monolithic 3-D integration | optical_link |
| IEDM | 10.1109/iedm13553.2020.9372102 | Low Temperature and Ion-Cut Based Monolithic 3D Process Integration Platform Incorporated with CMOS, RRAM and Photo-Sensor Circuits | detector |
| IEDM | 10.1109/iedm13553.2020.9372109 | Low power consumption and high resolution 1280X960 Gate Assisted Photonic Demodulator pixel for indirect Time of flight | photonic, lidar_ranging |
| IEDM | 10.1109/iedm13553.2020.9372123 | Flexible Bootstrapped Cascode System with Feedback for Capacitive Through-Substrate Electric Potential Measurements with a 55 dB Relative Gain | fiber |
| IEDM | 10.1109/iedm13553.2020.9372128 | Surface Wave and Lamb Wave Acoustic Devices on Heterogenous Substrate for 5G Front-Ends | modulator |
| ISSCC | 10.1109/isscc19947.2020.9062924 | 5.6 A 1/2.65in 44Mpixel CMOS Image Sensor with 0.7µm Pixels Fabricated in Advanced Full-Depth Deep-Trench Isolation Technology | detector |
| ISSCC | 10.1109/isscc19947.2020.9062934 | 6.8 A 100Gb/s NRZ Transmitter with 8-Tap FFE Using a 7b DAC in 40nm CMOS | optical_link, cpo_lpo |
| ISSCC | 10.1109/isscc19947.2020.9062978 | 12.4 A 700mW 4-to-1 SiGe BiCMOS 100GS/s Analog Time-Interleaver | session |
| ISSCC | 10.1109/isscc19947.2020.9062992 | 12.2 A 4-Channel 200Gb/s PAM-4 BiCMOS Transceiver with Silicon Photonics Front-Ends for Gigabit Ethernet Applications | photonic |
| ISSCC | 10.1109/isscc19947.2020.9062993 | 23.1 A 4GS/s 80dB DR Current-Domain Analog Front-End for Phase-Coded Pulse-Compression Direct Time-of-Flight Automotive LiDAR | lidar_ranging |
| ISSCC | 10.1109/isscc19947.2020.9063027 | 12.3 A 48GHz BW 225mW/ch Linear Driver IC with Stacked Current-Reuse Architecture in 65nm CMOS for Beyond-400Gb/s Coherent Optical Transmitters | photonic, optical_link, modulator |
| ISSCC | 10.1109/isscc19947.2020.9063045 | 5.2 A 1200×900 6µm 450fps Geiger-Mode Vertical Avalanche Photodiodes CMOS Image Sensor for a 250m Time-of-Flight Ranging System Using Direct-Indirect-Mixed Frame Synthesis with Configurable-Depth-Resolution Down to 10cm | detector, lidar_ranging |
| ISSCC | 10.1109/isscc19947.2020.9063073 | 30.6 A Low-Power BLE Transceiver with Support for Phase-Based Ranging, Featuring 5µs PLL Locking Time and 5.3ms Ranging Time, Enabled by Staircase-Chirp PLL with Sticky-Lock Channel-Switching | lidar_ranging |
| ISSCC | 10.1109/isscc19947.2020.9063092 | 5.5 A 2.1e − Temporal Noise and −105dB Parasitic Light Sensitivity Backside-Illuminated 2.3µm-Pixel Voltage-Domain Global Shutter CMOS Image Sensor Using High-Capacity DRAM Capacitor Technology | detector |
| ISSCC | 10.1109/isscc19947.2020.9063095 | 5.7 A 132dB Single-Exposure-Dynamic-Range CMOS Image Sensor with High Temperature Tolerance | detector |
| ISSCC | 10.1109/isscc19947.2020.9063101 | 5.4 A Dynamic Pseudo 4-Tap CMOS Time-of-Flight Image Sensor with Motion Artifact Suppression and Background Light Cancelling Over 120klux | detector, lidar_ranging |
| ISSCC | 10.1109/isscc19947.2020.9063107 | 5.3 An Up-to-1400nm 500MHz Demodulated Time-of-Flight Image Sensor on a Ge-on-Si Platform | laser, detector, lidar_ranging |
| ISSCC | 10.1109/isscc19947.2020.9063122 | 12.1 A 3D-Integrated Microring-Based 112Gb/s PAM-4 Silicon-Photonic Transmitter with Integrated Nonlinear Equalization and Thermal Control | photonic, optical_link, modulator |
| ISSCC | 10.1109/isscc19947.2020.9063148 | 5.1 A 240×192 Pixel 10fps 70klux 225m-Range Automotive LiDAR SoC Using a 40ch 0.0036mm2 Voltage/Time Dual-Data-Converter-Based AFE | lidar_ranging |
| VLSI Symposia | 10.1109/vlsicircuits18222.2020.9162807 | A 36-Channel SPAD-Integrated Scanning LiDAR Sensor with Multi-Event Histogramming TDC and Embedded Interference Filter | laser, detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsicircuits18222.2020.9162831 | A 2D-SPAD Array and Read-Out AFE for Next-Generation Solid-State LiDAR | detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsicircuits18222.2020.9162908 | A 120–330V, Sub-μA, 4-Channel Driver for Microrobotic Actuators with Wireless-Optical Power Delivery and over 99% Current Efficiency | optical_other |
| VLSI Symposia | 10.1109/vlsicircuits18222.2020.9162996 | A Monolithically Integrated Silicon Photonics 8×8 Switch in 90nm SOI CMOS | photonic, optical_other |
| VLSI Symposia | 10.1109/vlsicircuits18222.2020.9163060 | A Packaged Ingestible Bio-Pill with 15-Pixel Multiplexed Fluorescence Nucleic-Acid Sensor and Bi-Directional Wireless Interface for In-Vivo Bio-Molecular Sensing | optical_other, waveguide |
| VLSI Symposia | 10.1109/vlsitechnology18217.2020.9265012 | TeraPHY: An O-Band WDM Electro-Optic Platform for Low Power, Terabit/s Optical I/O | photonic, optical_link, cpo_lpo, wdm, modulator, detector |
| VLSI Symposia | 10.1109/vlsitechnology18217.2020.9265017 | Ultrahigh Responsivity and Tunable Photogain BEOL Compatible MoS2 Phototransistor Array for Monolithic 3D Image Sensor with Block-Level Sensing Circuits | detector |
| VLSI Symposia | 10.1109/vlsitechnology18217.2020.9265051 | High-Temperature Operation of Chip-Scale Silicon-Photonic Transceiver | photonic, optical_link, laser |
| VLSI Symposia | 10.1109/vlsitechnology18217.2020.9265079 | Flexible and Transparent BEOL Monolithic 3DIC Technology for Human Skin Adaptable Internet of Things Chips | optical_other |
| VLSI Symposia | 10.1109/vlsitechnology18217.2020.9265082 | O-Band GeSi Quantum-Confined Stark Effect Electro-Absorption Modulator Integrated in a 220nm Silicon Photonics Platform | photonic, optical_link, modulator, waveguide |
| VLSI Symposia | 10.1109/vlsitechnology18217.2020.9265088 | III/V-on-Bulk-Si Technology for Commercially Viable Photonics-Integrated VLSI | photonic, optical_other, laser, detector, lidar_ranging |
| VLSI Symposia | 10.1109/vlsitechnology18217.2020.9265101 | An Optically Sampled ADC in 3D Integrated Silicon-Photonics/65nm CMOS | photonic |

## Non-paper rule counts

| Rule | Records |
|---|---|
| no_author_no_abstract | 26 |
| title | 73 |
