# EO modulator re-ingestion (gap-fill) batches `eo_gf_NN` (DevLog-021, 2026-12-02)

The EO modulator atlas was moved into this repo: its 521 device rows were converted mechanically into the
`modulator` family (`data/_staging/components/eo_mod/`: `components.csv`, `component_metrics.csv`,
`component_attributes.csv`, `pending.csv`). The converted values were audited in the EO atlas; the wide EO schema
could not hold everything (one ER, one IL, one Vpi per row; ranges, channels, other operating points and many results
only in the row notes). Each batch re-reads its papers and writes a patch that completes the rows. Read `SKILL.md`
(hard rules, Contracts v4-v7) first; this file adds the modulator rules and the batch mechanics. Rules here win over
the old hard rule 2 (modulators are now in scope).

## Inputs (read-only)

- Batch list: `data/_staging/components/eo_mod/gf/batches.csv` (batch, paper_id).
- Paper text: `references/eo/<paper_id>/text.md` (`<!-- page N -->`), page renders `figures/page_NN.png`, embedded
  images `figures/img_pNN_k.png`; supplements `references/eo/<paper_id>/supplement/text.md` where present.
  `li2026a` (OFC 2026 W1A.5) and `qiu2026` (OFC 2026 Th4B.3) have no PDF: their text is
  `../PlayGround/20260320_OFC/extracted_text/W1A.5-*.md` and `Th4B.3-*.md` (no page markers: locators `p.~N` from the
  nearest preceding `_page_K_` image reference, N = K + 1, or `pNA`, as for OFC sources, D4).
- Converted rows of your papers in `eo_mod/*.csv` (`source_id` `eo:<paper_id>`; modulator ids
  `cmp_<paper_id>_mod_<suffix>`; `host_device_ids` = the original EO device id).
- `eo_mod/basis_conflicts.csv`: converted rows whose EO evidence basis differs from the EO row-level basis (task 6).
- `eo_mod/pending.csv`: EO values that were not converted because their evidence locator names no main-text page
  (supplement, figure-only, OFC text) or because they were derived from such inputs.
- The original EO row and evidence: `data/eo/devices.csv` (notes column), `data/eo/evidence/<paper_id>.yaml`,
  conventions in `data/eo/devices.schema.yaml` header (a)-(gg): Vpi frequency split at 1 GHz (m), bandwidth bounds (c),
  optical power (w), figure reading (aa). They stay binding.
- Side components already merged for your papers: `data/components/components.csv` rows with `source_id`
  `eo:<paper_id>` and no `_mod_` in the id (non-modulator parts: couplers, rings for loss, lasers, PDs, ...). The
  `cmp_<paper_id>_mod_*` rows in `data/components` are a preliminary merge of `eo_mod`; patch the `eo_mod` rows only.
- Registry: `data/schema/component_parameters.yaml` (family `modulator`, its parameters and the `attributes:`
  block), `data/schema/components.schema.yaml`, `data/registry/organizations.csv` + `org_aliases.csv`.

## Modulator rules (D1000-D1011)

- One component row per EO device row (drive configuration / Vpi convention). Other operating points of the same row
  (other wavelength, bias, temperature, frequency, channel, data format) are extra metric rows with conditions, never
  new components. A sibling design the EO row did not hold (different length, gap) is a new component
  `cmp_<paper_id>_mod_<label>` only when the paper reports its own performance.
- Parameters: `v_pi_v` (dc or <= 1 GHz, frequency in condition), `v_pi_rf_v` (> 1 GHz), `vpi_l_v_cm`,
  `vpi_l_rf_v_cm`, `bw3db_ghz` (condition "referenced to 1 GHz", "measured to 67 GHz"; `method` eo_s21 / sideband /
  link_eoe / photon_lifetime_estimate / optical_linewidth / indirect / unspecified), `bw6db_ghz`, `eo_rolloff_db`
  (condition "at X GHz"), `insertion_loss_db` (scope device_total / per_component for a phase section /
  on_chip_excess / fiber_to_fiber / de_embedded / unspecified; ref_plane), `extinction_db` (static dc or resonance
  dip; type in condition), `dynamic_extinction_db` (eye ER at the stated rate / format / swing), `drive_vpp_v`,
  `symbol_rate_gbd`, `data_rate_gbps`, `net_data_rate_gbps` (format, criterion, FEC in condition; one row per format
  or rate result that the paper reports as a result), `energy_pj_per_bit`, `r_eff_pm_per_v`, `rf_loss_db_per_cm`,
  `z0_ohm`, `n_rf`, `group_index`, `capacitance_ff`, `q_loaded`, `fsr_nm`, `tuning_efficiency_pm_per_v`,
  `power_handling_dbm`, `prop_loss_db_per_cm`; geometry `length_um`, `eo_film_thickness_nm`, `etch_depth_nm`,
  `slab_thickness_nm`, `width_nm` (condition "rib (top) width"), `sidewall_angle_deg`, `electrode_gap_um`,
  `signal_width_um`, `electrode_thickness_um`, `buffer_oxide_um`. A quantity with no registry parameter: report it as a
  registry gap (value, locator, proposed name and definition), do not force it into another parameter. Also allowed
  for modulators (added after the pilot): `radius_um`, `gap_nm` (ring-bus gap), `slot_width_nm`, `period_nm`,
  `crosstalk_db` (between array channels, which in condition), `delta_neff`, `photon_lifetime_ns`, `linewidth_pm`,
  `q_intrinsic`, `tuning_power_mw` (heater power of a ring tuner), `tdecq_db`, `oma_dbm`, `vpi_l_alpha_v_db`.
