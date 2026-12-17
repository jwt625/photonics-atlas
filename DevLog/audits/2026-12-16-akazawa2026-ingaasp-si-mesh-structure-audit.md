---
title: "Structure audit: akazawa2026-ingaasp-si-mesh (Akazawa et al., arXiv:2609.24611, 2026, 4 x 4 programmable circuit with InGaAsP phase shifters)"
date: 2026-12-16
mode: read-only, fresh context, structure lens (skill pic-layout-reconstruct step j)
---

# Structure audit: akazawa2026-ingaasp-si-mesh

Audited build: `outputs/layout.gds`, sha256 a901abc7..., md5 32a79a68.... Everything that writes ran in a scratch copy of the chip and the
harness. The 222 files of the chip and web folders (without `references/`) were hashed before and after: identical.

## Verdict

The structure is sound: no high finding. Guides, metal nets, manifest and netlist agree, also when traced from the polygons without the
harness. Four medium findings to fix before publishing: a wrong connection count in `chip.yaml` (S1), 2 nm wedges at 160 guide seams that
also put 0.9 um steps into the drawn band (S2), device layers that no check or guard watches (S3), and schematic views with wires through
boxes (S4). Four low findings.

## Results

| Item | Evidence | Result |
|---|---|---|
| Determinism | two builds, sha256 | both equal `outputs/layout.gds` byte for byte, so XOR is 0 |
| Generator, LVS export, preview | rerun and compared | `netlist.yaml`, manifest, `report.md` and `layout.png` identical |
| Checks | all 9 classes | PASS, 0 everywhere |
| Self-test | `checks --selftest` | PASS (143 cases) |
| Chip negtests | 24 cases | 24 / 24 caught |
| LVS | strict | 395 exact, 1 none (withheld fill), 59 = 59 nets, 0 errors, 0 strict findings; no warning about wire ends |
| lyp | `lyp --check` | 10 layers in 4 groups, equal to the config |
| `build_pic_layouts.py --check`, `ruff check` | scripts | valid (17 chips); passes |
| Core pieces | merged region | 125 = 13 guides + 24 filter stubs + 88 contact strips; also 125 after closing 10 nm: no cut guide |
| Core spacing | KLayout | smallest real gap 0.2 um (couplers and filters); see S2 for the seams |
| Guides, end to end | merged polygons | alignment loop row 0 to row 15; the other 12 edge guides each pass two filters and end in one blind stub |
| Gates | merged polygons | 44 / 44 gate electrodes reach their netlist pad, 44 separate pieces |
| Commons | merged polygons | 9 / 9 lines join both their pads and all common electrodes of their column |
| Metal | KLayout | 59 pieces = 44 + 9 + 6 spare pads; smallest distance 5.76 um (the slot) |
| Manifest vs GDS | own hierarchy walk | 503 instances, no duplicate path; 395 paths each used once and all present; no dangling connection. Unconnected: 6 spare pads, name, 2 marks, fill |
| Stated counts | `stated_counts` | 4 input interferometers, 8 named ports: pass |
| Polygons | raw shapes | at most 1234 vertices, no holes or keyholes |
| Bend radius | three loop corners against arcs on the picture | 20 um follows the line; 14 and 26 um do not. Circular arcs are tagged as measured |
| Draw order | painted in ascending layer / datatype with the `.lyp` styles | guide and contact strips stay visible under membrane, contacts and metal (all hatched); band, pad area and frame are outlines. Emulated: gdsjam itself was not run |
| Wire kinds | all 41 schematic views | 44 gate wires dashed, 125 guide wires solid |
| Hygiene | 27 files to be committed, GDS and manifest strings | no absolute paths, internal ids, e-mail, emoji or non-ASCII text |
| Ignore rules | `git check-ignore` | `outputs/`, `references/`, `.scratch/`, `__pycache__/` ignored |

### Settings and exceptions in `config/checks.yaml`

| Entry | Reason true? | Note |
|---|---|---|
| `optical_open_allow` | yes | used 14x, one per edge coupler; without it 14 findings |
| `bends.exceptions` | empty | no rule grants itself a lower floor; tolerances are 7 % (polygon) and 3 % (centre line) |
| `port_groups`, `conn.kinds` (4) | yes | all used |
| `metal.min_spacing_um` 5.0 | yes | a slot narrowed from 5.76 to 5.1 um passes, to 4.5 um fails |
| `active`, membrane | partly | "exact place ... is checked by the build" holds between the electrode ends only (S3) |
| `active`, contacts | partly | each opening that exists is checked; a missing one is not (S3) |
| `heater_contact_cluster_um` | not used | no heaters on the chip; harmless |

