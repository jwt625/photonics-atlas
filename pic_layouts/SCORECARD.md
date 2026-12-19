# Reconstruction confidence scorecard

How far a reconstructed layout can be trusted, per aspect. One file per chip, `pic_layouts/chips/<slug>/scorecard.yaml`;
shown in the Chips list hover (`scripts/build_pic_layouts.py`) and in the gdsjam LVS "i" popover (gdsjam
`src/lib/examples/scorecards.ts`, written by `uv run python -m pic_layouts.harness.scorecard ts <path>`).

Scores come from the reconstruction record: the chip's notes (`params.md`, netlist sources, check and LVS results), its
audit reports, and the owner's review feedback. They are judgments against the anchors below, not measurements; each
note says what the score rests on. Rescore when the chip is rebuilt or reviewed again.

## Scale

Every dimension is 1-5. A level applies when its anchor holds; between two anchors take the lower; a case that misses
an anchor and matches none below it takes the next level down. Overall = mean of the
seven, one decimal. A stated scale line counts only when what it measures is located on the picture (a stated length
whose extent on the picture is assumed is a check, not a line). A stated length located at one end only (the other
end cut off by the photograph) gives a one-sided bound: it counts as a line only together with a second located line
that sets the other bound. A scale bar on a companion picture counts as one line on this picture when two or more
lengths measured on both pictures carry it over and agree within the interval. A stated length drawn on a companion picture (a dimension arrow on a layout drawing) counts as a line on this picture when the features at both of its ends are located on this picture; the carry-over rule applies only when they are not. A stated length counts as located when both its ends are read on the picture within the interval of the level claimed; when readings of the same feature (other instances, the other side of a square, another edge criterion) spread by more than that, it is a check, and for the same reason not a conflict; the basis gives the spread. A value printed in two places (a caption and an arrow) is judged where each copy is located: an arrow at its ends, a die size at the die outline; a copy that reaches the range used is a line, a copy that does not is a conflict. Copies of one value that both reach the range are one line, not two independent lines. An upper and a lower
bound from the same statement (chip length and chip height) are together one line; bounds on one side only are none. A picture squeezed along one axis may be stretched back by a stated length along that axis; that length is a line for that axis only, and unstated shape cues (round pads, 45 deg diagonals) are checks for or against the stretch, not conflicts. A
stated value conflicts when it is drawn or located on this picture (an arrow drawn around the photograph counts) and its
interval, rounding and reading error included, does not reach the range used; an audit's reasoned rejection does not
remove the conflict. Two cases are not conflicts but are named in the basis: a feature at the picture's resolution limit,
and a scale bar on a separate close-up, which sets the scale of that close-up only, unless two or more lengths carry it
over as above. Bars on several close-ups that disagree with each other once carried over are not conflicts; a length taken
from a third picture does not carry a bar over. A conflict gives 3 at most, with one exception: when anchor 5 holds and one of its lines runs along the
direction of the conflicting value, the lines outweigh a single conflicting statement; the score is 5 and the note names
the conflict. Assumed contact dimensions inside a device count as "a few widths assumed" under Electrical; contact
dimensions estimated from the picture, via positions and pad openings do not. "Interval" in Scale is half
the range over the value (+-): 3.73-3.82 around 3.77 is 1.2 %. "Feature width" in Placement is the
width on the picture (the larger of the drawn width and the picture's line width); regions outside the paper's
circuit (test or decorative structures) count when drawn. A mirrored region counts as placed by symmetry when a known
offset is left as is or it was not compared with the picture; when it was measured and fits after the picture's own
distortion is taken out, it counts as measured. The same holds for a region placed by pitch or a line fit: compared with the picture and fitting, it counts as measured; otherwise as placed by pitch. Any part of the circuit placed by estimate where the picture does not resolve it (hidden under an annotation, merged with a neighbour) is a region placed approximately, whatever its size; the note says how many. The main devices in Geometry are the device kinds that carry the chip's function; when the defining dimension of one of them (a coupler width, a ring radius) is assumed, anchor 4 does not hold. An edge coupler drawn up to the picture edge is not withheld when only its
facet lies outside; the note says so. A coupler left out as a whole is an end part withheld. Completeness counts netlist
entries as they are, also when one entry stands for a layer or a part repeated in many devices; the note says what it
covers. A width detail the picture does not resolve (a taper) on a
guide drawn continuous counts under geometry, not as a withheld part of the optical path. "Audits passed" means fidelity and structure audits
whose high findings were fixed and the fixes checked (by a re-audit or the coordinator); level 5 also needs a final
audit after the fixes. "Reviewed" means the layout author looked at the published chip and his reports were fixed.

| Dimension | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|
| Scale | two or more independent stated lines (scale bar, stated die size, stated lengths or pitches) agree, interval 2 % or tighter | one stated line, interval 5 % or tighter, no stated value in conflict | a stated value conflicts with the scale used, or interval 5-10 % | assumed physical sizes only (pads, bond wires, typical waveguides), or interval 10-20 % | no scale evidence, or interval wider than 20 % |
| Placement | every drawn feature sits on its measured anchor; overlays and audits found no offset above about one feature width | small offsets found and fixed; residual offsets below one feature width | some regions placed approximately (by symmetry or pitch) | regions placed where the picture does not resolve them | placement not checked against the picture |
| Device geometry | the main devices' dimensions are stated by the source | most stated, the rest measured on the picture; a few minor parts (tapers, gaps, terminations) assumed | mostly measured on the picture | many dimensions assumed (tool defaults, typical values) | mostly assumed |
| Optical connectivity | every optical chain connects end to end and matches the stated topology; strict connectivity check clean; nothing on the optical path withheld | topology complete in the netlist and drawn chains continuous; a few links assumed with a stated reason, or end parts (facet couplers and their leads) withheld | some links assumed by symmetry or convention, or parts inside the chains withheld | topology partly unknown, or chains broken in the netlist | topology not established |
| Electrical | every electrical I/O traced from device to pad and drawn; nothing on the metal withheld (a feature drawn by interpretation counts when an audit accepted it; a back-side or substrate contact, or a contact neither stated nor visible, is not an electrical I/O) | drawn, with a few short joints, small metal features or devices withheld, or a few widths assumed | partly drawn; the rest withheld with specific reasons | mostly withheld, or represented in the netlist only | not represented |
| Completeness | 98 % or more of the netlist components drawn (LVS match exact, alias or geometry; withheld and unmatched count as not drawn) | 90-98 % | 75-90 % | 50-75 % | under 50 % |
| Review | fidelity, structure and final audits passed; owner reviewed, no open issue | audits passed; owner feedback addressed; minor open items | audits passed; not yet reviewed by the owner, or known open defects | partly audited | not audited |

## File

```yaml
# pic_layouts/chips/<slug>/scorecard.yaml
rubric: 1
date: 2026-12-13            # date of scoring (ISO)
scores:
  scale:        {score: 4, note: one plain-word line, what the score rests on}
  placement:    {score: 4, note: ...}
  geometry:     {score: 4, note: ...}
  optical:      {score: 5, note: ...}
  electrical:   {score: 3, note: ...}
  completeness: {score: 4, note: ...}
  review:       {score: 4, note: ...}
basis:                      # internal references (DevLogs, audits, session dates); not shipped
  - ...
```

Notes are plain words, one line each (about 100 characters at most), no internal ids, decision ids or DevLog
references; `basis` holds those.
