# Conference-paper scoring instructions (DevLog-043, LLM pass)

Extends `config/literature/scoring_prompt.md` (the journal / component rubric) for the conference scoping: rank the
papers of one conference year (OFC, ECOC, CLEO, CLEO-PR, ACP, IPC, Advanced Photonics Congress, Group IV / Silicon
Photonics, ISSCC, IEDM, VLSI, ECTC) by relevance to this atlas of optics / photonics / lasers / packaging for integrated
photonics and optical interconnects. The top papers per year are later read in full and their own measured results
entered with conditions and a page locator. Decide from the batch record only: `title`, `authors`, `institutions`,
`conf_name`, `venue`, `session`, `paper_code`, `abstract`, `topic_hits` (regex hints; they can be wrong). Do not browse.
Do not use outside knowledge to add facts about a paper; use domain knowledge only to interpret what the record says.

## Relevance tiers (what the points below encode)

- High (typically 8-10): the paper's own measured device, component, PIC, module or link-hardware result in
  integrated photonics:
  - lasers and laser sources: DFB / DBR / arrays, high-power CW sources, external / remote laser sources (ELS, ELSFP),
    comb sources, SOAs, heterogeneous / hybrid III-V on Si or SiN, VCSELs for interconnects;
  - modulators: microring, MZM, TFLN / LT, SiGe / EAM / EML, plasmonic, BTO, polymer;
  - photodetectors: Ge, III-V, APD, waveguide or high-speed vertical PDs for communication / integration;
  - passive PIC components: couplers, splitters, filters, WDM, resonators, crossings, polarization parts;
  - optical switches, switch fabrics and optical circuit switches (OCS);
  - optical interconnect transceivers and engines for datacenter / AI: co-packaged optics, optical I/O chiplets,
    linear-drive optics, DWDM microring links, 200G+/lane IM-DD and coherent-lite links;
  - electronic-photonic co-design of those links: drivers, TIAs, clocking and SerDes circuits measured with optics,
    EIC / PIC 3D stacks;
  - photonic packaging: fiber attach, optical interposers, glass / polymer waveguides, hybrid bonding of EIC / PIC,
    laser attach, reliability of optical modules.
- Medium (typically 4-7): advanced packaging that serves optics (2.5D / 3D integration where optics are named),
  integrated quantum / sensing / LiDAR / microwave-photonics / photonic-computing chips with component results,
  materials and platform loss results, fiber designs (hollow-core, multicore) with measured fiber results.
- Low / out (typically 0-3): fiber transmission and network experiments without a device result, DSP-only, network
  control / ML, electronic circuits and devices with no optical element (most of ISSCC / IEDM / VLSI / ECTC that reach
  scoring), CMOS image sensors and SPAD / ToF ranging-sensor ICs, photodetectors without a waveguide or
  communication context (imaging, UV, X-ray, material photoresponse; as in `scoring_prompt.md`), biophotonics / ultrafast / laser science / free-space
  physics without an integrated component, laser material processing, THz / mm-wave, reviews / tutorials / invited
  overviews (flag `is_review`).

## Classes (assign 0..n; first = primary; exact ids)

Use the class and subtype ids of `config/literature/scoring_prompt.md` (fiber_chip_coupler ... mode_converter) for the
components the record says were characterized. Modulators are not a class here: a modulator paper gets
`eo_modulator_main: true`, `conf_topic: modulator`, and classes only for other components it characterizes. A link or
transceiver paper lists the classes of the components it characterizes (laser, photodetector, wdm, ...) or none.
Out-of-scope papers get `classes: []`.

## conf_topic (exactly one; the paper's primary subject)

