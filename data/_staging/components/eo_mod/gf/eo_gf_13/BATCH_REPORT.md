# eo_gf_13 batch report (2026-12-02)

Papers: guo2026, kotz2026, ohata2026, qiu2026, schwarzenberger2026, starnault2026, wang2025, wu2025, yue2025, zheng2026. Every text.md read in full; figure renders checked where values were read off a plot or a conflict needed a look.

## Check

`scripts/eo_gf_check.py data/_staging/components/eo_mod/gf/eo_gf_13/patch.yaml --papers <the 10 papers>`: run 1 = 291 changes, run 2 = 0 changes, errors 0 (the 'all papers: 13' count is rows with no performance metric in other batches). Baseline before the patch: 2 errors in this batch (cmp_guo2026_mod_b, cmp_qiu2026_mod_a with no performance metric), both resolved.

## Counts

| paper | components changed | metrics changed | metrics added | components added | deleted |
|---|---|---|---|---|---|
| guo2026 | 0 | 11 | 11 | 0 | 1 component (mod_b) |
| kotz2026 | 0 | 5 | 3 | 0 | 0 |
| ohata2026 | 0 | 0 | 0 | 0 | 0 |
| qiu2026 | 1 | 0 | 16 | 2 (tps, ec) | 0 |
| schwarzenberger2026 | 0 | 6 | 15 | 0 | 0 |
| starnault2026 | 0 | 9 | 8 | 0 | 0 |
| wang2025 | 0 | 3 | 9 | 0 | 0 |
| wu2025 | 1 | 1 | 2 | 0 | 0 |
| yue2025 | 4 (+4 attributes) | 36 | 9 | 0 | 0 |
| zheng2026 | 6 | 17 | 0 | 0 | 0 |
| total | 12 | 88 | 73 | 2 | 1 |

Pending values resolved: 14 / 14 (guo2026 4: z0 49 ohm, n_rf 2.48, optical group index 2.45 (simulated, p.6 Fig. 3(b)-(c)), slab 100 nm (p.13); qiu2026 8: all mod_a values from the OFC text p.1-3; schwarzenberger2026 2: VpiL 0.067 V cm and propagation loss 32 dB/cm, both derived).

Basis conflicts: guo2026 mod_a-m5 kept measured (Fig. 4 measured trace); yue2025 mod_a-m2 set to measured (efficiency from measured phase vs DC voltage, p.15).

Fab set: yue2025 org_amf (4 rows, p.11 and p.16); zheng2026 org_imec;org_ghent_university (6 rows; p.11 acknowledgment: imec-Leuven teams provided the Si / SiN circuits; p.6: all back-end processing in the imec-Gent University pilot line TRANSVERSE, D448). Fab left empty (no named org or ambiguous): guo2026 (SCNU / ZJU authors, place of processing not stated), kotz2026, qiu2026 ('commercial silicon photonics fab'), schwarzenberger2026 (unnamed commercial foundry), starnault2026, wang2025, wu2025 (process_name names the CUMEC PDK for the Si side only).

## Main changes by paper

