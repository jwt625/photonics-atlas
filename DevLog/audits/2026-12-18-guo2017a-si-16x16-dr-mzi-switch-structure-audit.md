---
title: "Structure audit: guo2017a-si-16x16-dr-mzi-switch (Guo et al., J. Lightwave Technol. 2018, 16 x 16 silicon Benes switch of dual-ring-assisted MZI elements)"
date: 2026-12-18
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: guo2017a-si-16x16-dr-mzi-switch

Run 2026-12-18. No edits to the chip folder, harness, references or web files; no git, network or servers. Everything that writes
ran in scratch copies (not committed). Chip folder, harness and `app/static/pic_layouts/guo2017a-si-16x16-dr-mzi-switch/` hashed
before and after (60 files): identical.

## Verdict

No high finding: the drawn layout is what the netlist says, the build and the generator are deterministic, every stated count and
every published name agrees, and the floating-metal workaround hides no open or short. Three medium findings: the 9.5 um bend floor
(the ring radius) applies to every S-bend, so S-bends redrawn at 12 or 15 um pass every check and guard, and the "tightest S-bend
17.9 um" is a reading artefact of a 1 um window, the drawn bends are 20.0 um (S1); the floating-metal allow box is the whole die, so
stray metal anywhere passes (S2); the element blocks, the pads and the net names are structured so that the lead fans cannot be drawn
without restructuring (S3). Nine low findings.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds into scratch (`build --out`), sha256 | both `85297f8a04d9...598de`, equal to `outputs/layout.gds`; build guards clean, 4 seams |
| Generator | `netlist_gen.main` with the chip folder pointed at a scratch copy | byte-equal to `netlist.yaml`: 317 blocks, 2231 instances, 1996 connections, 280 nets; crossings per link 28, 12, 4, 4, 12, 28; graph check (16 x 16 reach through 7 elements, Fig. 3(a) path) passes |
| Checks | 9 classes on the scratch build | PASS, 0 everywhere (about 23 s) |
| Self-test | `checks --selftest` | PASS (143 cases) |
| Chip negtests | `negtests --gds <scratch build> --out <scratch>` | 17 / 17 layout cases caught, each by the intended finding (read in every log: a, b unmated ports at the moved / deleted part; c WG overlap; d broken passive; e 6 nm cut; f, g bend floor and 2 deg tangent break; h SHORT hu-hc; i, q WRONG net; j cut lead, WRONG on the heater half; k OPEN on swapped S-bends; l KIND on the MMI turned to bars; m OFF-CORE heater; n FAR P+; o etch OVERLAP; p HEATER contact 0 of 2); 9 / 9 guard cases caught with the stated text |
| LVS | strict `lvs_export --check` | 1912 exact, 319 none (all withheld), 0 strict findings, 0 errors; 10 stated counts ok; nets 280 = 280; clear_wires 0 findings in 318 views |
| Manifest vs GDS | own walk of the GDS instance names (property 0) | 1971 named paths, none unnamed; 1912 exact paths all resolve, each used once; 56 elements + io, pads, marks are the remaining 59 paths (block `gds_path`s); element leaves equal their joined path (`/se34/ring_u` -> `se34_ring_u`), io / pads / marks leaves keep their own name (not repeated, CONVENTIONS); 2231 components = netlist ids; 1996 connections, no unknown end; 280 NET_LABEL texts = 280 manifest nets = 280 netlist nets, every label position equal |
| Withheld | netlist, manifest, GDS | 319 = 280 fans (56 x hu, hc, hl, pp, pn) + 16 input guides + 16 output guides + 6 stage links + 1 test-lead entry; none drawn (no withheld id as a path or a leaf name in the GDS); each stage link: its `count` equals the inversions of the line map in its own withheld text (28, 12, 4, 4, 12, 28 = 88), the map is a permutation of 16, 16 connections in and 16 out |
| `chip.yaml` counts | GDS, manifest | 47 cells, 2231 components, 1996 connections: equal |
| Names | lvs.yaml, lyp.yaml, chip.yaml, manifest `design.gdsFile` | all `guo2017a-si-16x16-dr-mzi-switch_layout_20261218.*` |
| lyp | `lyp --check` | verified, 14 layers in 5 groups, equal to the config |
| Preview | re-rendered from the scratch build | byte-equal to `app/static/.../layout.png` (1600 x 706) |
| `build_pic_layouts.py --check` | script | 22 chips valid |
| Core | KLayout merged WG | 426 pieces, 168 holes (112 rings + 56 MZI loops), no space under 199 nm; ring-to-arm minimum 200 nm; 112 coupling regions within 205 nm, each 4.8 um long; 224 tap drop guides, minimum 300 nm to their bus, 224 regions within 305 nm, each 7.9 um long |
| Bends | own curvature of the cell centre lines; checks with a scratch config | S-bends 20.000 um (design and drawn), reference loops 57.7 um, ring 10 um; see S1 |
| Heaters | own measurement | 112 heaters, each covers 94.6 % of its ring's core area; 2 VIA1 each, every VIA1 inside TiN and Al; TiN over the arms 31.1 um2 (S7) |
| Diodes | own measurement | 56 P+ outside and 56 n+ inside their ring, both 0.50 um from the core, none over a core; one CONT each, inside its doping and its Al |
| Layers over core | own measurement | TRENCH, DOPE_P, DOPE_N, CONT, VIA1 never touch the core; M2 4278 um2 over the core, 112.8 of it over the rings (56 n+ leads cross their ring, 4 x 0.5 um each, needed to reach the n+ inside) - covered by the M2 `over_core` reason; GRATING only on the coupler fields |
| Polygons | all layers | at most 1788 vertices, 0 holes |
| Schematic | 318 views rendered with `--pane`, fit lines read; root, `g12`, `st4`, `se34`, `se34_mzi`, `se34_el`, `lk34`, `lkin`, `lkout` looked at | every view at or above 9 / 7 px, no view beyond 3:1; electrical wires dashed, optical solid; S9, S10 |
| Hygiene | 27 committed text files, manifest, lyp, report, GDS strings | no absolute paths, names, e-mail, emoji, DevLog or decision ids, agent names; no non-ASCII character; `paper_id: lit:guo2017a` is the schema field. outputs, references and `.scratch` ignored by `.gitignore` |

