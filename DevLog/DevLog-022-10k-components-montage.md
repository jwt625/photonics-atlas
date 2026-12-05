# DevLog-022: 10k components montage video

| | |
|---|---|
| Date | 2026-12-04 |
| Status | Audio analysed, loop cut for review; waiting for owner answers before figure survey and render |
| Scope | 1:1 montage cut to "The Son of Flynn" (TRON: Legacy OST): one component class per musical interval, 12 device crops flashed per interval on the beat, slow zoom per class, source credit as small subtitle; CC-BY figures only |
| Related | DevLog-018 (previous video in this repo), `references/README.md` (figure cache, license fields) |
| Decisions | D1140-D1159 reserved for this DevLog |

## Request (2026-12-04, Wentao)

1. Find the perfect loop of the soundtrack, from the start to about 1:23 where it almost repeats before the fade out.
2. Report the number of beats and intervals; he counted 12 beats per interval; count intervals in the repeated version.
3. One interval = one component class; 12 beats flash 12 examples, cropped from paper figures. Open access / CC-BY only,
   source in small subtitle text at the bottom. 1:1 aspect ratio, slow zoom in per class.
4. Survey papers and crop figures of e.g. the top-performing samples of each class.
5. (mid-turn) Cut the looping version of the audio for review.

## Audio analysis (scripts in session scratchpad, librosa 0.11 via `uv run --no-project`)

| Quantity | Value | How measured |
|---|---|---|
| Source | 95.23 s, mp3 48 kHz stereo; fade from about 81 s, -49 dB RMS by 93 s | ffprobe, RMS per 3 s |
| Tempo | 106.00 BPM (16th = 0.141509 s), identical fit on 1-40 s and 40-81 s | comb fit of onset strength, 16th grid phase 0.034 s |
| Interval (chord change) | 32 sixteenths = 2 bars of 4/4 = 4.5283 s | bass-chroma novelty: 11 changes 23.36-77.82 s, spacings 4.47-4.61 s; all land on grid index 5 + 32k |
| 12 beats per interval | consistent with a 3+3+2 grouping per half bar (sixteenth offsets 0,3,6,8,11,14,16,19,22,24,27,30); uniform 12 would be 0.377 s, off the 16th grid | arpeggio pitch per 16th (intro F3/A3 restarts at offsets 0, 6, 16, 22); not confirmed by ear |
| Loop | 0.7415 s to 82.2510 s = 576 sixteenths = 18 intervals = 81.509 s | first onset 0.728 s; bass progression G F Eb .. C# D returns to G at 82.25 s |
| Seam | no sample discontinuity (20 ms equal-power blend from the original continuation into the loop head); level drops 6.4 dB at the seam (quiet intro vs. full end), inherent | RMS 2 s either side |

Bass root per interval: G, F, Eb, (B/G), G, F, Eb, C, Bb/Ab, D, D, F#, Bb, E, Eb, D, C#, D.

Review files (tmp/, not committed): `SonOfFlynn_loop1x.mp3` (one loop, head pre-blended so a player loops it cleanly),
`SonOfFlynn_loop2x.mp3` (two passes, hear the seam at 81.51 s), `SonOfFlynn_loop2x_clicks.mp3` (two passes + 12 clicks
per interval on the 3+3+2 grid, high click on each interval start).

## Figure pool (2026-12-04 counts)

- 10,110 components, 21 class families, 109 subclasses.
- Cached papers whose fetched-version license is CC-BY / CC-BY-SA (no NC, no ND) with extracted figures: 303 in
  `references/` (lit corpus) plus 65 CC-BY-4.0 papers in `references/eo` (modulators). 1,699 lit refs have an empty
  license field (resolvable from OpenAlex). arXiv non-exclusive, Optica OA licence and NC/ND are excluded.
- Distinct CC-BY papers per family: fiber_chip_coupler 113, waveguide_platform 104, resonator 97, laser 71, modulator 65,
  phase_shifter 43, wdm 37, splitter 36, amplifier 31, switch_fabric 28, frequency_converter 24, chip_chip_coupler 22,
  reflector 19, photodetector 19, crossing 16, mode_converter 15, free_space_emitter 15, micro_optics 12,
  fiber_interface 9, polarization 8, nonreciprocal 6.

