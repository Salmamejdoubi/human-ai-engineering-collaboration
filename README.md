# Research revision v2 — development status

This branch contains an unfinished computational revision. Archived outputs, manuscript and audit documents below refer to v1 unless explicitly marked v2. Do not interpret them as regenerated results. The original main branch preserves the archived experiment.

The revised synthetic organisation uses six anonymised workstreams with headcounts 4, 3, 2, 2, 2, 7. Assumed weekly capacity is 40 hours at 85% effective availability before absences. Arrival rates and task durations are hypothetical. No employee records are included.

Run `python reproduce.py` in a clean checkout to regenerate inputs and execute notebooks sequentially. The revision has not yet been validated.

---

# Human–AI Collaboration in Engineering Teams

*A data-driven framework for technology adoption, operational performance and organisational resilience.*

Curiosity-driven exploratory research in technical team leadership, combining simulation, optimisation and offline multi-source evidence retrieval. All 20 engineers, six workstreams and 12,539 tasks are synthetic. No confidential employee or operator records are included.

## Research modules
- [01 human ai baseline](module_01/01_human_ai_baseline.ipynb)
- [02 technology adoption](module_02/02_technology_adoption.ipynb)
- [03 ai productivity](module_03/03_ai_productivity.ipynb)
- [04 quality oversight](module_04/04_quality_oversight.ipynb)
- [05 ai dependency retention](module_05/05_ai_dependency_retention.ipynb)
- [06 multisource knowledge retrieval](module_06/06_multisource_knowledge_retrieval.ipynb)
- [07 ai governance leadership](module_07/07_ai_governance_leadership.ipynb)
- [08 human ai optimisation](module_08/08_human_ai_optimisation.ipynb)
- [09 integrated simulation](module_09/09_integrated_simulation.ipynb)
- [10 human ai leadership dashboard](module_10/10_human_ai_leadership_dashboard.ipynb)

## Principal findings (synthetic experiments)
- Risk-based review reduced critical residual defects by 40.3% against uniform review at equal review budget.
- Governed retrieval achieved 88.89% complete evidence on 18 answerable synthetic queries; this is not a deployed agentic RAG system.
- Optimisation retained 6.90% expected effort savings with at least 60% expected independent practice per engineer.
- Governed collaboration reduced simulated additional outage effort by 82.5% against AI-first collaboration.

## Reproduction
Use Python 3.13.5 and install requirements.txt. Run `python reproduce.py`. The seed scripts are adapted from the companion engineering team operations research; they regenerate the starting synthetic inputs, and the runner distributes dependent outputs according to input_lineage.csv. The new integrated runner has not yet been executed as one command. Results and figures are embedded in the notebooks and can be regenerated. The archived full package was previously reproduced using bundled inputs: ten successful executions, 39/39 CSV results and 29/29 PNG figures byte-identical, 27/27 dependency matches, 59/59 saved-output checks. The CSV comparison reports record that earlier reproduction, not a new GitHub run.

## Documentation
- [Working manuscript (text extract)](paper/MANUSCRIPT.txt)
- [Literature review](LITERATURE_REVIEW.md)
- [Scientific audit](SCIENTIFIC_AUDIT.md)
- [Reproduction status](REPRODUCTION_STATUS.md)
- [Retrieval engine](module_06/retrieval.py)

Exploratory and not peer reviewed. Hypothetical behavioural coefficients and the small purpose-built retrieval benchmark require external validation. The professional savings estimate is a projection, not measured performance. Author review and applicable academic AI disclosure remain necessary. No licence selected.