### Audit probes

43 copies of the scratch build, 41 breaks and 2 controls (shared-cell breaks reach all 56 elements; single-element breaks through a private copy
`dr_mzi_p` of the element cell, run with a config copy whose `containers`, `optical_open_allow` and `^pin` regexes also name the
copies). Each ran through all 9 check classes and the four build guards. Two controls (private element copy; private element and
heater copy, no edit) pass everything. Three probes were degenerate and are not counted: the output MMI "as a bar" o1-o3 / o2-o4
(the two curves cross, so the cell stays one piece), an S-bend redrawn at 20 um with a straight (no solution), a strip from a lead to
a pad that crossed another lead.

Caught as they should be:

| Break | Caught by |
|---|---|
| One of two VIA1 removed (one heater; all upper heaters) | metal HEATER contact, guard |
| Al landings of one heater removed; TiN tab of one heater cut | metal, guard (+ active) |
| Labels swapped far apart (se11_hu / se87_hl) or anode / cathode of one diode | nets |
| One label deleted; one label moved 10 um off its lead | metal (NET missing / unplaced) + nets |
| TiN of all upper heaters shifted 0.5, 1.0 um north, 3 um east, 1 um west | guard only (S4) |
| P+ shifted 2 um; n+ shifted 0.6 um onto the core; n+ grown over the ring | etch COVER (DOPE layers have no `over_core`), guard for the P+ shift |
| P+ landing moved 3 um off its contact; P+ and n+ exchanged | guard only (S4) |
| Arm cut 2 um (all) or 1 nm (one element) | optical, conn, wg, guard |
| Input tap deleted (all); tap coupler of one element deleted; upper tap drop guides deleted | ports, conn, optical, guard |
| Upper ring redrawn at 9.6, 10.5 or 12 um radius with the 200 nm gap kept | guard (heater no longer on the ring), etch (ring under the doping) |
| Upper ring deleted | conn, active, guard |
| Upper-heater lead shortened 6 um at its end (label and export off metal) | metal (unplaced), ports (electrical port without metal), nets |
| Upper-heater lead of one element deleted | metal, ports, nets |
| Al bridge from one element's lead end to the neighbour's | metal SHORT |
| Lower-heater branch of the common lead cut (all) | nets only (S5) |
| Element se34 moved 50 um with its labels | metal FLOATING (its exports stay behind), ports |

Pass every check, guard and strict LVS:

| Escape | Finding |
|---|---|
| S-bend into the upper arm (112 placements) redrawn at 12 um or 15 um minimum radius, same ends | S1 |
| Stray 20 x 20 um Al square beside se34 | S2 |
| Al bridge between two adjacent pads of row b1 | S2 (no pad carries a net; expected until the fans are drawn) |
| Elements se34 / se44 swapped by name with their 10 labels; couplers gc_in01 / gc_in02 swapped | S6 |
| VIA1 of all upper heaters moved 1.6 um east | not a fault: the hole stays inside the TiN tab and under the lead Al |

## Findings

### S1 (medium): the ring's 9.5 um floor binds every S-bend; the 17.9 um reading is a window artefact