## Owner answers (2026-12-04)

1. One pass of the loop.
2. "put the flash at the exact beat time, i.e., 12 flashes in every ~2s, and they should be near evenly spaced, not
   your click time" (the 3+3+2 clicks were wrong).
3. OE / Optica and arXiv are fine, as well as CC-BY; private use, shared with close academic friends who can reach the
   journals from the subtitle.
4. Device images only (microscope, SEM, etc.).
5. No license text; no opening or end screen for now.
6. 1080x1080, 30 fps, H.264 + AAC, `cache/showcase_video/`: OK.

## Beat grid: open (2026-12-04)

Per bar the arpeggio is five triad groups at sixteenth offsets 0, 3, 6, 9, 12 (3+3+3+3+4; e.g. bar 0: G4 Bb4 D5 | G5
Bb5 D6 | G4 Bb4 D6 | G5 Bb5 D5 | G4 Bb4 D4 D5), plus a low note at 14 in some bars; onset energy shows no phase
preference on the 3-sixteenth grid. Every sixteenth carries a note. librosa's tracker locks to steady 3-sixteenth
beats (191/191 gaps = 3 sixteenths, 0.4245 s) and finds exactly 192 per loop. No energy at 0.377 s or 0.189 s
periods. Candidate grids, click files in tmp/:

| File | Grid | Interval | Intervals per loop |
|---|---|---|---|
| `SonOfFlynn_clicks_A_18x4.53s.mp3` | bar offsets 0,3,6,9,12,14 (gaps 3,3,3,3,2,2) | 4.528 s, chord change | 18 |
| `SonOfFlynn_clicks_B_16x5.09s.mp3` | every 3 sixteenths, 0.4245 s, perfectly even | 5.094 s, drifts against chords | 16 |
| `SonOfFlynn_clicks_C_48x1.70s.mp3` | every sixteenth, 0.1415 s | 1.698 s (the only "~2 s") | 48 |

The figure survey runs for 18 classes meanwhile (covers A; B drops two; C would need subclasses).

## Decisions

