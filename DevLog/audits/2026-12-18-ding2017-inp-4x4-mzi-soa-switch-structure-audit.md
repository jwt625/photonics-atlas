---
title: "Structure audit: ding2017-inp-4x4-mzi-soa-switch (Ding et al., IEEE J. Sel. Topics Quantum Electron. 2018, InGaAsP/InP 4 x 4 dilated Benes hybrid MZI-SOA switch)"
date: 2026-12-18
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: ding2017-inp-4x4-mzi-soa-switch

Run 2026-12-18. No edits to the chip folder, harness, references or data; no git, network or servers. Builds, probes, LVS exports
and config experiments ran on copies in a scratch folder (not committed); the chip's own negative tests wrote their copies and logs
to `<chip>/.scratch/negtests/` as designed. Chip folder hashed before and after (33 files outside `.scratch/`): identical.

## Verdict

No high finding. The layout is deterministic, every check class, the self-test, all 20 chip negative tests and all 9 guard cases
pass, the strict LVS export is clean and reproduces byte for byte, and the guard claims hold under an independent check. Three
medium findings, all about what the checks let through rather than about the drawn layout: the bend floor lets every route shrink to
97 um (S1), the tangent-break limit is three times the harness default so 1-1.4 deg kinks pass (S2), and nothing ties the SOA
active section or its transitions to the guide (S3). Three low findings. The builder's harness-gap workaround hides no mismatch (S5).

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds into scratch, sha256 | both equal `outputs/layout.gds` byte for byte (3bb1e840...), so XOR is 0 on every layer |
| Build log | both builds | 128 seams; core 1 piece, 37 loops, no gap under 1500 nm; leads, contacts, pads in place; smallest radii: facet 727.3, lane S-bends 1517.9, diagonals 100.0, shuffle 110.0 um |
| Generator | `netlist_gen.main()` in a package copy | byte-equal to `netlist.yaml`: 446 instances, 256 connections |
| Checks | 9 classes, 1.5 s | PASS, 0 everywhere. bends: largest vertex turn 0.436 deg (fan_out12_d_f5), smallest centre-line radius 99.03 um (out34_r2b, drawn 100) |
| Self-test | `checks --selftest` | PASS (143 cases) |
| Chip negtests | 20 cases + guard cases g0-g8 | 20 / 20 caught, each for the stated reason (logs read: a ports, e / f conn KIND, h wg cut 7 nm, k radius 59.7 um, p / q nets WRONG, s / t active OFF-CORE); guards 9 / 9 as expected |
| LVS | `lvs_export --check`; fresh export in a copy | 444 exact + 2 withheld (die marks), strict findings 0, errors 0; stated counts 16 MZIs / 32 SOAs ok; nets 64 = 64; `clear_wires` 0 findings in 22 views. Fresh manifest, `golden_paths.json` and `report.md` byte-equal |
| Manifest vs GDS | own walk of the GDS tree (instance names from property 0) | 465 instance paths, all named, none duplicated; the 444 manifest paths all resolve, each used once; unmapped are the 21 block instances only (16 stages, 4 `<block>_wg`, shuffle). Withheld `mark_logo` / `mark_glyph` absent from the GDS. 480 manifest connections = 256 netlist connections + 224 `via` legs (96 fans, 64 routes, 64 leads). `design.gdsFile`, lvs.yaml, lyp.yaml `hf_name` and chip.yaml `files` all `..._layout_20261218.*` |
| Guards, independent | gdstk flatten + shapely on the 1 nm integer grid (no KLayout region code) | core 1 piece, 37 holes (the Euler count 96 edges - 60 nodes + 1 checks); morphological closing at 1.5 um fills nothing above 1 um2, at 2.0 um only the six 2 um gaps between coupler input pairs: no gap under 1.5 um. 96 contact windows, all inside M1 and M2 with at least 1.5 um margin; 32 SOA sections, all under M2 and fully over the core; 96 pad openings, all inside M2, none over the core |
| Metal over the core | areas from the same flatten | M1 74640 um2 = 32 electrodes + 32 SOA strips exactly; M2 15040 = the 32 L-pad feet exactly; VIA1 14400 = the 32 SOA windows exactly. No lead or pad crosses a passive guide |
| Bend floor and window | `checks.yaml` against `smooth_report` | floor 100 um = the assumed diagonal corner radius (cells.yaml `diag_radius_um`, [assumed]); `window_um` 10 is narrower than the harness default R / 3 = 33 um, so it is not a loosening; `max_turn_deg` 1.5 is (S2) |
| Pad openings | code, params.md, layers.yaml | 5 um inset on all 64 round and 32 L pads, tagged [assumed] in code, params.md and layers.yaml; listed as assumed in the chip.yaml attribution |
| lyp | `lyp --check` | 9 layer entries in 3 groups, NET_LABEL hidden; matches the config |
| `chip.yaml` | `build_pic_layouts.py --check`; counts against build and manifest | 20 chips valid; cells 263, components 446, connections 480 all equal |
| Hygiene | 26 committed chip files, manifest, lyp, GDS strings, web images | no absolute paths, personal data, e-mail, emoji, DevLog or decision ids, agent names. `[atlas: cmp_...]` tags only in `params.md` source columns (allowed). One non-ASCII character: the copyright sign in the quoted license in `params.md`. GDS strings are cell names and kfactory metadata only. `layout.png` holds only the KLayout cell and rect text; `micrograph.jpg` has no EXIF |