### Audit variants (all 9 classes, strict LVS, and the build guards run on the edited GDS)

| Break | Result |
|---|---|
| Guide cut by 1, 5, 12 nm; all mesh coupler arms cut by 5 nm | caught (wg, optical, conn; guard) |
| Guide notched to 0.02 um, or necked to 0.1 um | caught (bends) |
| Lead cut by 10 nm; lead 3 um short of its electrode; two leads or two spare pads bridged | caught (metal, nets) |
| Gate and common joined across one slot | caught (metal) |
| Labels common_3 / common_4 swapped in the GDS only | caught (nets 17) |
| The same swap in the GDS and the netlist together | passes; a pure rename, not a defect |
| **Labels of two spare pads swapped** | **NOT CAUGHT** |
| Names swapped: leads; leads with pads; common lines; arms; modules c2_m1 / c2_m2, c3_m1 / c6_m1; output loops; edge couplers; whole output rows | caught (nets, conn) |
| Names of two spare pads, or of the two pads of one common line, swapped | checks pass, strict LVS fails |
| Coupler, module, blind end or filter coupler deleted | caught |
| Lower arm or lower module not mirrored | caught |
| Module moved 1 nm / 2 nm / 5 nm | passes (within tolerance) / caught / caught |
| Gate electrodes 0.7 um, common electrodes 1.5 um off | caught |
| Membrane 0.5 and 1 um off | caught (active, guard) |
| **Membrane 2, 4, 6, 8 um off to the common side, 2 and 4 um to the gate side, 30 um along the guide** | **checks pass; build guard catches every one** |
| Membrane drawn 2 um off in `cells/devices.py`, rebuilt | build stops, as intended |
| **Membrane end tapers removed** | **NOT CAUGHT, guard passes (S3)** |
| Contact openings 0.5 um off | caught |
| **Gate-side or common-side contact openings deleted** | **NOT CAUGHT (S3)** |
| **Thin silicon deleted or moved 5 um** | **NOT CAUGHT (S3)** |
| **Second filter guide moved 2 um away; coupler gap built at 1.2 um** | **NOT CAUGHT (S6)** |
| **Second filter guide with a sharp 45 deg corner** | **NOT CAUGHT (S6)** |
| Free guide 1.5 um beside a mesh guide | checks pass, guard catches it |
| Box on an unlisted layer over a guide or coupler | checks pass, `lyp --check` fails |
| **Pad contact area moved 100 um off the pads; lead notched 5 um** | **NOT CAUGHT** |
| **Netlist: one pad-to-gate connection deleted; names output 1 / 2 exchanged** | **NOT CAUGHT (S7)** |
| Netlist: coupler ports swapped, optical connection deleted, nets swapped, stated count changed | caught |

There is no etch layer on this chip, so the "etch over the core" case was run as a box on an unlisted layer.

## Findings

### S1 (medium): `chip.yaml` gives 267 connections, the manifest has 436

`SCHEMA.md` defines `counts.connections` as the LVS manifest connections. `report.md` says "436 connections"; 267 is the number of netlist
entries, before guides and leads are split into two links each. The number shows in the Chips tab. Cells (96) and components (396) are right.
Fix: `connections: 436`.

### S2 (medium): the coupler and filter arms have tilted end faces, 160 wedge seams

The end face of `wg_dc_arm_63532`, `wg_dc_arm_41176` and `wg_flt_through` is tilted by 0.4 deg, because the first piece of the arc is a
straight chord. Its corners lie 2 nm before and behind the port plane ((46818, 63792) and (46822, 63272) nm, port at 46820). At each of the
160 ends one half of the guide overlaps its neighbour by 2 nm and the other half has an open wedge, 0 to 2 nm wide and 0.26 um long. No
guide is cut, so every class passes.
It has a visible effect: where the CLEAR band is grown from the silicon, each wedge corner makes a 0.91 um step in the outline, 160 in all,
at the start of every coupler and filter bend (for example near (3561.5, 1296) um).

Fix, tested in scratch: in `cells/wg.py` `route()`, put the corners of both end faces on the port plane before the polygon is drawn:

```python
poly = path_polygon([tuple(p) for p in P], width)
for q, h in ((P[0], h0), (P[-1], h1)):
    t = np.array([math.cos(math.radians(h)), math.sin(math.radians(h))])
    n = np.array([-t[1], t[0]])
    for k, v in enumerate(poly):
        a, b = float((np.array(v) - q) @ t), float((np.array(v) - q) @ n)
        if abs(a) < 0.01 and abs(abs(b) - width / 2) < 0.01:
            poly[k] = tuple(q + math.copysign(width / 2, b) * n)
core = region([poly])
```