| ID | Decision | Source |
|---|---|---|
| D1140 | Beat grid option C: one flash per sixteenth (0.14151 s at 106.00 BPM), interval = 12 sixteenths = 1.698 s, 48 intervals in the one-pass loop (576 sixteenths) | owner 2026-12-04 |
| D1141 | Option C click file remade: the first one had 12 clicks per accent (verified: 576 clicks, 48 accents 1.698 s apart) but the low clicks (0.25 amplitude) were masked under the music, so the owner heard the music's own 8-sixteenth accent. New file: low click 1500 Hz 0.55, accent 3200 Hz 1.0, music at 0.45; accent about 7 dB above the low clicks | owner report + coordinator |
| D1142 | 48 component types, one per interval, type name shown on screen; list `TYPES48` in `scripts/montage10k_pool.py` (subclasses; thin siblings merged; family entries catch the rest of a family, e.g. "Laser diodes" = laser subclasses not listed separately); pool `--types48` -> `pool48/` | owner 2026-12-04 + coordinator |
| D1144 | (owner 2026-12-04: "It should be a bit more than 2 s per component. I counted it wrong, do 16") 16 flashes per type, one per sixteenth; one type per bar = 16 sixteenths = 2.264 s; 36 types per loop; type starts on every bar downbeat (t = 2.2642 k s from the loop start). Supersedes the 12-per-interval grid of D1140; click file `tmp/SonOfFlynn_clicks_36x2.26s.mp3` (verified 36 accents, 16 sixteenths apart); the 48-sixteenth C file removed | owner |
| D1145 | 36 types (`TYPES36_SPEC` in `scripts/montage10k_pool.py`, merges of the 48): pool `--types36` -> `pool36/`, 21-332 candidate papers per type; pool48 removed. Needs 16 crops per type + 1 spare = 612 | coordinator |
| D1146 | (owner 2026-12-04) Every component type gets exactly 16 picks plus at most 2 spares. Wave-1 agents are capped at 14 per family class (12 + 2) and told to ignore the per-type numbers here; the waveguide + crossing lane was stopped after it went to 20 crossing crops (it read D1144 here and raised its own target). Crossing trimmed in rank order to n 1-16 picks + n 17-18 spares; n 19-20 removed. Wave 2 fills every one of the 36 types to exactly 16 + up to 2 spares. (owner "why is it 14???") The 7 running wave-1 lanes were then switched to exactly 16 + at most 2 spares per class; the finished wdm / mode_pol lane stays at 14, its crops are split across several types | owner |
| D1147 | (owner 2026-12-04: "spin up 9 more agents") Wave 2 started early, 9 lanes in parallel with wave 1 (18 concurrent; owner request overrides the 10-agent default for this run). Lanes own the 28 types that split a wave-1 family: picks/t_<type>.jsonl, crops/t_<type>/; per type, wave-1 picks showing that type + wave-2 picks = exactly 16, plus at most 2 wave-2 spares; no paper reused within a type. One-to-one types (crossing, chip coupler, reflector, switch, amplifier, frequency converter, emitter, isolator) come from wave 1 at 16 + 2. Coordinator assigns wave-1 picks to types and trims any race overshoot at merge | owner + coordinator |
| D1148 | (owner 2026-12-04 22:34-22:42) Wave-1 extension of multi-type families stopped (redundant with wave 2); all lanes write each crop on acceptance (some had batched, nothing on disk for 10-20 min). Waveguide lane died on API timeouts (2 x 10 min no response), no output. 7 wave-1 lanes with no writes since 22:13-22:29 stopped (owner: "restart the stuck agents now"); state at stop: chip_coupler 16+1 and emitter 16+0 complete; isolator 12+2, amplifier 12+2, freq_converter 12+2, switch 14+0, reflector lines 1-31 nothing written. Restarted as 5 narrow lanes (finish one type each to 16 + at most 2; reflector top half 8 + at most 1). Killed lanes' files are unreviewed: check at the contact-sheet stage | owner + coordinator |
| D1149 | (owner "go", 22:50) Slow lanes split: lasers lane keeps t_dfb only, waveguide lane keeps t_wg_straight only; 5 new single-type lanes: t_tunable, t_het_laser, t_laser_diode (laser credit precedence DFB > tunable/SIL > heterogeneous > other diodes), t_wg_bend, t_wg_transition | owner |
| D1150 | Crop-tool native estimate was overstated (clip size x raster density even where the clip extends past the raster). Fixed 22:55: union of all raster parts inside the clip (PDFs often store one figure as strips) x highest raster density. Audit (`scratchpad/montage/native_audit.py`) found 23 picks below 400 px; all running lanes told to recheck and not to credit them; finished crossing / emitter types get a fixer lane | coordinator |
| D1151 | (owner 23:00: "Build the montage with existing crops ... Leave black for the pending crops") Renderer `scripts/montage10k_render.py`: 1080x1080, 30 fps, 2445 frames = 576 sixteenths of the loop (81.5 s), one flash per sixteenth, type = bar; image box 1008 x 900 under a 96 px label band and above an 84 px credit band; zoom 1.00 -> 1.12 linear per bar, reset at each type; type name top-left, credit "<Surname> et al., <Venue> <Year>" bottom centre (Helvetica Neue, white, black stroke, auto-shrunk to fit); missing slots black. Wave-1 family picks assigned to types by keyword rules on "what" (preview only; lanes' own credits may differ). Assembly written to <out>.assembly.json. Full render 26 s. Preview v0: `cache/showcase_video/montage10k_preview.mp4`, 384 / 576 slots | owner + coordinator |
| D1152 | (owner 23:05: "prioritize high res and 1:1, and lower res is fine, just scale/stretch them up. Keep asp rto and fill with black if needed") The 400 px floor and the 1:2-2:1 aspect limit become preferences, not rejections: among valid device images prefer higher native resolution and nearer 1:1; lower-res images are upscaled by the renderer (aspect kept, black fill, as it already does). Existing low-res picks are replaced only when a clearly better candidate is at hand. Shortfall types (t_pol 13, isolator 14) are filled to 16 with the best remaining candidates | owner |
| D1153 | (owner 23:15: "Remake with new crops, and update the component type text to top middle, and same smaller font as used for the paper info at the bottom") Type label moved to top centre at the credit size (28 px); renderer now writes to `<out>.part.mp4` and renames on success, and a crop that vanishes mid-render (lanes renumbering) shows black instead of aborting | owner |
| D1154 | (owner 23:17: "stop rerendering next update, i did not ask you to keep updating it") Previews are rendered only on request; lane results are recorded (credits.json, counts) without a render | owner |
| D1155 | (owner 23:20: "kill and restart the agents thats been stall") Six multi-type lanes with no transcript activity for 5-13 min were stopped; their partial t_ files were kept. Seven single-type lanes (comb, ring_filter, mmi, mzm, ge_pd, awg, other_pd) restarted from one shared brief (`scratchpad/montage/lane_brief_r2.md`): sole owner of picks/t_<type>.jsonl, count check through `assemble()` after every add, stop at exactly 16 + at most 2 spares. All seven reached 16 in 4-8 min each. Preview v2 (23:40): 576 / 576 | owner + coordinator |
| D1156 | Coordinator fixes after preview v2 (owner 23:42: "fix the issues"): (a) other_pd drops song2021 (InGaAs PIN) and zhou2020 (GeSn/Ge MQW), both not avalanche / graphene / superconducting; spares akhlaghi2015 and brisson2023 (both SNSPD) promoted; dropped crops kept in `lane_coord_fix/dropped_crops/`. (b) mmi n7 ortegamonux2013 (native ~124x143) made spare, spare n13 hu2026a (~734x238) promoted. (c) iii_v_pd n8 gassenq2012 bbox set to the raster edge; the SEM data bar is cut in the source raster itself. (d) dc: wave-1 splitter n13 shang2015 is a star coupler; renderer `EXCLUDE` removes it, next wave-1 splitter pick chen2022a fills the slot. (e) Credits: surname overrides for paper-id fallbacks checked against text.md (Del'Haye, Sherwood-Droz, Van Acoleyen); trailing journal volumes and duplicate years stripped; venue spellings unified (IEEE Photonics Journal, Light: Science & Applications, Laser & Photonics Reviews, arXiv); qi2024 = CLEO 2024 and keyvaninia2012 = IEEE Group IV Photonics 2012, both from their DOIs. Backups of edited pick files in `lane_coord_fix/` | owner + coordinator |
| D1157 | Contact sheets `scripts/montage10k_sheet.py` -> `montage10k/sheets/NN_<type>.png` (4x4, video order, same `assemble()` as the renderer). Fresh-context audit: 3 read-only agents x 12 types, brief `scratchpad/montage/audit_brief.md` (type fit, device image, clean crop, legibility, duplicates, credit spelling/year) | coordinator |
| D1158 | Fresh-context audit (3 agents x 12 types) + coordinator cross-type check, applied without a render. Credits: `surname()` keeps particles (van, De, Del, ...) and capitalizes per hyphen segment; overrides for compound surnames and a wrong first_author (Miarabbas Kiani, Sfar Zaoui, Vosoughi Lahijani, Shah Hosseini, Pita Ruiz, Al Sayem, Osornio-Martinez for garciablanco2025), "PsiQuantum team" byline for alexander2024; `YEAR_FIX` for 20 picks carrying the arXiv / received year (eo pool year = arXiv v1 year); sun2026a = Light: Science & Applications 2026 (DOI), iadanza2024 = IEDM. Picks: misfits or unclear images demoted with an `audit_drop` reason (edge-coupler photonic lantern, III-V PD beam-steering chip, comb SEM under overlays, 3 echelle / concave gratings under AWG, InP EO phase shifter under other_ps, PhC slot with the crystal only in insets, DFB 4.6:1 strip, wg_transition 4-panel TEM strip); re-crops (grating ding2014, chip_coupler theurer2020, comb shu2022, amplifier vazquezcordova2014, emitter hutchison2016, phase_mod lotkov2024). 17 identical panels shown under two types: each kept in the better-fitting type, the other slot filled from a spare or a new pick (3 single-pick lanes: wg_transition +2 huang2026 / eo:wu2025, chip_coupler +1 blaicher2020, amplifier +1 bonneville2024). credits.json: dfb drops laser 10, het_laser drops laser 2. Pre-fix picks backup: session scratchpad `picks_before_audit_fix/` | coordinator |
| D1143 | Wave 1 (18 family classes, 14 picks each) is kept and its picks are mapped onto the 48 types; wave 2 fills each type to 12 + 1 spare | coordinator |

## Figure survey method

- Pool: `scripts/montage10k_pool.py` -> `cache/showcase_video/montage10k/pool/<cls>.jsonl`: fabricated components,
  registry access open_access or arxiv, cached PDF, a page whose caption (from text.md) mentions a device image;
  papers ranked by the class headline metric (waveguide loss, coupler IL, ring Q0, modulator 3 dB bandwidth, ...).
- Crops: `scripts/montage10k_crop.py` renders the bbox from source.pdf (long side 1800 px, up to 1200 dpi), trims white,
  optional snap to the raster frame, reports native raster resolution. Floor: native short side >= 400 px.
- Lanes: 9 subagents x 2 classes, 12 picks + 2 spares per class, each crop viewed before acceptance.

## TODO

- [x] Beat / interval analysis, loop points
- [x] Loop audio for review
- [x] Owner answers recorded
- [x] Type list and order: 36 types (D1145)
- [x] Figure survey: 36 x 16 slots filled (D1155)
- [x] Contact sheet per type (D1157)
- [x] Renderer: 1:1, sixteenth-note flashes, slow zoom per type, label top centre, credit bottom (D1151, D1153)
- [x] Preview v2 with all 576 slots (owner reviewed, 23:42)
- [x] Known issues fixed: other_pd type misfits, mmi low-res pick, dc star coupler, credit spellings / venues / years (D1156)
- [ ] Fresh-context audit (3 agents, running): for each finding apply the stated fix: promote the named spare, re-crop with the given bbox, or start a single-type lane for a new pick; regenerate that type's sheet and view it
- [ ] Remaining accepted weak picks, kept unless the audit or owner says otherwise: wide strips (dc xu2018 ~6:1, ring_filter deng2026 / luo2014 ~3.4:1, comb shu2022 ~3.1:1, mmi zhang2019f ~3.4:1), low-res upscales (DFB xiang2022a ~214 px)
- [x] Final render (owner 23:50: "go ahead do the final render and cleanup"): `cache/showcase_video/montage10k_final.mp4` (+ `.assembly.json`), 1080x1080, 30 fps, 81.5 s, h264 yuv420p + aac, 42.8 MB, 576/576 slots, includes D1156 fixes. Command: `cd scripts && uv run --with pillow python montage10k_render.py --audio ../cache/showcase_video/montage10k/loop1x.wav --out ../cache/showcase_video/montage10k_final.mp4` (loop wav copied from the session scratchpad into montage10k/)
- [x] Cleanup: `montage10k/grid/`, all `montage10k/lane_*` folders, preview mp4 + assembly, and the 3 click mp3s in `tmp/` zipped (669 files, 389 MB, sha256 9adde812...f682) to the NAS backup share (mac mini backups, `montage10k_scratch_2026-12-04.zip`) (checksum verified on the NAS), then removed locally. Kept: picks/, crops/, credits.json, sheets/, pool/, pool36/, loop1x.wav, final mp4, `tmp/SonOfFlynn_loop1x.mp3`, `tmp/SonOfFlynn_loop2x.mp3`
- [x] Audit findings applied (D1158); sheets regenerated, 36 x 16, no duplicate panels
- [x] Final re-rendered with D1158 (owner request 2026-12-05)
- [ ] Owner decision: IEEE papers credited with online year (konoike2022, testa2018, suzuki2020, suzuki2021, rizzo2020 have print issues one year later); kept as online year unless told otherwise

## Progress log

- 2026-12-04: audio analysed; loop and review files cut; pool counted.
- 2026-12-04 23:00-23:40: wave 1 + wave 2 lanes filled the 36 types; previews v0 (384/576), v1 (497/576, label top centre), v2 (576/576).
- 2026-12-04 23:45: D1156 fixes applied (no render); contact sheets generated; fresh-context audit started.
- 2026-12-04 23:50: final render; scratch backed up to the NAS and removed locally.
- 2026-12-05 00:20: audit fixes applied (D1158), sheets regenerated.
- 2026-12-05 00:30: final re-rendered with D1158 (576/576, 81.5 s); scripts and DevLog committed (videos, audio and cache untracked).
