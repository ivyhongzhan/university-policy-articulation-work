# Making University Policies Actionable Through Collaborative Articulation Work Among Chinese International Students

**Hong Zhan** · Independent Researcher ([ORCID: 0009-0002-1862-0913](https://orcid.org/0009-0002-1862-0913))  
*Sole-author manuscript under review at Proceedings of the ACM on Human-Computer Interaction (PACM HCI, CSCW)*  
License: [CC BY 4.0](./LICENSE)

- **Manuscript PDF**: [`paper.pdf`](./paper.pdf)
- **Zenodo Archival Record (DOI)**: https://doi.org/10.5281/zenodo.24977012 (All-version DOI: https://doi.org/10.5281/zenodo.24977011)
- **Project page**: https://ivyhongzhan.github.io/research/masters/
- **Companion Python validation toolkit**: https://github.com/ivyhongzhan/msc-qualitative-analysis-toolkit

This repository holds the de-identified supplementary replication materials for *Making University Policies Actionable Through Collaborative Articulation Work Among Chinese International Students*.

---

## Study overview

International students can find credible information and still not know whether they can act on it. Based on **15 semi-structured Mandarin interviews** (~60 minutes each, conducted between February and September 2023) with full-time Chinese students at one UK university (11 one-year master's students resident `<1 year`; 4 undergraduates resident `2–3 years`), this study analyzes **55 first-hand information episodes** alongside **13 secondhand cautionary accounts**.

Using *situational relevance*, *cognitive authority*, and *articulation work*, the analysis distinguishes three judgments within episodes—**credibility**, **personal applicability**, and **actionability**—and traces:
1. **Allocating questions across sources**: How students use Chinese-language social platforms (Xiaohongshu, Zhihu, Bilibili, Douyin, Weibo) to discover opportunities and experiential vocabulary while screening promotional cues (*ruanguang* and *yinliu*), consult institutional documents and UK public portals (GOV.UK, NHS, HMRC, DVSA, council webpages) to verify thresholds, and approach staff or peers when individual coverage remains open or contested.
2. **Repairing terminology, scope, and provenance**: How students repair broad vernacular labels that collapse distinct institutional procedures (e.g., Basic vs. Enhanced DBS; prior informed consent vs. post-experiment debriefing; fiber vs. CO2 laser cutter) and literal English translations that miss institutional terms (*COSHH*, *burden of proof*, *repeat prescriptions*, *Travel Grant*); restore detached temporal, jurisdictional, or cohort conditions; and evaluate multi-platform repetition that lacks independent support.
3. **Obtaining peer assistance and navigating the social costs of verification**: How peers contribute local process diagnostics, physical evidence location, draft review, language/pathway brokering, and practical resources—and how **competence exposure**, **relational imposition**, and **competitive disclosure** shape whether students ask or hold back.

---

## Repository contents

To protect participant confidentiality under institutional ethics approval, raw audio recordings, full Mandarin transcripts, verbatim group-chat logs, and institution-identifying markers are not publicly shared.

| File | Description | Scope / Verified Count |
| :--- | :--- | :--- |
| [`S1_Interview_Guide.md`](./S1_Interview_Guide.md) | Bilingual (English & Mandarin) semi-structured interview guide | 5 parts, 9 core question prompts |
| [`S2_Participant_Characteristics.csv`](./S2_Participant_Characteristics.csv) | Anonymized participant overview (`P01`–`P15`) | 15 participants (11 Master's, 4 Undergraduates) |
| [`S3_Coding_Framework.md`](./S3_Coding_Framework.md) | Analytic distinctions (`Credibility`, `Personal applicability`, `Actionability`) and 3 primary NVivo code families | Families A (`Source_Allocation`), B (`Repair_Work`), C (`Peer_Articulation`) |
| [`S4_First_Hand_Episodes_Matrix.csv`](./S4_First_Hand_Episodes_Matrix.csv) | Structured episode matrix of first-hand tasks | 55 first-hand information episodes |
| [`S5_Cautionary_Accounts_Matrix.csv`](./S5_Cautionary_Accounts_Matrix.csv) | Structured matrix of secondhand stories about roommates/classmates | 13 cautionary accounts across 12 narrators |
| [`verify_package.py`](./verify_package.py) | Standard-library Python script verifying CSV schemas, counts, cross-table invariants, and SHA-256 checksums | Python 3.9+, zero external dependencies |
| [`.zenodo.json`](./.zenodo.json) & [`CITATION.cff`](./CITATION.cff) | Archival and citation metadata | CC BY 4.0 |

---

## Exact CSV schema documentation

### 1. `S2_Participant_Characteristics.csv` (15 rows: `P01`–`P15`)
- `Participant_ID`: Pseudonymous participant identifier (`P01` through `P15`).
- `Degree_Stage`: Degree level (`One-year Master's (MA/MSc/LLM)` or `Undergraduate (Year 2/3, BA/BSc)`).
- `Discipline`: Academic field across humanities, social sciences, engineering, health, and life sciences (Art History, Electronic Engineering, Nursing, Business and Management, Social Work, Mathematics, Food Science, Film and Television Production, International Law, Computer Science, Education, Architecture, Biomedical Science, International Relations, Psychology).
- `Time_in_UK`: Length of residence at interview (`<1 year`, `2 years`, or `3 years`).
- `First_Hand_Episodes_Count`: Number of first-hand episodes contributed by the participant in `S4` (sums to `55`).
- `Cautionary_Accounts_Count`: Number of third-party cautionary accounts narrated by the participant in `S5` (sums to `13`).
- `Primary_Sources_Discussed`: Social platforms, institutional documents, public portals, and interpersonal channels reported across the participant's episodes.

### 2. `S4_First_Hand_Episodes_Matrix.csv` (55 rows)
- `Episode_ID`: Unique episode identifier (`P01-E01` through `P15-E03`, matching each participant's episode count).
- `Participant_ID`: Foreign key to `S2_Participant_Characteristics.csv` (`P01`–`P15`).
- `Task_Domain`: Domain classification (`Institutional/Academic`, `Institutional/Healthcare`, `Institutional/Everyday`, `Everyday/Academic`, `Everyday/Cultural`, `Everyday/Transaction`, `Everyday/Work`).
- `Concrete_Task`: Identifiable institutional procedure, resource access, or everyday transaction around which the episode is organized.
- `Initial_Source`: First source or prompt encountered in the episode.
- `Prompting_Uncertainty_or_Barrier`: Specific uncertainty, conflicting claim, promotional cue (*ruanguang* / *yinliu*), terminology mismatch, missing scope condition, or repeated claim prompting further consultation.
- `Consultation_Pathway`: Reported sequence of subsequent sources and repair steps.
- `Interpersonal_Involvement`: Role played by peers, senior students, cohort WeChat groups, or institutional staff (or `None` / withheld request).
- `Social_Cost_of_Asking`: Relational restraint reported when considering interpersonal checking (`Competence exposure`, `Relational imposition`, `Competitive disclosure`, low-hesitation framing, or `None`).
- `Interim_Outcome`: Reported task resolution, workaround, premature action, or decision against proceeding.

### 3. `S5_Cautionary_Accounts_Matrix.csv` (13 rows)
- `Account_ID`: Unique account identifier (`P03-T01` through `P15-T01`; `P05` contributed two accounts, `P05-T01` and `P05-T02`).
- `Narrator_Participant_ID`: Participant who narrated the secondhand account (`12` distinct participants: `P03`–`P06` and `P08`–`P15`).
- `Task_Domain`: Domain of the reported third-party task.
- `Reported_Third_Party_Task`: Task faced by the roommate, classmate, teammate, or labmate.
- `Initial_Source_Reported`: Initial source involved in the reported incident.
- `Unresolved_Gap_or_Omitted_Check`: Verification step omitted by the third party.
- `Reported_Pathway`: Sequence of actions or peer intervention described by the narrator.
- `Peer_Intervention`: Whether and how a peer intervened before or after the negative event.
- `Reported_Barrier_to_Asking`: Perceived social or competence barrier to asking peers or staff.
- `Reported_Consequence`: Reported financial, academic, health, or procedural outcome.

---

## Verification

Run the zero-dependency verification script to confirm all schema headers, participant totals, cross-table counts, and SHA-256 file hashes:

```bash
python3 verify_package.py
```

For codebook and segment-level coding matrix auditing utilities (with synthetic illustration data matching this study's coding tree), see the companion repository [`msc-qualitative-analysis-toolkit`](https://github.com/ivyhongzhan/msc-qualitative-analysis-toolkit).

---

## Citation

```bibtex
@unpublished{zhan2026articulation,
  title  = {Making University Policies Actionable Through Collaborative Articulation Work Among Chinese International Students},
  author = {Zhan, Hong},
  year   = {2026},
  note   = {Manuscript under review at Proceedings of the ACM on Human-Computer Interaction (CSCW)}
}
```