### Audit probes

51 broken GDS copies, each run through all 9 classes and both build guards; 14 of them also through a strict LVS export in a chip
copy. Two config copies (S1 + S2 + S3 + S4 together; S2 alone) run against the built layout and the escapes.

Caught as they should be:

| Edit | Caught by |
|---|---|
| Contact windows removed: all eight 230 um SOAs; the output-end pad of in12_a upper arm | metal OPEN + nets; nets |
| SOA contact strip (M1) of the 250 um SOAs removed | active, device guard |
| Labels pm2 / soa1 swapped (in12_c); label soa2 deleted (out12_b); label pm1 moved onto pad 2 | nets, metal |
| Names swapped: pads pp1 / pp2, SOAs soa1 / soa2, MMIs mmi1 / mmi2, shuffle crossings 2 / 5, routes in12_r2a / in12_r3a | nets or conn, and strict LVS except the MMI swap (conf I boxes, no IoU rule; conn catches it, 16 findings) |
| Names of leads l1 / l3 swapped (both on net pm1) | strict LVS only (2 findings); checks pass, as both ends carry the same net |
| Cuts of 5 nm across a modulator arm, the SOA guide, a crossing arm; 0.5 um across an MMI body | wg, optical, conn, core guard |
| Crossings to bar: in12 45 deg, shuffle 8, shuffle 4 (other bar); shuffle crossing 3 moved 1 um | conn KIND, bends, ports, core guard |
| Leads deleted (input-end and output-end); L pad deleted; lead redrawn onto the lower arm; M1 bridge between the arms; lead moved 30 um | nets, metal SHORT / OPEN, device guard, strict LVS |
| Round pad deleted | checks pass (the lead still joins the labelled electrode); device guard (window not under M2) and strict LVS catch it |
| L pad moved 40 um north (foot off its SOA) | metal, nets, device guard |
| Diagonal corner redrawn at 97.5 and 96 um (drawn 100) | bends |
| M1 box on a passive route; pad opening over a route; stray SOA box on a route | metal FLOATING; etch; device guard (33 SOA sections) |

Pass all 9 classes and both guards:

| Escape | Finding |
|---|---|
| Facet route r_fin1u redrawn as straight + 131.8 um S-bend (drawn 735.7); lane route in34_r4 at 260 um (drawn 1713.5); shuffle route sh_in12_c1 corners at 98 um (drawn 110, read 97.2) | S1 |
| Tent kinks of 0.95 and 1.36 deg on r_fin1u, 1.17 deg on in12_r1 | S2 |
| SOA active marker of the 230 um SOAs moved 3 um and 20 um north (off the guide, still under the gold); transitions moved 6 um north; a stray transition box on route in12_r1 | S3 |
| Modulator electrodes moved 9 and 10.5 um north (22 um electrode, 2 um guide); SOA contact strip and window moved 2 and 3 um north (6 um strip) | S4 |
| L pad moved 10 um north; round pad moved (4, 4) um | correct: the foot still covers the SOA, the window stays inside the pad |

## Findings

### S1 (medium): one 100 um bend floor for every route