- Categorical facts are attributes (`component_attributes.csv`): eo_material, eo_effect, integration, electrode_type,
  drive, vpi_convention, temperature_class (enums) and crystal_cut, waveguide_orientation, electrode_metal, substrate,
  modulation_format, driver (text). Change one by delete + add.
- Row wavelength: converted performance rows carry the EO row's wavelength with `wavelength_inferred: true` and the
  note "wavelength from the device's operating wavelength". When the paper states the wavelength with the value, set
  `wavelength_inferred` to empty and drop that note sentence; when a value is at another wavelength, fix it.
- Unit conversions (D157 / D256): converted `length_um`, `energy_pj_per_bit` and `tuning_efficiency_pm_per_v` rows are
  `derived` with "unit converted from ... (basis of the stored value: X)" in notes. When the paper prints the stored
  unit form for the same quantity, set the basis rule 4 gives for that printed value (not blindly X) and cite that
  locator; otherwise leave them.
- Geometry basis (rule 4, D402): a dimension is `design_target` unless the paper measured it (SEM / AFM / profilometer,
  stated); purchased-wafer and film thicknesses are `design_target`. Converted geometry rows with `measured` for a
  design or nominal dimension are corrected.
- Shared facility named as the place of fabrication: the org is both fab and facility (D448).
- Modulation depth in % with no ER: ER = -10 log10(1 - depth), basis `derived`, formula and printed % in notes.
- Statistics over several devices (mean +/- spread of N devices): `statistic` mean (or median) with `n_samples`, the
  spread as a second row with `statistic` std (or a range as value / value_max with `statistic` range), as stated.
- Papers with no converted modulator row (material papers, reviews, EO transducers): enter a modulator row only when
  the paper reports a device-level modulation result of its own (Vpi / VpiL, EO bandwidth, ER, tuning efficiency of an
  EO-driven device, a data result); EO transducers with such values are `modulator.cavity`, their conversion
  efficiency and coupling rates are registry gaps (report). Material-only results (r33 of a film, index) and reviews:
  nothing entered, say so in the report.
- Basis, bounds, ranges, statistics: SKILL.md rules 4 and 7, D435 (fit beyond the data range -> author_estimate),
  D454. EO `qualifiers` became metric `qualifier`; a range the EO row held in notes becomes `value` + `value_max`.
- Values cited from earlier work, comparison tables and other papers are never entered (rule 3, D259 / D408).

## Tasks per paper

1. Read the whole text (and supplement), the converted rows, the EO notes and `pending.csv` rows.
2. Pending values: locate each; add it with a page locator (`p.N`, `p.N Supp. <label>` with N = page of the
   supplement `text.md`, or `p.~N` / `pNA` for the two OFC papers), or leave it out and say why in the report.
3. Completeness of the modulator rows: add every quantitative result the paper states for each row that the
   converted rows lack, ER (static and dynamic) and insertion loss first, then Vpi / VpiL at other frequencies or
   biases, bandwidth variants, data results per format, drive swing, energy, power handling, Q / FSR / tuning,
   temperature dependence, RF line values, geometry the paper states. Values the EO row kept only in its notes are
   entered.
4. Rows with no performance metric (`eo_gf_check.py` lists them): add their performance metrics; when the paper truly
   reports none for that row, `delete_components` with the reason.
5. Component fields per Contract v7: `fab_org_ids`, `facility_org_ids`, `process_name` (explicit statements only),
   `platform` when empty and stated, `core_material` when the converted text is wrong.
6. Basis conflicts: `eo_mod/basis_conflicts.csv` lists converted rows whose EO evidence basis differs from the EO
   row-level basis of the same quantity (the converter kept the evidence basis). Resolve each listed row of your
   papers at its locator under rule 4 (a value the paper prints from its own measurement is `measured`; a product or
   value printed with no stated origin is `author_estimate`; arithmetic you or the EO distiller did is `derived`) and
   record the decision in the report, changed or not.
