# Conference selection 2024 (DevLog-043)

Written by `scripts/conf_prefilter.py select --year 2024 --top 500` from the scored batches (git-ignored `cache/literature/conf_scoring/2024/`). Rule: score 7+ eligible (8+ for records without an abstract, 6+ for core interconnect and packaging records); rank by score plus atlas fit (0-3; 3 = core interconnect and packaging), then score, record claim, stated conditions, stated numbers; floors of 45 packaging and 25 link-circuit papers measured with optics, up to the eligible supply; at most 30 % per topic; 4 per last author per topic below score 9. Papers already in the atlas are not candidates (counted below). Rerunning overwrites this file.

Selected 500 of 5241 scored records; lowest selected score 7.

| Conference | Scored | Score 8+ | Eligible | Selected | Already in atlas |
|---|---|---|---|---|---|
| CLEO | 1903 | 192 | 272 | 154 | 4 |
| OFC | 760 | 131 | 181 | 117 | 5 |
| Silicon Photonics Conference | 127 | 60 | 69 | 52 | 1 |
| ACP | 635 | 59 | 85 | 46 | 2 |
| IPC | 299 | 40 | 56 | 38 | 1 |
| CLEO-PR | 540 | 43 | 65 | 34 | 1 |
| ECOC | 515 | 29 | 29 | 26 | 1 |
| ECTC | 37 | 11 | 17 | 17 | 5 |
| Advanced Photonics Congress | 360 | 8 | 23 | 7 | 0 |
| IEDM | 27 | 3 | 4 | 3 | 2 |
| ISSCC | 23 | 3 | 6 | 3 | 0 |
| VLSI Symposia | 15 | 3 | 4 | 3 | 0 |
| Total | 5241 | 582 | 811 | 500 | 22 |

| Topic | Eligible | Selected |
|---|---|---|
| Lasers and sources | 226 | 135 |
| Passive components | 168 | 97 |
| Modulators | 88 | 71 |
| Transceivers and links | 66 | 58 |
| Packaging | 43 | 43 |
| Platforms and materials | 48 | 32 |
| Photodetectors | 47 | 31 |
| Circuits for optical links | 17 | 13 |
| Switches | 25 | 13 |
| Other | 83 | 7 |

## Selected papers

