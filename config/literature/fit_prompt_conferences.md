# Atlas-fit pass for scored conference records (DevLog-043 D1768)

Runs after scoring (`scoring_prompt_conferences.md`) on every scored row with score 6 or more. It adds two keys to the
row in `out_batch_NN.jsonl` and changes nothing else: `fit` (integer 0-3) and `talk_route` (boolean). The selection
(`scripts/conf_prefilter.py select`) ranks by score, then `fit`; a row at score 6 with `fit` 3 and an abstract is
eligible.

`fit` says how central the record is to this atlas: integrated-photonics components, optical interconnects and photonic
packaging. Judge from the record (title, abstract, venue, session), not from the score.

- 3, core: hardware for optical interconnects and transceivers: transceivers, optical engines and links with the
  authors' own hardware; co-packaged optics, optical I/O chiplets, linear-drive optics; modulators, photodetectors and
  laser sources (DFB / DBR arrays, external laser sources, comb sources for WDM links, SOAs, interconnect VCSELs) at
  100G+ per lane or for WDM interconnects; optical circuit switches and switch fabrics; photonic packaging (fiber attach,
  optical interposers and polymer / glass waveguides, PIC / EIC bonding, laser attach, connectors, reliability of
  optical modules); drivers, TIAs and SerDes measured with optics; WDM passive parts (ring / AWG / filter multiplexers)
  shown in an interconnect context.
- 2, component: other integrated-photonics components with their own measured metrics: couplers, splitters, resonators,
  filters, polarization parts, crossings, phase shifters, waveguide and platform loss, integrated lasers, modulators and
  photodetectors outside an interconnect context, integrated amplifiers and isolators.
- 1, medium: quantum, sensing, LiDAR / optical phased arrays, microwave photonics, photonic computing and nonlinear
  frequency generation on chips; optomechanics; fiber designs, fiber amplifiers and fiber lasers; free-space parts.
- 0, adjacent or out: application-level results, electronics without optics, imaging detectors, bulk lasers, anything
  the score already marks adjacent or out of scope.

`talk_route` true: an invited, tutorial or industry talk (often scored low with `review`) that states the speaker's own
data on co-packaged or linear-drive optics, optical I/O, hybrid bonding, module reliability or field operation. These go
to a separate list for the talk-ingest workflow, not into the top 500. Otherwise false.