7. Corrections: a converted value that disagrees with the paper at its locator is changed with a `metrics:` op (why +
   locator); a converted value with a wrong basis or scope likewise. Never silently.
8. Side components: non-modulator components of the paper with quantitative results that are neither in
   `data/components` nor in `eo_mod` are added (`add_components` + `add_metrics`, ids `cmp_<paper_id>_<label>`,
   `host_device_ids` = the EO device ids they serve), under SKILL.md rules.

## Output

- `data/_staging/components/eo_mod/gf/<batch>/patch.yaml` (patch format of `scripts/patch_component_staging.py`:
  `components`, `metrics`, `delete_metrics`, `delete_components`, `add_components`, `add_metrics`,
  `attributes` (set basis / locator / notes of one row, key `"<component_id>|<attribute>|<value>"`),
  `delete_attributes`, `add_attributes`; every op has `why` with the locator). New metric ids continue the component's
  numbering (`-m<max+1>`). Never edit the `eo_mod/*.csv` files, `pending.csv` or `data/`.
- `data/_staging/components/eo_mod/gf/<batch>/BATCH_REPORT.md`: per paper counts (metrics added / changed / deleted,
  components added / deleted), pending values resolved or left out (why), registry gaps (value, locator, proposed
  parameter), missing orgs (name as printed + locator + fab or facility), judgment calls. Final message 5-10 lines.
- Check until 0 errors for your papers: `env -u VIRTUAL_ENV uv run --offline python scripts/eo_gf_check.py <your
  patch.yaml> --papers <comma list>` (about 1 s; applies the patch twice to a scratch copy; the second run must report
  0 changes).

## Audit (fresh context, per batch)

Read-only on the distiller's patch. For every paper: page-1 title matches the source; every added or changed row at
its locator (figure renders for figure values); class, scope, basis (incl. D256), conditions, qualifiers, attributes;
fab / facility / process statements; misses (a stated modulator result still absent, ER and IL first); spot-check at
least 5 converted rows per paper at their locators. Output `DevLog/audits/<date>-<batch>-audit.md` (counts ok /
imprecise / wrong per added or changed row, misses, questions with a recommendation) and
`<batch>/audit_patch.yaml` (applied after `patch.yaml`; new metric ids continue after the distiller's). Check:
`eo_gf_check.py <batch>/patch.yaml <batch>/audit_patch.yaml --papers ...` to 0 errors.

## Disk (nearly full machine)

Never run `pytest`, `pnpm build` / `pnpm test`, `validate_db.py`, `merge_component_staging.py` or copies of `data/`
(each full test run copied `data/` into temp folders, 3.5 GB, and filled the disk on 2026-12-02). `eo_gf_check.py`
is the only check you need. Keep scratch files small; delete your crops / copies when done.

## Privacy and rights

Facts and locators only; no quotes beyond a few words; no e-mail addresses, street addresses or postal codes in any
output; no emoji; ISO dates; no network requests (`uv run --offline`); helper scripts in a private scratchpad folder
named after the batch.

## Rulings from the re-ingestion (DevLog-021 D1015-D1028), binding for later modulator batches

- A VpiL, product, average or net rate the paper prints as its own result is `measured`; arithmetic on the paper's own
  values (Vpi x length, film minus etch, OOK line rate as baud, lambda^2/c conversions) is `derived` with the formula in
  notes (rule 4); a printed value is never replaced by a recomputation.
- Calculated electrical limits (RC, velocity mismatch, a modelled load) are not `bw3db_ghz` (notes only); a bandwidth
  estimated from the photon lifetime / linewidth is `bw3db_ghz` with method `photon_lifetime_estimate`.
- A small-signal dT/T or modulation index is not an extinction ratio; a full-swing modulation depth m is
  ER = -10 log10(1 - m), derived.
- Source conflicts: empty with both readings in notes, unless a figure settles it or one reading is repeated (abstract,
  caption, summary) against a single other mention.
- Fab: a sentence naming the fabricating org, or first-person fabrication with all (or nearly all) authors at one org;
  a facility named as where the device was made is fab and facility (D448); staff thanked for assistance, a platform
  named, or a PDK foundry used only for the Si side of a heterogeneous device is not fab.
- An on-chip loss that subtracts a coupler loss of unstated origin is `author_estimate`.
- The buried oxide below the film is `box_thickness_um`; `buffer_oxide_um` is only the layer between waveguide and
  electrodes (say so in its note); an oxide between the core and a bonded film has no parameter (notes).
- Electrical rows (RF loss, Z0, n_rf, capacitance) carry no optical wavelength.
- Notes never carry decision ids, batch or audit ids, or EO lettered conventions.
- `bias_v`: reverse bias is negative (the atlas stores 350 of 355 reverse-bias rows that way); quote the source's wording.