laser_source (lasers, comb sources, SOAs, external laser modules), modulator, photodetector, passive (couplers,
splitters, filters, WDM, resonators, polarization, waveguide components), switch_ocs (switches, switch fabrics, OCS,
programmable meshes), transceiver_link (transceivers, optical engines, CPO / optical I/O links, link demonstrations
with own hardware), eic_for_optics (drivers, TIAs, CDR / clocking, SerDes, DSP ASICs designed and measured for optical
links), packaging (fiber attach, optical interposers, glass / polymer waveguides in packages, hybrid bonding and
assembly of photonic chips, module reliability), platform (materials, waveguide loss, heterogeneous integration
platforms, fabrication processes), other (everything else, incl. out-of-scope papers).

## Score 0-10 = relevance to the atlas, from the points below

Points (from the record):
- measured +3: the paper's own fabricated device, chip, module, package or link hardware is characterized
  experimentally (lab transmission with commercial parts and a new algorithm is not "own hardware")
- dedicated +2: that hardware is the subject of the paper (not side data of a system, network or DSP experiment).
  For an electronic circuit (driver, TIA, CDR, retimer, DSP ASIC) only when the record states it was measured with
  optics or co-integrated with photonics; otherwise score it without `dedicated`
- numbers +2: the abstract states quantitative hardware metrics (dB, Gb/s, pJ/b, GHz, A/W, mW, nm, BER at a power)
- conditions +1: platform / material / process node, wavelength band or geometry is stated
- industrial +1: foundry / PDK / company / volume-process result, or a research-institute fab (imec, IME, Leti, AIM,
  IHP, CEA, Fraunhofer, ITRI); from institutions or the record text only
- record +1: the abstract claims a record or first demonstration of a hardware metric
Penalties:
- sim_only -3: design or simulation only, no fabricated hardware
- review -4: review, tutorial, invited overview, roadmap, perspective, panel summary (also `is_review: true`)
- system_level -2: transmission / network / sensing-system / DSP result whose hardware is not the paper's own subject
- adjacent -2: medium-tier subject with no component-level metric of its own: application-level demonstrations on
  quantum / sensing / photonic LiDAR / microwave-photonics / photonic-computing chips, packaging where optics is only
  named as an application, materials / platform without a device, fiber designs, fiber lasers / amplifiers. A chip or device in
  these areas that states its own measured component metrics (loss, Q, responsivity, bandwidth, efficiency, power,
  linewidth) takes no adjacent penalty and is scored like any other component paper.
  Calibration ruling (2026-12-18, after five batches): only metrics of an optical component lift the penalty: loss,
  Q, coupling, gain, optical output power, linewidth, responsivity, optical bandwidth, efficiency (incl. pair or
  conversion efficiency), dispersion, extinction, crosstalk, tuning range, switching time. Application-level metrics
  keep it: sensor sensitivity or detection limit, quantum-state figures (fidelity, purity, coincidence-to-accidental
  ratio), RF-domain system figures (phase noise, RF extinction, noise figure, filter resolution), oscillation
  dynamics. Free-space detector arrays and cameras (SNSPD or SPAD) are imaging photodetectors (out of scope); a
  single-photon detector device (waveguide-coupled or a discrete Ge-on-Si / InGaAs SPAD with its own metrics) is in
  scope. "Proposed ... achieving" with no measurement stated is not `measured`.
  Measured reading (2026-12-18, corrects an over-strict brief): conference abstracts say "we present / report /
  introduce / demonstrate" for fabricated hardware. A device, chip or link with stated performance figures (Q,
  bandwidth, baud rate, linewidth, responsivity, loss, power) is `measured` unless the record says design,
  simulation, model, concept or proposal; "propose" alone with figures and no fabrication or experiment word is
  not measured.
  Fiber ruling (2026-12-18, after 23 batches): fiber items are medium tier. A fiber design, splice, fiber laser or
  fiber comb with its own measured metrics takes no adjacent penalty but scores at most 7. A doped, Raman or
  parametric fiber amplifier stating its own gain or noise figure takes no adjacent penalty and is capped at 7 too
  (selection audit 2026-12-19); distributed amplification in transmission fiber is `system_level`. Ultrafast, mode-locked or spectroscopy fiber lasers and combs (Mamyshev, ring-down, metrology combs)
  are laser science: the adjacent penalty stays.
  To apply the cap keep every true flag and add `"cap": 7` to the line; the score is then min(7, sum).
  Consistency ruling (2026-12-18, after the 2026 batches): (1) packaging whose subject is a photonic die or an
  optical connection (PIC or laser bonding, fiber attach, optical interposer) is high tier even when its metrics are
  mechanical or thermal; packaging of electrical parts that only serves optics (TSV / TGV RF tests, electrical
  die-to-die attach for CPO) is adjacent. (2) Free-space metasurfaces, bulk optics and bulk (non-fiber,
  non-integrated) lasers are not this atlas: metasurfaces and bulk optics keep the adjacent penalty whatever their
  metrics; bulk lasers are laser science (out). (3) An industrial platform paper (optical I/O, photonic fabric, CPO
  engine) that reports its own measured link hardware is `dedicated` and not a review. (4) Hardware is the authors'
  own when the authors' institution makes that device class (a laser maker's link with its own lasers); otherwise
  the system_level penalty stays. (5) A UTC photodiode used as a THz emitter is adjacent (THz application).
  Micro-LED ruling (2026-12-19): a micro-LED or micro-LED array used as a transmitter for a chip-to-chip or
  short-reach guided link (fiber, fiber bundle, imaging fiber, waveguide) is high tier with no penalty; free-space
  visible-light communication (VLC / LiFi) links are adjacent; micro-LED displays are out (displays).