`bends.min_radius_um` is 9.5 (the paper's 10 um ring), and no other floor exists, while every S-bend, tap S-bend and loop is drawn
with the `[assumed]` 20 um minimum (`cells.yaml sbend.min_radius`). An S-bend redrawn at 12 um or at 15 um (same ends, 112
placements) passes all classes and guards: the floor grants the routed guides half their design radius (skill pitfall rombouts2025).
The smallest radius the checks print, 17.886 um (smooth, `tap_S1`) and 16.35 um (geometry, `sbend_D21p975`), is not in the layout:
the centre lines are 20.000 um by construction and on the drawn polygons (19.95 um over the default window); the low readings come
from the chip's `smooth.window_um: 1.0` and `geometry_window_um: 1.0`, where the 1 nm grid moves a 6 nm sagitta by about 15 %.
Fix in `config/checks.yaml`, tested in a scratch config on the build and the probes:

    bends:
      min_radius_um: 20.0            # [assumed: cells.yaml sbend.min_radius] every S-bend, tap S-bend and loop
      geometry_window_um: 3.0        # harness default
      exceptions:
        - {cell: '^ring_arm', min_radius_um: 9.5, reason: "[paper: p.3, racetrack radius 10 um] inner core edge 9.75 um"}
      smooth: {cells: '^(sbend|tap|uloop)', radius_tolerance: 0.06}   # window_um and max_turn_deg removed (defaults R/3, 1.15 deg)

Result: build 0 (S-bends 19.95 um, ring 10.19 um at its exception), S-bend at 12 um and at 15 um fail (geometry 11.68 / 14.59 um and
smooth 12.53 / 15.11 um), the 2 deg tap kink (negtest g) still fails. State the 20.0 um value in `params.md` as the drawn S-bend
radius, not 17.9.

### S2 (medium): the floating-metal allow box is the whole die

`metal.floating_metal_allow` holds one box `[0, 90, 2050, 925]` px, which contains the whole die (`die_px` x 8.7-1944.3, y
101.5-912.5): it acts as `floating_metal: info` for the chip, so any loose metal passes (probe: a 20 x 20 um Al square beside se34).
Fix, tested (build 0, the stray square FLOATING): one box per edge pad row (t1, t2, b1, b2, l1, l2, r1, r2: row extent +-32 px), one
box per test pad (57, centre +-20 x 25 px) and one for the long metal line, each with its reason; a generator in the chip folder can
write them from `placement.yaml`. A pad-to-pad bridge still passes (no pad carries a net until the fans are drawn).

### S3 (medium): what makes drawing the 280 lead fans hard

The coordinator's C1 will draw the fans. As built, these parts of the structure stand in the way; settle them in the same pass:
1. Block membership. Each fan id (`se34_fan_hu`) sits in block `se34_el`, a child of `se34`, whose `gds_path` is `/se34`, and every
   element is one shared cell `dr_mzi`. A fan drawn per element cannot live inside `/se34`, and one drawn at the top fails the strict
   rule "a block with not all member paths inside" (`lvs_export.block_membership`). Move the fans to their own netlist block (for
   example `fans` with `gds_path: [/fans]` and one sub-block per column, a `fans` block cell listed in `containers`), keeping the
   connection `se34_ld_hu.e2 -> se34_fan_hu.e1`.
2. Pads have `ports: []` and no nets; the fans' `e2` connect to nothing. Give pads an electrical port and add `fan.e2 -> pad.e1`
   connections with `net:`.
3. Net names are per element (`se34_hc`). The withheld text says 280 leads go to 174 edge pads, so pads are shared (heater commons,
   cathodes); a shared pad joins two labelled nets and gives a SHORT. Decide the shared nets first (one net name per pad, or
   `net_joins`), then label.
4. `build.py` exports each lead end as a top port and puts the label there. With a fan attached the export is an interior point and the
   label should move to the fan or pad; remove the 280 exports in the same pass (they exist only because the fan is withheld, see H2).
5. S2's allowlist must shrink to the pads that stay unassigned.
6. The lead ends (`lead.end_x` 97 um, measured on the first element of column B only) lie over the output MMI (x 95.9-121.4 um in the
   element frame) and the input MMI / S-bend region; a fan leaving there along the element axis runs over the element's MMIs, S-bends
   and taps. The M2 `over_core` reason covers that; measure `end_x` per column before drawing.
7. Leads are 4 um `[assumed]`, the fans measure about 13 um (2.4 px): decide where the width changes.
8. M2 is the only metal: fans cannot cross each other; check on the picture that they do not.
9. Fans as two-port line cells inherit H1: a cut fan is caught by `nets` only, so give every fan cell `e1` / `e2` ports and a `net:` on
   both connections.

### S4 (low): build guards and the checks are separate

Heater shifts of 0.5-3 um, P+ and n+ exchanged, a P+ landing 3 um off its contact, and a ring redrawn at another radius pass `checks`
and are caught only by `guards.py`, which runs in the build and in `negtests.py`, not in `checks` or `lvs_export`. The `active` rule
(`min_overlap_um` 0.4 anywhere on the ring) passes a heater that still crosses the ring somewhere. A GDS edited after the build is not
guarded. Fix: let the runner's `checks` step (or `negtests.py`, which already does with `--gds`) call `guards.all_guards` on the GDS
under test, or state in `build.py` that the guards are build-only (the guards docstring says so).

### S5 (low): a cut lead is silent in the metal class

Cutting the upper-heater lead (negtest j) or the lower branch of the common lead (probe) gives metal 0; `nets` reports 56 each. Same
root cause as H1 of the jayatilleka2019 structure audit (a two-port lead is a device to the metal check). Covered by `nets` here.

### S6 (low): element and coupler identity rest on the placement only

se34 and se44 swapped by name with their labels, and gc_in01 / gc_in02 swapped, pass everything: all boxes are conf I computed from
the build, the stage links and coupler guides are withheld, and the stage order and coupler order are `[estimate]` / `[assumed]`.
Nothing to fix; recorded so that a later stage-order correction is known to have no check behind it.

### S7 (low): heaters overlap the MZI arms

Heater outer edge R + 0.5 = 10.5 um from the ring centre, arm inner edge d - 0.25 = 10.45 um: each TiN band lies 50 nm over its arm
along the coupling section (31.1 um2 over the arms in all, 0.28 um2 per heater). The heater width 1.0 um is `[assumed]`. Fix: 0.8 um
(still over the 0.5 um core with 0.15 um each side), or state the overlap in the heater docstring.

### S8 (low): heater coverage number

`guards.py` says the heater covers the ring "but for +-20 deg round its east end (89 %)"; the measured core-area fraction is 94.6 %
(the straights add length). `HEATER_ON_RING` 0.8 catches a 0.5 um shift, so it works; correct the comment.

### S9 (low): internal abbreviations in schematic labels

Element views show "Lead hu", "Lead hc", "Lead hl", "Fan hu", "Fan hc", "Fan hl", "Fan pp", "Fan pn" (`short:` in `netlist_gen.py`
parts and fans). Use plain words: "Lead, upper", "Lead, common", "Lead, lower", "Fan P+", "Fan n+", and so on (the full name stays the
hover title). Net names `se34_hu` are identifiers and can stay.

### S10 (low): input and output guide views read as a weave

`lkin` and `lkout` (16 guides each) place the guides in three staggered columns (I1, I4, I7 ... / I2, I5 ... / I3, I6 ...) with the
wires crossing between them, not as 16 parallel lanes. Within the pane target; split into two sub-blocks of 8 or keep die order so
each column reads as parallel (skill step h).

### S11 (low): "2 um guides" in the withheld texts

The input / output guide and stage-link withheld reasons say the picture does not resolve "single 2 um guides", while the guides are
500 nm (`cells.yaml xsection`, paper p.4). Say "single 500 nm guides" or give the pitch meant.

### S12 (low): publication state

`chip.yaml` already carries `gdsjam_example_id`, which the skill sets after the gdsjam release (ding2017 had it removed until the
release, DevLog-042). `scorecard.yaml` is not written yet (step j2, after the audits).

## Harness notes (described, not changed)

- **H1 (open, confirmed again):** the metal check does not flag a cut two-port lead (S5); fix as proposed in the jayatilleka2019 audit.
- **H2:** a withheld line with only one drawn end (lead to an unassigned pad) cannot mark that end as continuing, so the FLOATING rule
  fires on every lead island (probe i2 shows the message once the exports are off the metal). The chip's top-level exports are a sound
  workaround: they are pinned at the lead ends, checked as `no_metal` when the metal moves, and opens and shorts still show. A harness
  option would let a drawn end of a connection to a withheld instance count as continuing for FLOATING, as `conn` already counts
  "drawn ends abutting a withheld end", and the exports could go.
- **H3:** contacts to non-conductors (CONT on doped silicon) have no check class: a landing moved off its contact (probe d4) passes
  `checks`; only the chip guard sees it. A generic enclosure class (contact inside both its layers) would cover every chip.
- **H4:** a `smooth.window_um` or `geometry_window_um` far below R / 3 lets grid noise read 10-20 % low (S1). The checks could warn when
  the window is under about R / 5 for the floor in force.

## Not verified

Positions and identities against the picture, the scale, and whether the fans and pads are drawn where the picture shows them (fidelity
audit). gdsjam itself was not run; schematics judged from the pane PNGs. The S1 and S2 fixes were tested in scratch config copies only.
