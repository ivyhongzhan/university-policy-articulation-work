# Making Information Actionable Across Platforms, Institutions, and Peer Networks: Articulation Work Among Chinese International Students

**Hong Zhan** ([ORCID: 0009-0002-1862-0913](https://orcid.org/0009-0002-1862-0913))  
*Under review at Proceedings of the ACM on Human-Computer Interaction (PACM HCI, CSCW)*  
License: [CC BY 4.0](./LICENSE)

- **Manuscript PDF**: [`paper.pdf`](./paper.pdf)
- **Zenodo Archive**: https://doi.org/10.5281/zenodo.24977012
- **Project Page**: https://ivyhongzhan.github.io/research/masters/
- **Codebook Validation Toolkit**: https://github.com/ivyhongzhan/msc-qualitative-analysis-toolkit

Deidentified supplementary materials for *Making Information Actionable Across Platforms, Institutions, and Peer Networks: Articulation Work Among Chinese International Students*.

## Overview

International students can find accurate documents and still remain unsure how a rule applies to their case or what step to take next. Drawing on **15 Mandarin interviews** (about 60 minutes each, conducted between February and September 2023) with Chinese students at a UK university (11 master's students in their first year in the UK and 4 undergraduates in years two and three), this study examines **55 firsthand information episodes** (36 university and academic episodes and 19 everyday service episodes; 29 involving active interpersonal participation) and **13 cautionary accounts**.

Using *situational relevance*, *cognitive authority*, and *articulation work*, the paper separates two evaluative judgments about information (**credibility** and **case-specific applicability**) from the task-level condition of **actionability**, and distinguishes individual from cooperative articulation work across three areas:

1. **Dividing questions across sources**: Students used Chinese social platforms (Xiaohongshu, Zhihu, Bilibili, Douyin, Weibo) to find opportunities and everyday terms while filtering out promotional posts (*ruanguang* and *yinliu*), checked university handbooks and UK public portals (GOV.UK, NHS, HMRC, DVSA, local council pages) for formal rules, and contacted staff or peers when an individual case remained unclear.
2. **Resolving terminology, missing conditions, and repeated claims**: Participants worked around broad Chinese terms that grouped distinct procedures together (such as Basic vs. Enhanced DBS, prior consent vs. post study debriefing, or different workshop tools) and literal English translations that missed official terms (*COSHH*, *burden of proof*, *repeat prescriptions*, *Travel Grant*), recovered missing dates or cohort rules, and checked whether claims repeated across platforms came from a single source.
3. **Peer help and the social costs of asking**: Peers helped diagnose local system quirks, locate primary documents, review drafts, and translate terms, while concerns over exposing basic knowledge gaps, imposing on busy peers, or revealing interest in a competitive opportunity shaped when students asked for help.

## Contents

Raw audio recordings, full Mandarin transcripts, group chat logs, and university identifiers are kept private under ethics approval.

| File | Description | Scope |
| :--- | :--- | :--- |
| [`S1_Interview_Guide.md`](./S1_Interview_Guide.md) | Bilingual (English and Mandarin) interview guide | 5 parts, 9 question prompts |
| [`S2_Participant_Characteristics.csv`](./S2_Participant_Characteristics.csv) | Anonymized participant summary (`P01` to `P15`) | 15 participants (11 Master's, 4 Undergraduates) |
| [`S3_Coding_Framework.md`](./S3_Coding_Framework.md) | Analytic definitions and three NVivo code families | `Source_Allocation`, `Repair_Work`, `Peer_Articulation` |
| [`S4_First_Hand_Episodes_Matrix.csv`](./S4_First_Hand_Episodes_Matrix.csv) | Episode matrix of firsthand tasks | 55 firsthand episodes |
| [`S5_Cautionary_Accounts_Matrix.csv`](./S5_Cautionary_Accounts_Matrix.csv) | Matrix of cautionary stories about peers or roommates | 13 accounts across 12 narrators |
| [`verify_package.py`](./verify_package.py) | Python verification script checking CSV schemas, counts, and SHA256 hashes | Python 3.9+ |

## CSV columns

- **`S2_Participant_Characteristics.csv`** (15 rows): `Participant_ID`, `Degree_Stage`, `Discipline`, `Time_in_UK`, `First_Hand_Episodes_Count` (sums to 55), `Cautionary_Accounts_Count` (sums to 13), `Primary_Sources_Discussed`.
- **`S4_First_Hand_Episodes_Matrix.csv`** (55 rows): `Episode_ID`, `Participant_ID`, `Task_Domain`, `Concrete_Task`, `Initial_Source`, `Prompting_Uncertainty_or_Barrier`, `Consultation_Pathway`, `Interpersonal_Involvement`, `Social_Cost_of_Asking`, `Interim_Outcome`.
- **`S5_Cautionary_Accounts_Matrix.csv`** (13 rows): `Account_ID`, `Narrator_Participant_ID`, `Task_Domain`, `Reported_Third_Party_Task`, `Initial_Source_Reported`, `Unresolved_Gap_or_Omitted_Check`, `Reported_Pathway`, `Peer_Intervention`, `Reported_Barrier_to_Asking`, `Reported_Consequence`.

## Verification

```bash
python3 verify_package.py
```

## Citation

```bibtex
@unpublished{zhan2026articulation,
  title  = {Making Information Actionable Across Platforms, Institutions, and Peer Networks: Articulation Work Among Chinese International Students},
  author = {Zhan, Hong},
  year   = {2026},
  note   = {Under review at Proceedings of the ACM on Human-Computer Interaction (CSCW)}
}
```