- out_of_scope -10: no optical element in the result (pure electronics, RF / THz, power devices, memory, logic), or
  optics outside this atlas (biophotonics without a photonic chip, ultrafast / attosecond / strong-field science, free-space quantum optics
  without a chip, laser material processing, fiber sensors, displays, CMOS image sensors, SPAD /
  ToF ranging-sensor ICs, imaging / UV / X-ray photodetectors)
score = clamp(sum, 0, 10).

Title-only records (empty `abstract`, e.g. table-of-contents units ECOC 2016 / 2022 / 2024, ACP 2019, VLSI Technology
2021, some ACP 2026 records): score from title, venue, session and paper code. Give `measured` only when the title
names a demonstration / experiment / fabricated device ("demonstration of", "a 112 Gb/s ... transmitter", "measured");
`numbers` when the title itself states a hardware metric; `conditions` when it names the platform or band. Do not
assume content beyond the title; start the rationale with "title only:".

## Output: one JSON object per input record, one per line (JSONL), same order, same uid

{"uid": "...", "conf": "<conf of the input>", "classes": ["..."], "subtypes": ["class.subtype"], "platform": "...",
 "band": "...", "conf_topic": "...", "score": 0,
 "c": {"measured":0,"dedicated":0,"numbers":0,"conditions":0,"industrial":0,"record":0,"sim_only":0,"review":0,"system_level":0,"adjacent":0,"out_of_scope":0},
 "rationale": "<= 20 words: which hardware, which metrics the record states; no praise",
 "is_review": false, "eo_modulator_main": false, "industrial": false, "record_claim": null}

- `platform`, `band`, `subtypes`, `record_claim`: as in `scoring_prompt.md` (platform enum: soi, sin, tfln, lt, inp,
  gaas_algaas, aln, ta2o5, sic, diamond, polymer, al2o3, silica_plc, ge_sige, bto, chalcogenide, hybrid, other,
  unstated; band enum: O, C, L, multi, visible, uv, mid_ir, nir_other, unstated). CMOS-only EICs and fiber papers use
  `other`; VCSELs `gaas_algaas`; 850-1060 nm is `nir_other`.
- Rationale: plain words, only what the record says; name no company or product the record does not name.
- Validation: `uv run --offline python scripts/conf_prefilter.py check --year <year>` (uid set, enums, class ids, score
  = clamp of the points, rationale length).