| # | Conference | Score | Topic | Title | Id |
|---|---|---|---|---|---|
| 1 | OFC | 10 | Modulators | A Co-planar Stripline Mach-Zehnder Modulator Enabling 160 GBd PAM-4 on an Indium Phosphide Platform | 10.1364/ofc.2024.tu2d.4 |
| 2 | IEDM | 10 | Packaging | EPIC-BOE: An Electronic-Photonic Chiplet Integration Technology with IC Processes for Broadband Optical Engine Applications | 10.1109/iedm50854.2024.10873589 |
| 3 | ECTC | 10 | Packaging | Advanced 3D Packaging of 3.2Tbs Optical Engine for Co-packaged Optics (CPO) in Hyperscale Data Center Networks | 10.1109/ectc51529.2024.00026 |
| 4 | ECTC | 10 | Packaging | Development of robust and cost-effective electrical & optical interconnect solution for high performance silicon photonic applications | 10.1109/ectc51529.2024.00280 |
| 5 | OFC | 10 | Modulators | High-Performance Thin-Film Lithium Niobate Mach-Zehnder Modulator on 8-Inch Silicon Substrate | 10.1364/ofc.2024.m3k.2 |
| 6 | ACP | 10 | Transceivers and links | Energy Efficient and Compact Optical DAC Transmitter Using CMOS Inverter Driver and Silicon Segmented Modulator | 10.1109/acp/ipoc63121.2024.10810088 |
| 7 | ACP | 10 | Transceivers and links | C+L 800G Integrated Coherent Receiver Based on Silicon Photonics | 10.1109/acp/ipoc63121.2024.10809792 |
| 8 | OFC | 10 | Transceivers and links | 1.6 Tbps (224 Gbps/λ) Silicon Photonic Engine Fabricated with Advanced Electronic-Photonic FOWLP for Co-Packaged Optics and Linear Drive Applications | 10.1364/ofc.2024.tu3a.2 |
| 9 | CLEO | 10 | Platforms and materials | BEOL Post-processing of Phase Change Material in Commercial Foundry Silicon Photonics | 10.1364/cleo_at.2024.jth2a.99 |
| 10 | Silicon Photonics Conference | 10 | Lasers and sources | First Demonstration of a Fully Integrated Hybrid External Cavity Laser in Edge-Coupling Configuration via µTransfer-Printing | 10.1109/siphotonics60897.2024.10543959 |
| 11 | OFC | 10 | Lasers and sources | Feedback tolerant quantum dot lasers integrated with 300mm silicon photonics | 10.1364/ofc.2024.m3c.2 |
| 12 | ACP | 9 | Modulators | Up to 320-GBaud Coherent Optical System Based on Broadband Segmented TFLN I/Q Modulator | 10.1109/acp/ipoc63121.2024.10809634 |
| 13 | IPC | 9 | Modulators | MHz-to-THz Plasmonic Modulator | 10.1109/ipc60965.2024.10799894 |
| 14 | ACP | 9 | Switches | First Demonstration of S+C+L-Band 3.29Pbit/s SDM Network Node Enabled by Integrated S+C+L-Band WSS | 10.1109/acp/ipoc63121.2024.10809641 |
| 15 | OFC | 9 | Transceivers and links | First Demonstration of 200-G Coherent PON at O-band with Heterogeneously-Integrated SiP Tx and Rx with Lasers | 10.1364/ofc.2024.th4c.1 |
| 16 | OFC | 9 | Transceivers and links | Net 1.6 Tbps (4×400Gbps/λ) O-Band IM/DD Transmission Over 2 km Using Uncooled DFB Lasers on the LAN-WDM grid and Sub-1V Drive TFLN Modulators | 10.1364/ofc.2024.th4c.6 |
| 17 | ACP | 9 | Modulators | Comb-Driven Micrometer-Scale I/Q Modulator for Tb/s O-Band Coherent DWDM Interconnects | 10.1109/acp/ipoc63121.2024.10810124 |
| 18 | OFC | 9 | Modulators | O-Band SOH Mach-Zehnder Modulator Operating at a PAM4 Line Rate of 384 Gbit/s with Sub-Volt Drive Voltage | 10.1364/ofc.2024.th4b.6 |
| 19 | OFC | 9 | Transceivers and links | Tbps IM/DD Transmission over 10 km SMF with O-Band Quantum Dot Laser Comb for DCIs | 10.1364/ofc.2024.m3c.3 |
| 20 | OFC | 9 | Lasers and sources | Lithographic Aperture VCSELs Enabling Beyond 100G Datacom Applications | 10.1364/ofc.2024.m2d.1 |
| 21 | CLEO-PR | 9 | Transceivers and links | Optical-Amplification-Free 206/112 Gbaud OOK/PAM4 O-Band SiP RRM-Based Links | 10.1109/cleo-pr60912.2024.10676533 |
| 22 | IPC | 9 | Lasers and sources | Suppression of Spatial Hole Burning Effect in Single-Mode VCSEL by Using Zn-Diffusion Optical Aperture | 10.1109/ipc60965.2024.10799882 |
| 23 | OFC | 9 | Transceivers and links | 8.5 Tbps Net SiP O-band Coherent Transmission over 10 km Using a Quantum-Dot Mode-Locked Comb Laser | 10.1364/ofc.2024.m3e.2 |
| 24 | CLEO | 9 | Modulators | Barium Titanate Racetrack Modulator on Silicon Nitride for 200 GBd Data Communication in the O-band | 10.1364/cleo_si.2024.sw4r.4 |
| 25 | ECTC | 9 | Packaging | Packaged Tunable Single Mode III-V Laser Hybrid Integrated on a Silicon Photonic Integrated Chip using Photonic Wire Bonding | 10.1109/ectc51529.2024.00226 |
| 26 | ACP | 9 | Photodetectors | Space-Charge Effect Assisted GeSi Avalanche Photodetector with Record 67 GHz Bandwidth | 10.1109/acp/ipoc63121.2024.10809551 |
| 27 | OFC | 9 | Photodetectors | Ultrafast 67 GHz Waveguide-Coupled Silicon-Germanium Avalanche Photodiode | 10.1364/ofc.2024.tu3d.3 |
| 28 | ACP | 9 | Lasers and sources | Record-Breaking 150-Channel DFB Laser Array with Asymmetric Multiple-Quantum Well and Equivalent Reconstruction Chirp Technologies | 10.1109/acp/ipoc63121.2024.10809412 |
| 29 | CLEO | 9 | Modulators | 60 GHz Adiabatic Microring Modulator with ultra-wide 80nm operation wavelength range | 10.1364/cleo_si.2024.sw3r.2 |
| 30 | OFC | 9 | Transceivers and links | Experimental Demonstration of 51.2 Tb/s Self-Homodyne Coherent Interconnects on a 3D Photonic Chip Inspiring Coherent Technology Transfer to Centimeter-Scale Ultra-Short-Reach Applications | 10.1364/ofc.2024.w2b.15 |
| 31 | OFC | 9 | Modulators | A 64 Gb/s NRZ O-Band Ring Modulator with 3.2 THz FSR for DWDM Applications | 10.1364/ofc.2024.tu2d.5 |
| 32 | OFC | 9 | Transceivers and links | A Cost-efficient 1.28 Tb/s DWDM Receiver using All-Si Double Microring Avalanche Photodiodes | 10.1364/ofc.2024.w1k.4 |
| 33 | OFC | 9 | Photodetectors | Ultra-Fast Ge-on-Si Photodetectors | 10.1364/ofc.2024.tu3d.1 |
| 34 | OFC | 9 | Modulators | High-speed and low-power optical DAC transmitter using all-silicon lumped segmented modulator directly driven by CMOS inverter driver | 10.1364/ofc.2024.th2a.11 |
| 35 | OFC | 9 | Transceivers and links | 400 Gbps/λDP-16QAM O-band Link with SiP TX and RX PICs using only Heterogeneously Integrated Lasers and SOAs for Optical Gain | 10.1364/ofc.2024.th4c.5 |
| 36 | CLEO | 9 | Lasers and sources | Over39 GHz-Bandwidth of Directly Modulated 1060 nm Single-Mode VCSEL with Intra-cavity Metal-aperture | 10.1364/cleo_si.2024.stu3c.3 |
| 37 | Silicon Photonics Conference | 9 | Modulators | 170 Gbaud On-Off-Keying SiP Ring Resonator Modulator-based Link for Short-Reach Applications | 10.1109/siphotonics60897.2024.10543976 |
| 38 | OFC | 9 | Lasers and sources | Cryogenic Oxide-VCSEL at 2.8 K Demonstrates Record Bandwidth f-3dB > 50 GHz, Pout > 14 mW and PAM-4 Data Rate up to 128 Gb/s | 10.1364/ofc.2024.m2d.2 |
| 39 | OFC | 9 | Lasers and sources | Silicon Carbide Soliton Microcomb Generation for Narrow-grid Optical Communications | 10.1364/ofc.2024.m3c.6 |
| 40 | OFC | 9 | Transceivers and links | SM-TCC-VCSEL-based 800 Gbps Linear Drive Pluggable Transceiver | 10.1364/ofc.2024.th4c.7 |
| 41 | ECTC | 9 | Packaging | Laser Attach Process Development and Material Selection | 10.1109/ectc51529.2024.00230 |
| 42 | ACP | 9 | Modulators | Automatic Wavelength Locking Stabilization of Silicon Microring Modulator With 240Gb/s PAM4 Modulation | 10.1109/acp/ipoc63121.2024.10809775 |
| 43 | OFC | 9 | Lasers and sources | Dark soliton microcomb with high conversion efficiency in a 400-nm-thick Si3N4 microring for WDM light sources | 10.1364/ofc.2024.w3d.4 |
| 44 | Silicon Photonics Conference | 9 | Passive components | Silicon Ring Based Wavelength Division Multiplexing With an Ultra-wide Spectral Range of 6.4 THz | 10.1109/siphotonics60897.2024.10543750 |
| 45 | ECTC | 9 | Packaging | 3D-printed Beam Expanding Lens for Chip to Fiber Vertical Coupling | 10.1109/ectc51529.2024.00027 |
| 46 | ISSCC | 9 | Transceivers and links | 18.2 A 4x64Gb/s NRZ 1.3pJ/b Co-Packaged and Fiber-Terminated 4-Ch VCSEL-Based Optical Transmitter | 10.1109/isscc49657.2024.10454455 |
| 47 | Silicon Photonics Conference | 9 | Photodetectors | Polarization-Insensitive High-Speed All-Silicon Double-Microring Avalanche Photodiodes | 10.1109/siphotonics60897.2024.10543865 |
| 48 | OFC | 9 | Photodetectors | 08 fF, 0.72 nA dark current, 91% Quantum Efficiency, 38 Gb/s Nano-photodetector on a 45 nm CMOS Silicon-Photonic Platform | 10.1364/ofc.2024.th2a.19 |
| 49 | Silicon Photonics Conference | 9 | Transceivers and links | Frequency Comb-based High-Speed Data Transmission with Integrated Tunable Dispersion Compensation | 10.1109/siphotonics60897.2024.10543847 |
| 50 | VLSI Symposia | 9 | Transceivers and links | A 4×50Gb/s NRZ 1.5pJ/b Co-Packaged and Fiber-Terminated 4-Channel Optical RX | 10.1109/vlsitechnologyandcir46783.2024.10631327 |
| 51 | ECTC | 9 | Transceivers and links | A Compact, High Performance Passive Optical Network Transceiver Integration Approach | 10.1109/ectc51529.2024.00189 |
| 52 | OFC | 9 | Passive components | Inverse-designed CWDM demultiplexer operated in O-band | 10.1364/ofc.2024.w1a.6 |
| 53 | Silicon Photonics Conference | 9 | Transceivers and links | A polarization-diverse coarse wavelength-division multiplexing silicon photonic receiver | 10.1109/siphotonics60897.2024.10543386 |
| 54 | OFC | 9 | Modulators | 256 GBd Barium-Titanate-on-SiN Mach-Zehnder Modulator | 10.1364/ofc.2024.m3k.5 |
| 55 | CLEO | 9 | Modulators | Compact, low loss, and high-speed GeSi quantum-confined stark-effect electro-absorption modulator | 10.1364/cleo_si.2024.sm2i.6 |
| 56 | ECTC | 9 | Lasers and sources | Characterization of QSFP and OSFP CPO ELS modules employing an 8-channel CWDM TOSA in practical air-cooling conditions | 10.1109/ectc51529.2024.00028 |
| 57 | ISSCC | 9 | Transceivers and links | 12.1 Monolithically Integrated Sub-63 fJ/b 8-Channel 256Gb/s Optical Transmitter with Autonomous Wavelength Locking in 45nm CMOS SOI | 10.1109/isscc49657.2024.10454519 |
| 58 | VLSI Symposia | 9 | Transceivers and links | A 256Gbps Microring-Based WDM Transceiver with Error-Free Wide Temperature Operation for Co-Packaged Optical I/O Chiplets | 10.1109/vlsitechnologyandcir46783.2024.10631547 |
| 59 | Silicon Photonics Conference | 9 | Photodetectors | Membrane InGaAsP-bulk Photodetector Using Franz-Keldysh Effect for Wide Bandwidth and High Responsivity | 10.1109/siphotonics60897.2024.10543855 |
| 60 | Silicon Photonics Conference | 9 | Lasers and sources | Transfer Printed InP-based Membrane Laser on Sapphire-Si Bonded Substrate | 10.1109/siphotonics60897.2024.10543494 |
| 61 | ECTC | 9 | Packaging | A surface-mount photonic package with a photonic-wire-bonded glass interposer as a hybrid integration platform for co-packaged optics | 10.1109/ectc51529.2024.00024 |
| 62 | IPC | 9 | Lasers and sources | Multi-channel Flip-chip RSOA InP-SiN ECL Array integrated on a 200mm Si Photonics Platform | 10.1109/ipc60965.2024.10799827 |
| 63 | ECTC | 9 | Packaging | High Power Performance Assessment of Low-Loss Spot Size Converter based on Self-aligned Passive Fiber Attach Process | 10.1109/ectc51529.2024.00188 |
| 64 | Silicon Photonics Conference | 9 | Photodetectors | Alternative fabrication method for Ge-fin photodiodes with 3-dB bandwidths exceeding 110 GHz | 10.1109/siphotonics60897.2024.10543707 |
| 65 | ECTC | 9 | Packaging | Polymer Waveguides for Co-Packaged Optics | 10.1109/ectc51529.2024.00278 |
| 66 | CLEO | 9 | Lasers and sources | Widely tunable, integrated blue diode laser using the Si3N4 platform | 10.1364/cleo_si.2024.sth1o.6 |
| 67 | CLEO | 9 | Lasers and sources | Titanium:Sapphire-on-insulator tunable chip-scale laser | 10.1364/cleo_si.2024.sw3o.1 |
| 68 | CLEO | 9 | Lasers and sources | Erbium-doped lithium niobate on insulator waveguide amplifier with ultra-high internal net gain of 38 dB | 10.1364/cleo_at.2024.atu4m.3 |
| 69 | CLEO | 9 | Lasers and sources | L Band Thermo-Optically Tuned Multi-Channel Interference Widely Tunable Laser | 10.1364/cleo_si.2024.sth1o.5 |
| 70 | IEDM | 9 | Photodetectors | Highly-Sensitive Free-Standing Waveguide-Integrated Bolometer on Germanium-on-Insulator Platform for Mid-Infrared on-Chip Spectroscopy | 10.1109/iedm50854.2024.10873320 |
| 71 | CLEO | 9 | Lasers and sources | 1390nm Dilute Nitride VCSELs on 150mm GaAs | 10.1364/cleo_at.2024.jtu2a.49 |
| 72 | CLEO | 9 | Passive components | Broadband Filters Based on Tilted Waveguide Bragg Gratings Written in Bulk Glass by Femtosecond Laser | 10.1364/cleo_at.2024.jtu2a.178 |
| 73 | IPC | 9 | Lasers and sources | Broadband and high-gain continuous-wave parametric amplification in a Gallium Phosphide waveguide | 10.1109/ipc60965.2024.10799869 |
| 74 | OFC | 9 | Photodetectors | Cryogenic Ge-on-Si avalanche photodiodes operating at 1550 nm wavelength | 10.1364/ofc.2024.w2b.17 |
| 75 | CLEO | 9 | Photodetectors | Geiger-mode Single Photon Detection at 2 µm | 10.1364/cleo_si.2024.sm2d.7 |
| 76 | CLEO | 9 | Lasers and sources | Sub-MHz linewidth, FMCW photonic integrated blue laser | 10.1364/cleo_at.2024.am3j.5 |
| 77 | IPC | 9 | Lasers and sources | Sub-100 fs Pulses From Bragg Laser Diodes | 10.1109/ipc60965.2024.10799834 |
| 78 | IPC | 9 | Lasers and sources | Broadband and turnkey Pockels micro-comb with Monolithic Microwave Resonator | 10.1109/ipc60965.2024.10799553 |
| 79 | CLEO | 9 | Passive components | Mode-Division Multiplexing at Visible Wavelengths | 10.1364/cleo_at.2024.jth2a.37 |
| 80 | CLEO | 9 | Lasers and sources | Demonstration and Analysis of the very first Mid-infrared Sub-mW Threshold Brillouin Laser | 10.1364/cleo_si.2024.sw4p.6 |
| 81 | ACP | 9 | Lasers and sources | 2.05 µm Laser Diodes and Broadband Superluminescent Diodes Based on InP-Based Antimony-Free Quantum Well | 10.1109/acp/ipoc63121.2024.10809690 |
| 82 | CLEO | 9 | Platforms and materials | Surface acoustic wave Brillouin scattering in thin-film lithium niobate waveguides | 10.1364/cleo_si.2024.stu4p.3 |
| 83 | CLEO | 9 | Platforms and materials | Lithium tantalate photonic integrated circuits for high volume manufacturing | 10.1364/cleo_at.2024.ath1j.5 |
| 84 | CLEO-PR | 9 | Lasers and sources | Titanium:Sapphire-on-Insulator for On-Chip Solid-State Laser Technology | 10.1109/cleo-pr60912.2024.10676724 |
| 85 | CLEO | 9 | Platforms and materials | Wafer-Scale Processing of Ultra-Low-Loss Gallium Phosphide Integrated Photonics | 10.1364/cleo_si.2024.stu4e.4 |
| 86 | CLEO | 9 | Lasers and sources | Passive-mode-locked InP/LiNbO3 integrated soliton laser | 10.1364/cleo_si.2024.sf3e.6 |
| 87 | CLEO | 9 | Lasers and sources | Continuous Wave Interband Cascade Lasers Near 13 µm | 10.1364/cleo_si.2024.sth1o.2 |
| 88 | CLEO | 9 | Passive components | High Efficiency and Optically Transparent 2D-MoS2 Heaters for Silicon Photonics | 10.1364/cleo_si.2024.stu4q.7 |
| 89 | CLEO | 9 | Modulators | Mid-Infrared Integrated Electro-Optic Modulator on a Suspended Lithium Niobate Platform | 10.1364/cleo_si.2024.sw4p.4 |
| 90 | OFC | 9 | Photodetectors | Type-II GaInAsSb/InP Modified Uni-Traveling Carrier Photodiodes Under Zero-Bias Operation | 10.1364/ofc.2024.tu3d.5 |
| 91 | OFC | 9 | Passive components | 32 ×100 GHz WDM filter based on ultra-compact silicon rings with a high thermal tuning efficiency of 5.85 mW/π | 10.1364/ofc.2024.w1a.3 |
| 92 | OFC | 9 | Passive components | 1 Million Intrinsic Q-Factor Microring Resonators From PVD Aluminum Nitride on SiO2-on-Si Substrate | 10.1364/ofc.2024.tu2b.4 |
| 93 | OFC | 9 | Lasers and sources | Integrated Optical Parametric Amplifier with Record Gain | 10.1364/ofc.2024.th1d.4 |
| 94 | CLEO | 9 | Other | Titanium-sapphire-on-insulator (Ti:SaOI) nanophotonic waveguide amplifier | 10.1364/cleo_si.2024.sw3o.2 |
| 95 | CLEO | 9 | Lasers and sources | Filtered High-Chirp Directly-Modulated Membrane Lasers for Ultra-Energy-Efficient High-Sensitivity Communications§ | 10.1364/cleo_si.2024.sth5c.3 |
| 96 | IPC | 9 | Passive components | Precision tuning of silicon photonic devices using multi-shot femtosecond laser irradiation | 10.1109/ipc60965.2024.10799524 |
| 97 | OFC | 9 | Modulators | High Efficiency Single-Sideband Modulator using Coupled Bragg Grating Resonators on Thin-Film Lithium Niobate | 10.1364/ofc.2024.m3k.3 |
| 98 | Silicon Photonics Conference | 9 | Passive components | Achromatic subwavelength-assisted power splitter for next-generation silicon photonics | 10.1109/siphotonics60897.2024.10544185 |
| 99 | IEDM | 9 | Photodetectors | First Photon-Trapping InGaAs Avalanche Photodiode and its Integration on the SOI Platform | 10.1109/iedm50854.2024.10873544 |
| 100 | IPC | 9 | Lasers and sources | Large modulation bandwidth and low power consumption blue laser with InGaN quantum barrier | 10.1109/ipc60965.2024.10799787 |
| 101 | OFC | 9 | Lasers and sources | High Temperature and Large Bandwidth Blue InGaN/GaN Micro-LEDs | 10.1364/ofc.2024.th3d.6 |
| 102 | CLEO | 9 | Lasers and sources | Hybrid InP-Si3N4 Tunable External Cavity Laser Achieving an Ultra-low Intrinsic Linewidth below 10 Hz | 10.1364/cleo_at.2024.jth2a.88 |
| 103 | Silicon Photonics Conference | 9 | Modulators | Integrated SiGe electro-optical modulator based on PIN diode in the 5.5-10 µm wavelength range | 10.1109/siphotonics60897.2024.10543931 |
| 104 | CLEO | 9 | Modulators | Hybrid integration of silicon slot photonics with ferroelectric nematic liquid crystal for poling-free Pockels-effect modulation | 10.1364/cleo_si.2024.sw3r.1 |
| 105 | CLEO | 9 | Lasers and sources | Integrated Femtosecond Pulse Amplifier | 10.1364/cleo_at.2024.am3j.4 |
| 106 | OFC | 9 | Platforms and materials | Foundry compatible, efficient wafer-scale manufacturing of ultra-low loss, high-density Si3N4 photonic integrated circuits | 10.1364/ofc.2024.tu2b.3 |
| 107 | CLEO | 9 | Modulators | Strong phase modulation in integrated O-band GeSi-QCSE waveguide modulators | 10.1364/cleo_si.2024.sw4r.1 |
| 108 | CLEO-PR | 9 | Lasers and sources | III-V Membrane on Si Platform for Energy Efficient Photonic Devices | 10.1109/cleo-pr60912.2024.10676808 |
| 109 | CLEO | 9 | Modulators | Ultralow Voltage Folded Electro-Optical Modulators in Thin-Film Lithium Niobate Foundry Process | 10.1364/cleo_at.2024.aw3j.1 |
| 110 | Silicon Photonics Conference | 9 | Modulators | Compact photonic crystal Si-LN modulator realized by micro-transfer printing | 10.1109/siphotonics60897.2024.10543804 |
| 111 | Silicon Photonics Conference | 9 | Lasers and sources | III-V-on-Si Membrane Distributed Reflector Lasers with Intermixed MQW DBRs | 10.1109/siphotonics60897.2024.10543646 |
| 112 | Silicon Photonics Conference | 9 | Platforms and materials | Monolithic integration of various-type III-V epitaxial structures on silicon-photonics platform using chip-on-wafer hydrophilic bonding process | 10.1109/siphotonics60897.2024.10543539 |
| 113 | Silicon Photonics Conference | 9 | Passive components | Reversible and Non-Volatile Optical Phase Shift in Silicon Nitride Waveguide | 10.1109/siphotonics60897.2024.10543377 |
| 114 | Silicon Photonics Conference | 9 | Lasers and sources | Toward all-MOCVD grown InAs/GaAs quantum dot laser diode on a Si substrate for O-band telecommunication | 10.1109/siphotonics60897.2024.10543451 |
| 115 | CLEO | 9 | Lasers and sources | A 6 mm2 Wideband Modulation-free Laser Stabilization Chip in a Commercial SiN Process | 10.1364/cleo_si.2024.sth3c.4 |
| 116 | Silicon Photonics Conference | 9 | Modulators | Long-term photoreliability of electro-optic polymer for high optical power modulator | 10.1109/siphotonics60897.2024.10544062 |
| 117 | CLEO | 9 | Passive components | Subwavelength-engineered Antislot Photonic Crystals in a Silicon Photonics Foundry for On-chip Communications | 10.1364/cleo_si.2024.sth4p.2 |
| 118 | OFC | 9 | Passive components | Towards polarization insensitive photonic integrated circuits: polarization dependent loss reduction of CMOS-integrated monolithic SiPh components | 10.1364/ofc.2024.m1j.4 |
| 119 | Silicon Photonics Conference | 9 | Passive components | Wavelength-insensitive and Lossless 50:50 Directional Coupler Based on Silicon Bent Waveguides | 10.1109/siphotonics60897.2024.10543882 |
| 120 | Silicon Photonics Conference | 9 | Passive components | Rapid wavelength measurements with a silicon photonic wavemeter | 10.1109/siphotonics60897.2024.10543691 |
| 121 | IPC | 9 | Photodetectors | Characterization of Schottky Photodiodes in 65 nm bulk CMOS for 1310 nm Optical Receivers | 10.1109/ipc60965.2024.10799549 |
| 122 | Silicon Photonics Conference | 9 | Lasers and sources | SOA Integrated InP/Si Hybrid Tunable Laser by Utilizing Chip-on-Wafer Hydrophilic Bonding | 10.1109/siphotonics60897.2024.10543526 |
| 123 | Silicon Photonics Conference | 9 | Photodetectors | Micro-transfer printing of O-band InP-InGaAs photodiodes on a silicon nitride photonic platform | 10.1109/siphotonics60897.2024.10543648 |
| 124 | OFC | 9 | Photodetectors | Broadband, Efficient, and Low Dark Current SiN-on-SOI Waveguide-Coupled Photodetectors for Visible Light | 10.1364/ofc.2024.w2a.37 |
| 125 | CLEO | 9 | Passive components | Silicon Nitride-based CMOS-photonic Devices Using High-Q Resonators | 10.1364/cleo_at.2024.aw3j.5 |
| 126 | Advanced Photonics Congress | 8 | Lasers and sources | Ultrafast Membrane Lasers with Optical Feedback for Optical Interconnects and Neuromorphic Computing | 10.1364/iprsn.2024.itu2b.1 |
| 127 | IPC | 8 | Lasers and sources | Ultrahigh-coherence microcomb generation and low-noise amplification using integrated photonics | 10.1109/ipc60965.2024.10799874 |
| 128 | Silicon Photonics Conference | 8 | Transceivers and links | 53 Gbps Optical Link with Co-designed DSP and Integrated EAM Driver, Heterogeneously-Integrated Transmitter, and Monolithically-Integrated Receiver | 10.1109/siphotonics60897.2024.10543620 |
| 129 | OFC | 8 | Transceivers and links | 128 GBaud Coherent Receiver Engine with Flat Frequency Response | 10.1364/ofc.2024.w1k.7 |
| 130 | ACP | 8 | Transceivers and links | Single-Wavelength 1.9-Tb/s Direct Detection Using TFLN DDMZM and Optical Hilbert Receiver | 10.1109/acp/ipoc63121.2024.10809497 |
| 131 | OFC | 8 | Lasers and sources | High Bandwidth (>35GHz) 1060nm Single-mode Transverse Coupled-cavity VCSEL Array for Single-mode Fiber Transmission | 10.1364/ofc.2024.w2b.32 |
| 132 | Silicon Photonics Conference | 8 | Transceivers and links | 430nm optical transceiver on CMOS using 304 μLEDs with aggregate 1 Tbps and sub-pJ per bit capability | 10.1109/siphotonics60897.2024.10543558 |
| 133 | CLEO | 8 | Modulators | PAM-4 optical transmission beyond 224 Gbps based on an ultrahigh-bandwidth slow-light silicon modulator | 10.1364/cleo_at.2024.am4j.3 |
| 134 | CLEO | 8 | Packaging | 3-D Free-Form Micro-Reflectors for Broadband and Low-Loss Scalable Fiber to Si-Waveguide Coupling | 10.1364/cleo_si.2024.sf3f.5 |
| 135 | ECOC | 8 | Modulators | Segmented MZM Enhanced Silicon Coupling-Modulated Ring Resonator Modulator Operating up to 170-GBaud for Coherent Applications | ecoc-toc:2024:p1984 |
| 136 | ACP | 8 | Switches | High-performance Calibration-free 4×4 Mach-Zehnder Switches | 10.1109/acp/ipoc63121.2024.10809721 |
| 137 | OFC | 8 | Packaging | Arbitrary Mode Size Conversion with 3D-Nanoprinted Couplers: A Generic Coupling Strategy | 10.1364/ofc.2024.th3h.6 |
| 138 | CLEO | 8 | Transceivers and links | High-Capacity Transmission with Single External Laser Source and Polymer-Based Splitters for Co-Packaged Optics | 10.1364/cleo_si.2024.sf3f.7 |
| 139 | OFC | 8 | Switches | Intra-datacenter Optical Circuit Switch Architecture with Multi-band Transmission Technologies | 10.1364/ofc.2024.m2g.3 |
| 140 | OFC | 8 | Transceivers and links | 304 channel MicroLED based CMOS transceiver IC with aggregate 1 Tbps and sub-pJ per bit capability | 10.1364/ofc.2024.m3a.1 |
| 141 | CLEO-PR | 8 | Lasers and sources | High-Temperature 53.12 Gb/s PAM4 Transmission of 1.3-$\mu \mathrm{m}$ DFB Lasers for 400 GbE Optical Communication | 10.1109/cleo-pr60912.2024.10706259 |
| 142 | OFC | 8 | Packaging | Sub-1 dB Loss SiN-to-Polymer Waveguide Coupling: an Enabler for Co-Packaged Optics | 10.1364/ofc.2024.th2a.27 |
| 143 | OFC | 8 | Circuits for optical links | 467 Gbit/s Net Bitrate IM/DD Transmission Using 176 GBd PAM-8 Enabled by SiGe AMUX with Excellent Linearity | 10.1364/ofc.2024.m2h.4 |
| 144 | OFC | 8 | Packaging | Collective die-to-wafer bonding enabling low-loss evanescent coupling for optically interconnected System-on-Wafer | 10.1364/ofc.2024.tu3a.4 |
| 145 | ECOC | 8 | Modulators | Terabit All-Silicon Micrometer-Scale Coherent Modulator | ecoc-toc:2024:p1988 |
| 146 | OFC | 8 | Switches | Si-SiN-SiN Tri-Layer Strictly Non-blocking 8×8 Microring-Based Optical Switch | 10.1364/ofc.2024.w2b.31 |
| 147 | Silicon Photonics Conference | 8 | Transceivers and links | Direct-Drive 224 Gbps/λ PAM4 and 112 Gbps/λ NRZ Silicon Photonic Transmitter Enabled by FOWLP Electronic-Photonic Integration | 10.1109/siphotonics60897.2024.10544230 |
| 148 | OFC | 8 | Modulators | 112 Gbaud optical PAM8 modulation based on segmented thin film lithium niobate modulator | 10.1364/ofc.2024.m2d.6 |
| 149 | CLEO | 8 | Transceivers and links | FPGA-Programmable 512 Gbps 2.5D DWDM Photonic Network Interface Card | 10.1364/cleo_si.2024.sf2l.2 |
| 150 | VLSI Symposia | 8 | Circuits for optical links | A 48-Gb/s Half-Rate PAM4 Optical Receiver with 0.27-pJ/bit TIA Efficiency, 1.28-pJ/bit RX Efficiency, and 0.06-mm2 area in 28-nm CMOS | 10.1109/vlsitechnologyandcir46783.2024.10631502 |
| 151 | ECOC | 8 | Modulators | 60-GHz-Bandwidth Silicon Optical Modulator Utilizing Electro-Optic Frequency-Domain Equalizer | ecoc-toc:2024:p0695 |
| 152 | OFC | 8 | Modulators | Single Carrier net 400 Gbit/s IM/DD over 400 m Fiber enabled by Plasmonic Mach-Zehnder Modulator | 10.1364/ofc.2024.w4h.5 |
| 153 | CLEO | 8 | Passive components | Silicon Photonic Integration of DWDM and Mode-Division Multiplexing for Advancing Multi-Dimensional Data Transmission | 10.1364/cleo_si.2024.sf1o.5 |
| 154 | OFC | 8 | Lasers and sources | Multi-wavelength sources for Optical IO Co-packaged optics | 10.1364/ofc.2024.th1b.1 |
| 155 | ACP | 8 | Lasers and sources | A Dual-Segment Distributed Feedback Laser with 70 GHz Bandwidth | 10.1109/acp/ipoc63121.2024.10810089 |
| 156 | ECOC | 8 | Lasers and sources | A 1.6-Tbps (16-ch x 100Gbps PAM-4) Single-mode VCSEL array for Multi-core Fiber-based Co-packaged Optics | ecoc-toc:2024:p1861 |
| 157 | OFC | 8 | Photodetectors | Polarization-Independent Photodetector with Integrated Optical Preamplifier and 60 GHz 3 dB Bandwidth | 10.1364/ofc.2024.tu3d.6 |
| 158 | Silicon Photonics Conference | 8 | Modulators | Carrier-suppressed Silicon IQ Modulator at 75 Gbaud | 10.1109/siphotonics60897.2024.10543323 |
| 159 | OFC | 8 | Packaging | Dust Insensitive, Low Loss, and Low Mating Force Multi-Fiber Expanded Beam Optical Ferrule and Connectors | 10.1364/ofc.2024.m3a.3 |
| 160 | Silicon Photonics Conference | 8 | Modulators | DAC- and DSP-Free Optical Transmitter Based on Triple-Parallel Si Mach-Zehnder Modulators | 10.1109/siphotonics60897.2024.10544370 |
| 161 | ACP | 8 | Transceivers and links | Ultra-low-LO-Power Optical Coherent Receiver on Silicon | 10.1109/acp/ipoc63121.2024.10809445 |
| 162 | Silicon Photonics Conference | 8 | Circuits for optical links | Beyond 300Gb/s from an integrated single-channel silicon photonics modulator driver combination | 10.1109/siphotonics60897.2024.10543408 |
| 163 | CLEO | 8 | Switches | Compact Low-Loss 20x4 Switch for ROADM Applications | 10.1364/cleo_at.2024.jth2a.89 |
| 164 | CLEO | 8 | Switches | Mode-folded phase shifter based Reconfigurable Optical Switch with 0.6V·cm Vπ·L on Thin-film lithium niobate for Channel Scalable Optical Interconnects | 10.1364/cleo_si.2024.sm3g.7 |
| 165 | CLEO | 8 | Transceivers and links | Isolator-free data transmission using a feedback tolerant heterogenous III-V/Si quantum dot laser | 10.1364/cleo_at.2024.jth5d.2 |
| 166 | ECOC | 8 | Circuits for optical links | A Monolithic CMOS 2R Burst Mode Receiver Packaged in TO-CAN with 19 ns Settling Time | ecoc-toc:2024:p1736 |
| 167 | ISSCC | 8 | Transceivers and links | 25.1 Short-Reach Silicon Photonic Interconnects with Quantum Dot Mode Locked Laser Comb Sources | 10.1109/isscc49657.2024.10454400 |
| 168 | OFC | 8 | Modulators | 59-fJ/bit Si Photonic Crystal Slow-Light Modulator with FinFET-Compatible Driving Voltage | 10.1364/ofc.2024.m2d.5 |
| 169 | OFC | 8 | Transceivers and links | Dual-Polarization Phase Retrieval Receiver in Silicon Photonics | 10.1364/ofc.2024.w1a.7 |
| 170 | Silicon Photonics Conference | 8 | Passive components | Polarization-insensitive Tunable Silicon Photonic Optical Filters for Data Center Transceivers | 10.1109/siphotonics60897.2024.10544326 |
| 171 | ECOC | 8 | Transceivers and links | Real-time Interoperability Demonstration of Silicon-Photonics-Based OSFP 800GBASE-DR8 LPO and LRO Transceivers over 10km Fiber Transmission | ecoc-toc:2024:p1098 |
| 172 | OFC | 8 | Lasers and sources | Ten-Channel High Power DFB Laser Array with High Single Mode Stability and Low RIN | 10.1364/ofc.2024.m1d.4 |
| 173 | ACP | 8 | Passive components | 8-Channel CWDM Filter on the Lithium-Niobate-on-Insulator Platform Using Cascaded Multimode Waveguide Gratings | 10.1109/acp/ipoc63121.2024.10809876 |
| 174 | Advanced Photonics Congress | 8 | Modulators | Optical-Amplification-Free 245/140 Gbaud OOK/PAM4 C-band SiP Ring Resonator Modulator-based Links | 10.1364/networks.2024.nem3c.4 |
| 175 | IPC | 8 | Photodetectors | Development of High-Performance 1550 nm GaInAsSb Unitraveling Carrier Photodiodes (Invited) | 10.1109/ipc60965.2024.10799841 |
| 176 | Silicon Photonics Conference | 8 | Switches | 192-channel silicon Reconfigurable Optical Add-Drop Multiplexer | 10.1109/siphotonics60897.2024.10544241 |
| 177 | CLEO | 8 | Switches | Demonstration of Reconfigurable Microring-Based Silicon Optical Switch for Optical Fronthaul | 10.1364/cleo_si.2024.sth4q.3 |
| 178 | CLEO-PR | 8 | Circuits for optical links | 4 x 50 Gb/s 0.85 pJ/bit PAM-4 CMOS VCSEL Driver for Linear Pluggable Optics | 10.1109/cleo-pr60912.2024.10676555 |
| 179 | CLEO | 8 | Packaging | High Density, Broadband Vertical Optical Interconnects for Passive Assembly | 10.1364/cleo_at.2024.jth2a.223 |
| 180 | OFC | 8 | Lasers and sources | 6.48 Tb/s Transmissions Using 50 GHz Integrated Lithium Niobate Flat-Top Electro-Optic Combs | 10.1364/ofc.2024.m3c.7 |
| 181 | OFC | 8 | Transceivers and links | 100-GHz-bandwidth InP-based On-board Coherent Tx Front-end enabling 2-Tb/s/λ Optical Transmission | 10.1364/ofc.2024.th4c.2 |
| 182 | CLEO-PR | 8 | Transceivers and links | 24-Tb/s PS-PDM-64QAM Bidirectional Transmission over 10-km 24-Core Fiber Using Silicon Photonics IC-TROSA | 10.1109/cleo-pr60912.2024.10676702 |
| 183 | OFC | 8 | Transceivers and links | Bidirectional 100G-PAM4 transceiver for 60-km O-band transmission | 10.1364/ofc.2024.m3e.1 |
| 184 | OFC | 8 | Modulators | 400G cost-effective EML for B5G/6G Fronthaul Network | 10.1364/ofc.2024.th2a.17 |
| 185 | ACP | 8 | Photodetectors | High-Performance Balanced Photodiode on Thin-Film Lithium Niobate Platform | 10.1109/acp/ipoc63121.2024.10809387 |
| 186 | OFC | 8 | Transceivers and links | Fully integrated silicon photonic high-speed transmitter with Ring-Assisted Mach-Zehnder modulator | 10.1364/ofc.2024.w3a.3 |
| 187 | OFC | 8 | Modulators | Net-1.8 Tbps/λ Transmission Enabled by C+L-band InP-based Coherent Driver Modulator | 10.1364/ofc.2024.w3a.1 |
| 188 | OFC | 8 | Lasers and sources | Single-Mode VCSEL with Zn-Diffusion Apertures and Strong Immunity Against Optical Feedback for Improved Data Transmission | 10.1364/ofc.2024.m2d.4 |
| 189 | IPC | 8 | Transceivers and links | Mode-Multiplexed PAM-4 Fiber Optic Interconnects using Integrated Silicon Photonic Processors | 10.1109/ipc60965.2024.10799624 |
| 190 | ECOC | 8 | Lasers and sources | Hybrid Integrated Self-Injection Locking Laser with 42 Hz Lin-ewidth Enabling Net 400 Gbit/s Self-Homodyne Coherent Transmission system tolerating 1 km fiber mismatch | ecoc-toc:2024:p1694 |
| 191 | ECOC | 8 | Transceivers and links | A 64Gbaud/s Hybrid Integrated Silicon Photonic Transceiver with Co- Designed CMOS Driver and TIA for In-Package Optical I/O | ecoc-toc:2024:p0372 |
| 192 | CLEO | 8 | Modulators | A 70-GHz Lumped-EML Submodule Using Resistance-Optimized LC Resonance for Wide Temperature 112-Gbaud PAM4 Operations | 10.1364/cleo_at.2024.am4j.7 |
| 193 | ECOC | 8 | Transceivers and links | 1.6 Tbps Coarse-Wavelength-Division-Multiplexing O/E Converter for Active Optical Package | ecoc-toc:2024:p1853 |
| 194 | Silicon Photonics Conference | 8 | Transceivers and links | A 112-Gb/s Hybrid-Integrated Si Photonic WDM Receiver with Ring-Resonator Filters | 10.1109/siphotonics60897.2024.10543480 |
| 195 | OFC | 8 | Transceivers and links | Integrated Silicon Photonics Transmitter and Receiver Array Modules Enabling 1 Tb/s Interboard Optical Interconnect over 8-channel Polymer Optical Waveguide | 10.1364/ofc.2024.w2b.20 |
| 196 | OFC | 8 | Switches | Low-Crosstalk 8×8 Silicon Photonic Switch Fabric with Dual-Stage MZI Cells | 10.1364/ofc.2024.th1a.6 |
| 197 | ACP | 8 | Modulators | Thin-Film Lithium Niobate Modulator Module with over 90 GHz Electro-Optic Response | 10.1109/acp/ipoc63121.2024.10809900 |
| 198 | ACP | 8 | Transceivers and links | Silicon-Based Quantum Dot Comb Laser and Micro Ring Modulator Array Empowered Compact Optical Interconnect | 10.1109/acp/ipoc63121.2024.10809983 |
| 199 | OFC | 8 | Lasers and sources | High efficiency high-power uncooled CWDM4 wavelength CW-DFB lasers | 10.1364/ofc.2024.m1d.2 |
| 200 | ECOC | 8 | Transceivers and links | IM/DD Silicon Receiver Subassembly with Opto-Electrical Bandwidth of 84 GHz | ecoc-toc:2024:p1728 |
| 201 | ECOC | 8 | Packaging | Light turning connector optimized for 800G MMF extended reach with the use of Multi Aperture Single Mode 850 nm VCSELs | ecoc-toc:2024:p0732 |
| 202 | CLEO | 8 | Lasers and sources | Thermally Shunted Heterogeneously Integrated DFB Laser Arrays Spanning O- and C-band Wavelengths | 10.1364/cleo_si.2024.sth4o.6 |
| 203 | OFC | 8 | Switches | Assessment of an O-band 4x4 InP Monolithic Photonic Switch at 100 Gbit/s PAM-4 | 10.1364/ofc.2024.w4f.4 |
| 204 | CLEO-PR | 8 | Lasers and sources | Reconfigurable Soliton Crystals in Integrated Microresonators | 10.1109/cleo-pr60912.2024.10676646 |
| 205 | ACP | 8 | Transceivers and links | High-Density MDM-WDM Silicon Photonic Transmitter Chiplet Based on MRMs and Dual-Mode GC for Single-Fiber 4×56-Gbps Signaling | 10.1109/acp/ipoc63121.2024.10809627 |
| 206 | OFC | 8 | Lasers and sources | Toward 200G per Lane VCSEL-based Multimode Links | 10.1364/ofc.2024.m2d.3 |
| 207 | ECOC | 8 | Transceivers and links | Single-Polarization 300-Gb/s 32-QAM 80-km Transmission using a SiP Modified CADD Receiver with 7.7-b/s/Hz Net ESE | ecoc-toc:2024:p0349 |
| 208 | ECTC | 8 | Packaging | Hybrid Integrated Chip-Scale Laser Systems Based on Automated Assembly | 10.1109/ectc51529.2024.00190 |
| 209 | ACP | 8 | Transceivers and links | Dense Wavelength-Division Multiplexing Transmitter Chip Based on Lithium-Niobate-on-Insulator Platform | 10.1109/acp/ipoc63121.2024.10809962 |
| 210 | OFC | 8 | Circuits for optical links | AMUX-based Bandwidth Tripler with Time-interleaved Nonlinear Digital Pre-distortion Enabling 216-GBd PS-PAM8 Signal | 10.1364/ofc.2024.m2h.3 |
| 211 | Silicon Photonics Conference | 8 | Transceivers and links | Energy-Efficient Optical Transceiver Circuits Enabled by 3D Heterogeneous Integration | 10.1109/siphotonics60897.2024.10544078 |
| 212 | ECOC | 8 | Modulators | A 40 Gb/s NRZ O-band Silicon Disk Modulator with 5.4 THz FSR and 60 GHz/mW Heater Efficiency | ecoc-toc:2024:p1980 |
| 213 | ACP | 8 | Switches | Low-Loss Calibration-Free 8×8 Mach-Zehnder Switches with Bent Directional Couplers on Silicon Nitride | 10.1109/acp/ipoc63121.2024.10809379 |
| 214 | CLEO | 8 | Modulators | RF Crosstalk Suppression in Parallel Silicon Photonic Mach-Zehnder Modulators | 10.1364/cleo_at.2024.am4j.6 |
| 215 | CLEO | 8 | Packaging | Demonstration of Thermal Characteristics of 3D Mirror-based Optical Link for Co-packaged Optics | 10.1364/cleo_si.2024.sf3f.6 |
| 216 | CLEO | 8 | Modulators | A Weak DC-Drift Silicon/Lithium Niobate Heterogeneous Integrated Electro-Optical Modulator | 10.1364/cleo_at.2024.am4j.2 |
| 217 | OFC | 8 | Transceivers and links | Integrated Photonic Resonant Modulator-Based Equalization and Optimization for DWDM | 10.1364/ofc.2024.w1k.5 |
| 218 | OFC | 8 | Transceivers and links | 56G VCSEL Transmission at 980 nm across 500 m Multimode Fiber | 10.1364/ofc.2024.th1b.3 |
| 219 | CLEO | 8 | Passive components | Low-Loss 3D Fiber-to-Chip Couplers for Polymer Waveguides | 10.1364/cleo_at.2024.jth2a.68 |
| 220 | ECOC | 8 | Modulators | Silicon Photonics GeSi Electro Absorption Modulator for Beyond 300 Gb/s #$%! | ecoc-toc:2024:p0426 |
| 221 | OFC | 8 | Modulators | Heterogenous InP Electro-Absorption Modulator with Si Waveguides for Beyond 200 Gbps/λ Optical Interconnects | 10.1364/ofc.2024.th4c.8 |
| 222 | OFC | 8 | Modulators | Thin-Film Lithium Niobate Modulator for a Flat Frequency-Response over 110 GHz Bandwidth with Integrated Electro-Optic Frequency-Domain Equalizer | 10.1364/ofc.2024.m3k.4 |
| 223 | OFC | 8 | Transceivers and links | Ultra-Thin Bottom-Emission VCSEL-Based Optoelectronic Flexible Printed Circuit Module for High-Speed Transmission | 10.1364/ofc.2024.w3a.5 |
| 224 | CLEO | 8 | Lasers and sources | C-band 12-Channel DFB Laser Array with High Output Power and Narrow Linewidth | 10.1364/cleo_at.2024.jtu2a.46 |
| 225 | CLEO | 8 | Modulators | High-Performance Thin-Film Lithium Niobate Modulator with Low-k Underfill for over 110 GHz Electro-Optic Response | 10.1364/cleo_si.2024.sw4r.5 |
| 226 | IPC | 8 | Modulators | Highly Reliable Si and Polymer Hybrid Modulators for High-speed Transmission | 10.1109/ipc60965.2024.10799758 |
| 227 | OFC | 8 | Platforms and materials | Low-loss, multi-reticle stitched SiN waveguides for 300mm wafer-level optical interconnects | 10.1364/ofc.2024.m4a.3 |
| 228 | ECOC | 8 | Transceivers and links | A Packaged 1.6 Tb/s O-band Optical Transceiver Based on the Hybrid Integration of SiGe Electronics and InP-Polymer Photonics | ecoc-toc:2024:p0369 |
| 229 | ACP | 8 | Packaging | 8-inch Wafer Level Through Glass Via (TGV) Interposer with 110-GHz Bandwidth Facing 128-GBaud 2.5D Co-Packaged Optics (CPO) | 10.1109/acp/ipoc63121.2024.10809725 |
| 230 | OFC | 8 | Transceivers and links | A 4×112Gbps Compact Polarization-Insensitive Silicon Photonic WDM Receiver | 10.1364/ofc.2024.w3a.6 |
| 231 | IPC | 8 | Packaging | Development of Electrical and Optical Packaging for Silicon Photonic MEMS | 10.1109/ipc60965.2024.10799857 |
| 232 | OFC | 8 | Packaging | 100 Gbps PAM4 VCSEL-based Transmission over Meter-scale Flexible Multimode Polymer Waveguides for Board-level Optical Interconnects Application | 10.1364/ofc.2024.w2a.6 |
| 233 | OFC | 8 | Modulators | Demonstration of 155 Gbaud PAM4 and PAM6 EML with Narrow High-Mesa EA Modulator for 400 Gbps per Lane Transmission | 10.1364/ofc.2024.tu2d.1 |
| 234 | OFC | 8 | Lasers and sources | Performance comparison of QD-SOA, QW-SOA, Bulk-SOA and PDFA for multi-Tbps O-band WDM links | 10.1364/ofc.2024.m3e.5 |
| 235 | CLEO-PR | 8 | Lasers and sources | High-Performance 940 nm Ge-Based VCSEL with an Over 16.8 GHz Modulation Bandwidth at 85 °C | 10.1109/cleo-pr60912.2024.10676570 |
| 236 | OFC | 8 | Modulators | 300-Gbit/s/λ PAM8 Modulation with a Silicon Microring Modulator using Long Short Term Memory Regression and Deep Neural Network Classification | 10.1364/ofc.2024.w4h.4 |
| 237 | OFC | 8 | Passive components | 3D Self-Aligning, Polarization-Independent Fiber-to-Chip Couplers | 10.1364/ofc.2024.m1j.1 |
| 238 | ECOC | 8 | Transceivers and links | 1.9-pJ/bit 0.5-mm2 High-Speed Optical Transmitter including Silicon Slow- Light Modulator and Current-Mode BiCMOS Driver | ecoc-toc:2024:p0778 |
| 239 | CLEO | 8 | Packaging | Investigation of Polymer Waveguide Splitters for Co-packaged Optics using External Laser Sources | 10.1364/cleo_at.2024.jth2a.32 |
| 240 | OFC | 8 | Passive components | Towards Tbps Single-λ Interconnect by a Multimode Integrated Optical I/O on Silicon for Few-Mode Fibers | 10.1364/ofc.2024.m3b.2 |
| 241 | OFC | 8 | Packaging | 96-Core MPO-APC Connector using 4-core fiber with SMF Standard Insertion Loss Grade | 10.1364/ofc.2024.w4j.6 |
| 242 | OFC | 8 | Packaging | Single Wavelength Laser TO-CAN Integrated with One-Chip Wavelength Locker | 10.1364/ofc.2024.w2a.11 |
| 243 | ECOC | 8 | Modulators | 75 GHz BW Ultra-High Speed O-band Hybrid CMBH Ridge EMLs for Next Generation Ethernet | ecoc-toc:2024:p0596 |
| 244 | OFC | 8 | Modulators | Linear-Drive Amplifier-Less 112 Gbit/s PAM4 Operation of a Silicon-Organic Hybrid (SOH) Mach-Zehnder Modulator at 265 mVpp | 10.1364/ofc.2024.m3k.6 |
| 245 | ECOC | 8 | Transceivers and links | All-Silicon Hybrid-integrated 128-GBd Analog Demultiplexing Optical Receiver | ecoc-toc:2024:p1740 |
| 246 | CLEO | 8 | Modulators | 4× 25 Gb/s on-chip WDM cascaded with MOSCAP-driven silicon microring modulators | 10.1364/cleo_at.2024.jth2a.96 |
| 247 | OFC | 8 | Modulators | 110 GHz Plasmonic Lithium Niobate Phase Modulator | 10.1364/ofc.2024.m3k.7 |
| 248 | OFC | 8 | Switches | Reconfigurable Lightwave Fabrics for ML Supercomputers | 10.1364/ofc.2024.w3h.1 |
| 249 | CLEO | 9 | Passive components | 613% efficiency of second harmonic generation in a lithium niobate microresonator | 10.1364/cleo_si.2024.sm4n.4 |
| 250 | CLEO | 9 | Other | Slow Light Enhanced On-chip Stimulated Brillouin Scattering | 10.1364/cleo_at.2024.jth2a.30 |
| 251 | CLEO | 9 | Passive components | A Brillouin Microwave Photonic Notch Filter in Thin Film Lithium Niobate Platform | 10.1364/cleo_si.2024.stu4p.4 |
| 252 | OFC | 9 | Passive components | Single-Shot Ultra-Broadband Spectrometer with Cascaded Nanobeam Mirrors | 10.1364/ofc.2024.m4b.2 |
| 253 | CLEO | 9 | Other | On-Chip Backward Stimulated Brillouin Scattering in Lithium Niobate Waveguides | 10.1364/cleo_si.2024.sth4c.2 |
| 254 | OFC | 9 | Passive components | Highly Efficient Second-Harmonic Generation in a Double-Layer Thin-Film Lithium Niobate Waveguide | 10.1364/ofc.2024.th1d.7 |
| 255 | CLEO | 9 | Other | Telecom-to-Visible Frequency Conversion in a SiN Microresonator | 10.1364/cleo_fs.2024.fw3k.4 |
| 256 | CLEO | 9 | Platforms and materials | Stimulated Brillouin scattering in a 3 µm thick non-suspended silicon platform | 10.1364/cleo_si.2024.sth4c.6 |
| 257 | CLEO | 9 | Passive components | High Q-factor Nanobeams in Polycrystalline Diamond | 10.1364/cleo_at.2024.jth2a.65 |
| 258 | IPC | 9 | Passive components | Single wavelength 2D beam steering using an Optical Phased Array on a MEMS cantilever | 10.1109/ipc60965.2024.10799832 |
| 259 | IPC | 9 | Lasers and sources | Improved efficiency and beam divergence in kW-class diode laser bars with edge-heaters | 10.1109/ipc60965.2024.10799904 |
| 260 | CLEO | 9 | Lasers and sources | Wafer-Scale Manufacturing of Photonic Molecule Microcombs | 10.1364/cleo_at.2024.jth2a.84 |
| 261 | IPC | 9 | Other | Efficient miniaturized time-bin photon pair source | 10.1109/ipc60965.2024.10799732 |
| 262 | IPC | 9 | Lasers and sources | Analyses of degradation mechanisms in single mode InGaN based laser diodes | 10.1109/ipc60965.2024.10799609 |
| 263 | Silicon Photonics Conference | 9 | Passive components | Second-Harmonic-Wave Assisted Octave-Spanning Supercontinuum Generation in an AlGaAs-on-Insulator Waveguide | 10.1109/siphotonics60897.2024.10543509 |
| 264 | IPC | 8 | Platforms and materials | Exceptionally Low Optical Absorption in Aluminum Nitride Thin Films Deposited by Magnetron Sputtering | 10.1109/ipc60965.2024.10799525 |
| 265 | OFC | 8 | Transceivers and links | Spectrally Sliced Optical Arbitrary Waveform Measurement (OAWM) Using a Photonic Multi-Chip Receiver Assembly | 10.1364/ofc.2024.tu2a.4 |
| 266 | CLEO | 8 | Platforms and materials | Hybrid germanium-on-zinc selenide waveguides for longwave infrared integrated photonics | 10.1364/cleo_at.2024.am1j.6 |
| 267 | Silicon Photonics Conference | 8 | Photodetectors | Low breakdown voltage and high speed Avalanche Photodiode Based on SOI substrate | 10.1109/siphotonics60897.2024.10544175 |
| 268 | OFC | 8 | Lasers and sources | Widely Tunable Laser Based on Thin-film Lithium Niobate / III-V Hybrid Integration | 10.1364/ofc.2024.w1k.2 |
| 269 | CLEO | 8 | Lasers and sources | Sub-kHz-Linewidth and Wide-Tuning External Cavity Laser Based on Low-Loss Lithium Niobate Photonics | 10.1364/cleo_si.2024.sth4m.2 |
| 270 | CLEO-PR | 8 | Platforms and materials | Low-Loss Tantalum Pentoxide Photonics Based on Damascene Process | 10.1109/cleo-pr60912.2024.10676478 |
| 271 | CLEO | 8 | Lasers and sources | Tunable 778 nm Integrated Brillouin Laser Probe for a Rubidium Two-Photon Optical Atomic Clock | 10.1364/cleo_si.2024.sm1r.7 |
| 272 | CLEO | 8 | Lasers and sources | On-chip InP/LiNbO3 microcomb laser | 10.1364/cleo_si.2024.sw3o.5 |
| 273 | IPC | 8 | Lasers and sources | Ultra-Narrow-Linewidth Hybrid-Integrated Self-Injection Locked Laser at 780 nm | 10.1109/ipc60965.2024.10799653 |
| 274 | CLEO | 8 | Lasers and sources | Narrow linewidth Chip-Scale InP-PIC Mode-locked Laser enabled by Filtering and Self-injection locking with a Fabry-Perot Etalon | 10.1364/cleo_si.2024.sth4o.5 |
| 275 | CLEO | 8 | Lasers and sources | Electrically Injected GeSn Laser Operating up to 135 K | 10.1364/cleo_at.2024.jtu2a.48 |
| 276 | CLEO | 8 | Lasers and sources | Integrated Brillouin laser in 4-meter-coil resonator realizing 40 mW output power and 31 mHz fundamental linewidth | 10.1364/cleo_si.2024.sth4o.4 |
| 277 | CLEO-PR | 8 | Passive components | Sampled Gratings on InP Membrane Platform for Tunable Narrow Linewidth Laser | 10.1109/cleo-pr60912.2024.10676470 |
| 278 | OFC | 8 | Lasers and sources | Reducing the linewidth of hybrid integrated III-V/silicon laser by utilizing high-Q multimode-waveguide-based silicon ring resonator | 10.1364/ofc.2024.m1d.5 |
| 279 | Silicon Photonics Conference | 8 | Lasers and sources | High power >1.5W tunable laser based on CMOS compatible high-power amplifier | 10.1109/siphotonics60897.2024.10544301 |
| 280 | CLEO | 8 | Platforms and materials | A Hybrid 3C-silicon carbide-lithium niobate Photonic Platform for Active and Nonlinear devices | 10.1364/cleo_at.2024.atu4m.7 |
| 281 | ACP | 8 | Photodetectors | Design of Modified Mushroom-Type Near-Ballistic Uni-Traveling-Carrier Photodetectors | 10.1109/acp/ipoc63121.2024.10809702 |
| 282 | CLEO | 8 | Modulators | 500 GHz Terahertz Wave-Optic Modulators in Thin Film Lithium Niobate | 10.1364/cleo_at.2024.jtu2a.52 |
| 283 | Silicon Photonics Conference | 8 | Lasers and sources | Optically-Pumped Lasing in GeSn Slab Waveguide on Silicon | 10.1109/siphotonics60897.2024.10544033 |
| 284 | Advanced Photonics Congress | 8 | Passive components | Direct Laser Writing of a Compact 1x4 Splitter for Multi-Core Optical Fibers | 10.1364/iprsn.2024.iw3b.2 |
| 285 | CLEO-PR | 8 | Platforms and materials | SiN Strip-Loaded Chemical Beam Vapour Deposited LiNbO3 on Sapphire Waveguides | 10.1109/cleo-pr60912.2024.10676870 |
| 286 | CLEO | 8 | Platforms and materials | Manufacturing High-Q Silicon Nitride Photonic Chips via Silicon Hardmask Etching | 10.1364/cleo_si.2024.sf1m.3 |
| 287 | CLEO | 8 | Modulators | Monolithic Barium Titanate Modulators on Silion-on-Insulator Substrates | 10.1364/cleo_at.2024.am1j.4 |
| 288 | OFC | 8 | Lasers and sources | Hertz-linewidth, high-power, frequency-agile photonic integrated E-DBR laser | 10.1364/ofc.2024.m1d.6 |
| 289 | CLEO | 8 | Passive components | Ultra-high Q values for microtoroid resonators with free space coupling | 10.1364/cleo_at.2024.atu3b.2 |
| 290 | OFC | 8 | Passive components | Highly rectangular SCL-band MUX/DEMUX filter using compact cascaded arrayed waveguide gratings | 10.1364/ofc.2024.w1a.2 |
| 291 | CLEO-PR | 8 | Lasers and sources | A Waveguide Laser with a Quantum Efficiency of 99% | 10.1109/cleo-pr60912.2024.10676439 |
| 292 | IPC | 8 | Modulators | Silicon and Polymer Hybrid Waveguide Modulator for O-Band Transmitters | 10.1109/ipc60965.2024.10799803 |
| 293 | CLEO | 8 | Passive components | Amplitude-Invariant Phase Shifter Based on Carrier-Injection Mechanism for Optical Phased Array | 10.1364/cleo_at.2024.am3j.7 |
| 294 | Silicon Photonics Conference | 8 | Passive components | Temperature-insensitive Mach-Zehnder interferometer filters based on silicon nitride waveguides | 10.1109/siphotonics60897.2024.10544360 |
| 295 | Advanced Photonics Congress | 8 | Passive components | Highly Efficient TM Fundamental Mode Filter on InP Membrane | 10.1364/iprsn.2024.iw3b.3 |
| 296 | Silicon Photonics Conference | 8 | Photodetectors | Bandwidth enhancement in GeSn-on-Si avalanche photodiodes with a 60 GHz gain-bandwidth-product | 10.1109/siphotonics60897.2024.10543351 |
| 297 | CLEO | 8 | Lasers and sources | Narrow-linewidth and frequency-agile FMCW laser on the Si3N4 -on-SOI photonic platform | 10.1364/cleo_at.2024.aw3j.7 |
| 298 | CLEO | 8 | Lasers and sources | Low-Phase-Noise Frequency-Agile Hybrid Integrated Laser Offering Highly Linear Tuning for FMCW LiDAR | 10.1364/cleo_si.2024.sm2m.1 |
| 299 | OFC | 8 | Passive components | Polarization-insensitive, silicon-photonics circuit, four-mode spatial multiplexer matched to a rectangular core fiber | 10.1364/ofc.2024.w2a.20 |
| 300 | Silicon Photonics Conference | 8 | Passive components | High-order Euler Adiabatic Microring Filters with Free-Spectral-Range of over 49nm | 10.1109/siphotonics60897.2024.10544091 |
| 301 | OFC | 8 | Lasers and sources | Heterogeneously-Integrated Self-injection Locked Lasers on Thin Film Lithium Niobate | 10.1364/ofc.2024.w1k.3 |
| 302 | CLEO | 8 | Lasers and sources | Red VCSEL Array for Optical Parallel-Interconnected Links with Ultra-Low Energy Consumption | 10.1364/cleo_si.2024.sw3h.2 |
| 303 | CLEO | 8 | Platforms and materials | Heterogeneous Integration of Lithium Niobate and Silicon Photonics for Nonlinear Optics | 10.1364/cleo_at.2024.aw4h.1 |
| 304 | OFC | 8 | Passive components | High-performance chiral mode switching device at 2 μm waveband using photonic crystal waveguide | 10.1364/ofc.2024.w2b.14 |
| 305 | CLEO | 8 | Lasers and sources | Achieving InAs Quantum Dot Laser Operation at and Beyond 150 °C | 10.1364/cleo_at.2024.ath3o.2 |
| 306 | OFC | 8 | Passive components | A Multi-Channel Chromatic Dispersion Compensation for 15-km Front-Haul Transmission | 10.1364/ofc.2024.w2b.11 |
| 307 | CLEO | 8 | Lasers and sources | Spectroscopic Properties of Thulium-doped High-power Integrated LMA Amplifiers | 10.1364/cleo_si.2024.stu3d.7 |
| 308 | CLEO | 8 | Passive components | High quality lithium niobate Euler racetrack resonators | 10.1364/cleo_si.2024.sth3f.7 |
| 309 | CLEO | 8 | Modulators | Ultra-Wide FSR Vertical-Junction Microdisk Modulator With Efficient External Heater | 10.1364/cleo_si.2024.sw4r.3 |
| 310 | ACP | 8 | Passive components | Broadband Adiabatic Polarization Rotator-Combiner Based on Thin-Film Lithium Niobate Platform | 10.1109/acp/ipoc63121.2024.10809677 |
| 311 | OFC | 8 | Platforms and materials | Mitigating substrate leakage loss on a monolithic SiPh platform: experimental demonstration of hybrid Si-SiN waveguides for O-band datacom | 10.1364/ofc.2024.th3h.3 |
| 312 | CLEO-PR | 8 | Lasers and sources | High-Power C-Band DFB Lasers with Sub-50 kHz Linewidth for Precise FMCW LiDAR | 10.1109/cleo-pr60912.2024.10706260 |
| 313 | OFC | 8 | Passive components | Monolithic Silicon Photonic Few-mode Waveguide with Satellite Structures for Athermal Spectral Filtering | 10.1364/ofc.2024.w1a.5 |
| 314 | CLEO | 8 | Lasers and sources | Characterization of Three-Section AlGaInAs Multiple Quantum-Well Mode-locked Lasers for Space Applications | 10.1364/cleo_at.2024.ath3o.5 |
| 315 | CLEO | 8 | Lasers and sources | Mode-Hop-Free Tunable Chip-Scale Laser at 780 nm for Integrated Quantum Photonic and Atomic Applications | 10.1364/cleo_si.2024.sm1r.6 |
| 316 | CLEO | 8 | Lasers and sources | Full C-band tunable integrated Erbium lasers via wafer-scale fabrication | 10.1364/cleo_at.2024.am3j.2 |
| 317 | ACP | 8 | Passive components | Highly Integrated Polarization Beam Splitter with MMI Structure Based on LNOI-SiN Rib Waveguide | 10.1109/acp/ipoc63121.2024.10809766 |
| 318 | Silicon Photonics Conference | 8 | Platforms and materials | Escalator Interconnects for Massively Multi-Layer Integrated Photonic Systems | 10.1109/siphotonics60897.2024.10544092 |
| 319 | OFC | 8 | Lasers and sources | Low Threshold and 10kHz-Class Narrow Linewidth 1.55 μm-Band Quantum Dot Laser Diode on InP(311)B Substrate | 10.1364/ofc.2024.m3c.4 |
| 320 | ACP | 8 | Photodetectors | Waveguide-Integrated Graphene-Colloidal-Quantum-Dots Photodetector with High Responsivity and Fast Response | 10.1109/acp/ipoc63121.2024.10809617 |
| 321 | CLEO | 8 | Platforms and materials | Chip Scale Bonding For Heterogeneous Integration of Lithium Niobate on Low Loss Passive Silicon Nitride | 10.1364/cleo_at.2024.jth2a.92 |
| 322 | CLEO | 8 | Lasers and sources | Monolithic 50 GHz tunable microwave signal generation based on erbium-doped lithium niobate dual lasers | 10.1364/cleo_si.2024.sth4m.5 |
| 323 | ACP | 8 | Lasers and sources | Observation of Fundamental Charge Noise in Electro-Optic Photonics Integrated Circuits | 10.1109/acp/ipoc63121.2024.10809660 |
| 324 | CLEO-PR | 8 | Lasers and sources | Characterization of 940 nm PCSEL Under Nanosecond Pulsed Operation with Peak Power of Up to 3.12 W | 10.1109/cleo-pr60912.2024.10706262 |
| 325 | CLEO | 8 | Lasers and sources | Hybrid integrated GaSb/Si3N4 DBR lasers with >30 mW output power and >50 nm wavelength coverage | 10.1364/cleo_si.2024.sm4g.5 |
| 326 | ACP | 8 | Lasers and sources | A High-Power and Low-Timing Jitter Mode-Locked Semiconductor Laser Based on a Distributed Bragg Reflector | 10.1109/acp/ipoc63121.2024.10809516 |
| 327 | ECOC | 8 | Lasers and sources | Wide temperature C-band SOA with NF lower than 6.5dB | ecoc-toc:2024:p0688 |
| 328 | CLEO | 8 | Platforms and materials | Significant substrate leakage loss reduction with hybrid Si-SiN waveguides on a monolithic SiPh platform | 10.1364/cleo_at.2024.jth2a.25 |
| 329 | Silicon Photonics Conference | 8 | Passive components | Broadband and efficient polarization splitter-rotator in the silicon nitride platform for the 0.95 μm wavelength band | 10.1109/siphotonics60897.2024.10543309 |
| 330 | CLEO | 8 | Other | Broadband and high-gain traveling-wave optical parametric amplification in a gallium phosphide photonic integrated circuit | 10.1364/cleo_si.2024.sm3n.6 |
| 331 | CLEO | 8 | Passive components | Low Crosstalk, Dual-polarization Dense Waveguide Array | 10.1364/cleo_at.2024.am2j.6 |
| 332 | OFC | 8 | Passive components | Dual-band polarization beam splitter based on cascaded multimode anti-symmetric apodized Bragg gratings | 10.1364/ofc.2024.m1j.7 |
| 333 | ACP | 8 | Lasers and sources | 25 GHz 3-dB Bandwidth Directly Modulated DBR Laser at 55°C | 10.1109/acp/ipoc63121.2024.10809486 |
| 334 | ACP | 8 | Passive components | Voltage-Controlled Resonance Tuning in Silicon-on-Insulator Microring Resonators by Lateral Diodes | 10.1109/acp/ipoc63121.2024.10809420 |
| 335 | CLEO-PR | 8 | Passive components | Efficient High Order Mode Supercontinuum Generation via Shortcut to Adiabaticity Coupling in Communication Band | 10.1109/cleo-pr60912.2024.10676671 |
| 336 | ECOC | 8 | Modulators | Electro-absorption Modulation of a III–V-on-Silicon DFB Laser co-integrated with SOA boosters at 32 Gbps NRZ | ecoc-toc:2024:p0786 |
| 337 | Silicon Photonics Conference | 8 | Passive components | Wavelength division multiplexer base on modal-engineered Bragg filters in silicon | 10.1109/siphotonics60897.2024.10543302 |
| 338 | CLEO | 8 | Lasers and sources | High-coherence hybrid-integrated 780 nm source by self-injection-locked second-harmonic generation in a high-Q silicon-nitride resonator | 10.1364/cleo_fs.2024.fth1d.2 |
| 339 | ECOC | 8 | Lasers and sources | Monolithically Grown Quantum Dot Laser with 105ć reliability on CMOS compatible Silicon | ecoc-toc:2024:p1725 |
| 340 | IPC | 8 | Passive components | Silicon Photonic Adiabatic Low-pass/high-pass Filters Using Sub-wavelength Grating Waveguides | 10.1109/ipc60965.2024.10799798 |
| 341 | CLEO | 8 | Lasers and sources | 104Hz Linewidth, Self-Injection Locked, Chip Scale NIR Laser | 10.1364/cleo_si.2024.sth4o.3 |
| 342 | CLEO | 8 | Modulators | Carrier Dispersion Modulation in a Silicon Strip Waveguide | 10.1364/cleo_at.2024.jth2a.195 |
| 343 | CLEO | 8 | Lasers and sources | High Performance In-Line Er-Doped Waveguide Amplifiers Using Room Temperature Sputtered Er:TeO2 Thin Film | 10.1364/cleo_si.2024.sm3g.6 |
| 344 | CLEO | 8 | Platforms and materials | Enhanced stimulated Brillouin scattering in tellurite covered silicon nitride waveguides via geometric and cladding engineering | 10.1364/cleo_si.2024.sth4c.1 |
| 345 | CLEO | 8 | Lasers and sources | Low-noise Microwave Signal Generation by Heterodyning Two Narrow-linewidth Self-injection Locked Lasers | 10.1364/cleo_si.2024.sth4m.4 |
| 346 | CLEO | 8 | Lasers and sources | Dynamic Characteristics of Low Threshold 1.55-μm-band Quantum Dot DFB-LD | 10.1364/cleo_si.2024.stu4c.4 |
| 347 | ECOC | 8 | Modulators | Radiation-Hardened Silicon Traveling-Wave Mach-Zehnder Modulator for Beyond 50 Gb/s Readout Links in Particle Detectors | ecoc-toc:2024:p0599 |
| 348 | CLEO | 8 | Passive components | Supercontinuum Generation via Adiabaticity Shortcut Coupling for High Order Modes in Ta2O5 Waveguides | 10.1364/cleo_at.2024.jw2a.6 |
| 349 | CLEO | 8 | Other | Recombination Rate Analysis of High-Speed Blue InGaN/GaN micro-LEDs at Elevated Temperatures | 10.1364/cleo_at.2024.atu4j.6 |
| 350 | CLEO-PR | 8 | Modulators | Thin Film Silicon-Organic Hybrid Electro-Optic Modulator | 10.1109/cleo-pr60912.2024.10676567 |
| 351 | ECOC | 8 | Lasers and sources | Nanosecond Scale Wavelength Switching of High Capacity Coherent Transmission at 720 Gbit/s Based on a Monolithic InP Tunable Laser | ecoc-toc:2024:p1134 |
| 352 | CLEO | 8 | Lasers and sources | Erbium-doped lithium niobate waveguide amplifier with internal net gain exceeding 20 dB | 10.1364/cleo_si.2024.sw3o.3 |
| 353 | IPC | 8 | Modulators | Electrical Characterization of Traveling-Wave Thin-Film Lithium Niobate Modulator at Frequencies up to 220 GHz | 10.1109/ipc60965.2024.10799903 |
| 354 | CLEO | 8 | Modulators | Efficient Optical Modulation: Unveiling the Potential of Si-ITO Distributed Heterojunctions Coupling in Subwavelength Gratings | 10.1364/cleo_at.2024.am4j.5 |
| 355 | CLEO | 8 | Passive components | Arbitrary Waveforms From a Fine-Resolution Microresonator-Based Spectral Shaper | 10.1364/cleo_si.2024.sm2m.6 |
| 356 | CLEO-PR | 8 | Lasers and sources | Broadband Erbium Doped Aluminium Oxide Waveguide Amplifier in Thin Film Lithium Niobate | 10.1109/cleo-pr60912.2024.10676748 |
| 357 | Advanced Photonics Congress | 8 | Photodetectors | Demonstration of Graphene Waveguide Photodetector Based on Photothermoelectric Effect | 10.1364/iprsn.2024.ith2b.2 |
| 358 | CLEO | 8 | Passive components | Ultrabroadband and Compact Silicon-to-Silicon Nitride Light Couplers | 10.1364/cleo_si.2024.sf3f.4 |
| 359 | CLEO-PR | 8 | Lasers and sources | Experimental and Numerical Evaluation of High Power Fabry-Perot Semiconductor Lasers with Considerations of Thermal Effects | 10.1109/cleo-pr60912.2024.10676572 |
| 360 | ACP | 8 | Passive components | Broadband Ultra-Low Thermal Sensitivity Silicon Nitride Mach-Zehnder Interferometer Filters | 10.1109/acp/ipoc63121.2024.10809954 |
| 361 | IPC | 8 | Platforms and materials | Alumina Waveguides for Supercontinuum Generation From Near-IR to UV | 10.1109/ipc60965.2024.10799742 |
| 362 | CLEO | 8 | Lasers and sources | 980 nm micro-cavity lasers with sub-milliampere threshold | 10.1364/cleo_at.2024.jtu2a.50 |
| 363 | CLEO | 8 | Lasers and sources | Low-threshold single ternary GaAsSb nanowire lasers emitting at silicon transparent wavelengths | 10.1364/cleo_si.2024.sth3m.5 |
| 364 | Silicon Photonics Conference | 8 | Passive components | Thinfilm lithium niobate 3-dB power splitter with ultrabroadband bandwidth from 1.2 to 2 µm | 10.1109/siphotonics60897.2024.10544202 |
| 365 | OFC | 8 | Transceivers and links | Heterogeneous integrated fiber-chip system enabling 192-channel and 20-Tbit/s multi-dimensional optical signal transmission and processing | 10.1364/ofc.2024.w3b.6 |
| 366 | CLEO | 8 | Photodetectors | Graphene-Inserted Metal-Slot-Added Si Waveguide Photodetector with a Large Responsivity | 10.1364/cleo_at.2024.jth2a.204 |
| 367 | CLEO-PR | 8 | Passive components | Large Free Spectral Range Optical Filtering with Engineered Multi-Mode Asymmetric Grating | 10.1109/cleo-pr60912.2024.10676573 |
| 368 | CLEO-PR | 8 | Photodetectors | MMI-Based Ge/Si Hybrid Compact Inline Optical Power Monitor | 10.1109/cleo-pr60912.2024.10676556 |
| 369 | IPC | 8 | Lasers and sources | Hybrid III-V DFB laser integrated on SiC substrate | 10.1109/ipc60965.2024.10799675 |
| 370 | ACP | 8 | Passive components | A Broadband and Polarization-Insensitive 2 × 2 Power Splitter with CMOS Compatibility | 10.1109/acp/ipoc63121.2024.10809390 |
| 371 | CLEO | 8 | Modulators | Monolithically Integrated Tunable Inductive Termination for Equalizing Traveling-Wave Mach-Zehnder Modulators | 10.1364/cleo_at.2024.jth2a.74 |
| 372 | ACP | 8 | Photodetectors | Wide Bandwidth and High Responsivity Photodiodes Utilizing Aperiodic Distributed Bragg Reflectors | 10.1109/acp/ipoc63121.2024.10810049 |
| 373 | ACP | 8 | Platforms and materials | Meter-Length and Crossingless Si3N4 Waveguide with Multimode Euler Bend Towards Integrated Optical Gyroscope Applications | 10.1109/acp/ipoc63121.2024.10809527 |
| 374 | IPC | 8 | Switches | Colorless Power-efficient Thermo-optic Switch based on Mode-looped Phase Shifters | 10.1109/ipc60965.2024.10799577 |
| 375 | CLEO | 8 | Passive components | High-quality Mid-infrared Chalcogenide Ring Resonator | 10.1364/cleo_at.2024.jth2a.42 |
| 376 | CLEO | 8 | Platforms and materials | Germano-silicate Ultra-low Loss Photonic Integrated Circuits Across Visible and Near-infrared Spectrum | 10.1364/cleo_si.2024.sth5c.1 |
| 377 | CLEO | 8 | Platforms and materials | Niobium-Titanium Oxide (NbTiOx): a Novel High-Index Material for Visible and Near Infrared Integrated Photonics | 10.1364/cleo_si.2024.sm2d.4 |
| 378 | CLEO | 8 | Lasers and sources | Transfer Printing of GaAs-based Amplifiers on a-Si:H Waveguides for Evanescently-Coupled Light Amplification in the Near-Infrared Band | 10.1364/cleo_si.2024.sm3g.4 |
| 379 | ACP | 8 | Passive components | On-Chip Dispersion Compensation in the 2-µm Waveband Based on Circulator-Free Silicon Nitride Chirped Bragg Grating | 10.1109/acp/ipoc63121.2024.10809671 |
| 380 | Silicon Photonics Conference | 8 | Passive components | OFDR characterization of silicon wavelength (de)multiplexer based on cascaded MZIs and apodized waveguide gratings | 10.1109/siphotonics60897.2024.10544142 |
| 381 | CLEO-PR | 8 | Passive components | Ultra-Wideband Edge Coupler Based on SubWavelength Grating Slot Waveguide (SWGS) | 10.1109/cleo-pr60912.2024.10676611 |
| 382 | CLEO | 8 | Passive components | Sixteen-channel 2.5 GHz-spaced wavelength (de)multiplexer on SOI for microwave photonic applications | 10.1364/cleo_at.2024.jth2a.66 |
| 383 | CLEO-PR | 8 | Passive components | An Integrated Large Dispersion Optical Delay Line Based on Cladding-modulated Chirped Grating | 10.1109/cleo-pr60912.2024.10676914 |
| 384 | CLEO-PR | 8 | Modulators | A Mach-Zehnder Modulator Based on Silicon Nitride Loaded Waveguide in Z-cut Thin Film Lithium Niobate | 10.1109/cleo-pr60912.2024.10676471 |
| 385 | OFC | 8 | Lasers and sources | High-Power O-band QD Booster Amplifier for Uncooled Operation | 10.1364/ofc.2024.th4b.5 |
| 386 | CLEO | 8 | Lasers and sources | High-Speed Directly Modulated Quantum Dot Lasers Utilizing Photon-Photon Resonance Effect | 10.1364/cleo_at.2024.jth2a.192 |
| 387 | ACP | 8 | Photodetectors | Research on InGaAsP/InGaAs High-Performance MUTC Photodiodes with Monolithic Integrated Microlens | 10.1109/acp/ipoc63121.2024.10809391 |
| 388 | CLEO | 8 | Lasers and sources | Semiconductor distributed-feedback (DFB) laser integrated with reflected mirror for light source in Si photonic | 10.1364/cleo_at.2024.jth2a.196 |
| 389 | OFC | 8 | Passive components | A High-Speed Compact Polarization Controller in Silicon Photonics | 10.1364/ofc.2024.m1j.8 |
| 390 | Silicon Photonics Conference | 8 | Photodetectors | Franz-Keldysh Effect in Lateral pin Photodetectors of Ge Strip on Si at C-, L- and U-Band Wavelengths | 10.1109/siphotonics60897.2024.10543324 |
| 391 | CLEO-PR | 8 | Lasers and sources | Low-Intensity Noise of Dual-State Quantum Dot Lasers With Optical Injection Locking | 10.1109/cleo-pr60912.2024.10676647 |
| 392 | IPC | 8 | Passive components | High-Q microring resonator on hybrid Si3N4/ScAlN platform | 10.1109/ipc60965.2024.10799800 |
| 393 | CLEO | 8 | Passive components | Demonstration of silicon on-chip spectrometer using a racetrack resonator and a Mach-Zehnder lattice filter | 10.1364/cleo_at.2024.jth2a.164 |
| 394 | CLEO | 8 | Lasers and sources | 10 GHz Low Divergence Angle Mode-Locked Lasers with Ultralow Timing Jitter through Injection-Locking Techniques | 10.1364/cleo_at.2024.jtu2a.31 |
| 395 | OFC | 8 | Transceivers and links | Integrated Non-sliced OAWM Engine Enabling 320 GHz Photonic-Electronic Analog-to-Digital Conversion | 10.1364/ofc.2024.w3b.4 |
| 396 | OFC | 8 | Platforms and materials | Low-loss and Thermal-stable Ta2O5 Photonic Platform with Low-temperature Process | 10.1364/ofc.2024.tu2b.5 |
| 397 | CLEO | 8 | Lasers and sources | Narrow-Ridge Red-Wavelength InP Quantum Dot Lasers Grown Heteroepitaxially Within Patterned Si-Based PIC | 10.1364/cleo_si.2024.sth3m.2 |
| 398 | CLEO | 8 | Lasers and sources | Phonic Integrated External Cavity Coil-Resonator Stabilized Laser with Hertz-Level-Fundamental and Sub-250-Hertz Integral Linewidth | 10.1364/cleo_si.2024.sth5c.7 |
| 399 | ACP | 8 | Circuits for optical links | Fully-Analog Automatic Bias Controller for Electro-Optic Modulator | 10.1109/acp/ipoc63121.2024.10810002 |
| 400 | CLEO | 8 | Lasers and sources | Automated Tuning of an Integrated InP Laser Comprising an 8-arm Intra-Cavity Filter | 10.1364/cleo_si.2024.sth4m.6 |
| 401 | CLEO | 8 | Passive components | Experimental demonstration of adiabatic polarization splitter rotator on a monolithic silicon photonics platform | 10.1364/cleo_at.2024.am2j.3 |
| 402 | CLEO | 8 | Modulators | High-speed, sub-volt silicon microring modulator driven by high-mobility transparent conducting oxide | 10.1364/cleo_si.2024.sw3r.7 |
| 403 | Silicon Photonics Conference | 8 | Passive components | High-performance integrated spectrometer with broad operation temperature range | 10.1109/siphotonics60897.2024.10543528 |
| 404 | ACP | 8 | Passive components | Swept-Wavelength Interferometry for Phase Error Measurement of Arrayed-Waveguide Grating on X-Cut TFLN | 10.1109/acp/ipoc63121.2024.10809569 |
| 405 | CLEO | 8 | Lasers and sources | Optical fiber communication system based on an ultrahigh-Q packaged fused silica microrod | 10.1364/cleo_si.2024.sth1q.4 |
| 406 | ACP | 8 | Modulators | Dual-Optical-Modes-Based Polarization-Insensitive Thin-Film Lithium Niobate Electro-Optic Modulator | 10.1109/acp/ipoc63121.2024.10809796 |
| 407 | ACP | 8 | Passive components | Broadband Thin-Film Lithium Niobate (TFLN) TE-Pass Waveguide Polarizer | 10.1109/acp/ipoc63121.2024.10810069 |
| 408 | Silicon Photonics Conference | 8 | Passive components | Self-Referencing Silicon Micro-Racetrack Resonator for on-Chip Optical Frequency Reference | 10.1109/siphotonics60897.2024.10543538 |
| 409 | OFC | 8 | Lasers and sources | Frequency Modulated Integrated 780 nm Brillouin Laser with 24 Hz Fundamental and 1.4 kHz Integral Linewidths and 22 kHz Modulation Bandwidth | 10.1364/ofc.2024.w3d.2 |
| 410 | CLEO-PR | 8 | Lasers and sources | Mode Control and Direct Modulation for a Deformed-Square-FP Coupled-Cavity Laser | 10.1109/cleo-pr60912.2024.10676612 |
| 411 | CLEO | 8 | Photodetectors | Evanescently Coupled Waveguide Uni-Travelling Carrier Photodiodes with Wide Bandwidth and High Responsivity | 10.1364/cleo_si.2024.sm1l.6 |
| 412 | CLEO | 8 | Lasers and sources | High efficiency Raman Lasing in integrated GaN microresonators | 10.1364/cleo_si.2024.sw3o.7 |
| 413 | IPC | 8 | Lasers and sources | Mechanical-Strain-Induced Wavelength and Birefringence Tuning in VCSELs | 10.1109/ipc60965.2024.10799651 |
| 414 | Silicon Photonics Conference | 8 | Passive components | AGF-based optimization for wideband flat directional coupling and microring resonating | 10.1109/siphotonics60897.2024.10543383 |
| 415 | CLEO | 8 | Lasers and sources | High-peak-power short-pulse operation of modulated PCSELs emitting structured light | 10.1364/cleo_si.2024.stu4c.7 |
| 416 | CLEO | 8 | Passive components | Experimental Demonstration of an On-Chip Coherent Beam Combiner Based on MMI | 10.1364/cleo_at.2024.jth2a.104 |
| 417 | Silicon Photonics Conference | 8 | Passive components | 2-μm-long VO2/Si device with multilevel-memory response | 10.1109/siphotonics60897.2024.10543830 |
| 418 | ACP | 8 | Lasers and sources | Enhanced Modulation Bandwidth in Tunneling-Injection Quantum Dot Laser | 10.1109/acp/ipoc63121.2024.10810063 |
| 419 | CLEO | 8 | Lasers and sources | Frequency-agile Hybrid Integrated Laser at Sub-micron Spectral Range for Coherent Sensing and Quantum Applications | 10.1364/cleo_at.2024.am3j.3 |
| 420 | ECOC | 8 | Transceivers and links | 2.4-THz Bandwidth Optical Coherent Receiver Based on a Photonic Crystal Microcomb | ecoc-toc:2024:p0766 |
| 421 | ACP | 8 | Modulators | Segmented Thin-Film Lithium Niobate Modulator for Photonic Digital-to-Analog Conversion and High-Level PAM Signal Generation | 10.1109/acp/ipoc63121.2024.10809428 |
| 422 | CLEO-PR | 8 | Passive components | Rapid Adiabatic Couplers Based on Lithium Niobate-on-Insulator Platform | 10.1109/cleo-pr60912.2024.10676755 |
| 423 | CLEO | 8 | Platforms and materials | Reconfigurable SiGe waveguide using Sb2S3 phase-change material in the mid-IR | 10.1364/cleo_si.2024.sm2o.5 |
| 424 | OFC | 8 | Lasers and sources | Low-Divergent 940-nm Photonic-Crystal Surface-Emitting Laser for Short-Reach Free-Space Data Link | 10.1364/ofc.2024.w2a.8 |
| 425 | CLEO | 8 | Passive components | Low Loss Asymmetric Bragg Grating Mode Couplers on Thin Film Lithium Niobate for Efficient Extraction of Reflected Light | 10.1364/cleo_at.2024.atu4m.5 |
| 426 | CLEO-PR | 8 | Passive components | Ultra-Low Power Stress-Optic Phase-Shifters in 400 nm Silicon Nitride Platform Using Thin Film Sputtered-PZT | 10.1109/cleo-pr60912.2024.10676878 |
| 427 | IPC | 8 | Lasers and sources | Polarization characteristics and carrier lifetime of DBR lasers grown on SOI with lateral QWs | 10.1109/ipc60965.2024.10799750 |
| 428 | IPC | 8 | Platforms and materials | Ultra-Low Loss Alumina and Silicon Nitride Waveguides in the Blue Through Multipass Lithography | 10.1109/ipc60965.2024.10799842 |
| 429 | CLEO | 8 | Platforms and materials | Wafer-Scale Fabrication of InGaP-on-Insulator for Nonlinear Quantum Photonics Applications | 10.1364/cleo_si.2024.stu4p.5 |
| 430 | CLEO | 8 | Modulators | Novel Electro-Optic Modulation via PT Symmetry Breaking on a Hybrid Silicon Oxynitride on Lithium Niobate Platform | 10.1364/cleo_si.2024.sw3r.3 |
| 431 | Advanced Photonics Congress | 8 | Lasers and sources | High fiber-to-fiber gain low noise figure erbium doped waveguide amplifiers in the manufacturable Al2O3 platform | 10.1364/bgpp.2024.jth4a.1 |
| 432 | OFC | 8 | Passive components | Cost-effective ROADM Using Wide-bandwidth Silicon Tunable Ring Filter for Drop Operation | 10.1364/ofc.2024.w1a.4 |
| 433 | IPC | 8 | Passive components | 19-Mode, 3D Printed, Microscale Photonic Lantern | 10.1109/ipc60965.2024.10799617 |
| 434 | CLEO-PR | 8 | Passive components | Reconfigurable Dispersion Engineering in Silicon Nitride Microring with Partial Gratings | 10.1109/cleo-pr60912.2024.10676792 |
| 435 | Advanced Photonics Congress | 8 | Platforms and materials | Room-Temperature Sputtered Silicon Nitride for Soliton Microcombs | 10.1364/bgpp.2024.jtu1a.20 |
| 436 | CLEO | 8 | Passive components | High-Q Microdisk Resonator on Aluminum Nitride Photonics Platform | 10.1364/cleo_at.2024.jth2a.28 |
| 437 | CLEO | 8 | Passive components | A Polarization-Insensitive a-Si Grating Coupler on the Lithium Niobate-on-Insulator Platform | 10.1364/cleo_at.2024.jth2a.33 |
| 438 | ECOC | 8 | Passive components | 600-krad/s Polarization Tracking Using a DC-Stable Integrated Polarization Controller Based on Thin Film Lithium Niobate | ecoc-toc:2024:p0735 |
| 439 | OFC | 8 | Circuits for optical links | Free-space optical receiver with real-time self-configuration using a fully integrated CMOS controller | 10.1364/ofc.2024.th1f.1 |
| 440 | CLEO | 8 | Platforms and materials | Low-Temperature Sputtered Ultralow-Loss Silicon Nitride for Integrated Photonics | 10.1364/cleo_si.2024.sm2i.2 |
| 441 | OFC | 8 | Platforms and materials | Low-temperature and hydrogen-free silicon dioxide cladding for next-generation integrated photonics | 10.1364/ofc.2024.th3h.5 |
| 442 | ACP | 8 | Passive components | Ultrahigh Purcell Factor in a Hybrid Plasmonic Crystal Nanobeam Cavity with an Atomically Smooth Single-Crystalline Gold Microflake | 10.1109/acp/ipoc63121.2024.10810041 |
| 443 | CLEO | 8 | Platforms and materials | Ge2Sb2Se4Te Phase Change Material Monolithic Platform for Integrated Photonics | 10.1364/cleo_si.2024.sm2o.3 |
| 444 | CLEO | 8 | Passive components | 10% Component Efficiency of Fully Integrated and Oxide Embedded Photonic Crystal Cavity | 10.1364/cleo_at.2024.jth2a.46 |
| 445 | ACP | 8 | Modulators | Highly Efficient Silicon Michelson Interferometer Modulator at 2 µm Waveband | 10.1109/acp/ipoc63121.2024.10810006 |
| 446 | IPC | 8 | Passive components | Broadband high coupling efficiency edge coupler with low polarization-dependence on the silicon-nitride platform | 10.1109/ipc60965.2024.10799587 |
| 447 | CLEO-PR | 8 | Lasers and sources | Racetrack Resonators Based III-V/Si Laser with Cu Metal Pad | 10.1109/cleo-pr60912.2024.10676845 |
| 448 | OFC | 8 | Passive components | A Partially Etched Silicon Spot-Size-Converter for O Band High NA Fibers | 10.1364/ofc.2024.m1j.3 |
| 449 | Silicon Photonics Conference | 8 | Modulators | High-Speed Low-Voltage MOSCAP-Driven Silicon Microring Modulator | 10.1109/siphotonics60897.2024.10544126 |
| 450 | Silicon Photonics Conference | 8 | Lasers and sources | Monolithically Integrated 940 nm VCSELs on Bulk Ge Substrates | 10.1109/siphotonics60897.2024.10543819 |
| 451 | CLEO-PR | 8 | Lasers and sources | GaN-based Photonic-Crystal Surface-Emitting Lasers Made from Edge-Emitting Laser Structure | 10.1109/cleo-pr60912.2024.10676536 |
| 452 | ECOC | 8 | Lasers and sources | Low-Noise Hybrid InP/Si3N4 Comb Laser Enabling Sub-Hz Linewidth Fully Integrated Microwave Photonic Generator | ecoc-toc:2024:p1142 |
| 453 | CLEO | 8 | Lasers and sources | High power >1.5W tunable laser based on integrated LMA power amplifier | 10.1364/cleo_si.2024.sm2i.3 |
| 454 | CLEO | 8 | Lasers and sources | Kilowatt-class high-peak-power pulsed operation of large-area photonic-crystal surface-emitting lasers | 10.1364/cleo_si.2024.stu4c.3 |
| 455 | OFC | 8 | Passive components | Ultra-Compact and Ultra-Broadband Mode (De)Multiplexer Utilizing an Asymmetrical Coupler with SWG and Cascaded Tapered Waveguide | 10.1364/ofc.2024.m3b.3 |
| 456 | ACP | 8 | Lasers and sources | Broadband Flat-Top Electro-Optic Frequency Comb Generation Based on Integrated Thin-Film Lithium Niobate Modulators | 10.1109/acp/ipoc63121.2024.10809930 |
| 457 | IPC | 8 | Passive components | High extinction tuneable filters at visible wavelengths | 10.1109/ipc60965.2024.10799889 |
| 458 | CLEO | 8 | Passive components | L- to U-Band Wavelength Conversion Based on Intermodal Four-Wave Mixing on-Chip | 10.1364/cleo_si.2024.sth1i.6 |
| 459 | CLEO | 8 | Passive components | Efficient Grating Coupling for Silicon Nitride Photonics | 10.1364/cleo_si.2024.sm1i.2 |
| 460 | CLEO | 8 | Lasers and sources | Active nonlinear mid-infrared photonics | 10.1364/cleo_si.2024.sm4n.5 |
| 461 | OFC | 8 | Modulators | An ultimate-high linear silicon modulator based on all-optical linearization method | 10.1364/ofc.2024.m2d.7 |
| 462 | CLEO | 8 | Lasers and sources | Multiwavelength Distributed Bragg Reflector Laser Platform for Quantum Applications | 10.1364/cleo_at.2024.jw2a.228 |
| 463 | ACP | 8 | Photodetectors | Waveguide Integrated Graphene Bolometer Based on Johnson Noise Read-Out | 10.1109/acp/ipoc63121.2024.10810061 |
| 464 | CLEO | 8 | Passive components | Ultra-high-Q Integrated Flame Hydrolysis Deposited Germano-silica Resonators on Silicon | 10.1364/cleo_si.2024.stu3q.5 |
| 465 | OFC | 8 | Modulators | Ultra-Efficient Interleaved Vertical-Junction Microdisk Modulator with Integrated Heater | 10.1364/ofc.2024.w2a.21 |
| 466 | CLEO | 8 | Modulators | Exploiting Ferroionic 2D Materials for Enhanced Electro-Optic Functionality in Silicon Photonics | 10.1364/cleo_at.2024.jth2a.5 |
| 467 | CLEO | 8 | Photodetectors | Fractal superconducting nanowire single-photon detector coupled with multi-mode optical fiber | 10.1364/cleo_at.2024.jw2a.95 |
| 468 | OFC | 8 | Lasers and sources | Hybrid integrated multi-lane erbium-doped Si3N4 waveguide amplifiers | 10.1364/ofc.2024.m4a.5 |
| 469 | CLEO | 8 | Lasers and sources | High-speed 940 nm Ge-VCSEL with an Over 15 GHz Modulation Bandwidth at 85 °C | 10.1364/cleo_at.2024.jtu2a.27 |
| 470 | CLEO-PR | 8 | Passive components | High-Bandwidth, Low-Insertion-Loss Nonreciprocal Transmission Based on a Chiral Silicon Microring | 10.1109/cleo-pr60912.2024.10676500 |
| 471 | CLEO | 8 | Passive components | Ultra-High Efficiency Fully-Etched Grating Coupler for Transverse Magnetic Mode with Al Mirror | 10.1364/cleo_at.2024.jth2a.211 |
| 472 | OFC | 8 | Passive components | Monolithically integrated magneto-optical isolators, circulators and phase shifters on SiN photonics | 10.1364/ofc.2024.tu2b.6 |
| 473 | ACP | 8 | Passive components | Integrated Self-Interference Micro-Disk Resonator Reconstructive Spectrometer | 10.1109/acp/ipoc63121.2024.10810105 |
| 474 | IPC | 8 | Lasers and sources | Ultrafast Pockels-tunable hybrid integrated E-DBR laser | 10.1109/ipc60965.2024.10799656 |
| 475 | CLEO | 8 | Passive components | Bandwidth Enhancement of Silicon Thermo-Optic Phase Shifter with Electronic-Photonic Co-Design | 10.1364/cleo_at.2024.jth2a.103 |
| 476 | Silicon Photonics Conference | 8 | Circuits for optical links | Light Monitoring in Standard Silicon Photonics with a Monolithic Transimpedance Amplifier | 10.1109/siphotonics60897.2024.10544234 |
| 477 | CLEO-PR | 8 | Lasers and sources | Heterogeneous III-V-On-Silicon-Nitride Mode-Locked Laser With Intra-Cavity Filter | 10.1109/cleo-pr60912.2024.10676527 |
| 478 | OFC | 7 | Packaging | Optical Fiber Bendable at 3-mm Diameter for Optical Transceivers and Silicon Photonic Packaging | 10.1364/ofc.2024.th2a.1 |
| 479 | ECTC | 7 | Packaging | Fan-Out Embedded Bridge Structure for CoPackaged Optics Characterization and Evaluation | 10.1109/ectc51529.2024.00201 |
| 480 | ECTC | 7 | Packaging | Interfacing silicon photonics for CPO | 10.1109/ectc51529.2024.00187 |
| 481 | ECTC | 7 | Packaging | A Compact Wafer-Level Heterogeneously Integrated Scalable Optical Transceiver for Data Centers | 10.1109/ectc51529.2024.00228 |
| 482 | ECTC | 7 | Packaging | Fiber array attach for co-packaged optics: high volume production process control and performance | 10.1109/ectc51529.2024.00185 |
| 483 | CLEO | 7 | Circuits for optical links | A Programmable Pulse Predistortion Technique for an 8×25Gb/s NRZ Microring Modulator Transmitter | 10.1364/cleo_at.2024.jth2a.213 |
| 484 | CLEO-PR | 7 | Circuits for optical links | Experimental Investigation on Opto-Electronic Adaptive Equalizer with Parallel Scalability | 10.1109/cleo-pr60912.2024.10676766 |
| 485 | Silicon Photonics Conference | 7 | Circuits for optical links | Zero-Change Zero-Cost Electronics in Silicon Photonics for Real-Time Control of Programmable Interferometric Meshes | 10.1109/siphotonics60897.2024.10543736 |
| 486 | CLEO | 7 | Circuits for optical links | CMOS analog electronics for on-chip monitoring and control of Silicon Photonics circuits | 10.1364/cleo_si.2024.sf1m.4 |
| 487 | OFC | 7 | Packaging | Co-packaged micro reference cavity with photonic integrated circuits | 10.1364/ofc.2024.m4b.6 |
| 488 | CLEO | 6 | Packaging | Thermal Shock Resistant Optical Packaging of Thin Film Lithium Niobate Devices for Cryogenic Operation | 10.1364/cleo_at.2024.jth2a.115 |
| 489 | CLEO | 6 | Packaging | Power Handling in 3D Polymer Fiber-to-Chip Couplers at Visible Wavelengths | 10.1364/cleo_at.2024.jth2a.95 |
| 490 | IPC | 6 | Packaging | Die-Transfer Bonded Superluminescent diode (SLD) integrated Si waveguide for interferometric fiber optical gyro | 10.1109/ipc60965.2024.10799810 |
| 491 | CLEO | 6 | Packaging | Hybrid Integration of Semiconductor Lasers: Impact of Matching Laser AR Coatings to Photonic Wire Bonds | 10.1364/cleo_at.2024.ath1j.7 |
| 492 | IPC | 6 | Packaging | Laser to PIC Coupling using Hybrid Photonic Packaging | 10.1109/ipc60965.2024.10799856 |
| 493 | CLEO | 6 | Packaging | Pluggable Single-Mode Chip-Chip Connections Using Facet-Attached Microlenses and Passive Mechanical Joints | 10.1364/cleo_si.2024.sm1d.5 |
| 494 | ECTC | 6 | Packaging | Microprinting process development enabling cost effective, high density and flexible electro-optical integration | 10.1109/ectc51529.2024.00298 |
| 495 | CLEO-PR | 6 | Packaging | Development of 808 nm Laser-Assisted-Bonding (LAB) for Photonic System-in-Package Integration | 10.1109/cleo-pr60912.2024.10676851 |
| 496 | IPC | 6 | Packaging | Towards an Enhanced Metrology Analysis Procedure for Assessing Position Accuracy of Edge-Emitting Lasers to Photonic Integrated Circuits | 10.1109/ipc60965.2024.10799691 |
| 497 | IPC | 6 | Packaging | Enabling Volume-Compatible Photonic Medical Devices Through Hybrid Integration Assembly | 10.1109/ipc60965.2024.10799614 |
| 498 | OFC | 7 | Packaging | Self-Written Waveguide Approach for Optical Interconnects in Multi-Core Fiber Systems | 10.1364/ofc.2024.w4j.7 |
| 499 | OFC | 7 | Packaging | Fast, Reliable and Portable Low-loss Antiresonant Hollow-core Fiber Fusion Splicing | 10.1364/ofc.2024.m3j.3 |
| 500 | ECTC | 7 | Packaging | Characterization of 224 Gbps/lambda Interconnects in Co-Packaged Optics for Hyperscale Data Centers and AI/ML Clusters | 10.1109/ectc51529.2024.00316 |

## Industry and invited talks for the talk-ingest route (not in the selection)

| Conference | Score | Title | Id |
|---|---|---|---|
| Advanced Photonics Congress | 0 | From Analog Coherent Optics to Linear Drive Pluggable Optics: Lessons Learnt | 10.1364/sppcom.2024.spth1h.3 |
| CLEO | 0 | 300-mm monolithic CMOS silicon photonics foundry technology [Invited] | 10.1364/cleo_at.2024.atu3h.1 |
| CLEO | 3 | Breaking the Beachfront Limitations with Silicon Photonics | 10.1364/cleo_at.2024.atu4h.3 |
| OFC | 0 | Optical Interconnects: Path to High Volume Manufacturing | 10.1364/ofc.2024.m4a.2 |
| OFC | 0 | High-Density Optical I/O for ML/AI Applications | 10.1364/ofc.2024.w3h.2 |
