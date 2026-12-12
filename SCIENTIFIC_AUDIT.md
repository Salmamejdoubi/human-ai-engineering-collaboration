# Scientific consolidation and audit

## Status and scope
All ten notebooks are included, with revised Modules 01–03 and the original Modules 04–05 preserved. The archive contains 39 original result CSV files, 29 figures and the offline lexical retrieval engine. The audit script checked saved files; it did not freshly execute the full notebooks. All 59 checks passed, including 27 byte-identical upstream-to-downstream input links. All notebooks validate under nbformat and have no saved error outputs or unexecuted code cells. The literature cutoff is absent from notebook cell sources. Original notebook results are not replaced. Independent author reproduction, complete fresh execution and review of regenerated figures remain pending.

## Module-level review
| Module | Finding verified from saved outputs | Important limitation |
|---|---|---|
| 01 | 20 synthetic engineers, 12,539 tasks, 50,156 task-policy evaluations; governed hybrid 1.62% residual defects | Assumed task error probabilities and policy-specific detection, no queue or causal field estimates |
| 02 | Baseline uptake 29.11%; combined training/support/workshop 63.80% at nominal workshop strength | Positive intervention coefficients are stipulated, not empirically estimated; uptake is task-level |
| 03 | AI-first 16.78% net effort saving after assumed training; business case independent of professional projection | Static outcomes under verification-cost sensitivity; no licence costs or throughput conversion |
| 04 | Equal review budget 5,683.35 h; risk-based critical residual defects 1.80% vs 3.01% uniform at bias .15 | Heuristic redistribution, hypothetical detection function; higher detected errors add rework |
| 05 | Pre-outage competency index 54.63% AI-first, 79.58% governed hybrid | Bounded assumed learning model, no observed learning or skill testing |
| 06 | Governed completeness 16/18; 3/3 negative-control abstentions; zero superseded hits | Corpus and gold labels authored together; ranking recall is not answer correctness; no LLM or actual expert validation |
| 07 | Governed participation 7.41% effort savings and 2.00% residual defects | Mandatory use and modelled unwillingness not evidence of real coercion; proxies not employee autonomy measurements |
| 08 | 60% expected independent practice policy saves 6.90% at nominal detection penalty | Linear programme quality constraint evaluated at .30 penalty; nominal effort at .15; expected constraints not per-run guarantees |
| 09 | 90 matched runs; task and capacity totals reconcile; stress SLA 31.52% governed vs 25.92% traditional | Fixed individual assignments, mode at first service, incomplete support overhead dropped, completion-conditioned defects |
| 10 | All ten dashboard inputs match upstream CSVs; dashboard summary exactly reconciles with Module 09 | Notebook is a static decision-support analysis, not a live production deployment |

## Important interpretive corrections
- Module 08: average minimum realised engineer practice is 57.63% for the illustrative 60% expected policy at the three evaluated penalties. The expected threshold is not guaranteed. At 30% detection penalty, 2/40 optimised-policy runs exceed the matched traditional defect rate; at 45%, 40/40 do. Do not state that the strategy guarantees quality.
- Module 09: under combined stress, governed overall SLA is 31.52%, but critical SLA is 81.64%, below the traditional 82.63%. Governed residual defects among completed tasks are 2.44% vs 2.34% traditional. AI-first has highest overall and critical SLA in that scenario; governed offers an intermediate trade-off, not dominance. Defect rates have different completed-task denominators across policies.
- Module 09: in-flight AI tasks retain their mode during an outage. The model blocks new AI-assisted starts; it is not a complete service-interruption model. Its support-query success assumption of 80% is not derived from Module 06's evidence recall or completeness. Nominal support saving is 254.525 h, before the separate 400-hour AI training investment. Unserved overhead differs by policy and is not carried forward.
- Module 06: source-diverse retrieval and current-only metadata filtering are evaluated at a small fixed budget. The separate `answer` function additionally applies a lexical threshold; evidence completeness for raw retrieval must not be interpreted as thresholded answer completeness. No external test set, human expert scoring, generation, or live integration is claimed.
- Module 03: for 20 engineers, 46 weeks, three queries per week, 15 gross minutes saved, five minutes review and 160 h overhead, net savings are 300 h (34.09 person-days at 8.8 h/day). To reach the unverified 55-day professional projection under those assumptions requires 14 net minutes/query (before overhead). Do not describe the projection as observed or use it to calibrate the model.
- Different modules use different policies, review assumptions and training costs. Comparisons are meaningful within an experiment; do not pool percentages across modules or multiply them into an aggregate benefit.

## Proposed next validation
Fresh execution of all modules using their packaged input snapshots; numerical comparison of regenerated tables with the originals; record dependency versions; then end-to-end sequential regeneration of upstream inputs and downstream outputs. Independently authored retrieval queries, blinded expert evaluation, empirical task times and quality, independent competency assessments and a prospective participatory implementation study are needed for external validity. Do not expose confidential operational or employee information. Author review and applicable AI disclosure remain necessary before academic dissemination.
