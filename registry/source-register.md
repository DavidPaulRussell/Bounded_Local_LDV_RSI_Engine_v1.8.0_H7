# B18 — Source Register (RG1)

Total sources: 31 (1 spec, 1 atlas, 1 config, 1 qualification probe, 27 paired vault locations, 1 locator policy).

| ID | Classification | Type | Reference | Verification |
|---|---|---|---|---|
| SRC-SPEC-B18 | source-stated | institutional_master_prompt | attachment_extracted/01_Modular_Master_Prompts_001_041/18_Bounded_Local_LDV_RSI_Engine_Master_Prompt | file hash verified against work/specs.json manifest |
| SRC-ATLAS-B18 | source-stated | portfolio_index | attachment_extracted/00_Atlas_and_Index/00_Master_Portfolio_Index_Dependency_Matrix_UMF_8S_001_041.m | verified in v2.0 package manifest |
| SRC-CONFIG-B18 | implementation-choice | versioned_configuration | config.json | hashed in artifacts_digest.json and preflight/report.json |
| SRC-PROBE-B18 | computed-evidence | qualification_probe | qualification/b18_core.json | executed by src/run_*.py and reproduced in 3 cold replay subprocesses (timing-stripped digest) |
| SRC-FF-D00282 | vault-context (archive-reported) | finished_future_programme | D00282 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00422 | vault-context (archive-reported) | finished_future_programme | D00422 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00042 | vault-context (archive-reported) | finished_future_programme | D00042 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00442 | vault-context (archive-reported) | finished_future_programme | D00442 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00222 | vault-context (archive-reported) | finished_future_programme | D00222 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00382 | vault-context (archive-reported) | finished_future_programme | D00382 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00122 | vault-context (archive-reported) | finished_future_programme | D00122 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00142 | vault-context (archive-reported) | finished_future_programme | D00142 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00062 | vault-context (archive-reported) | finished_future_programme | D00062 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00262 | vault-context (archive-reported) | finished_future_programme | D00262 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00362 | vault-context (archive-reported) | finished_future_programme | D00362 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-FF-D00342 | vault-context (archive-reported) | finished_future_programme | D00342 | cards read during v2.0 portfolio build; archive verdict NOT used as build evidence; external locators PRIMARY_SOURCE_UNVERIFIED |
| SRC-PV-P09177 | vault-context | prompt_workflow_vault_location | P09177 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P10077 | vault-context | prompt_workflow_vault_location | P10077 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P10071 | vault-context | prompt_workflow_vault_location | P10071 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P04740 | vault-context | prompt_workflow_vault_location | P04740 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P10080 | vault-context | prompt_workflow_vault_location | P10080 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P10072 | vault-context | prompt_workflow_vault_location | P10072 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P00732 | vault-context | prompt_workflow_vault_location | P00732 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P01772 | vault-context | prompt_workflow_vault_location | P01772 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P02033 | vault-context | prompt_workflow_vault_location | P02033 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P08322 | vault-context | prompt_workflow_vault_location | P08322 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P09960 | vault-context | prompt_workflow_vault_location | P09960 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P03416 | vault-context | prompt_workflow_vault_location | P03416 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P04770 | vault-context | prompt_workflow_vault_location | P04770 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P05347 | vault-context | prompt_workflow_vault_location | P05347 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |
| SRC-PV-P09878 | vault-context | prompt_workflow_vault_location | P09878 | cards read during v2.0 portfolio build; external locators NOT dereferenced (PRIMARY_SOURCE_UNVERIFIED) |

## Locator policy

- Primary-source locators inside vault cards (external URLs/files) are flagged **PRIMARY_SOURCE_UNVERIFIED**; they were not dereferenced in this execution.
- Finished Future archive verdicts are treated as archive-reported context only and are **not** used as build evidence.
- Paired cards are bound by phase in the v2.0 package `phase_crosswalk.csv`; **0 cards are claimed individually satisfied** in this pass.
- v2.0 package counts: {"anchors": 80, "cards": 1052, "cards_finished_future": 144, "cards_prompt_vault": 908, "context": 1, "core": 724, "distinct_locators": 24, "locations": 27, "locations_finished_future": 12, "locations_prompt_vault": 15, "phases": 6, "spine": 247}
