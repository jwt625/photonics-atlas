# Conference selection 2023 (DevLog-043)

Written by `scripts/conf_prefilter.py select --year 2023 --top 500` from the scored batches (git-ignored `cache/literature/conf_scoring/2023/`). Rule: score 7+ eligible (8+ for records without an abstract, 6+ for core interconnect and packaging records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated conditions, stated numbers; floors of 45 packaging and 25 link-circuit papers measured with optics, up to the eligible supply; at most 30 % per topic; 4 per last author per topic below score 9. Papers already in the atlas are not candidates (counted below). Rerunning overwrites this file.

Selected 500 of 3996 scored records; lowest selected score 7.

| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |
|---|---|---|---|---|---|
| CLEO | 1697 | 166 | 208 | 162 | 6 |
| OFC | 646 | 91 | 130 | 96 | 4 |
| ECOC | 446 | 74 | 107 | 74 | 5 |
| ACP | 615 | 52 | 74 | 54 | 1 |
| IPC | 290 | 36 | 45 | 35 | 3 |
| Silicon Photonics Conference | 72 | 34 | 39 | 33 | 2 |
| Advanced Photonics Congress | 155 | 18 | 27 | 19 | 0 |
| ECTC | 30 | 5 | 17 | 17 | 6 |
| IEDM | 18 | 4 | 4 | 4 | 0 |
| VLSI Symposia | 12 | 3 | 4 | 4 | 0 |
| ISSCC | 15 | 2 | 3 | 2 | 0 |
| Total | 3996 | 485 | 658 | 500 | 27 |

| Topic | Eligible | Selected |
|---|---|---|
| Lasers and sources | 164 | 118 |
| Passive components | 115 | 95 |
| Modulators | 91 | 87 |
| Photodetectors | 59 | 50 |
| Transceivers and links | 55 | 50 |
| Packaging | 29 | 29 |
| Switches | 29 | 24 |
| Platforms and materials | 28 | 23 |
| Circuits for optical links | 12 | 12 |
| Other | 76 | 12 |

## Selected papers

| # | Conference | Score | Topic | Title | Id |
|---|---|---|---|---|---|
| 1 | VLSI Symposia | 10 | Transceivers and links | A 256 Gbps Heterogeneously Integrated Silicon Photonic Microring-based DWDM Receiver Suitable for In-Package Optical I/O | 10.23919/vlsitechnologyandcir57934.2023.10185280 |
| 2 | ECOC | 10 | Modulators | Demonstration of a silicon ring resonator coupling-modulator-based coherent optical sub-assembly operating at 802 Gbps | 10.1049/icp.2023.1851 |
| 3 | ECOC | 10 | Lasers and sources | A record energy efficient QSFP ELS for co-packaged optics | 10.1049/icp.2023.2364 |
| 4 | ECOC | 10 | Modulators | Up to 256 GBd PAM transmission using plasmonic ring resonator modulator | 10.1049/icp.2023.2293 |
| 5 | OFC | 10 | Transceivers and links | First Monolithically-Integrated Silicon CMOS Coherent Optical Receiver | 10.1364/ofc.2023.th2a.2 |
| 6 | OFC | 10 | Circuits for optical links | A Direct Bond Interconnect 3D Co-Integrated Silicon-Photonic Transceiver in 12nm FinFET with -20.3dBm OMA Sensitivity and 691fJ/bit | 10.1364/ofc.2023.m3i.4 |
| 7 | ACP | 10 | Transceivers and links | Real-Time 1.6T $(2\times 800\mathrm{G})$ Optical Interconnection with Coherent BiDi and SiP-Based Polarization Tracker for Dual LOs with 1THz Spacing | 10.1109/acp/poem59049.2023.10369505 |
| 8 | ECOC | 10 | Modulators | Extremely high-power laser-modulators with integrated amplifier section (EML-SOAs) | 10.1049/icp.2023.2541 |
| 9 | ECOC | 10 | Photodetectors | Accelerated dark current degradation study of monolithically integrated In 0.2 Ga 0.8 As/GaAs-on-Si nano-ridge photodetectors | 10.1049/icp.2023.2269 |
| 10 | IEDM | 9 | Modulators | First Demonstration of HZO-LNOI Integrated Ferroelectric Electro-Optic Modulator and Memory to Enable Reconfigurable Photonic Systems | 10.1109/iedm45741.2023.10413812 |
| 11 | ECOC | 9 | Modulators | Silicon microring modulator achieving 1 Tb/s net rate with coherent detection | 10.1049/icp.2023.2674 |
| 12 | OFC | 9 | Transceivers and links | First Demonstration of MWDM-Based 400G-LR4 over 10-km SSMF Supporting 400GE and OTN Dual Rates | 10.1364/ofc.2023.w3d.4 |
| 13 | CLEO | 9 | Transceivers and links | Parallel microLED-based optical links with record data rates and low power consumption | 10.1364/cleo_at.2023.am1r.2 |
| 14 | OFC | 9 | Transceivers and links | A 224 Gbps/λ O-Band Coherent Link for Intra-Data Center Applications | 10.1364/ofc.2023.m1e.5 |
| 15 | OFC | 9 | Modulators | High-Performance EO Polymer/Si and InP Nano-Hybrid Optical Modulators in O-band and C-band Wavelengths | 10.1364/ofc.2023.tu3c.4 |
| 16 | OFC | 9 | Transceivers and links | First 100 Gb/s monolithically integrated electronic-photonic coherent receiver with direct edge coupling to standard single mode fiber array | 10.1364/ofc.2023.m3i.3 |
| 17 | OFC | 9 | Lasers and sources | 16-ch 1060-nm Single-mode Bottom-emitting Metal-aperture VCSEL Array for Co-packaged Optics | 10.1364/ofc.2023.w4b.3 |
| 18 | ECOC | 9 | Transceivers and links | Net 426-Gb/s and 11.83-b/s/Hz 80-km transmission with an integrated SiP dual-polarization direct detection receiver | 10.1049/icp.2023.2673 |
| 19 | Silicon Photonics Conference | 9 | Modulators | 240/160 Gbaud OOK Silicon Photonics MZM/RRM Transmitters for Short-Reach Applications | 10.1109/siphotonics55903.2023.10141935 |
| 20 | OFC | 9 | Lasers and sources | 100 Gbps/λ Transmission with Quantum Dot O-Band Comb Source using 50 GBd PAM4/16QAM-OFDM Signals | 10.1364/ofc.2023.m4c.6 |
| 21 | OFC | 9 | Modulators | Single Lane 330 Gb/s Silicon Photonic Microring Modulator with sub 2 Vpp Driving Voltage | 10.1364/ofc.2023.th3b.4 |
| 22 | OFC | 9 | Modulators | Ultrahigh-speed silicon-based modulators/photodetectors for optical interconnects | 10.1364/ofc.2023.th3b.2 |
| 23 | OFC | 9 | Lasers and sources | Record high efficiency high-power uncooled 1.31 µm CW-DFB lasers | 10.1364/ofc.2023.m4c.1 |
| 24 | OFC | 9 | Circuits for optical links | A 0.4 pJ/bit NRZ Voltage Mode VCSEL Driver for up to 224 Gbit/s SWDM Links | 10.1364/ofc.2023.m4e.1 |
| 25 | CLEO | 9 | Packaging | Fully-Passive Optical Packaging of Arrays of Surface-Normal Electroabsorption Modulators to Fiber Arrays | 10.1364/cleo_si.2023.sf1p.3 |
| 26 | VLSI Symposia | 9 | Circuits for optical links | A 0.32pJ/b 90Gbps PAM4 Optical Receiver Front-End with Automatic Gain Control in 12nm CMOS FinFET | 10.23919/vlsitechnologyandcir57934.2023.10185378 |
| 27 | CLEO | 9 | Passive components | Vertical Silicon-on-Insulator Coupler for High Density Optical Interconnects | 10.1364/cleo_at.2023.jw2a.3 |
| 28 | ECOC | 9 | Modulators | Ultra-compact silicon IQ modulator beyond 100 GBaud | 10.1049/icp.2023.2618 |
| 29 | OFC | 9 | Modulators | 280 Gbit/s PAM-4 Ge/Si Electro-absorption Modulator with 3-dB Bandwidth beyond 110 GHz | 10.1364/ofc.2023.th4a.3 |
| 30 | ECOC | 9 | Lasers and sources | Uncooled operations of 100Gbps 1060nm single-mode metal-aperture VCSEL for standard SMF transmission | 10.1049/icp.2023.2375 |
| 31 | OFC | 9 | Transceivers and links | Net 1.6 Tbps O-band Coherent Transmission over 10 km Using a TFLN IQM and DFB Lasers for Carrier and LO | 10.1364/ofc.2023.th4b.1 |
| 32 | OFC | 9 | Transceivers and links | Ultra-dense 3D integrated 5.3 Tb/s/mm2 80 micro-disk modulator transmitter | 10.1364/ofc.2023.m3i.1 |
| 33 | ECOC | 9 | Transceivers and links | 1800 km 16QAM transmission with a 400G QSFP-DD coherent pluggable | 10.1049/icp.2023.2272 |
| 34 | ECOC | 9 | Modulators | Plasmonic modulators: bringing a new light to silicon | 10.1049/icp.2023.2642 |
| 35 | Silicon Photonics Conference | 9 | Transceivers and links | A 224 Gb/s per Channel PAM4 DR4-Tx Optical Sub-System Based on Si Micro-Ring Modulator with Hybrid Integrated Laser and SOA | 10.1109/siphotonics55903.2023.10141921 |
| 36 | ECOC | 9 | Transceivers and links | Silicon photonic direct-detection phase retrieval receiver | 10.1049/icp.2023.2238 |
| 37 | ECOC | 9 | Modulators | 256 GBd single-carrier transmission over 100km SSMF by a plasmonic IQ modulator | 10.1049/icp.2023.2587 |
| 38 | ECOC | 9 | Transceivers and links | Energy-efficient 500/800 Gbps short-reach SDM interconnects based on directly-modulated membrane lasers on silicon | 10.1049/icp.2023.1858 |
| 39 | ECOC | 9 | Circuits for optical links | Monolithic Mach-Zehnder modulator bias controls in a 45 nm silicon photonics process | 10.1049/icp.2023.2603 |
| 40 | ISSCC | 9 | Circuits for optical links | A 7 pA/$\surd\text{Hz}$ Asymmetric Differential TIA for 100Gb/s PAM-4 links with −14dBm Optical Sensitivity in 16nm CMOS | 10.1109/isscc42615.2023.10067483 |
| 41 | ISSCC | 9 | Circuits for optical links | A O.96pJ/b 7 × 50Gb/s-per-Fiber WDM Receiver with Stacked 7nm CMOS and 45nm Silicon Photonic Dies | 10.1109/isscc42615.2023.10067617 |
| 42 | ECOC | 9 | Circuits for optical links | A 100 GBd PAM-4 optical receiver using a SiGe BiCMOS traveling-wave EIC and a silicon photonic Ge photodetector | 10.1049/icp.2023.2550 |
| 43 | ECOC | 9 | Transceivers and links | A microring resonator-based clock-forwarded DWDM optical interconnect in a monolithic silicon photonics process | 10.1049/icp.2023.2604 |
| 44 | ECOC | 9 | Lasers and sources | Spot-size-converter-integrated directly modulated membrane lasers on SiC for 100-GBaud PAM-4 transmission over 2 km | 10.1049/icp.2023.2061 |
| 45 | OFC | 9 | Transceivers and links | 800 Gbps Silicon Photonics Transmitter PIC with Integrated Lasers in an Open Market Platform | 10.1364/ofc.2023.w3d.3 |
| 46 | Silicon Photonics Conference | 9 | Transceivers and links | A Single-Chip High-Speed Silicon Photonic Transmitter with Integrated Laser and Micro-Ring Modulator | 10.1109/siphotonics55903.2023.10141969 |
| 47 | IPC | 9 | Modulators | A 160 Gb/s Two-Segment Silicon Microring Modulator with Z-Shape Doping Profile | 10.1109/ipc57732.2023.10360779 |
| 48 | ECOC | 9 | Lasers and sources | 16-channel membrane directly modulated laser array on Si for 2-km transmission of 112-Gbps PAM-4 | 10.1049/icp.2023.1868 |
| 49 | ECOC | 9 | Lasers and sources | 16-channel directly-modulated membrane laser array on Si utilizing photon-photon resonance for 1.6 Tbps interconnects | 10.1049/icp.2023.2657 |
| 50 | ECOC | 9 | Transceivers and links | 194 GBaud integrated SiGe BiCMOS multiplexer and thin-film LiNbO 3 modulator module | 10.1049/icp.2023.2294 |
| 51 | ECOC | 9 | Transceivers and links | 230-Gb/s on-chip optical interconnection based on GeSi transceiver | 10.1049/icp.2023.2290 |
| 52 | ACP | 9 | Transceivers and links | Performance Analysis of Silicon-Based Optical Coherent Transceiver Chip in S-Band Based on Standard 400 G Modulation Format | 10.1109/acp/poem59049.2023.10369448 |
| 53 | ACP | 9 | Photodetectors | Transfer-Printing of III - V Photodetector for High-Bandwidth Si -Photonic Integrated Coherent Receiver | 10.1109/acp/poem59049.2023.10369913 |
| 54 | Silicon Photonics Conference | 9 | Photodetectors | Germanium Fin Photodiode with 3dB-Bandwidth >110 GHz and High L-Band Responsivity | 10.1109/siphotonics55903.2023.10141946 |
| 55 | IEDM | 9 | Transceivers and links | A silicon photonic 8λ, x 32Gbps/λ, WDM transceiver with integrated laser array and SOA for optical I/O | 10.1109/iedm45741.2023.10413683 |
| 56 | CLEO | 9 | Passive components | Low-channel-crosstalk silicon CWDM wavelength (de)multiplexer employing fabrication-tolerant cascaded MZIs with cross-port connection | 10.1364/cleo_si.2023.sm2i.3 |
| 57 | ECOC | 9 | Transceivers and links | Low-complexity balanced quasi-coherent receiver with integrated 2×2 MMI balanced photodiode and TIA for 50G PON | 10.1049/icp.2023.2449 |
| 58 | ECOC | 9 | Packaging | Enhanced butt coupling efficiency of VCSELs into hollow core fibre using a graded index fibre lens | 10.1049/icp.2023.2103 |
| 59 | Silicon Photonics Conference | 9 | Modulators | Uncooled Operation of Membrane InGaAlAs MQW Electro-absorption Modulator on Si Platform | 10.1109/siphotonics55903.2023.10141948 |
| 60 | ECOC | 9 | Photodetectors | Low dark current and high responsivity Si-contacted Ge-on-Si avalanche photodetectors in a 300-mm Si photonics platform | 10.1049/icp.2023.2489 |
| 61 | Silicon Photonics Conference | 9 | Lasers and sources | Experimental Measurement of the Tolerance on Optical Feedback for the Heterogeneous Silicon Quantum Dot Comb Laser | 10.1109/siphotonics55903.2023.10141925 |
| 62 | ECOC | 9 | Photodetectors | Monolithic integration of III-V photodiodes and emitters on silicon | 10.1049/icp.2023.2328 |
| 63 | ECOC | 9 | Modulators | Ultra-compact DP-IQ modulator with hybrid integration of InP-based high-speed modulator and Si-based optical circuit | 10.1049/icp.2023.1843 |
| 64 | ECOC | 9 | Lasers and sources | Compact single wavelength laser optical sub-assembly integrated with one-chip wavelength locker for short reach coherent communication | 10.1049/icp.2023.1840 |
| 65 | IPC | 9 | Lasers and sources | Stable CW operation of III-V/Si hybrid lasers by chip-on-wafer direct bonding technique using UV-ozone hydrophilization | 10.1109/ipc57732.2023.10360742 |
| 66 | IEDM | 9 | Platforms and materials | Photonic BiCMOS Technology with 80 GHz Ge Photo Detectors and 100 GHz Ge Electro-Absorption Modulators | 10.1109/iedm45741.2023.10413677 |
| 67 | OFC | 9 | Passive components | Passive Integrated Athermal (De) Multiplexers on 300 mm Silicon Photonics Wafers | 10.1364/ofc.2023.m4i.2 |
| 68 | ECOC | 9 | Photodetectors | Monolithic InP-based coherent 53 GHz photodetector PIC with integrated polarization rotator-splitter | 10.1049/icp.2023.1832 |
| 69 | ECOC | 9 | Transceivers and links | 8λ×200 Gb/s WDM transmission enabled by a hybrid-integrated comb source without optical amplification | 10.1049/icp.2023.2425 |
| 70 | ECTC | 9 | Packaging | A Heterogeneously Integrated Wafer-level Processed Co-Packaged Optical Engine for Hyper-scale Data Centres | 10.1109/ectc51909.2023.00043 |
| 71 | ECTC | 9 | Packaging | Development of Electronic-Photonic 3D System in Package: Architecture, Integration, and Scaling | 10.1109/ectc51909.2023.00327 |
| 72 | CLEO | 9 | Lasers and sources | Multi-wavelength injection locking by single section QD comb lasers | 10.1364/cleo_si.2023.sth3q.4 |
| 73 | OFC | 9 | Photodetectors | High-Power Performance of Type-II GaInAsSb/InP Uniform Absorber Uni-Traveling Carrier Photodiodes | 10.1364/ofc.2023.th2a.7 |
| 74 | OFC | 9 | Photodetectors | Demonstration of an Ultra-High-Responsivity All-Silicon Avalanche Photodetectors | 10.1364/ofc.2023.w1a.2 |
| 75 | CLEO | 9 | Passive components | Chalcogenide Glasses Microresonators with Ultra-high Q-factor in Near- and Mid-infrared Regions | 10.1364/cleo_si.2023.sm3g.5 |
| 76 | ECOC | 9 | Modulators | Ultra-high efficiency electro-optic modulator on thin-film lithium niobate | 10.1049/icp.2023.2653 |
| 77 | CLEO | 9 | Lasers and sources | Experimental Demonstration of Photonic Crystal Nanolaser with sub-µA Threshold Current | 10.1364/cleo_si.2023.sth1q.2 |
| 78 | IEDM | 9 | Photodetectors | Fully CMOS-Compatible Room-Temperature Waveguide-Integrated Bolometer Based on Germanium-on-Insulator Platform at Mid-Infrared Operating Beyond 4 μm | 10.1109/iedm45741.2023.10413868 |
| 79 | CLEO | 9 | Lasers and sources | A dual-mode 2 × 2 semiconductor optical amplifier on an InP membrane | 10.1364/cleo_si.2023.sf2o.2 |
| 80 | Silicon Photonics Conference | 9 | Photodetectors | GeSi APD with Ultralow Dark Currents for LiDAR | 10.1109/siphotonics55903.2023.10141970 |
| 81 | CLEO | 9 | Passive components | Design and Characterization of High-Q Micro-Ring Resonator using X-Cut LNOI | 10.1364/cleo_at.2023.jw2a.133 |
| 82 | CLEO | 9 | Lasers and sources | Self-assembled gratings in chalcogenide microresonators for ultralow-threshold integrated Brillouin lasers | 10.1364/cleo_si.2023.sth1f.7 |
| 83 | ECOC | 9 | Modulators | Electric-field-induced Pockels effect based phase modulator on micron-thick silicon photonic platform | 10.1049/icp.2023.2343 |
| 84 | CLEO | 9 | Passive components | Compact Low-loss S-bends Designed by CMA-ES | 10.1364/cleo_si.2023.sf3e.1 |
| 85 | OFC | 9 | Photodetectors | Heterogeneous balanced photodetector on silicon nitride with 30 GHz bandwidth and 26 dB common mode rejection ratio | 10.1364/ofc.2023.w2b.2 |
| 86 | CLEO | 9 | Photodetectors | Ultra-narrowband interference circuits for 1.25 GHz gated single-photon InGaAs/InP avalanche photodiodes | 10.1364/cleo_at.2023.jth2a.35 |
| 87 | ACP | 9 | Platforms and materials | 0.9-dB/m Single-Mode Silicon Nitride Nonlinear Integrated Waveguides for Continuous-Wave Wavelength Conversion | 10.1109/acp/poem59049.2023.10368890 |
| 88 | OFC | 9 | Passive components | Universal CMOS-Foundry Compatible Platform for Ultra-Low Loss SOI Waveguide Bends | 10.1364/ofc.2023.th3a.5 |
| 89 | CLEO | 9 | Lasers and sources | Titanium:sapphire-on-insulator microresonator laser | 10.1364/cleo_si.2023.sf1k.2 |
| 90 | IPC | 9 | Lasers and sources | Free Space Emission Spectra and Bandwidths of Vertical Cavity Surface Emitting Lasers (VCSELs) for Optical Wireless Communication | 10.1109/ipc57732.2023.10360608 |
| 91 | CLEO | 9 | Passive components | Line-by-Line Inscription of Waveguide Bragg Gratings in Bulk Glass Using Femtosecond Laser | 10.1364/cleo_at.2023.jtu2a.13 |
| 92 | OFC | 9 | Switches | On-Chip Universal Linear Optics using a 4x4 Silicon Photonic Coherent Crossbar | 10.1364/ofc.2023.tu3b.3 |
| 93 | IPC | 9 | Lasers and sources | Widely Tunable Frequency Conversion with Self-Pumped Bragg Reflection Photonic Crystal Lasers | 10.1109/ipc57732.2023.10360694 |
| 94 | CLEO | 9 | Passive components | Dual-Level Silicon Grating Coupler with a Record -0.8 dB Coupling Efficiency | 10.1364/cleo_si.2023.sm2g.8 |
| 95 | CLEO | 9 | Lasers and sources | Visible 780 nm SBS laser with mW level threshold in an ultra-high 145 million Q integrated waveguide resonator | 10.1364/cleo_si.2023.sf1k.6 |
| 96 | ACP | 9 | Passive components | A Fast Silicon Polarization Scrambling Device Utilizing Novel Thermal Tuning Scheme | 10.1109/acp/poem59049.2023.10369114 |
| 97 | CLEO | 9 | Lasers and sources | Record-High Fiber Output of External Cavity Laser Modules Using GaInAsP/InP Electric-Field-Controlled Lasers for S-band-Raman Amplifier | 10.1364/cleo_si.2023.sf2q.2 |
| 98 | CLEO | 9 | Lasers and sources | Heterogeneously Integrated Hybrid III-V/Silicon Superluminescent Diode with >10 mW Output Power | 10.1364/cleo_at.2023.ath5a.6 |
| 99 | CLEO | 9 | Lasers and sources | High-quality Integrated Chalcogenide Microring Resonators for Efficient Brillouin lasers | 10.1364/cleo_fs.2023.fth3b.5 |
| 100 | Silicon Photonics Conference | 9 | Platforms and materials | Toward FEOL integration of SiN waveguides into a photonic BiCMOS process | 10.1109/siphotonics55903.2023.10141964 |
| 101 | Silicon Photonics Conference | 9 | Photodetectors | Micro-transfer printed InGaAs photodetector on SOI platform | 10.1109/siphotonics55903.2023.10141914 |
| 102 | CLEO | 9 | Modulators | Carrier Injection Micro-ring Modulator with a High Drop Signal ON-OFF Ratio Fabricated in AIM Photonics Technology | 10.1364/cleo_at.2023.jw2a.36 |
| 103 | ACP | 9 | Passive components | Fused Tapered Fan-in/Fan-out Device of 6-Mode 7-Core Fiber Based On OM3 Multimode Fiber | 10.1109/acp/poem59049.2023.10369150 |
| 104 | IPC | 9 | Modulators | Active and passive mode-locking of a laser using a graphene modulator on an SOI chip | 10.1109/ipc57732.2023.10360780 |
| 105 | ECOC | 9 | Lasers and sources | Monolithic FMCW tunable laser with high modulation linearity and narrow linewidth | 10.1049/icp.2023.2428 |
| 106 | ECOC | 9 | Modulators | Heterogeneously integrated Si-LN microring modulator based on transfer-printing method | 10.1049/icp.2023.2581 |
| 107 | ECOC | 9 | Circuits for optical links | High symbol rate 200-GBd PDM-QPSK transmission over 3520 km using ultra-broadband InP-DHBT analogue multiplexer | 10.1049/icp.2023.2046 |
| 108 | Silicon Photonics Conference | 9 | Passive components | Low-loss Waveguide Bend Supporting a Whispering Gallery Mode | 10.1109/siphotonics55903.2023.10141913 |
| 109 | ECOC | 9 | Passive components | Low-crosstalk compact optical isolator for 4-core fiber | 10.1049/icp.2023.2054 |
| 110 | ECOC | 9 | Photodetectors | 50 Gbps vertical separate absorption charge multiplication Ge/Si avalanche waveguide photodetectors integrated in a 300-mm Si photonics platform | 10.1049/icp.2023.2486 |
| 111 | CLEO | 9 | Passive components | Compact Echelle Grating Filter for Monolithic Silicon Photonics | 10.1364/cleo_si.2023.sf1o.4 |
| 112 | OFC | 9 | Lasers and sources | III-V-on-silicon nitride narrow-linewidth tunable laser based on micro-transfer printing | 10.1364/ofc.2023.th3b.5 |
| 113 | ACP | 9 | Modulators | Highly Efficient and Differentially Driven Thin-Film Lithium Niobate Modulators Based on Reversely-Poled Arms | 10.1109/acp/poem59049.2023.10369963 |
| 114 | CLEO | 9 | Platforms and materials | Ultra-Low Loss Silicon Nitride Waveguides on Monolithic Integrated Photonics Circuits for a Mature 300 mm Wafer Scale Silicon Photonics Platform | 10.1364/cleo_at.2023.am4m.7 |
| 115 | ECOC | 9 | Modulators | Modulation enhancement through resonant microwave-photonic co-design | 10.1049/icp.2023.2368 |
| 116 | IPC | 9 | Platforms and materials | Integrated Photonic with Divacancy Defects in 4H-SiC-on-Insulator Platform | 10.1109/ipc57732.2023.10360648 |
| 117 | ECOC | 9 | Photodetectors | A lateral interleaved P-well/N-well photodetector with enhanced transit-time bandwidth in 28-nm CMOS | 10.1049/icp.2023.2099 |
| 118 | CLEO | 9 | Platforms and materials | Enhancing Thermo-Optic Tuning in Low-Loss Silicon Nitride Photonic Integrated Circuits | 10.1364/cleo_si.2023.sth1h.3 |
| 119 | CLEO | 9 | Passive components | Low-Loss High-Density Inverse-Designed Structures for High Power Signal Routing on Integrated Silicon Photonics Foundry Platforms | 10.1364/cleo_si.2023.sth4g.4 |
| 120 | CLEO | 9 | Modulators | Zero-Change CMOS Nanophotonics: Converting Foundry Semiconductor Chips to Plasmonic Electro-optic Modulators | 10.1364/cleo_si.2023.sth3r.2 |
| 121 | Silicon Photonics Conference | 9 | Platforms and materials | Monolithic Ultra-Low-Loss Si3N4 / Si Photonic Platform for High Delay Density | 10.1109/siphotonics55903.2023.10141956 |
| 122 | ACP | 9 | Passive components | A Novel Thermo-Optic Phase Shifter Based on Anti-Symmetric Bragg Grating | 10.1109/acp/poem59049.2023.10369778 |
| 123 | CLEO | 9 | Lasers and sources | Low-optical-pumping-threshold InGaAs/GaAs Nano-ridge Laser Monolithically Grown on 300 mm Silicon Substrate | 10.1364/cleo_si.2023.sth3h.3 |
| 124 | Silicon Photonics Conference | 9 | Photodetectors | An O-Band All-Silicon Microring Avalanche Photodiode with > 38 GHz RF Bandwidth | 10.1109/siphotonics55903.2023.10141950 |
| 125 | ECOC | 9 | Modulators | Z-cut barium titanate modulator on a silicon photonic platform | 10.1049/icp.2023.2616 |
| 126 | ECOC | 9 | Lasers and sources | Widely tunable O-band laser with narrow linewidth, fast switching speed and an integrated SOA | 10.1049/icp.2023.2362 |
| 127 | IPC | 9 | Lasers and sources | High-wall-plug-efficinecy InP-based photonic-crystal surfce-emitting lasers with reflective metal mirror | 10.1109/ipc57732.2023.10360708 |
| 128 | Silicon Photonics Conference | 9 | Passive components | Inverse-Designed Photonic Polarization Control for High-Density Integration on Foundry Platforms | 10.1109/siphotonics55903.2023.10141959 |
| 129 | CLEO | 9 | Switches | Low-loss, fine resolution wavelength-selective switch realized at a silicon photonics foundry | 10.1364/cleo_si.2023.stu3j.6 |
| 130 | CLEO | 9 | Lasers and sources | Low Repetition Rate Mode-Locked Laser on a Commercial Foundry Low-Index Photonic Platform | 10.1364/cleo_si.2023.sw4l.3 |
| 131 | ECOC | 8 | Transceivers and links | 1.6-Tb/s (4 SDM × 400 Gb/s/lane) O-band transmission over 10 km of installed multicore fibre | 10.1049/icp.2023.1852 |
| 132 | ECOC | 8 | Switches | C+L-band 16 × 16 16-channel silicon photonics wavelength cross-connect switch based on waveguide Bragg gratings | 10.1049/icp.2023.2080 |
| 133 | ECOC | 8 | Lasers and sources | High-performance micro-transfer-printed silicon photonic DBR laser | 10.1049/icp.2023.2592 |
| 134 | CLEO | 8 | Modulators | Ultra-Efficient Foundry-Fabricated Resonant Modulators with Thermal Undercut | 10.1364/cleo_si.2023.sf2k.6 |
| 135 | OFC | 8 | Transceivers and links | Optical Amplification-Free 310/256 Gbaud OOK, 197/145 Gbaud PAM4, and 160/116 Gbaud PAM6 EML/DML-based Data Center Links | 10.1364/ofc.2023.th4b.2 |
| 136 | OFC | 8 | Photodetectors | Low dark current backside-illuminated photodiode for 200 Gb/s operation with 40 µm wide alignment tolerance | 10.1364/ofc.2023.w1a.6 |
| 137 | ECOC | 8 | Modulators | Performance analysis of BTO-based MZM for 200 Gbps/λ O-band intra-datacenter interconnects | 10.1049/icp.2023.2510 |
| 138 | Silicon Photonics Conference | 8 | Switches | Ultra-scalable Microring-based Architecture for Spatial-and-Wavelength Selective Switching | 10.1109/siphotonics55903.2023.10141951 |
| 139 | OFC | 8 | Transceivers and links | C-band 100 Gb/s Transmission over 40 km SSMF Using a Silicon Photonic Vestigial Sideband Transmitter Based on Dual-Drive MZM and Passive Optical Delay Line | 10.1364/ofc.2023.th3e.7 |
| 140 | CLEO | 8 | Passive components | Gate-Tuning Silicon Microring Resonator Filters for On- chip Wavelength Division Multiplexing | 10.1364/cleo_si.2023.sm4p.5 |
| 141 | OFC | 8 | Modulators | A 66-GHz Lumped-EML Submodule Using Resistance-Optimized LC Resonance with Low Temperature Dependence of 3-dB Bandwidth | 10.1364/ofc.2023.w4b.4 |
| 142 | OFC | 8 | Passive components | Monolithically integrated self-aligned SiN edge coupler with <0.6/0.8 dB TE/TM insertion loss, <-39 dB back reflection and >520 mW high-power handling capability | 10.1364/ofc.2023.m3c.3 |
| 143 | Silicon Photonics Conference | 8 | Modulators | The superlinear carrier absorption enhanced silicon MOS micro-ring modulator | 10.1109/siphotonics55903.2023.10141899 |
| 144 | OFC | 8 | Lasers and sources | A high-power, power-efficient 1.3-µm SOA-integrated DFB laser for CPO applications | 10.1364/ofc.2023.m4c.4 |
| 145 | OFC | 8 | Transceivers and links | Device Engineering and Performance Optimization of Silicon PICs for 800Gb/s Coherent Transmission | 10.1364/ofc.2023.th2a.22 |
| 146 | OFC | 8 | Lasers and sources | Fully Integrated III-V-on-Silicon Multi-Port DFB Laser Comb Source for 100 GHz DWDM | 10.1364/ofc.2023.m4c.5 |
| 147 | ECOC | 8 | Switches | Experimental demonstration of 128×128 optical cross-connects with 2.45 Pbps throughput | 10.1049/icp.2023.2536 |
| 148 | OFC | 8 | Lasers and sources | Integrated Comb-Driven Silicon Photonics | 10.1364/ofc.2023.th1a.1 |
| 149 | OFC | 8 | Lasers and sources | 106-Gbps PAM4 Operation at an Extinction Ratio above 3.5 dB using a Conventional Buried-Heterostructure Directly Modulated Laser | 10.1364/ofc.2023.m2d.6 |
| 150 | OFC | 8 | Lasers and sources | Full 3-inch Wafer Processed 1060 nm Single-mode Transverse Coupled-cavity VCSEL for Data Transmission in Standard 1300nm Single-mode Fiber | 10.1364/ofc.2023.th2a.9 |
| 151 | ECOC | 8 | Switches | Experimental assessment of C- and L-band photonic integrated SOA-based-1×8 wavelength selective switch | 10.1049/icp.2023.2465 |
| 152 | OFC | 8 | Modulators | A 200Gb/s QAM-16 Silicon Photonic Transmitter with 4 Binary-Driven EAMs in An MZI Structure | 10.1364/ofc.2023.m1e.6 |
| 153 | OFC | 8 | Lasers and sources | EAM-integrated DBR-LD with 16-channel and 100-Gbps/λ PAM-4 modulation | 10.1364/ofc.2023.tu2b.4 |
| 154 | CLEO | 8 | Lasers and sources | WDM Transmission via High-Power Fully-Integrated Kerr Frequency Combs | 10.1364/cleo_si.2023.stu4l.1 |
| 155 | OFC | 8 | Modulators | 225-Gb/s PAM4 Operation Using Lumped-Electrode-Type EA-DFB Laser for 5- and 10-km Transmission with Low TDECQ | 10.1364/ofc.2023.m2d.4 |
| 156 | IPC | 8 | Circuits for optical links | A 56Gb/s PAM4 Optical Receiver Integrated with Si-Ge APD | 10.1109/ipc57732.2023.10360762 |
| 157 | ECOC | 8 | Photodetectors | Metamaterial-graphene photodetector for high-speed cryogenic signal generation | 10.1049/icp.2023.2675 |
| 158 | OFC | 8 | Switches | C- and L-band low polarization sensitive nanosecond 1×2 electro-optic MZI switch on 3-µm thick silicon platform | 10.1364/ofc.2023.m4j.3 |
| 159 | OFC | 8 | Photodetectors | A 4 × 100 Gbps DWDM Receiver using All-Si Microring Avalanche Photodiodes | 10.1364/ofc.2023.w1a.5 |
| 160 | ECTC | 8 | Packaging | Scalable Fiber-Array-to-Chip Interconnections with Sub-Micron Alignment Accuracy | 10.1109/ectc51909.2023.00130 |
| 161 | OFC | 8 | Modulators | 200G per Lane Uncooled CWDM Hybrid CMBH-Ridge Electroabsorption Modulated Lasers for 2-km Transmission | 10.1364/ofc.2023.m2d.3 |
| 162 | CLEO | 8 | Transceivers and links | Optical data transmission using inverse-designed silicon multimode photonic circuits and spectrally flattened microcombs | 10.1364/cleo_si.2023.sth3j.3 |
| 163 | ECOC | 8 | Switches | Prototype demonstration of nanosecond optical switching based on REC-DFB laser array | 10.1049/icp.2023.2363 |
| 164 | OFC | 8 | Switches | Sub-ms Data Recovery at 1,000-port Scale Optical Switch Developed with Customized Practical Devices | 10.1364/ofc.2023.m3e.4 |
| 165 | ECTC | 8 | Transceivers and links | QPSK Transmitter Photonics Integrated Circuit (PIC) with Integrated Micro-Transfer-Printed EAMs and Custom Driver Compatible with 3D Integration | 10.1109/ectc51909.2023.00127 |
| 166 | ACP | 8 | Transceivers and links | O-band TOSA enabled 100 Gbaud PAM-8 Transmission over 2 km SSMF with FFE | 10.1109/acp/poem59049.2023.10369168 |
| 167 | OFC | 8 | Modulators | 200 Gbit/s Transmitter Based on a Spin-on Ferroelectric Waveguide Modulator | 10.1364/ofc.2023.tu3c.2 |
| 168 | OFC | 8 | Switches | Core-to-Core Switching Module for 4-Core MCFs Using Silicon Photonics Matrix Switch Incorporating Silicon Vertically Curved Optical Coupler | 10.1364/ofc.2023.m4j.2 |
| 169 | Silicon Photonics Conference | 8 | Modulators | Reliable High-speed Transmitter of Spin-on Electro-optic Waveguide Modulators | 10.1109/siphotonics55903.2023.10141934 |
| 170 | ACP | 8 | Transceivers and links | 800 Gbps Integrated Silicon Photonics Receiver Chip Based on Cascaded Mach-Zehnder Interferometer (MZI) Lattice Filters | 10.1109/acp/poem59049.2023.10369752 |
| 171 | IPC | 8 | Modulators | High-speed electro-absorption modulator integrated DFB laser using traveling-wave electrodes | 10.1109/ipc57732.2023.10360542 |
| 172 | Silicon Photonics Conference | 8 | Transceivers and links | A Si Photonic BiCMOS Coherent QPSK Transmitter Based on Parallel-Dual Ring Modulators | 10.1109/siphotonics55903.2023.10141915 |
| 173 | VLSI Symposia | 8 | Transceivers and links | A Sub-500fJ/bit 3D Direct Bond Silicon Photonic Transceiver in 12nm FinFET | 10.23919/vlsitechnologyandcir57934.2023.10185246 |
| 174 | OFC | 8 | Transceivers and links | 8×250 Gbit/s PAM4 transmission over 1 km single mode fiber with an all-silicon LAN WDM transmitter | 10.1364/ofc.2023.tu3i.6 |
| 175 | Advanced Photonics Congress | 8 | Photodetectors | Inverse-Designed Polarization Rotator-Splitter Monolithically Integrated with 75 GHz Photodetectors on InP | 10.1364/iprsn.2023.im3c.3 |
| 176 | IPC | 8 | Modulators | 152 Gbaud Transmision using Strong Ferroelectric Mach-Zhender Interferometer Modulator | 10.1109/ipc57732.2023.10360588 |
| 177 | OFC | 8 | Modulators | 225 Gb/s PAM4 2 km and 10 km Transmission of EMLs with Hybrid Waveguide Structure for 800GbE and 1.6TbE Transceivers | 10.1364/ofc.2023.m2d.2 |
| 178 | Silicon Photonics Conference | 8 | Modulators | Towards subvolt and half-mm scale silicon MOS-capacitor MZI modulators | 10.1109/siphotonics55903.2023.10141906 |
| 179 | OFC | 8 | Packaging | Low Insertion Loss 128-Gbaud HB-CDM with 3D-Printed Spot Size Converter Integrated InP-based Modulator | 10.1364/ofc.2023.th2a.8 |
| 180 | OFC | 8 | Modulators | 4x 200 Gb/s EML-Array with a Single MQW Layer Stack | 10.1364/ofc.2023.m2d.5 |
| 181 | CLEO | 8 | Lasers and sources | 1060nm Single-mode Intra-cavity Metal-aperture VCSEL for over 2km Standard 1300nm SMF Transmission | 10.1364/cleo_si.2023.sth4q.2 |
| 182 | OFC | 8 | Lasers and sources | High-performance O-band QD DFB laser for uncooled operation | 10.1364/ofc.2023.th4a.1 |
| 183 | CLEO | 8 | Passive components | Efficient Silicon Photonic Add-Drop Microdisk Filters for DWDM Systems | 10.1364/cleo_at.2023.jw2a.127 |
| 184 | ACP | 8 | Modulators | A Comprehensive Equivalent Circuit Model of Silicon-Based Segmented Microring Modulators for Electronic and Photonic Integrated Circuit Codesign | 10.1109/acp/poem59049.2023.10369115 |
| 185 | OFC | 8 | Modulators | Highly Optimized O-band Si Ring Modulators for Low-Power Hybrid CMOS-SiPho Transceivers | 10.1364/ofc.2023.w3d.5 |
| 186 | Advanced Photonics Congress | 8 | Passive components | Silicon-Based Polarization Independent CWDM Optical Demultiplexer with TM-mode Rejection Filters | 10.1364/iprsn.2023.iw4a.4 |
| 187 | Silicon Photonics Conference | 8 | Passive components | A Polarization Splitter and Rotator and an Optical Demultiplexer for a Polarization-Diverse Silicon Photonic Receiver | 10.1109/siphotonics55903.2023.10141938 |
| 188 | OFC | 8 | Packaging | Integrated Microlens Coupler for Photonic Integrated Circuits | 10.1364/ofc.2023.tu3b.2 |
| 189 | OFC | 8 | Transceivers and links | 3.2Tb/s Heterogeneous Photonic Integrated Circuit Chip in a Co-Packaged Optics Configuration | 10.1364/ofc.2023.w3d.2 |
| 190 | OFC | 8 | Photodetectors | 80-GHz Bandwidth and High Responsivity of InP Coherent Receiver PIC with Butt-joint waveguide PDs | 10.1364/ofc.2023.w1a.3 |
| 191 | CLEO | 8 | Modulators | Attojoule/bit Folded Thin Film Lithium Niobate Coherent Modulators using Air-Bridge Structures | 10.1364/cleo_si.2023.sth4o.3 |
| 192 | ECOC | 8 | Switches | Large-scale silicon photonic MEMS switch with flip-chip integrated CMOS drivers | 10.1049/icp.2023.2553 |
| 193 | OFC | 8 | Packaging | Automated Assembly of 500-Count, Laser-Welded, Fiber-Optic Arrays at Density Limit | 10.1364/ofc.2023.m3c.6 |
| 194 | CLEO | 8 | Modulators | Low Loss Thin-Film Lithium Niobate Modulator with T-Rail Electrodes on Quartz Substrate Fabricated by Photolithography | 10.1364/cleo_si.2023.sth4o.4 |
| 195 | OFC | 8 | Lasers and sources | High Power Uncooled CW-DFB lasers with High Reliability | 10.1364/ofc.2023.m4c.2 |
| 196 | OFC | 8 | Transceivers and links | 30-Gbps/ch x 4 ch Simultaneous Error-Free Transmission with A Low-Power Transmitter Flip-Chip-Bonded 1.3-µm LD-Array-on-Si | 10.1364/ofc.2023.m4e.2 |
| 197 | ECOC | 8 | Transceivers and links | Towards 3.2 Tb/s direct detection polarization-multiplexed transceivers using on-chip microring assisted coherent network | 10.1049/icp.2023.2534 |
| 198 | OFC | 8 | Passive components | Low-Loss Wide-FSR Miniaturized Racetrack Style Microring Filters for ⩾1 Tbps DWDM | 10.1364/ofc.2023.th3a.3 |
| 199 | ACP | 8 | Modulators | Driverless $400-\text{Gbps}/\lambda$ PS-PAM16 Transmission Using Packaged 60-GHz Thin-Film LiNbO3 Modulator with 16-fJ/bit Energy Efficiency | 10.1109/acp/poem59049.2023.10368994 |
| 200 | OFC | 8 | Modulators | Ultrahigh Speed EA-DFB Lasers beyond 200 Gbps per Lane | 10.1364/ofc.2023.m2d.1 |
| 201 | ACP | 8 | Packaging | A Laser-to-Chip Edge Coupling Scheme Based on Novel Dual Lens | 10.1109/acp/poem59049.2023.10369127 |
| 202 | ACP | 8 | Modulators | High-Baudrate Silicon Photonics Ring Resonator Modulators for Short-Reach Applications | 10.1109/acp/poem59049.2023.10368959 |
| 203 | Advanced Photonics Congress | 8 | Transceivers and links | Single-Lane 108 Gbit/s C-band PAM-4 Transmissions over 1 km using a 40 GHz EAM and Monolithically Integrable SOA-PIN for Intra-Data Center Interconnects | 10.1364/networks.2023.new2b.3 |
| 204 | ECOC | 8 | Modulators | Ferroelectric spin-on-film based Mach-Zehnder interferometer modulator for 252 Gbit/s PAM4 transmission | 10.1049/icp.2023.2621 |
| 205 | OFC | 8 | Switches | Performance Verification of 7,424 × 7,424 Optical Switch Offering 1.4 µs Switching Time | 10.1364/ofc.2023.m4j.5 |
| 206 | OFC | 8 | Switches | Scalability Assessment of O-band SOA-based Broadcast and Select Switch with 100 Gb/s LWDM Commercial Transceivers | 10.1364/ofc.2023.th3d.3 |
| 207 | OFC | 8 | Switches | Core-Selective Switch for SDM Network based on LCPG and MEMS technology | 10.1364/ofc.2023.m4j.4 |
| 208 | ECTC | 8 | Packaging | Experimental Identification of the Failure Modes and Failure Mechanisms of Fiber to Waveguide Couplings Under Cyclic Tensile Loading | 10.1109/ectc51909.2023.00061 |
| 209 | OFC | 8 | Transceivers and links | DSP-Free Frequency Stabilized DCI Coherent Fiber Links Operating at 5.4Tbps 15λx90G-16QAM, 330G 72G-32QAM, and 336G 56G-64QAM | 10.1364/ofc.2023.m1e.3 |
| 210 | CLEO | 8 | Packaging | 3D Nano-printed Coupler with Parabolic Reflectors | 10.1364/cleo_si.2023.sf1o.3 |
| 211 | OFC | 8 | Photodetectors | 56 GBaud PAM-4 Direct Detection with High-Speed Avalanche Photodiodes | 10.1364/ofc.2023.tu3i.2 |
| 212 | OFC | 8 | Lasers and sources | Multi Aperture High Power 100G Single Mode 850nm VCSEL for Extended Reach 800G Ethernet | 10.1364/ofc.2023.m4c.8 |
| 213 | Advanced Photonics Congress | 8 | Lasers and sources | O-Band Quantum Dot Colliding Pulse Mode-Locked laser for Tbps transmission | 10.1364/iprsn.2023.itu3a.3 |
| 214 | OFC | 8 | Modulators | 200 Gbit/s Barium Titanate Modulator Using Weakly Guided Plasmonic Modes | 10.1364/ofc.2023.tu3c.3 |
| 215 | IPC | 8 | Modulators | Effects of Junction Doping Profile on the Performance of Traveling-Wave Silicon Modulators | 10.1109/ipc57732.2023.10360693 |
| 216 | OFC | 8 | Lasers and sources | 10-km Transmission of 106-Gb/s PAM4 with Directly Modulated DFB Lasers in the CWDM Range | 10.1364/ofc.2023.m2d.7 |
| 217 | Advanced Photonics Congress | 8 | Lasers and sources | Performance of Quantum-Dash Mode-Locked Laser Diode (QD-MLLD) for Data Rates Beyond Tb/s in WDM Coherent Transmission Over 80 km-SMF | 10.1364/sppcom.2023.spw4e.2 |
| 218 | CLEO | 8 | Lasers and sources | 100 GHz Amplified Mode-locked Frequency Comb with 80 Gbaud NRZ Transmission Ability Based on Ultra-fast Quantum Dot Technology | 10.1364/cleo_si.2023.sth3q.2 |
| 219 | CLEO | 8 | Lasers and sources | Eight-channel EML array based on four phase-shifted sampled Bragg gratings | 10.1364/cleo_si.2023.sf2q.3 |
| 220 | ECOC | 8 | Switches | Demonstration of an O-band InP monolithically integrated 4×4 SOA-based broadcast and select optical space switch | 10.1049/icp.2023.2094 |
| 221 | Silicon Photonics Conference | 8 | Modulators | Ultra-Compact Silicon Modulator for 124 GBaud Coherent Optical Links | 10.1109/siphotonics55903.2023.10141908 |
| 222 | ECOC | 8 | Switches | Photonic integrated nanosecond 1×2 wavelength selective switch on 3-μm silicon platform | 10.1049/icp.2023.2370 |
| 223 | CLEO | 8 | Modulators | Beyond 100-GHz bandwidth with monolithic indium phosphide integrated circuits | 10.1364/cleo_si.2023.sf2o.1 |
| 224 | OFC | 8 | Transceivers and links | Fully integrated dual-polarization silicon photonic transceiver with automated polarization control | 10.1364/ofc.2023.tu2e.3 |
| 225 | CLEO | 8 | Passive components | Silicon-Nanowire-Based Polarization Diversified CWDM Optical DeMUX Based on Delayed Interferometric Filters | 10.1364/cleo_at.2023.jw2a.15 |
| 226 | ECOC | 8 | Photodetectors | High efficiency/high bandwidth preamplified receiver for high speed networks | 10.1049/icp.2023.2336 |
| 227 | ECOC | 8 | Modulators | An integrated coherent driver modulator enabled 1.6-Tb/s coherent transmission | 10.1049/icp.2023.2068 |
| 228 | ECOC | 8 | Modulators | 2-ch EML array and assembling technique operating at 224 Gbps PAM4 | 10.1049/icp.2023.1836 |
| 229 | IPC | 9 | Other | Surface acoustic wave Brillouin scattering in a photonic integrated circuit | 10.1109/ipc57732.2023.10360748 |
| 230 | CLEO | 9 | Passive components | Efficient Intermodal Four-Wave Mixing in AlGaAs-on-Insulator Waveguide | 10.1364/cleo_si.2023.sf2p.3 |
| 231 | ACP | 9 | Other | 1 Milliwatt Pumped Error-Free 38 GBaud Wavelength Conversion with AlGaAs Microresonators of 1 GHz Intrinsic Linewidth | 10.1109/acp/poem59049.2023.10369703 |
| 232 | ACP | 9 | Passive components | Exceptionally Efficient Second-Harmonic Generation in a Double-Layer Thin-Film Lithium Niobate Waveguide | 10.1109/acp/poem59049.2023.10368731 |
| 233 | CLEO | 9 | Lasers and sources | AlGaAs soliton microcombs at room temperature | 10.1364/cleo_si.2023.sth1f.2 |
| 234 | CLEO | 9 | Other | Cavity-Enhanced 2D Quantum Emitters Deterministically Integrated with Silicon Nitride Microresonators | 10.1364/cleo_fs.2023.fth1a.3 |
| 235 | IPC | 9 | Lasers and sources | Robust Generation of Dark Soliton Combs in AlGaAs-on-Insulator Microresonators | 10.1109/ipc57732.2023.10360670 |
| 236 | ACP | 9 | Passive components | An Optical Arbitrary Spectral Synthesizer | 10.1109/acp/poem59049.2023.10368924 |
| 237 | ECOC | 9 | Lasers and sources | Mid-IR soliton microcomb generation in silicon nitride microring resonators | 10.1049/icp.2023.2365 |
| 238 | Silicon Photonics Conference | 8 | Lasers and sources | Mid-infrared dual-comb QCLs integrated with beam combiner based on Ge-on-Si platform | 10.1109/siphotonics55903.2023.10141936 |
| 239 | CLEO | 8 | Lasers and sources | Scalable on-chip lasers grown on 300 mm Si wafers | 10.1364/cleo_at.2023.am3m.6 |
| 240 | CLEO | 8 | Platforms and materials | Integration of Phase Change Material with Commercial 45nm Monolithic Silicon Photonics | 10.1364/cleo_si.2023.sf3e.5 |
| 241 | ECOC | 8 | Transceivers and links | Optical arbitrary waveform generation (OAWG) based on RF injection-locked Kerr soliton combs | 10.1049/icp.2023.2431 |
| 242 | CLEO | 8 | Lasers and sources | 133 fs Pulses generated in Colliding-Pulse Mode-Locking, Enable Record χ2 Frequency Conversion | 10.1364/cleo_si.2023.sth3q.1 |
| 243 | OFC | 8 | Transceivers and links | First Demonstration of Erbium-Doped Waveguide Amplifier Enabled Multi-Tb/s (16×1.6T) Coherent Transmission | 10.1364/ofc.2023.th4b.3 |
| 244 | CLEO | 8 | Passive components | Low-channel-crosstalk and low-return-loss wavelength (de)multiplexer based on grating-assisted cascaded MZIs | 10.1364/cleo_si.2023.sf1o.5 |
| 245 | CLEO | 8 | Switches | 2×2 Broadband Thermo-optic Polarization-insensitive Switch on the SOI Platform | 10.1364/cleo_si.2023.stu3j.5 |
| 246 | CLEO | 8 | Lasers and sources | Sub-kHz linewidth, high power, frequency agile photonic integrated E-DBR laser | 10.1364/cleo_si.2023.stu3p.3 |
| 247 | ECOC | 8 | Modulators | Low-power BTO on SiN MZI weights for neuromorphic photonics | 10.1049/icp.2023.2522 |
| 248 | ACP | 8 | Lasers and sources | Mode Control for Octagonal Microcavity Lasers | 10.1109/acp/poem59049.2023.10369009 |
| 249 | IPC | 8 | Lasers and sources | Broadband Quantum-Dot Frequency-Modulated Comb Laser Induced by Kerr Nonlinearity | 10.1109/ipc57732.2023.10360527 |
| 250 | CLEO | 8 | Passive components | Piezo-optomechanical Control of Silicon Photonic Resonator with CMOS Compatibility | 10.1364/cleo_si.2023.sf1p.4 |
| 251 | CLEO | 8 | Lasers and sources | 50W Continuous-Wave Operation of a 3mm-diameter Photonic-Crystal Surface-Emitting Laser | 10.1364/cleo_si.2023.sf1q.5 |
| 252 | ACP | 8 | Lasers and sources | Narrow Linewidth, Tunable External Cavity Diode Laser using AlGaAs-Si3N4 Hybrid Integration | 10.1109/acp/poem59049.2023.10369554 |
| 253 | CLEO | 8 | Lasers and sources | CW-lasing 980 nm InGaAs/GaAs/GaAsP QW lasers monolithically grown on (001) Si | 10.1364/cleo_si.2023.sm2j.3 |
| 254 | CLEO | 8 | Modulators | 3D poling and drive mechanism for high-speed PZT-on-SOI Electro-Optic modulator | 10.1364/cleo_at.2023.jw2a.128 |
| 255 | ECOC | 8 | Passive components | Fully integrated Si-rich silicon nitride wavelength converter based on Bragg scattering intermodal four-wave mixing | 10.1049/icp.2023.2241 |
| 256 | OFC | 8 | Passive components | Broadband High-Performance 2×2 MMI 3-dB Coupler Enabled by SWG Lateral Cladding for the Silicon-on-Insulator Platform | 10.1364/ofc.2023.th2a.5 |
| 257 | CLEO | 8 | Lasers and sources | Evaluation of α-parameter of 1.55-αm-band QD-LD during lasing operation with external injection locking | 10.1364/cleo_at.2023.jth2a.56 |
| 258 | CLEO | 8 | Lasers and sources | Dual wavelength optofluidic distributed feedback dye laser on a single PDMS chip | 10.1364/cleo_at.2023.jw2a.1 |
| 259 | CLEO | 8 | Passive components | Photonic Crystal Microcavity Based Integrated Spectrometer at the 2 μm Wavelength Band | 10.1364/cleo_at.2023.ath4i.3 |
| 260 | ECOC | 8 | Passive components | Frequency locking on a DDO-OFDM system with two optical carriers using a silicon nitride PIC | 10.1049/icp.2023.2599 |
| 261 | ACP | 8 | Lasers and sources | Tunable MEMS-VCSEL with High-Contrast Grating | 10.1109/acp/poem59049.2023.10369868 |
| 262 | CLEO | 8 | Modulators | High-speed Electro-optic Modulation in Silicon Nitride | 10.1364/cleo_si.2023.sf2k.3 |
| 263 | CLEO | 8 | Passive components | Design and resonator-assisted characterization of low-loss waveguide crossings on thin-film lithium niobate | 10.1364/cleo_si.2023.sth3o.6 |
| 264 | CLEO | 8 | Switches | Ultra-Efficient Plasmonic Phase-Change Devices on SOI Platform | 10.1364/cleo_si.2023.sth1o.7 |
| 265 | CLEO | 8 | Photodetectors | All-optical biasing and readout of a superconducting single photon detector | 10.1364/cleo_fs.2023.fm2e.1 |
| 266 | ACP | 8 | Passive components | Ultra-Wide and Ultra-Compact Spot Size Converter Based on Dielectric Metasurfaces | 10.1109/acp/poem59049.2023.10369288 |
| 267 | ECOC | 8 | Switches | Non-volatile electrically reconfigurable optical MZI integrated with Sb 2 Se 3 sub-cell arrays for high endurance switching | 10.1049/icp.2023.2437 |
| 268 | OFC | 8 | Lasers and sources | Highly reliable quantum dot laser directly grown on CMOS compatible Si (001) substrate | 10.1364/ofc.2023.m4c.7 |
| 269 | CLEO | 8 | Lasers and sources | Dual Wavelength DFB Laser Array Based on Four Phase Shifted Sampled Bragg Gratings for THz Generation | 10.1364/cleo_si.2023.sf2q.4 |
| 270 | ACP | 8 | Switches | 2×2 SOI Optical Switch with Robust High Extinction Ratio on All Paths Enabled by Parabolic MMI Coupler | 10.1109/acp/poem59049.2023.10369772 |
| 271 | ACP | 8 | Passive components | On-Chip Reconfigurable Silicon Photonic Fabry-Perot Resonator | 10.1109/acp/poem59049.2023.10368725 |
| 272 | CLEO | 8 | Platforms and materials | Low-loss heterogeneously integrated barium-titanate-on-silicon-nitride photonics | 10.1364/cleo_si.2023.sf2k.4 |
| 273 | ECOC | 8 | Passive components | Nested spiral chirped waveguide Bragg gratings for tunable dispersion compensation | 10.1049/icp.2023.2398 |
| 274 | IPC | 8 | Photodetectors | Saturation effects in heterogeneously integrated high-speed photodiodes on thin-film lithium niobate | 10.1109/ipc57732.2023.10360736 |
| 275 | Silicon Photonics Conference | 8 | Passive components | Mode sensitive SWG-based Phase Shifter for Optical Processors | 10.1109/siphotonics55903.2023.10141902 |
| 276 | ACP | 8 | Lasers and sources | O- Band Optical Burst Mode Amplifier for Optical Switching Data Center Networks | 10.1109/acp/poem59049.2023.10368693 |
| 277 | CLEO | 8 | Passive components | Integrated High-Extinction-Ratio 2.0-Meter Unbalanced MZI for Laser Frequency Noise Measurements | 10.1364/cleo_si.2023.stu4p.5 |
| 278 | ACP | 8 | Lasers and sources | Integrated Broadband Lithium Niobate Optical Parametric Amplifier | 10.1109/acp/poem59049.2023.10368937 |
| 279 | CLEO | 8 | Lasers and sources | Buried Heterostructure Laser Using IFVD Quantum Well Intermixing technique | 10.1364/cleo_at.2023.jth2a.66 |
| 280 | OFC | 8 | Photodetectors | Guard-ring free InGaAs/InP single photon avalanche diodes for C-band quantum communication | 10.1364/ofc.2023.w3c.4 |
| 281 | CLEO | 8 | Passive components | Four-Waveguide Crossing Functions Utilizing Anisotropic Van der Waals 2D GeAs | 10.1364/cleo_si.2023.stu4n.6 |
| 282 | CLEO | 8 | Photodetectors | Compact Surface-Normal Coherent Receiver with Wire-Grid Polarizers | 10.1364/cleo_si.2023.sm4i.3 |
| 283 | CLEO | 8 | Passive components | Dual-band Optical Isolation in Thin-film Lithium Niobate Based on Dynamic Modulation | 10.1364/cleo_si.2023.sw3l.6 |
| 284 | ACP | 8 | Passive components | Digital-Based Inverse Design for Ultra-Compact Power Splitter on LNOI | 10.1109/acp/poem59049.2023.10369286 |
| 285 | ACP | 8 | Passive components | Photonic Crystals Nanohole Array-Based Silicon TM-Pass Polarizer for 1550/2000 nm Wavebands | 10.1109/acp/poem59049.2023.10369978 |
| 286 | OFC | 8 | Modulators | Uncooled Operation of Si Mach-Zehnder Modulator Integrated with Membrane Semiconductor Optical Amplifiers inside Interferometer Arms | 10.1364/ofc.2023.tu2b.5 |
| 287 | CLEO | 8 | Platforms and materials | Nonlinear optics in a high-index sputtered oxide | 10.1364/cleo_si.2023.sth1f.5 |
| 288 | OFC | 8 | Passive components | Fast (<9.4 µs) Full-C-Band Tuning of Silicon Photonics Double-Ring Filters using Feed-Forward Control | 10.1364/ofc.2023.th1a.3 |
| 289 | ACP | 8 | Platforms and materials | Silicon Nitride High Confinement Thermally- and E/O Tuned Photonic Integrated Platfrom | 10.1109/acp/poem59049.2023.10369153 |
| 290 | CLEO | 8 | Passive components | High Extinction Ratio Integrated Reconfigurable Distributed Bragg-Reflector from Lithium-Niobate-on-Insulator for Precise Pulse Shaping at Strontium Spectral Lines | 10.1364/cleo_at.2023.jw2a.27 |
| 291 | CLEO | 8 | Lasers and sources | 1D Photonic-Crystal Laser with Laterally-Current-Injected Ultrasmall Buried Active Region on SiO2/Si Substrate | 10.1364/cleo_si.2023.sm2j.4 |
| 292 | CLEO | 8 | Modulators | Impedance Peaking in Silicon Traveling Wave Mach-Zehnder Modulators | 10.1364/cleo_at.2023.jw2a.130 |
| 293 | CLEO | 8 | Photodetectors | Avalanche UTC Photodetector Using InAlAs Collection Layer at High Frequency Range | 10.1364/cleo_si.2023.sm4h.5 |
| 294 | Silicon Photonics Conference | 8 | Photodetectors | Germanium on Silicon Photodiodes for Back-End-Of-Line Photonic Integration | 10.1109/siphotonics55903.2023.10141912 |
| 295 | CLEO | 8 | Modulators | High-Speed Lithium Niobate Modulator on Silicon Nitride using Micro-Transfer Printing | 10.1364/cleo_si.2023.sth1r.1 |
| 296 | CLEO | 8 | Lasers and sources | NIR Ring Mirror Laser Utilizing Low Loss Silicon Nitride Photonic Platform | 10.1364/cleo_at.2023.jth2a.67 |
| 297 | OFC | 8 | Photodetectors | 100-Gbps 2-SDM 2-WDM FSO beam direct detection using resonant cavity 4x4 photodetector array | 10.1364/ofc.2023.w3i.2 |
| 298 | CLEO | 8 | Platforms and materials | Wafer-scale Manufacturing of Ultra-low Loss, High-density Si3N4 Photonic Integrated Circuits | 10.1364/cleo_at.2023.am2r.2 |
| 299 | CLEO | 8 | Lasers and sources | Photonic crystal surface emitting lasers operating near 2 µm | 10.1364/cleo_si.2023.sf3l.3 |
| 300 | Advanced Photonics Congress | 8 | Passive components | Temperature Dependent Performance Analysis Near Critical Coupling : Microdisc versus Microring Resonators | 10.1364/iprsn.2023.jtu4a.13 |
| 301 | IPC | 8 | Lasers and sources | Low Phase Noise InP-SiN Hybrid Mode-Locked Laser working at 3.64 GHz | 10.1109/ipc57732.2023.10360675 |
| 302 | OFC | 8 | Passive components | CMOS-Foundry Compatible, Broadband, and Compact Routing of Multimode SOI Waveguides | 10.1364/ofc.2023.m4i.1 |
| 303 | CLEO | 8 | Platforms and materials | HfO2-based Platform for High Index Contrast Visible and UV Integrated Photonics | 10.1364/cleo_si.2023.sth1o.6 |
| 304 | CLEO | 8 | Photodetectors | Ge-implantation-enhanced defect-state absorption in C-band silicon waveguide photodiode monitors | 10.1364/cleo_si.2023.sm4g.4 |
| 305 | CLEO | 8 | Lasers and sources | Single-mode Distributed Feedback Lasers for85Rb Two-Photon Quantum Technology Systems | 10.1364/cleo_at.2023.am2n.5 |
| 306 | CLEO | 8 | Passive components | Wavelength conversion with a high-Q thin-film lithiun niobate microring resonator | 10.1364/cleo_at.2023.jw2a.30 |
| 307 | CLEO | 8 | Passive components | Dispersion Control of High-quality Ge23Sb7S70 Reflowed Wedge Resonators | 10.1364/cleo_at.2023.jw2a.13 |
| 308 | CLEO | 8 | Lasers and sources | CMOS-compatible high energy passively Q-switched laser | 10.1364/cleo_si.2023.stu4p.2 |
| 309 | ACP | 8 | Lasers and sources | Reliability of 100GHz Colliding Pulse Mode-Locked Quantum Dots Laser | 10.1109/acp/poem59049.2023.10369984 |
| 310 | OFC | 8 | Photodetectors | Uncooled High Speed Ge/Si Avalanche Photodiode for 50 Gbit/s-PON with 60 km Reach | 10.1364/ofc.2023.th3g.3 |
| 311 | CLEO | 8 | Transceivers and links | A Chip-based Orbital Angular Momentum Transceiver for Underwater Optical Communications | 10.1364/cleo_si.2023.sf3k.5 |
| 312 | ACP | 8 | Lasers and sources | 50 Gb/s Wavelength Tunable DBR Laser Integrated with an Electro-Absorption Modulator | 10.1109/acp/poem59049.2023.10368899 |
| 313 | IPC | 8 | Passive components | Polarization Independent Add-Drop Filter | 10.1109/ipc57732.2023.10360611 |
| 314 | ECOC | 8 | Lasers and sources | Up to 25 Gb/s direct modulation of high power SOA integrated with a 1.5 μm InGaAlAs/InP DFB laser | 10.1049/icp.2023.2096 |
| 315 | IPC | 8 | Modulators | Integrated Microwave-to-Optical Converters on Thin- Film Lithium Niobate | 10.1109/ipc57732.2023.10360662 |
| 316 | ECOC | 8 | Transceivers and links | Experimental demonstration of single channel 800Gb/s on-chip MDM self-homodyne coherent detection with ultrafast laser inscribed photonic chips | 10.1049/icp.2023.2455 |
| 317 | Silicon Photonics Conference | 8 | Passive components | Electrically Tunable Silicon Microring Resonator with 589 pm/V Wavelength Tunability | 10.1109/siphotonics55903.2023.10141968 |
| 318 | Advanced Photonics Congress | 8 | Passive components | Lens-Assisted Two-Dimensional Receiver Based on Grating Array for Wide Angle Detection | 10.1364/iprsn.2023.iw4a.3 |
| 319 | CLEO | 8 | Photodetectors | Waveguide-Integrated Thin-Film Lithium Niobate-Two-Dimensional Material Photodetectors | 10.1364/cleo_si.2023.sf3j.5 |
| 320 | CLEO | 8 | Passive components | High Resolving Power Arrayed Waveguide Grating with Spiral Reusable Delay Lines (SRDL-AWG) | 10.1364/cleo_si.2023.sw3o.4 |
| 321 | ECOC | 8 | Modulators | Bandwidth enhancement of silicon traveling-wave modulators using distributed micro-capacitors | 10.1049/icp.2023.2615 |
| 322 | CLEO | 8 | Passive components | High-Q thin film lithium niobate microrings fabricated with wet etching | 10.1364/cleo_si.2023.sm2h.1 |
| 323 | CLEO | 8 | Photodetectors | Niobium Nitride Superconducting Nanowire Single Photon Detector on 4H-Silicon Carbide | 10.1364/cleo_at.2023.jth2a.48 |
| 324 | CLEO | 8 | Modulators | Integrated electro-optical modulator and photodetector for the mid-infrared spectral range | 10.1364/cleo_si.2023.sm3g.1 |
| 325 | Advanced Photonics Congress | 8 | Passive components | Investigation of Forward and Backward Light Propagation in Silicon Waveguide Junctions (as Photon Valves) | 10.1364/iprsn.2023.jtu4a.21 |
| 326 | CLEO | 8 | Photodetectors | Integrated SiN/InSe Waveguide Photodetector for O-band Applications | 10.1364/cleo_at.2023.jw2a.41 |
| 327 | Advanced Photonics Congress | 8 | Modulators | Ultra-high-linearity dual-drive scheme using a single silicon modulator | 10.1364/iprsn.2023.itu1a.3 |
| 328 | CLEO | 8 | Modulators | Visible Lithium Niobate Integrated Modulators for Classical and Quantum Technologies | 10.1364/cleo_si.2023.sw3l.2 |
| 329 | Advanced Photonics Congress | 8 | Modulators | High-efficiency Electro-Optic Modulators in Lithium Niobate on Insulator | 10.1364/iprsn.2023.ith2b.1 |
| 330 | CLEO | 8 | Passive components | Suppression of intrinsic backscattering in integrated optical resonators via acoustic pumping | 10.1364/cleo_si.2023.sf2k.5 |
| 331 | ACP | 8 | Photodetectors | A High-Power Modified Uni-Traveling-Carrier Photodiode (MUTC- PD) Operating at 1310nm Band for Radio-Over-Fiber (RoF) Communication System | 10.1109/acp/poem59049.2023.10369908 |
| 332 | IPC | 8 | Lasers and sources | Improved Current Injection for Resonant Leaky-Wave Coupled Arrays of Mid-Infrared Quantum Cascade Lasers | 10.1109/ipc57732.2023.10360696 |
| 333 | CLEO | 8 | Lasers and sources | Novel 1300 nm InP monolithic active/passive integration platform: application to widely tunable lasers | 10.1364/cleo_si.2023.sf2o.5 |
| 334 | CLEO | 8 | Lasers and sources | Sub-wavelength InP lasers selectively grown on SOI | 10.1364/cleo_si.2023.sm2j.7 |
| 335 | CLEO | 8 | Lasers and sources | Heterogeneously Integrated InGaAs DFB Laser on Tantalum Pentoxide | 10.1364/cleo_si.2023.sm2j.5 |
| 336 | ACP | 8 | Photodetectors | Graphene-Quantum-Dots-Graphene Heterojunction Waveguide Photodetector with Low Dark Current and High Speed | 10.1109/acp/poem59049.2023.10369757 |
| 337 | IPC | 8 | Lasers and sources | Multi-Mode Interference Reflector for Integrated Photonics | 10.1109/ipc57732.2023.10360650 |
| 338 | IPC | 8 | Switches | Compact and High-extinction-ratio Integrated Optical Switch for Optical True Time Delay | 10.1109/ipc57732.2023.10360800 |
| 339 | CLEO | 8 | Passive components | Compact Adiabatic Power Splitters with Polynomial Taper Profile Optimization | 10.1364/cleo_at.2023.jw2a.79 |
| 340 | CLEO | 8 | Passive components | Circulator-free Thin-film Lithium Niobate Dispersion Compensator Using Chirped Bragg Grating | 10.1364/cleo_si.2023.sth4o.7 |
| 341 | CLEO | 8 | Passive components | Arbitrary Electro-Optic Bandwidth and Frequency Control in Lithium Niobate Optical Resonators | 10.1364/cleo_si.2023.sth1r.4 |
| 342 | CLEO | 8 | Lasers and sources | Frequency-Agile Self-Injection-Locked Lasers With sub-100 Hz Linewidth based on In-Package Photonic Wire Bonds | 10.1364/cleo_si.2023.stu4p.4 |
| 343 | OFC | 8 | Lasers and sources | Temperature-Insensitive pulse and 120℃ CW Operation of 1550nm-Band p-doped InAs/InGaAlAs Quantum Dot Lasers on InP(311)B Substrate | 10.1364/ofc.2023.th2a.6 |
| 344 | OFC | 8 | Lasers and sources | Heterogeneously Integrated Near-Infrared DFB Laser on Tantalum Pentoxide | 10.1364/ofc.2023.tu3c.6 |
| 345 | CLEO | 8 | Photodetectors | Fractal superconducting nanowire single-photon detector at 1540 nm with 91% system detection efficiency | 10.1364/cleo_fs.2023.fm2e.6 |
| 346 | ECOC | 8 | Modulators | High bandwidth all silicon MOS-capacitor ring modulators | 10.1049/icp.2023.2594 |
| 347 | IPC | 8 | Passive components | High Throughput Arrayed Waveguide Grating with Resolving Power over 100,000 | 10.1109/ipc57732.2023.10360795 |
| 348 | IPC | 8 | Modulators | Loss-Induced Transparency Based ITO Monolithic Modulator in Integrated Photonics | 10.1109/ipc57732.2023.10360619 |
| 349 | CLEO | 8 | Platforms and materials | Gallium Oxide as Photonic Integrated Platforms in the UV–Visible Spectra | 10.1364/cleo_at.2023.jw2a.104 |
| 350 | ACP | 8 | Photodetectors | Design and Performance of High-Speed InGaAs/InGa0.351As0.755P Modified-Pin Photodiodes | 10.1109/acp/poem59049.2023.10369289 |
| 351 | IPC | 8 | Photodetectors | Avalanche Photodiode with Multiple Multiplication-Layers and Flip-Chip Bonding Package for 4-D FMCW LiDAR Applications | 10.1109/ipc57732.2023.10360573 |
| 352 | CLEO | 8 | Platforms and materials | Pushing the Limits of Photonics in the Visible Spectrum | 10.1364/cleo_si.2023.sf3k.1 |
| 353 | Silicon Photonics Conference | 8 | Lasers and sources | Electrically pumped GeSn/SiGeSn micro-rings lasers on Si with minimum threshold current of 40 mA | 10.1109/siphotonics55903.2023.10141949 |
| 354 | OFC | 8 | Passive components | High-speed and energy-efficient non-volatile memristive III-V-on-silicon photonic phase shifter | 10.1364/ofc.2023.w3g.3 |
| 355 | OFC | 8 | Photodetectors | 190 GHz Bandwidth Modified Uni-Traveling Carrier Photodiodes with High Saturation Power | 10.1364/ofc.2023.w1a.4 |
| 356 | CLEO | 8 | Modulators | Experimental Investigation of a Graphene-Inserted Metal-Slot-Added Waveguide Electroabsorption Modulator | 10.1364/cleo_fs.2023.fm3d.8 |
| 357 | CLEO | 8 | Lasers and sources | Actively mode-locked laser in nanophotonic lithium niobate | 10.1364/cleo_si.2023.sf1k.3 |
| 358 | Advanced Photonics Congress | 8 | Modulators | Highly Oriented PZT Films on MgO (002) Platform for Polarization Independent Electro-Optic Modulation | 10.1364/iprsn.2023.jtu4a.12 |
| 359 | IPC | 8 | Modulators | Hybrid III-V/Si high-confinement lateral-current injection optical waveguide in Si photonics | 10.1109/ipc57732.2023.10360685 |
| 360 | Advanced Photonics Congress | 8 | Passive components | Alignment-assisted efficient Liquid Crystal Loaded Phase Tuning of Silicon Photonic Devices | 10.1364/iprsn.2023.im2a.3 |
| 361 | CLEO | 8 | Passive components | High-Performance Sub-Wavelength Grating Assisted Compact WDM/MDM Hybrid (De)Multiplexer | 10.1364/cleo_at.2023.am3m.3 |
| 362 | Silicon Photonics Conference | 8 | Passive components | Tunable Integrated Photonic True Time Delay | 10.1109/siphotonics55903.2023.10141923 |
| 363 | ACP | 8 | Lasers and sources | High Linearity InAs/GaAs Quantum Dot Distributed Feedback Lasers | 10.1109/acp/poem59049.2023.10369023 |
| 364 | CLEO | 8 | Passive components | Fully Tunable Fabry-Pérot Cavity on Silicon Photonic MEMS with 10 nW Static Power Consumption | 10.1364/cleo_si.2023.stu3j.2 |
| 365 | ACP | 8 | Switches | Wavelength-Selective 2 × 2 Optical Switch Based on a Ge2Sb2 Te5-Assisted Microring for the 2-μm Wavelength Band | 10.1109/acp/poem59049.2023.10369648 |
| 366 | IPC | 8 | Modulators | Bias-stable Sub-Volt Visible Electro-optic Modulator in Thin-Film Lithium Niobate | 10.1109/ipc57732.2023.10360599 |
| 367 | ACP | 8 | Passive components | Flat-Top, Narrow-Band, Thermally Tunable Optical Filters Based on Multi-Phase-Shifted Bragg Gratings and Suspended Waveguide | 10.1109/acp/poem59049.2023.10369552 |
| 368 | CLEO | 8 | Modulators | Doubly-resonant metal-free aluminum nitride electro-optic modulator | 10.1364/cleo_si.2023.sf2k.2 |
| 369 | ACP | 8 | Lasers and sources | Narrow Spectral Linewidth O-Band Quantum Dot Distributed Feedback Lasers | 10.1109/acp/poem59049.2023.10369073 |
| 370 | CLEO | 8 | Modulators | Efficient coupling modulation of silicon racetrack ring resonators at 2 μm waveband | 10.1364/cleo_si.2023.sf1p.5 |
| 371 | CLEO | 8 | Lasers and sources | InAs/GaAs Quantum Dot Lasers on CMOS-Compatible (001) Silicon by MOCVD Direct Heteroepitaxy | 10.1364/cleo_si.2023.sm2j.2 |
| 372 | ECOC | 8 | Switches | Low-power add-drop microring resonator switch with positive/negative phase tuning using InGaAsP/Si hybrid MOS phase shifter | 10.1049/icp.2023.2070 |
| 373 | CLEO | 8 | Photodetectors | Platform independent integration of telluride thin films for high speed on-chip photodetection | 10.1364/cleo_si.2023.sth1o.3 |
| 374 | Silicon Photonics Conference | 8 | Passive components | Enable Fano resonances lineshapes in a Silicon Nitride Photonic Crystal-MicroRing structure | 10.1109/siphotonics55903.2023.10141919 |
| 375 | Silicon Photonics Conference | 8 | Passive components | High Resolving Power and Highly Compact Arrayed Waveguide Grating with Reusable Delay Lines (RDL-AWG) | 10.1109/siphotonics55903.2023.10141954 |
| 376 | CLEO | 8 | Lasers and sources | A hertz-linewidth Erbium laser based on photonic integrated circuits | 10.1364/cleo_si.2023.stu3p.2 |
| 377 | ACP | 8 | Lasers and sources | High-Power $1.5 \mu \mathrm{m}$ InGaAsP/InP BH Laser Having Dilute Waveguide Structure | 10.1109/acp/poem59049.2023.10368807 |
| 378 | Advanced Photonics Congress | 8 | Lasers and sources | Monolithic Integration of III-V Quantum Dot Lasers on SOI | 10.1364/iprsn.2023.im4a.3 |
| 379 | CLEO | 8 | Lasers and sources | Demonstration of High Performance Single-Mode Surface-Emitting DFB Lasers | 10.1364/cleo_at.2023.jth2a.65 |
| 380 | ACP | 8 | Passive components | PLC Splitter Encoded with Waveguide Bragg Grating by Femtosecond Laser Inscribing Technique for PON Monitoring | 10.1109/acp/poem59049.2023.10369565 |
| 381 | ACP | 8 | Passive components | High Performance Adiabatic Polarization Rotator-Combiner Based on Thin-Film Lithium Niobate Platform | 10.1109/acp/poem59049.2023.10369579 |
| 382 | CLEO | 8 | Passive components | Tunable Silicon Ring Resonator with Wavelength-scale Radius at 2-μm Waveband | 10.1364/cleo_at.2023.jw2a.33 |
| 383 | OFC | 8 | Passive components | Free-standing, microscale, mode-selective photonic lantern supported by a truss structure | 10.1364/ofc.2023.m1c.3 |
| 384 | IPC | 8 | Modulators | 50Gb/s transmission in Short-Reach distance using Silicon Photonics Negative-Chirp SiGe EAM | 10.1109/ipc57732.2023.10360654 |
| 385 | IPC | 8 | Lasers and sources | In-plane 1.5 μm DFB lasers laterally grown on SOI | 10.1109/ipc57732.2023.10360767 |
| 386 | CLEO | 8 | Modulators | Millivolt-scale, high-speed electro-optic ring modulators for a wide cryogenic temperature range | 10.1364/cleo_si.2023.sf2k.1 |
| 387 | OFC | 8 | Platforms and materials | Composite Morphology Laser Written 3D Waveguides with Reduced Bend Loss | 10.1364/ofc.2023.th2a.4 |
| 388 | CLEO | 8 | Passive components | Passive On-Chip Nonlinear Optical Isolator | 10.1364/cleo_si.2023.sth4f.6 |
| 389 | CLEO | 8 | Platforms and materials | In situ Thermal Refractive Index Trimming of Silicon Nitride Waveguides with Suspended Heaters | 10.1364/cleo_si.2023.stu3j.4 |
| 390 | CLEO | 8 | Modulators | Thin-Film Lithium Niobate Electro-Optic Modulators with Integrated Silicon Photonic Thermo-Optic Phase Shifters | 10.1364/cleo_si.2023.sth4o.5 |
| 391 | CLEO | 8 | Passive components | A compact 90-degree bending waveguide constructed using an intelligent inverse design algorithm | 10.1364/cleo_at.2023.jw2a.110 |
| 392 | CLEO | 8 | Modulators | Barium Titanate Electro-Optic Modulators for Silicon Photonics Grown by Off-Axis Sputtering | 10.1364/cleo_si.2023.sm2h.4 |
| 393 | ACP | 8 | Modulators | High-Efficient Silicon Microring Modulator of 3D Omni-Junction Profile | 10.1109/acp/poem59049.2023.10369943 |
| 394 | CLEO | 8 | Passive components | Non-volatile electrically programmable integrated photonics with 5-bit operation based on phase-change material Sb2S3 | 10.1364/cleo_si.2023.stu3j.1 |
| 395 | CLEO | 8 | Passive components | Silicon Ring Modulator Based Optical Phase Shifter | 10.1364/cleo_si.2023.sf2k.7 |
| 396 | ECOC | 8 | Photodetectors | Transparent in-line optical power monitor integrated with MOS optical phase shifter using InP/Si hybrid integration | 10.1049/icp.2023.1839 |
| 397 | IPC | 8 | Platforms and materials | Monolithic InAs QDs based Active-Passive Integration for Photonic Integrated Circuits | 10.1109/ipc57732.2023.10360634 |
| 398 | CLEO | 8 | Lasers and sources | Scalable Heterogeneous Integration of a Pre-Processed Facet-Emitting Visible-Wavelength GaAs Laser | 10.1364/cleo_si.2023.stu4p.6 |
| 399 | ACP | 8 | Passive components | On-Chip Four Mode-Division (De)Multiplexer for Conventional Telecom Bands and the TDFA Window | 10.1109/acp/poem59049.2023.10369078 |
| 400 | CLEO | 8 | Lasers and sources | High-efficiency tunable Raman lasers in compact multimode silicon racetrack resonators | 10.1364/cleo_si.2023.sw4l.5 |
| 401 | CLEO | 8 | Lasers and sources | Improvement of Lifetime of Semiconductor Optical Amplifiers for BECCAL | 10.1364/cleo_si.2023.sf1q.4 |
| 402 | Silicon Photonics Conference | 8 | Passive components | Racetrack resonator based-on SiGe waveguide for long-wave infrared range | 10.1109/siphotonics55903.2023.10141971 |
| 403 | CLEO | 8 | Lasers and sources | DBR laser integrated with SOA and SSC for FMCW LiDAR system | 10.1364/cleo_at.2023.jth2a.53 |
| 404 | OFC | 8 | Photodetectors | Enhancement of Bandwidth-Responsivity Product in High-Speed Avalanche Photodiodes with Optimized Flip-Chip Bonding Package for Coherent Detection | 10.1364/ofc.2023.w2a.8 |
| 405 | ACP | 8 | Modulators | Impact of Gamma- Ray Radiation on High Speed Silicon Optical Modulators | 10.1109/acp/poem59049.2023.10369369 |
| 406 | OFC | 8 | Photodetectors | In0.52Al0.48As Based Single Photon Avalanche Diodes with Multiple M-Layers for High-Efficiency and Fast Temporal Responses | 10.1364/ofc.2023.w1a.7 |
| 407 | IPC | 8 | Lasers and sources | Free-Space Gigabit Data Transmission with a Directly Modulated Interband Cascade Laser Epitaxially Grown on Silicon | 10.1109/ipc57732.2023.10360737 |
| 408 | Silicon Photonics Conference | 8 | Modulators | Electro-Optic Barium Titanate Modulators on Silicon Photonics Platform | 10.1109/siphotonics55903.2023.10141930 |
| 409 | CLEO | 8 | Photodetectors | 40-GHz resonant-cavity 2-D photodetector array using InP/InGaAs DH structure for advanced optical wireless communications | 10.1364/cleo_si.2023.sf2o.3 |
| 410 | CLEO | 8 | Lasers and sources | 1358 nm High-Power DFB Lasers with Integrated Spot-Size-Converter | 10.1364/cleo_at.2023.jth2a.57 |
| 411 | CLEO | 8 | Modulators | Interferometric Photonic Crystal Modulators with Lithium Niobate | 10.1364/cleo_si.2023.sth1r.3 |
| 412 | ACP | 8 | Lasers and sources | Gain-Coupled Wide-Ridge-Waveguide High-Power 1.55µm Single-Mode DFB Laser | 10.1109/acp/poem59049.2023.10369966 |
| 413 | CLEO | 8 | Lasers and sources | Highly efficient blue and green VCSELs with AlInN/GaN bottom DBRs | 10.1364/cleo_si.2023.sth4q.1 |
| 414 | ECOC | 8 | Lasers and sources | Monolithic dual-wavelength laser array based on four phase-shifted grating and equivalent chirp technology | 10.1049/icp.2023.2270 |
| 415 | ACP | 8 | Photodetectors | Modified dual depletion region photodiode with optimized collection layer | 10.1109/acp/poem59049.2023.10368710 |
| 416 | CLEO | 8 | Platforms and materials | High-density lithium niobate integrated photonics | 10.1364/cleo_si.2023.sw3l.1 |
| 417 | CLEO | 8 | Platforms and materials | Low Stress Bilayer LPCVD-PECVD SiN Waveguides for Kerr Frequency Comb Generation | 10.1364/cleo_si.2023.sth1j.2 |
| 418 | OFC | 8 | Passive components | Athermal Silicon Photonic Wavemeter with Wide Temperature Range | 10.1364/ofc.2023.m1c.5 |
| 419 | Silicon Photonics Conference | 8 | Passive components | Broadband, Fabrication-Tolerant Polarization Rotators in Silicon Nitride | 10.1109/siphotonics55903.2023.10141898 |
| 420 | OFC | 8 | Transceivers and links | A simple 25 and 12.5 Gb/s dual-rate burst-mode receiver compliant with ITU-T G.9804.3 N1-class | 10.1364/ofc.2023.th3g.4 |
| 421 | IPC | 8 | Circuits for optical links | A 16-32GHz RF Silicon Photonic Receiver with 22nm FD-SOI CMOS Driver | 10.1109/ipc57732.2023.10360718 |
| 422 | CLEO | 8 | Passive components | Orbital angular momentum emission from a high quality factor photonic crystal ring | 10.1364/cleo_fs.2023.fth3c.5 |
| 423 | Advanced Photonics Congress | 8 | Platforms and materials | Wafer-scale fabrication of high-Q Ta2O5 microresonator | 10.1364/iprsn.2023.im3a.3 |
| 424 | ECOC | 8 | Modulators | Universal silicon depletion ring resonator for an error free transmission link | 10.1049/icp.2023.2347 |
| 425 | OFC | 8 | Passive components | 4-Core Fiber Narrow Pitch Fanout Comprised of Tapered High-Δ MCF | 10.1364/ofc.2023.w2a.12 |
| 426 | CLEO | 8 | Passive components | Tunable Integrated 118 Million Q Reference Cavity for 780 nm Laser Stabilization and Rubidium Spectroscopy | 10.1364/cleo_si.2023.sf3k.4 |
| 427 | CLEO | 8 | Passive components | Mode Expansion Tapers via Inverse Design | 10.1364/cleo_at.2023.jw2a.109 |
| 428 | IPC | 8 | Lasers and sources | High-Speed VCSELs in the 650-nm Transmission Window of Polymer Optical Fibers | 10.1109/ipc57732.2023.10360563 |
| 429 | ACP | 8 | Passive components | Low-loss and broadband edge coupler for cleaved single mode fiber and lithium niobate waveguide | 10.1109/acp/poem59049.2023.10369595 |
| 430 | CLEO | 8 | Lasers and sources | High-Power 1.3 μm Wavelength Operation of Asymmetric Double-Lattice Photonic-Crystal Surface-Emitting Lasers | 10.1364/cleo_si.2023.sf1q.6 |
| 431 | Advanced Photonics Congress | 8 | Lasers and sources | 2-µm Band Monolithic Tunable Laser for CO2 TDLAS Covering >100-nm Wavelength Range with <10-mW Filter-Tuning Power Consumption | 10.1364/iprsn.2023.jth1a.2 |
| 432 | OFC | 8 | Passive components | Low-Reflection Ultrahigh-extinction-ratio All-silicon TM-pass Polarizer covering E to U optical communication bands | 10.1364/ofc.2023.m4i.4 |
| 433 | CLEO | 8 | Modulators | Bandwidth enhancement with high nonlinear effect in Silicon Photonics Micro-ring Modulator | 10.1364/cleo_at.2023.jw2a.134 |
| 434 | CLEO | 8 | Modulators | High-speed plasmonic ITO modulators | 10.1364/cleo_fs.2023.fm4d.1 |
| 435 | CLEO | 8 | Passive components | Subwavelength Diamond Grating Metawaveguides for Ring Resonator Mode Volume Reduction | 10.1364/cleo_at.2023.jw2a.37 |
| 436 | CLEO | 8 | Passive components | Modulated temperature sensitivity based on silicon ring resonators with titanium dioxide cladding | 10.1364/cleo_at.2023.am4m.5 |
| 437 | CLEO | 8 | Passive components | Large Dispersion Silicon Bragg Grating with Integrated Phase Shifter Array | 10.1364/cleo_si.2023.stu3j.3 |
| 438 | CLEO | 8 | Modulators | Low-voltage integrated lithium niobate phase modulator for efficient electro-optic comb generation | 10.1364/cleo_si.2023.sth3o.3 |
| 439 | IPC | 8 | Passive components | Towards Mode-Division-Multiplexed Optical Fiber Communications using Silicon Photonics | 10.1109/ipc57732.2023.10360790 |
| 440 | Silicon Photonics Conference | 8 | Passive components | Simulation, Fabrication and Characterization of a Si3N4 based Three Stigmatic Point Array Waveguide Grating with Multiple Input Channels by Using Aberration Theory | 10.1109/siphotonics55903.2023.10141973 |
| 441 | CLEO | 8 | Modulators | Generation of 100 GHz Periodic Nyquist Pulses using Cascaded Mach-Zehnder Modulators in Silicon Electronic-Photonic Platform | 10.1364/cleo_si.2023.sf1p.6 |
| 442 | CLEO | 8 | Platforms and materials | Low-temperature and hydrogen-free silicon dioxide cladding for integrated photonics | 10.1364/cleo_si.2023.sm2h.2 |
| 443 | CLEO | 8 | Lasers and sources | A Photonic Integrated High-power Soliton Microcomb Generator | 10.1364/cleo_si.2023.sw4l.1 |
| 444 | ECOC | 8 | Lasers and sources | Broadband and repetition rate tunable frequency comb based on electro-optic time lens with AlGaAsOI waveguide | 10.1049/icp.2023.2356 |
| 445 | ACP | 8 | Photodetectors | A Wide-Broadband Spectrum (110nm) Fabry-Perot Photodetector Enabling Cost-Efficient 10 Gb/s Optical Communications | 10.1109/acp/poem59049.2023.10369861 |
| 446 | OFC | 8 | Lasers and sources | Lithium-niobate-based narrow-linewidth frequency agile integrated lasers with petahertz frequency tuning rate | 10.1364/ofc.2023.w4b.5 |
| 447 | CLEO | 8 | Photodetectors | Burst-Mode Operation of Silicon Photonic Waveguide Integrated Germanium Avalanche Photodiodes | 10.1364/cleo_si.2023.sf3j.6 |
| 448 | CLEO | 8 | Modulators | Ultra-compact Forward-Biased PIN Silicon Mach-Zehnder Modulator with Thermal Tuning | 10.1364/cleo_at.2023.jw2a.147 |
| 449 | CLEO | 8 | Passive components | Frequency noise metrology of SiN microresonators with Qs of 100 million at the thermodynamical bounds | 10.1364/cleo_si.2023.sw4l.2 |
| 450 | ACP | 8 | Platforms and materials | Ultra-Low-Loss Silicon Waveguides Covering a Very Large Band | 10.1109/acp/poem59049.2023.10368676 |
| 451 | Advanced Photonics Congress | 8 | Passive components | Silicon Embedded High-Efficiency Grating Coupler for 125 nm Thin Silicon Nitride Waveguide | 10.1364/iprsn.2023.jtu4a.11 |
| 452 | ACP | 8 | Lasers and sources | 50 Gb/s Directly Modulated $1.3\ \mu \mathrm{m}$ InGaAlAs/InP DFB Laser Having MQW Based Passive DBR Section | 10.1109/acp/poem59049.2023.10369495 |
| 453 | IPC | 8 | Lasers and sources | Fabricating And Testing AlGaInAs Multiple Quantum-Well Laser Diodes For Space Application | 10.1109/ipc57732.2023.10360749 |
| 454 | OFC | 8 | Passive components | Silicon Photonic Tunable Flat-top Filters based on CROW Structures at 2-µm Spectral Range | 10.1364/ofc.2023.w2a.4 |
| 455 | ECOC | 8 | Transceivers and links | Single-carrier 2.5-Tb/s transmission using CSRZ-OTDM with 8×4 digital calibrator | 10.1049/icp.2023.1837 |
| 456 | ACP | 8 | Transceivers and links | Low Hardware-Complexity 100G Transceiver Using A Single DAC and Two ADCs | 10.1109/acp/poem59049.2023.10368656 |
| 457 | CLEO | 7 | Lasers and sources | Fully clad tantalum pentoxide on-chip optical frequency comb | 10.1364/cleo_si.2023.sth1f.3 |
| 458 | ECTC | 7 | Transceivers and links | High Density Integration Technologies for SiPh Based Optical I/Os | 10.1109/ectc51909.2023.00044 |
| 459 | ACP | 7 | Packaging | SDM Solution for Datacenters Based on Weakly-Coupled Multi-Core Fiber | 10.1109/acp/poem59049.2023.10368920 |
| 460 | ECTC | 7 | Packaging | Advanced 3D integration TSV and flip chip technologies evaluation for the packaging of a mobile LiDAR 256 channels beam steering device designed for autonomous driving application | 10.1109/ectc51909.2023.00049 |
| 461 | ECTC | 7 | Packaging | Innovative Fan-Out Embedded Bridge Structure for Co-Packaged Optics | 10.1109/ectc51909.2023.00047 |
| 462 | ECTC | 7 | Packaging | Silicon photonic co-packaging: Adhesive dispense challenge and control | 10.1109/ectc51909.2023.00311 |
| 463 | Advanced Photonics Congress | 7 | Lasers and sources | GaN µLED on 200mm Silicon Wafer toward Efficient Chip to Chip Communication | 10.1364/seled.2023.sw2d.3 |
| 464 | IPC | 7 | Lasers and sources | Ultra-low tuning power electro-optically tunable laser for coherent WDM systems | 10.1109/ipc57732.2023.10360649 |
| 465 | ECTC | 7 | Packaging | Robust Edge Coupling Probe Applied in Wafer-Level Optical Testing | 10.1109/ectc51909.2023.00300 |
| 466 | ECTC | 7 | Packaging | Laser integration on a photonic integrated circuit with high alignment accuracy for data transmission | 10.1109/ectc51909.2023.00322 |
| 467 | ECTC | 7 | Packaging | Reference Thermal Chips for 2D and 3D Co-packaging Process Development | 10.1109/ectc51909.2023.00372 |
| 468 | ECTC | 7 | Packaging | Packaging of Ultra-dynamic Photonic Switches and Transceivers for Integration into 5G Radio Access Network and Datacenter Sub-systems | 10.1109/ectc51909.2023.00129 |
| 469 | ECTC | 7 | Packaging | Low-Cost, HVM Singulation of Silicon Photonic ICs for Low-Loss Waveguide- To-Fiber Array Edge Coupling | 10.1109/ectc51909.2023.00128 |
| 470 | ECTC | 7 | Packaging | Photonic system integration by applying microelectronic packaging approaches using glass substrates | 10.1109/ectc51909.2023.00045 |
| 471 | ECTC | 7 | Packaging | 2.5D Silicon Photonics Interposer Flip Chip Attach | 10.1109/ectc51909.2023.00325 |
| 472 | OFC | 7 | Lasers and sources | Demonstration of a High-Power and High-Reflection- Tolerance Semiconductor Laser for Co-Packaged Optics | 10.1364/ofc.2023.m4c.3 |
| 473 | ACP | 7 | Transceivers and links | A 100Gbps Monolithic Integrated Analog Coherent QPSK Optical Receiver Based on a COSTAS Optical Phase-Locked Loop | 10.1109/acp/poem59049.2023.10369120 |
| 474 | OFC | 7 | Lasers and sources | High-efficiency Microcombs Aligned with ITU-T Grid for WDM Optical Interconnects | 10.1364/ofc.2023.th1b.6 |
| 475 | OFC | 7 | Packaging | Low-Loss, High Extinction Ratio Fiber to Chip Connection via Laser Fusion for Polarization Maintaining Fibers | 10.1364/ofc.2023.m3c.1 |
| 476 | OFC | 7 | Switches | Polarization Insensitive Photonic Integrated 1x4 WDM Wavelength Selective Switch for Optical Networks | 10.1364/ofc.2023.tu2e.2 |
| 477 | OFC | 7 | Packaging | Slim Push-Pull Fiber Array Connector for Optical Chips | 10.1364/ofc.2023.th1a.4 |
| 478 | ACP | 7 | Transceivers and links | 800G Receiver Integrated Chip based on Tunable Etched Diffraction Grating | 10.1109/acp/poem59049.2023.10368617 |
| 479 | OFC | 8 | Other | Novel Blue-green Light Phased Array by Light-sheet-excited One-dimension Strip Grating Array | 10.1364/ofc.2023.th3a.6 |
| 480 | CLEO | 8 | Other | High Brightness Broadband Photon-Pairs at 2 μm in Lithium Niobate Nanophotonics | 10.1364/cleo_fs.2023.ff2l.2 |
| 481 | CLEO | 8 | Photodetectors | High Temperature Cryogenic Single Photon Detector with Ultra-Low Time Jitter and Dark Count Rate for Spaceborne Quantum Communication Applications | 10.1364/cleo_at.2023.am4n.5 |
| 482 | Advanced Photonics Congress | 8 | Other | Gallium Arsenide Optical Phased Array Beam Steering Photonic Integrated Circuit | 10.1364/iprsn.2023.iw4a.1 |
| 483 | CLEO | 8 | Lasers and sources | Self-injection Locked Second-Harmonic Generation in Optically Poled Silicon Nitride Microresonators | 10.1364/cleo_si.2023.sth4o.1 |
| 484 | CLEO | 8 | Other | Demonstrated InP-Based Optical Phase Arrays with Low-Power Consumption | 10.1364/cleo_si.2023.sth4r.6 |
| 485 | CLEO | 8 | Lasers and sources | Versatile power-efficient octave-spanning soliton crystals with high conversion in a Si3N4 microresonator | 10.1364/cleo_fs.2023.fw3b.6 |
| 486 | Advanced Photonics Congress | 8 | Other | Tunable Picosecond Si3N4 Waveguide-Based Optical Parametric Oscillators | 10.1364/iprsn.2023.iw2a.2 |
| 487 | CLEO | 8 | Lasers and sources | Widely Tunable, Low-Threshold Raman Laser Based on Dispersion-Managed Lithium Niobate Microresonator | 10.1364/cleo_si.2023.stu3l.4 |
| 488 | Silicon Photonics Conference | 8 | Other | Metamaterial antenna array fed by distributed Bragg deflector for beam steering on SOI platform | 10.1109/siphotonics55903.2023.10141900 |
| 489 | CLEO | 8 | Other | Visible to Mid-infrared Supercontinuum Generation in 4H-Silicon-Carbide Nanophotonic Waveguides | 10.1364/cleo_si.2023.sth1f.4 |
| 490 | CLEO | 8 | Passive components | Aluminum Nitride Nanophotonic Phased Array on an 8-inch Silicon Wafer | 10.1364/cleo_at.2023.am3m.5 |
| 491 | CLEO | 8 | Other | Efficient Broadband Mid-Infrared Optical Parametric Amplification in Nanophotonic Waveguides | 10.1364/cleo_si.2023.sw4g.4 |
| 492 | CLEO | 8 | Other | High Resolution On-Chip Thin-Film Lithium Niobate Single-Photon Buffer | 10.1364/cleo_fs.2023.fth3a.2 |
| 493 | CLEO | 8 | Lasers and sources | Advancing Kerr Microresonator Optical Parametric Oscillators for Chip-based Laser Systems Across the Visible and Near-infrared | 10.1364/cleo_si.2023.sw4g.1 |
| 494 | CLEO | 7 | Circuits for optical links | Monolithic electronics in Silicon Photonics for time-multiplexed sensing and control | 10.1364/cleo_si.2023.sw3o.7 |
| 495 | CLEO | 6 | Packaging | Vertically Stacked Passive Silicon Photonic Chiplet by µ-Transfer Printing | 10.1364/cleo_si.2023.sth3h.6 |
| 496 | ECTC | 6 | Packaging | Cavity-Resonator-Integrated Guided-Mode-Resonance Mirrors for Hybrid Integration of Wavelength-Multiplexed Light Source | 10.1109/ectc51909.2023.00132 |
| 497 | OFC | 6 | Packaging | Self-aligned Fiber Attach on Monolithic Silicon Photonic Chips: Moisture Effect and Hermetic Seal | 10.1364/ofc.2023.th1a.5 |
| 498 | CLEO | 6 | Packaging | Laser-based micro-machining of high precision glass ferrules for 2D fiber arrays | 10.1364/cleo_at.2023.am4r.4 |
| 499 | ACP | 7 | Packaging | Low-loss Fan-in/Fan-out Devices Based On Multi-Cladding Bridge Fibers | 10.1109/acp/poem59049.2023.10369123 |
| 500 | VLSI Symposia | 7 | Circuits for optical links | A 2048-channel, 125μW/ch DAC Controlling a 9,216-element Optical Phased Array Coherent Solid-State LiDAR | 10.23919/vlsitechnologyandcir57934.2023.10185161 |

## Industry and invited talks for the talk-ingest route (not in the selection)

| Conference | Score | Title | Id |
|---|---|---|---|
| OFC | 3 | Apollo: Large-Scale Deployment of Optical Circuit Switching for Datacenter Networking | 10.1364/ofc.2023.m2g.1 |
| OFC | 0 | Developments of VCSEL-based transceivers for Co-Packaging | 10.1364/ofc.2023.m4e.6 |
| OFC | 0 | Advancements in heterogeneously integrated silicon photonics for IMDD and coherent data transmission | 10.1364/ofc.2023.tu2e.4 |
| OFC | 0 | Interoperable 400ZR Deployment at Cloud Scale | 10.1364/ofc.2023.w3h.2 |
