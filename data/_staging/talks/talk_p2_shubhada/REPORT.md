# REPORT: repp2026_3_1_shubhada (talk_p2_shubhada)

Extractor report, saved by the coordinator (D1549).

Dry run: errors 0 (findings 8, citations 5). There are no warnings for this talk after f02 was cut to 258 characters. Slide renders made at 400 dpi in scratch were deleted after use.

Verbatim check:
- No finding text shares 12 or more consecutive words with text.md.
- The citations `printed` field for r02-r04 repeats the cited works' titles as printed.

## Counts

- **By kind:**
  - design_rule 4 (f03, f06, f07, f08)
  - design_for_test 1 (f05)
  - performance_value 1 (f04)
  - roadmap 1 (f01)
  - lesson 1 (f02)
- **By basis:** speaker_statement 7, relayed 1 (f04, NVIDIA blog: 2 continuous-wave lasers per 1.6 Tb/s link).
- **Citations:** 5, all unresolved, none in the registry.
  - r03 (Lalovic, thermal annealing in silicon photonics ring modulators, Journal of Instrumentation) is routed to lit_queue.
  - r01 (NVIDIA technical blog), r02 (Cinch, forward error correction for aerospace optical links), r04 (FEC primer) and r05 (FiberMall, Intel pluggable optical connectors) are routed to none.
- **Links without `cited`:** f06, f07 and f08 are speaker_statement rows. Their `citation_id` points to the work their illustrating figure comes from, and `cited` is empty.

## Slides skipped

- **1-3:** organizer and speaker introduction.
- **4 and 27:** title and thank-you.
- **5-9, 13-15, 21, 26:** nature analogy, framework diagrams and section transitions, with no optical content.
- **12:**
  - The slide names the electronic IC and the photonic IC among the levels.
  - Its co-packaged optics picture is marked AI-generated.
  - Not entered: the f02 lesson and the optical row of each layer already cover it.
- **22-25:** generic electronics; listed under packaging-atlas items.
- **8:** the acknowledgement of a person is not a cited work. No row was made, and the name is not copied.

## Values not entered

- **Slide 17:** a relayed, generic BER-versus-SNR chart with PAM4 / PAM8 / PAM16 at 20 / 25 / 30 dB for BER 1e-4. It is not used for a reliability argument; f05 notes mention it.
- **Slide 16:** the inset prints "4dB (Substrate)" for co-packaged optics and does not define it. Kept in f04 notes only.
- **Slide 19:** the pre-FEC BER threshold is named, but no value is printed.
- **Slide 10:** no year is printed per item. The positions on the timeline are given only in f01 notes.

## Missing standards and organizations

- **Standards:** none printed.
- **Organizations:** QuRIuS Consultancy (printed as QuRIuS LLC) has no organization in the registry.

## Judgment calls

- **f01:** one timeline row, as in Chambers f01.
- **f02:** one lesson for the stress-vector slide.
- **f04:** a relayed count with an empty unit.
- **f06:** the slide says thermal tuning for the micro-ring modulator, while the cited paper's title is about thermal annealing. The mismatch is noted.
- **f08:** families fiber_chip_coupler;laser.
- **Summary:** accurate; kept unchanged.

## Component-metric candidates

None. The talk shows no measured device data.

## Packaging-atlas items (no optical part)

- **Slide 10:** semiconductor and packaging timeline, 1998-2030.
  - Nodes from 180 nm to 1 nm.
  - Packaging: system in package (SiP), 2.5D redistribution layer (RDL), CoWoS, EMIB, 3D silicon stacking, panel-level packaging.
  - Devices and materials: gate-all-around (GAA), complementary FET (CFET), 2D materials.
- **Slide 11:** stress vectors.
  - Silicon and interconnect scaling down, panel size up.
  - Multi-die, 2.5D and 3D.
  - Space, quantum cryostats, autonomy, reduced field servicing.
- **Slide 16:** layer 1 redundancy (passive, built-in protection).
  - Spare cores, lockstep and memory mirroring.
  - Redundant or non-critical ball grid array (BGA) balls, bumps and vias.
  - N+1 voltage regulators, on-package capacitors and dual fans.
- **Slides 17-19:** layer 2 (fast automatic response that does not diagnose the cause), mechanical and thermal entries.
  - Strain and crack-detection sensors.
  - Load re-routing across bumps.
  - Piezo or MEMS actuation.
  - On-die thermal sensors and hotspot migration.
- **Slide 20:** layer 3 (diagnosis-driven) hot servicing of modules, fans, power supplies, voltage regulators and coolant pumps.
- **Slide 22:** resilience model.
  - A rack holds 2 CPUs, 8 GPUs, 64 HBM, 32 DIMMs and 4 SSDs.
  - The fleet is 250 racks, 1000 nodes and 8000 VMs, aged 0-2 years.
  - The resilience index is the annual interrupt rate with resilience divided by the rate without.
  - It rises from 45 % to 70 % when error detection for GPU, HBM and DIMM goes from 50 % to 90 %.
  - It reaches 81 % when HBM self-correction also goes from 50 % to 90 %.
- **Slides 23-24:** execution examples.
  - ECC escalation to link retraining.
  - Frequency scale-back.
  - An electromigration current anomaly leading to re-routing.
  - Chiplet throttling coordination.
  - A latent defect in monitoring circuitry.
  - A single-event upset in a control register.
- **Slide 25:** call to action.
  - A framework with its trade-offs.
  - Resilience as a design requirement.
  - Execution audits by fault injection.
  - Field telemetry for physics-informed models and digital twins.
  - Autonomous servicing.
  - Shared metrics and test methods.

## Text-layer problems

- **Slide 10:** timeline labels are scrambled.
- **Slides 17 and 19:** the "Optical" row label is detached from its row.
- **Slide 16:** a caption is split across lines.
- **Slides 16-17:** the inset values appear only in the pictures.