`checks.yaml` `bends.min_radius_um` is 100 um, the assumed corner radius of the 45 deg diagonals (`cells.yaml diag_radius_um`,
[assumed]), with `smooth.radius_tolerance` 0.03 and `exceptions: []`. The same floor applies to all 160 route cells: facet S-bends drawn
727-770 um, lane S-bends 1518-2076 um, fans 130.6 um and up, shuffle corners 110 um (the one measured radius on the chip). Each can be
redrawn down to 97 um and pass: probes b4 (facet route at 131.8 um), b5 (lane route at 260 um) and b6 (shuffle corners at 98 um) pass
every class. The bend table does not show it: it prints the build-time `min_bend_radius` cell info (735.69 um for the redrawn r_fin1u),
not the geometry. This is the rombouts2025 / doerr2011b pattern: a floor that only binds the smallest drawn class.

Fix in `config/checks.yaml`, tested on a config copy (built layout passes; b4, b5, b6 fail; the existing negtests i, j, k unaffected):

    bends:
      exceptions:
        - {cell: '^wg_r_f(in|out)\d[ul]$', min_radius_um: 650.0, reason: "facet S-bends drawn at 727-770 um; the check reads them up to 8 percent low over the 10 um window"}
        - {cell: '^wg_(in|out)(12|34)_r[14]$', min_radius_um: 1300.0, reason: "lane S-bends drawn at 1518-2076 um; read up to 9 percent low"}
        - {cell: '^fan_', min_radius_um: 125.0, reason: "stage fans drawn at 130.6 um or more"}
        - {cell: '^wg_sh_', min_radius_um: 106.0, reason: "shuffle corners drawn at 110 um [measured: about 110 um]"}

(700 and 1450 fail the built layout: the 10 um window reads the facet routes at 674 um and the lane routes at 1375 um.) Add two
negative tests: r_fin1u as straight + 130 um S-bend, and sh_in12_c1 corners at 98 um, both `bends`. The entries print "exempts nothing
(stale entry?)" because they raise the floor (harness H3 below). The 100 um floor itself rests on an assumed radius; the fidelity
lens should say whether the diagonal corners can be measured the way the shuffle corners were (tangent length 41 um = 12 px at 100 um).

### S2 (medium): the tangent-break limit is three times the harness default

`bends.smooth.max_turn_deg: 1.5` ("a 2 deg kink is caught") replaces the harness default sqrt(8 dbu / R_min) = 0.51 deg at 100 um.
The built layout's largest vertex turn is 0.436 deg, so the default already passes it; with 1.5 deg, kinks of 0.95, 1.36 and 1.17 deg
(probes b1-b3) pass every class (the 10 um radius window reads them at 205-290 um, above the floor). Fix: delete `max_turn_deg`
(tested on a config copy: built layout passes, b1-b3 fail with "tangent break ... above 0.51 deg"; with the S1 cell floors the limit
per cell falls to 0.14-0.20 deg and the built layout still passes). Add a negative test with a 1 deg kink (`bends`). Keep
`window_um: 10` (narrower than the default 33 um, so stricter, and its comment is right).

### S3 (medium): the SOA active section and its transitions are not tied to the guide

`layers.yaml` gives SOA and TRANS an `over_core` reason, so `etch` accepts them over the core but never requires them there; the
`active` entry for `soa_\d+_[ew]` reads the M1 strip only; `guards.device_guard` checks that each SOA section lies under gold and that
there are 32 of them, not that it lies on its guide. Probes: SOA sections of the 230 um SOAs moved 3 um north (fully off the 2 um guide)
or 20 um north (still under the 50 um gold foot), transitions moved 6 um north, and a stray transition box on route in12_r1 all pass
every class and both guards. The skill's active-device rule (owner, fandino2016) asks for every gain section on its guide.

Fix, tested on a config copy (built layout passes; s3, s20, t3 fail with THIN / OFF-CORE):

    active:
      devices:
        - {cells: '^soa_\d+_[ew]$', layers: [SOA], min_overlap_um: 1.9, reason: "SOA active section (MQW) on its guide [paper: p.3 Sec. III]"}
        - {cells: '^soa_\d+_[ew]$', layers: [TRANS], min_overlap_um: 1.9, reason: "strong-to-weak transitions on the guide on both sides of the SOA [paper: p.3 Sec. III]"}