- guo2026: wavelength 532 nm stated on mod_a rows; IL m4 scope unspecified -> de_embedded (GC loss excluded; 12 - 2 x 4.5 = 3.0 dB vs printed 2.7 dB noted); added simulated z0 49 ohm, n_rf 2.48, group index 2.45, bw3db > 120 GHz, VpiL 0.77 V cm; electrode gap 3.5 um design; data 100 Gb/s OOK (3 m), 64 Gb/s OOK (9 m), 56 GBd PAM-4; power handling > 18 dBm (fiber). cmp_guo2026_mod_b deleted: it held only SSR > 15 dB and an 11-line comb (registry gaps).
- kotz2026: Vpi 0.78-0.79 V range over the two I/Q child MZMs; 144 GBd 64QAM; core thickness 220 nm, slot width 160 nm (figure design values); 16QAM 85 km condition (NGMI 0.857, 25% SD-FEC).
- ohata2026: nothing entered. Invited review; 106 GHz / 340-450 Gb/s are cited to ref 8 and 110 GHz to ref 10 (D259 / D408).
- qiu2026: process_name '200 mm BTO-on-SiPh platform, commercial silicon photonics fab'; Vpi 6 V, bw3db 55 GHz, bw6db 105 GHz, IL 3 dB (author_estimate, de_embedded), fiber-to-fiber 12.5-14 dB (n = 4), ER > 35 dB, 225 GBd PAM4 / 448 Gb/s, net 422 / 506 / 540 Gb/s, 112 GBd BER < 1e-6, 225 GBd at 85 degC, length 1750 um derived; side rows thermal phase shifter (P_pi 13 mW) and SiN edge coupler (1.25 dB per coupler, author_estimate).
- schwarzenberger2026: VpiL 0.067 V cm derived; propagation loss 32 dB/cm derived; IL 0.9 dB per_component; slot 160 nm and core 205 nm TEM measured; RF loss 172 dB/cm at 110 GHz derived (5.5 dB / 0.032 cm); symbol 180 GBd PAM6, 176 GBd PAM8, 176 GBd PAM4; data 408 / 465 / 352 Gb/s; NDR 356.5 / 375.9 / 410 Gb/s derived.
- starnault2026: 1310 nm stated on data rows; mod_a 448 Gb/s, net 421 / 410 / 425 Gb/s, OMA 7.1 dBm; mod_b net 800 Gb/s, net 1200 Gb/s 32QAM, 150 GBd 32QAM.
- wang2025: VpiL 2.41 V cm sim; EO roll-off < 1 dB at 100 GHz sim; z0 50 ohm design, 47-60 ohm figure range; 100 Gb/s OOK, 56 GBd PAM-4, 80 Gb/s OOK (KP4); dynamic ER 7.8-8.1 dB (n = 5); power handling > 35 dBm (fiber).
- wu2025: process_name 'CUMEC 8-inch 130 nm Si/SiN photonics PDK (Si side); TFLN BEOL die-to-wafer bonding'; 100 GBd PAM4 (HD-FEC); link EOE bw3db about 60 GHz.
- yue2025: fab org_amf; geometry rows (film, slab, width, gap, signal width, buffer oxide) measured -> design_target; Vpi 54 V -> derived (4.86 V cm / 0.09 cm); C-band stated on eye rows; FSR 9.6 / 9.3 nm; dynamic ER 2.94 / 2.77 / 2.54 / 2.26 / 2.08 dB at 100-140 GBd (mod_a), 2.36 / 2.14 dB (mod_b); substrate attribute basis -> design_target.
- zheng2026: fab and process_name on 6 rows; length notes design_target (7 mm design); electrode gap / thickness measured -> design_target (p.9-10 design and deposited values); al500 bw3db '< 30' -> 20-30 GHz range (n = 4, p.10, Fig. 4(g)); pre-metallisation ER > 30 dB statistic mean -> single at 1310 nm stated (representative device, p.7-8 Fig. 3(b)); IL excludes GCs / Si routing (reference waveguide). Fig. 4(f) box medians checked: 4 um about 3.95 V (text about 4 V), 5 um about 5.55 V, 6 um about 7.05 V.

## Registry gaps (values not entered)

- Side-mode suppression ratio and comb line count: guo2026 p.10-11 (SSR > 15 dB, 11 lines).
- Achievable information rate: kotz2026 (712 / 743 Gb/s), schwarzenberger2026.
- Constellation signal-to-noise ratio (CSNR): kotz2026 Fig. 1(d) (17.2 dB at 144 GBd, 85 km).
- Termination resistance: wu2025 (about 43 ohm), yue2025 (50 ohm).
- RF loss coefficient alpha0: wang2025 (0.194 dB/cm/GHz^0.5).
- Electrical-electrical S21 roll-off: wang2025 (5.7 dB at 67 GHz); S11 level: schwarzenberger2026.
- Optical signal-to-noise ratio (OSNR) penalty and received optical power penalty: starnault2026 (OSNR penalty 0.34 / 0.6 dB single-ended vs push-pull; ROP penalty table).
- Transfer-printing placement accuracy and print yield: zheng2026.
- Field-interaction factor Gamma_real about 0.185 (Gamma_ideal 0.154): schwarzenberger2026 Sec. II.

## Missing orgs

- imec-Gent University pilot line TRANSVERSE (zheng2026 p.6): no facility org in the registry; fab entered as org_imec;org_ghent_university. Recommendation: add a facility org (parent org_imec / org_ghent_university) and set facility_org_ids on the 6 zheng2026 rows.

## Coordinator questions

1. guo2026 mod_b deleted (only SSR > 15 dB and an 11-line comb). Recommendation: restore it if SSR / comb-line parameters are added to the registry.
2. On-chip IL with couplers subtracted (guo2026 m4 de_embedded; schwarzenberger2026 m4 kept device_total with GCs excluded via reference structure). Recommendation: keep as entered; a sweep rule for 'reference-structure normalized' vs de_embedded would make these consistent.
3. schwarzenberger2026 r_eff (m6) left derived although it rests on a simulated overlap Gamma. Recommendation: keep derived, note the simulated input (already noted).
4. qiu2026 process_name wording '200 mm BTO-on-SiPh platform, commercial silicon photonics fab'. Recommendation: keep; no foundry is named.
5. wu2025 fab empty though the Si side uses the CUMEC PDK. Recommendation: keep empty for the heterogeneous TFLN modulator (bonding place not stated); set org_cumec only if the coordinator treats the PDK foundry as fab.
6. schwarzenberger2026 PAM6 symbol rate: 180 GBd (Sec. I, Fig. 5 caption, Summary) vs 184 GBd / 476 Gbit/s (Sec. IV p.9). Recommendation: keep 180 with the conflict in notes.
7. kotz2026 Vpi changed from a single value to the 0.78-0.79 V range over the two child MZMs. Recommendation: keep.
8. yue2025 Vpi 54 V entered as derived from VpiL / length. Recommendation: keep.
9. zheng2026 fab org_imec;org_ghent_university from the acknowledgment (D448). Recommendation: keep; add the TRANSVERSE facility org (see Missing orgs).
