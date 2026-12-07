# VI Systems literature and identity review (2026-12-07)

Refs [issue #2](https://github.com/jwt625/photonics-atlas/issues/2).
This contribution supplies retrieval candidates and source-backed naming corrections.
It does not mark any new paper as retrieved, distilled or audited, and does not add
unreviewed performance numbers to the public component tables.

## Queued papers

Ten DOI-identified works are appended to `cache_list.csv` and `retrieval_queue.csv`
on day 248. Existing rows, ranks, routes, dates, sessions and statuses are unchanged.
The new date is the review date, not a promise of retrieval. Scores and record-claim
fields are blank: these are manual curator additions, not LLM-scored records.
`config/literature/curation/vi_systems.yaml` records replayable beyond-budget adds.
Titles, author endpoints and publication years were checked against Crossref's
publisher-deposited metadata and the linked publisher pages. Publication years refer
to the bibliographic work, not the date of the LinkedIn announcement.

| paper_id | Work | DOI |
| --- | --- | --- |
| ledentsov2021 | Serial data transmission at 224 Gbit/s applying directly modulated 850 and 910 nm VCSELs | [10.1049/ell2.12236](https://doi.org/10.1049/ell2.12236) |
| chen2026d | Investigation of Chirp–Fiber Dispersion Interaction of 850 nm and 880 nm Self-Injection-Locked VCSELs and Extended Reach Data Transmission over Standard Single-Mode Fiber | [10.3390/photonics13090843](https://doi.org/10.3390/photonics13090843) |
| ledentsov2026 | Control over self-injection locking regime by dielectric patterning in coherent multi-aperture VCSELs | [10.1364/OE.609191](https://doi.org/10.1364/OE.609191) |
| deadelsburgettmayer2026 | Interplay of the Lineshape and the Modulation Response in Self-Injection Locked Coupled-Cavity VCSELs | [10.1049/ell2.70768](https://doi.org/10.1049/ell2.70768) |
| ledentsov2025 | Intrinsic Modulation Response and Electrical Parasitics in Oxide-confined Vertical-Cavity Surface-Emitting Lasers Based on Single or Multiple Apertures | [10.1049/ell2.70234](https://doi.org/10.1049/ell2.70234) |
| hu2025d | Coherent CW THz generation with a coupled-cavity mini-array VCSEL | [10.1049/ell2.70146](https://doi.org/10.1049/ell2.70146) |
| ledentsov2025a | Single mesa multiaperture VCSELs for high data rate transmission over multimode fiber | [10.1117/12.3038844](https://doi.org/10.1117/12.3038844) |
| kazemi2025 | Achieving 70 Gb/s Over a VCSEL-Based Optical Wireless Link Using a Multi-Mode Fiber-Coupled Receiver | [10.1109/JLT.2025.3618798](https://doi.org/10.1109/JLT.2025.3618798) |
| ledentsov2025b | VCSELs: Influence of Design on Performance and Data Transmission over Multi-Mode and Single-Mode Fibers | [10.3390/photonics12101037](https://doi.org/10.3390/photonics12101037) |
| chorchos2025 | 850 nm Multiaperture Vertical Cavity Surface Emitting Lasers: Equivalent Circuit Modeling, Intrinsic Response, Transmission Performance and Comparison to Standard VCSEL Design | [10.1109/JLT.2025.3538126](https://doi.org/10.1109/JLT.2025.3538126) |

For `kazemi2025`, [arXiv 2506.18864](https://arxiv.org/abs/2506.18864) is a retrieval
copy of the journal work, not a second candidate. The review paper and SPIE paper
can overlap primary journal measurements: check for duplication during distillation.
The 224 Gbit/s work needs its modulation format, gross rate, link length and FEC
assumptions preserved; wireless results need optical power, distance and BER context.
Distinguish measured bandwidth from de-embedded intrinsic bandwidth or predictions.

## Discovery provenance

Eight additions beyond the two initially proposed new journal papers were identified
while reviewing public LinkedIn posts and following their publisher/company links:

- [Nikolay Ledentsov's four-paper post](https://www.linkedin.com/posts/nikolay-ledentsov-9791ab_single-mesa-multiaperture-vcsels-for-high-activity-7319078112606994432-0jrR)
  links the SPIE single-mesa paper, equivalent-circuit paper, intrinsic-response paper
  and coherent-THz paper.
- [Dielectric-patterning post](https://www.linkedin.com/posts/nikolay-ledentsov-9791ab_optics-express-vol-34-issue-19-pp-35941-activity-7505593620524257283-3yds)
  and [the matching company announcement](https://v-i-systems.com/2026/11/20/dielectric-patterning-self-injection-locking-multi-aperture-vcsels/).
- [Lineshape announcement](https://v-i-systems.com/2026/11/20/lineshape-modulation-response-self-injection-locked-coupled-cavity-vcsels/)
  links the paper and Nikolay Ledentsov's LinkedIn announcement.
- [Coauthor's 70 Gb/s announcement](https://www.linkedin.com/posts/hossein-kazemi-15844469_achieving-70gbs-over-a-vcsel-based-optical-activity-7384191796601487360-koEB),
  supported by the [Cambridge LRDC report](https://www.lifi-centre.com/experimental-proof-of-concept-demonstrates-vast-potential-of-next-generation-lifi-for-expanding-bandwidth-capacity/).
- The [2025 Photonics overview](https://www.mdpi.com/2304-6732/12/10/1037) was found
  while checking those publications and is included for context/reference discovery.

LinkedIn is discovery provenance, not the evidence for component measurements or
person identity. This is a targeted public-post review, not an exhaustive bibliography.
Announcements of Photonics West 2027 talks are not treated as published results.

## Existing source and manual follow-up

- `ofc2026:M3H.2` already exists in `data/registry/sources.csv`:
  **Demonstrating 80 Gb/s Optical Wireless Communication Using a Multi-Aperture VCSEL
  and a Multi-Mode Fiber-Coupled Receiver for Next-Generation LiFi Connectivity**,
  [10.1364/OFC.2026.M3H.2](https://opg.optica.org/abstract.cfm?URI=OFC-2026-M3H.2).
  Retrieve/audit against this existing source when adding device results; do not
  register a second `lit:` identity just to queue it. Its full text was not retrieved
  for this contribution.
- **Record 200-Gbps PAM6 Transmission over 200-m MMF Enabled by an 850-nm Single-Mode
  Multiaperture VCSEL**, Chen Cheng et al., ACP 2026, paper **ACP2026-0630-66**:
  [company report](https://v-i-systems.com/2026/11/20/record-200-gbps-pam6-transmission-200-m-mmf/)
  and [conference abstract booklet](https://www.acpconf.com/uploads/common/2026-10-31/file/1793453310569_qx3x65nv.pdf#page=171).
  **Pending manual bibliographic/full-text verification:** no article DOI has been
  confirmed. Do not invent a DOI, register the entire abstract booklet as the paper,
  or pass it to the DOI/arXiv curator-add resolver. The company report attributes
  the experiment to academic collaborators using VIS VCSEL/photodetector modules;
  preserve supplier versus experimental-author roles.

## Naming corrections

The [official website](https://v-i-systems.com/) uses **VI Systems GmbH** and
**VI Systems**. Keep `org_vertically_integrated_systems` and its ROR/QID unchanged;
retain **Vertically Integrated Systems** as an alias. The change is replayable through
`config/registry_corrections.yaml`.

The publisher's **Author Affiliations** section for OFC M3H.2 distinguishes author
4 (**Nikolay Ledentsov, Jr.**) from author 6 (**Nikolay Ledentsov**), although the
headline/imported metadata omit Jr. `config/people_name_corrections.yaml` applies
that exact source-slot correction before each people build. It preserves original
metadata spellings/locators and the existing person/observation IDs. The committed
snapshot updates the junior display name and documents both author positions.

No person merge, visibility promotion, career claim or ORCID assignment is made.
In particular, the review-only `person_nikolay_n_ledentsov` remains review-only.
ORCID metadata need a separate check: [ell2.70234](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/ell2.70234)
associates 0000-0003-4854-9476 with the printed senior name, whereas
[ell2.70146](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/ell2.70146) and
the publisher-deposited [JLT.2025.3538126 metadata](https://api.crossref.org/works/10.1109/JLT.2025.3538126)
support the distinction noted in issue #2. Names alone should not propagate an ORCID.

Keep issue #2 open after this PR: full-text retrieval, component distillation/audit,
ACP verification and the remaining identity review are still outstanding.