and in `device_guard` a TRANS piece count (64 merged pieces as built; a stray box adds one). Negative tests: SOA marker 3 um north
(`active`), transitions 6 um north (`active`), stray transition box on a route (guard).

### S4 (low): `active` minimum overlap of 1 um lets contacts slide half off

`min_overlap_um: 1.0` on a 2 um guide passes modulator electrodes moved 10.5 um north (the 22 um electrode then covers 1.5 um of the
guide) and SOA strips moved 3 um (1 um of cover); the chip's negtests s and t move them 40 and 30 um, far beyond the threshold. Fix:
`min_overlap_um: 1.9` on both entries (tested: built layout passes; electrodes at 10.5 um and strips at 3 um fail THIN); move negtests s
and t to 12 um and 4 um. Centring proper (electrodes moved 9 um still cover the guide fully and pass) needs a guard; optional, since the
22 um width is itself an estimate.

### S5 (low): inter-stage routes owned by an end stage

`netlist_gen.py` assigns each route of a `<block>_wg` cell to the stage at its source end (or its sink, for input facet routes) and adds
its path to that stage's `gds_path`. Checked that this hides no mismatch: the routes stay in the netlist as `via` waveguides of their
connections, `conn` verifies each one geometrically (probes n8 and negtests b, c, d catch a deleted or swapped route), and the
`gds_path` list is generated from the same `routes.plan()` the build uses, so it cannot diverge from the GDS. The workaround is needed:
a generator copy with the routes in their parent block gives the strict error "wire-only components not in exactly one comps-bearing
item" for 16 in-block routes (harness H1). Side effect: in gdsjam the block highlight of a first-column stage (in12_a) covers the facet
routes and the routes into in12_c and the crossing, about 600 um past its own cell, and the stage `desc` does not say so. Fix: append
to the stage `desc` in the generator "with the guides from its outputs to the next switch or crossing" (for input facet routes: "and the
guides from its facets").

### S6 (low): unit-cell dimensions hard-coded in `cells/devices.py`

`soa()` draws the transitions 8 um wide (`box(..., -4.0, ..., 4.0)`, no tag, not in params.md), the contact windows inset 5 um and
1.5 um (no tag), the 6 um contact strip (`cw = 6.0`, tagged in a comment); `lead()` the 6 um window (`v = 3.0`, comment); module
constant `OPEN_INSET_UM = 5.0` (comment). The skill puts dimensions in `config/cells.yaml`, each tagged. Fix: move them to `cells.yaml`
(`soa.transition_width_um`, `soa.strip_width_um`, `soa.window_inset_um`, `pm.window_um`, `pad.open_inset_um`), each `[assumed]` with
its reason, and add the transition width to the params.md SOA row. No geometry change.

## Builder's harness-gap claim

| Claim | Test | Judgement |
|---|---|---|
| Routes between two child blocks cannot sit in their parent block; assigned to an end stage, path added to its `gds_path` | generator copy with the routes in the parent block, strict LVS export | True: export error 1 ("wire-only components not in exactly one comps-bearing item", 16 routes, 2-3 items each). No mismatch hidden (S5) |

Harness observations (describe only; not changed):

- **H1 (low):** the schematic views rule counts a wire-only `via` component in every view item it touches; a via in a parent block
  whose connection joins leaves of two child blocks lands in 2-3 items and fails. Count it once, as the parent view's block-pair wire,
  so routes can stay in the block whose cell holds them.
- **H2 (low, known):** the bend table prints build-time `min_bend_radius` cell info, not the drawn geometry (also doerr2011b H1).
- **H3 (low, known):** a `bends.exceptions` cell entry that raises the floor prints "exempts nothing (stale entry?)" although in force.
- **H4 (low):** `over_core` on a non-etch layer is a blanket permit. An optional `over_core_cells` regex (cells where the layer may lie
  over the core) would make a stray marker on a passive guide (S3, stray transition box) fail `etch` on every chip.

## Not verified

Positions, identities and the shuffle topology against the photograph and the layout drawing (fidelity lens). gdsjam was not run (no
servers): draw order judged from layer numbers and the `.lyp`. Schematic PNG and pane renders were not looked at in this audit (the
export's fit and clash lines were read: 0 clashes in 22 views). Hugging Face files not checked (not yet published).