Result: 0 overlaps, 0 wedges, 125 core pieces, all 160 steps gone, all 9 classes pass.

### S3 (medium): contacts, thin silicon and membrane ends are outside every check

The membrane guard works: it stopped every shift tried, including the 2 um shift the `active` class misses. It reads only the part between
the electrode ends. The contact openings of one side, the thin silicon, or the membrane tapers of 36 phase shifters can vanish with all
checks, strict LVS and the guards clean. The drawing is right today; nothing keeps it right.

Fix: a second guard in `build.py` with these conditions (n = 44). Tested: the present GDS passes and all six variants fail.
1. CONTACT has 2n pieces, all inside M1; exactly n of them touch INGAASP and lie fully inside it.
2. SLAB90 has n pieces and covers all 2n contact strips.
3. Every INGAASP piece is 700.8 um long (length + 2 x `mem_over`).

Then change the `active` membrane reason to "its place between the electrode ends is checked by the build".

### S4 (medium): schematic wires through boxes

All 41 views were rendered with `--pane` and looked at; wires were also tested against the boxes by coordinates. Text meets the size target.

| View | Problem |
|---|---|
| Input 1, 3, 4 | the solid output guide of "DC out" runs along the inside of the lower edge of the box "Common", so the light seems to enter the electrode. The dashed wire to "Input 2" runs along the upper edge of the port "Mesh, pass 1" |
| Input 2 | the output guide to "Mesh, pass 1" passes through the lower part of the "end" symbol of the blind port |
| Outputs | two filter-to-filter guides (to O1 and to the free port 9b) lie on one line, 0.5 units apart over 14 units, so the lanes cannot be told apart. Also found by the fidelity audit (F9) |
| Outputs | the symbols strike the names "Free 9a" and "Free 9b" |
| Pair 2 of columns 2, 5, 6 and Input 2 | the dashed wire of the lower arm runs along the gap between "Common" and the coupler and touches the coupler box |
| Input 1-4, outer guides of columns 4 and 8 | the 12 wires to blind ends stop 2.8 units before the "end" circle |

Tried without success: `route: flow` on the upper common wire of Input 1, 3 and 4 clears the "Common" box but puts the two arm guides on one
line; `at` hints have no effect inside views.
Fix: in the harness (`schematic.py`), let the view layout honour `at` or keep wires off boxes that are not their ends, and draw the
terminator wire up to its circle. On the chip, if the harness stays as it is: place "Outputs" in two child blocks (upper and lower half),
which separates the merged lanes. The chip-side split was not tested.

### S5 (low): wording that does not match the drawing

- `layers.yaml` CONTACT: "contacts above the full-height silicon contact strips". The common-side opening ends at 7.4 um, the strip at
  6.45 um, so 0.95 um lies beside it, over the thin silicon. Add "and, on the common side, 0.95 um beyond their outer edge".
- `build.py` states 2.8 and 4.7 um in its header while the guard reads `cells.yaml`; changed values there pass. Refer to the config names.

### S6 (low): the second filter guide and the coupling gaps are unchecked

`checks.yaml` says the smooth check covers the centre line of "every guide with a bend, the coupler arms and the filter guide included".
Its pattern is `^wg_`; the second guide of the filter is drawn in `filter_dc` itself, so its two 45 deg bends are not read (sharp corner
passes). No class reads the 0.2 um gap of couplers or filters.
Fix: draw the second guide in its own cell `wg_flt_stub`; check that the smooth class accepts its tapered width, otherwise correct the comment.
Add a gap guard: 28 + 24 places where two core pieces face each other at 0.2 um over the stated straight lengths (13.64 and 9.26 um).

### S7 (low): `netlist.yaml` can differ from its generator

Today it is byte-equal to the output of `netlist_gen.py`. A hand edit passes: deleting the connection of pad T7 to its gate leaves checks and
LVS clean, and so does exchanging the names of outputs 1 and 2. Fix: compare the file with the regenerated text in `build.py` and stop on a
difference, with one negative case.

### S8 (low): remaining escapes

Swapped labels of spare pads, pad contact area off its pad, and a partly notched lead pass everything. Only the first two matter here: extend
the guard of S3 with "each PADOPEN box lies inside a pad", and give the spare pads their net in the netlist if the harness allows it.
