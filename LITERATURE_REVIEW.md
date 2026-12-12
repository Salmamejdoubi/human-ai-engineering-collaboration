# Human–AI collaboration in engineering teams — literature review

## Scope and selection

Focused narrative review of technology adoption, team learning, AI-enabled work, appropriate reliance, knowledge retrieval and governance. Publications publicly available on or before 1 August 2026 are eligible, including online-first articles. Preprints are labelled. The references below were checked against publisher, institutional or bibliographic records. This is not a systematic review: no exhaustive database coverage, formal screening flow, duplicate review or pooled effect-size estimation is claimed. The literature informs hypotheses and study design, not numerical calibration of the synthetic models.

## 1. Adoption and participatory technical leadership

Davis (1989) establishes perceived usefulness and ease of use as acceptance constructs. Venkatesh et al. (2003) expand acceptance modelling to include performance and effort expectations, social influence and facilitating conditions. These constructs motivate Module 02's stylised adoption probabilities, but its coefficients and proxies are not fitted TAM or UTAUT instruments. Edmondson (1999) links psychological safety to learning behaviour in work teams. It suggests a rationale for studying workshops and safe experimentation, not a quantitative prediction of their effect. Module 07 considers voluntary uptake and mandatory use separately; neither simulated willingness nor task-level uptake establishes actual consent, trust or empowerment.

Farach et al. (2026), a preprint reporting a field experiment on collaboration scaffolding, provides a useful counterpoint: behavioural protocols and cognitive reframing need not have the same effects. Its design limitations warrant caution. Participatory leadership should be evaluated for outcomes rather than assumed beneficial solely because it increases uptake.

## 2. Productivity, task suitability and collaboration

Noy and Zhang (2023) report efficiency and quality improvements on professional writing tasks. Brynjolfsson et al. (2025) examine AI assistance in customer support and document heterogeneous effects. Neither setting directly establishes the performance of telecom engineering tasks. Vaccaro et al. (2024) synthesise experimental evidence and distinguish human augmentation from synergy relative to the best standalone performer; combined systems are not automatically superior. This motivates separating efficiency from verification and residual defects in Modules 01, 03 and 04.

Cui et al. (2026, online first 27 February) combine three software-development field experiments, providing evidence relevant to skilled technical work; heterogeneity and differences between coding and telecom work limit transfer. Dell’Acqua et al. (2026a) study task-dependent productivity and quality effects on knowledge work; their 2023 working paper preceded the published article. Dell’Acqua et al. (2026b, online 12 June) report a preregistered experiment involving 791 professionals on product innovation, examining performance, expertise integration and social engagement. These studies motivate testing several collaboration policies rather than treating AI adoption as an end in itself. Their effect sizes are not model inputs.

## 3. Human oversight, independent practice and learning

Lee and See (2004) distinguish appropriate reliance from indiscriminate trust in automation. Module 04 operationalises a hypothetical detection penalty and redistributes review effort by task criticality; it is not an observed estimate of automation bias. Bastani et al. (2025) find that tool design matters for learning in a school mathematics experiment; this motivates distinguishing AI-supported performance from unaided capability. Educational findings cannot be transferred quantitatively to working engineers. Modules 05 and 06 use hypothetical bounded learning dynamics and include the possibility of AI-assisted learning. Module 08 protects expected independent practice; this proxy is not a validated measure of skill or autonomy.

## 4. Knowledge retrieval and organisational resilience

Lewis et al. (2020) introduce retrieval-augmented generation for knowledge-intensive tasks. Gao et al. (2023, preprint) survey RAG methods, and Singh et al. (2025, preprint) describe agentic extensions. Module 06 implements a much narrower lexical retrieval and source-diversity workflow with document status filtering, extractive evidence and an abstention threshold. It does not implement generative answer synthesis or autonomous agent planning. The small authored benchmark assesses document retrieval, not actual factual correctness, employee learning or field productivity. Its proposed human validation stage remains untested with experts.

NIST (2024) provides a generative AI risk management profile relevant to lifecycle governance, evaluation and oversight. It is guidance, not empirical proof or a certification of this prototype. Versioning, permissions, incident monitoring, adversarial retrieval tests and accountability should be examined before deployment.

## 5. Positioning and research gap

These literatures motivate an integrated engineering-operations decision framework that compares workload, capacity, review, residual defects, skill-practice constraints, knowledge access and simulated tool outages. The contribution is an exploratory computational integration and a small prototype, not the invention of TAM, RAG, participatory leadership, or a novel empirically validated theory. A field pilot should test real uptake, verification time, quality, independent skill assessments and expert interruption workload; representative independent queries and blinded expert scoring should evaluate retrieval quality. The proposed framework's value remains a hypothesis until such evaluation.

## References (source links)

1. Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quarterly*, 13(3), 319–340. https://doi.org/10.2307/249008
2. Edmondson, A. (1999). Psychological safety and learning behavior in work teams. *Administrative Science Quarterly*, 44(2), 350–383. https://doi.org/10.2307/2666999
3. Venkatesh, V., Morris, M. G., Davis, G. B., & Davis, F. D. (2003). User acceptance of information technology: Toward a unified view. *MIS Quarterly*, 27(3), 425–478. https://doi.org/10.2307/30036540
4. Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors*, 46(1), 50–80. https://doi.org/10.1518/hfes.46.1.50_30392
5. Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *NeurIPS 33*. https://papers.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html
6. Noy, S., & Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science*, 381(6654), 187–192. https://pubmed.ncbi.nlm.nih.gov/37440646/
7. Gao, Y., et al. (2023). Retrieval-augmented generation for large language models: A survey. *arXiv preprint*, first posted 18 December 2023. https://arxiv.org/abs/2312.10997
8. Vaccaro, M., Almaatouq, A., & Malone, T. W. (2024). When combinations of humans and AI are useful: A systematic review and meta-analysis. *Nature Human Behaviour*, 8, 2293–2303. https://doi.org/10.1038/s41562-024-02024-1
9. NIST (2024). Artificial intelligence risk management framework: Generative artificial intelligence profile. NIST AI 600-1, 26 July 2024. https://doi.org/10.6028/NIST.AI.600-1
10. Brynjolfsson, E., Li, D., & Raymond, L. (2025). Generative AI at work. *Quarterly Journal of Economics*, 140(2), 889–942. https://doi.org/10.1093/qje/qjae044
11. Bastani, H., et al. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS*, 122(34), e2518204122. https://doi.org/10.1073/pnas.2518204122
12. Singh, A., Ehtesham, A., Kumar, S., & Khoei, T. T. (2025). Agentic retrieval-augmented generation: A survey on agentic RAG. *arXiv preprint*, first posted 15 January 2025. https://arxiv.org/abs/2501.09136
13. Cui, K. Z., Demirer, M., Jaffe, S., Musolff, L., Peng, S., & Salz, T. (2026). The effects of generative AI on high-skilled work: Evidence from three field experiments with software developers. *Management Science*, online first 27 February 2026. https://doi.org/10.1287/mnsc.2025.00535
14. Dell’Acqua, F., et al. (2026a). Navigating the jagged technological frontier: Field experimental evidence of the effects of artificial intelligence on knowledge worker productivity and quality. *Organization Science*. https://doi.org/10.1287/orsc.2025.21838 (publisher search record; earlier working paper: https://aiinstitute.hbs.edu/navigating-the-jagged-technological-frontier/)
15. Dell’Acqua, F., et al. (2026b). The cybernetic teammate: A field experiment on generative AI and teamwork. *Organization Science*, online 12 June 2026. https://doi.org/10.1287/orsc.2025.20702
16. Farach, A., Cambon, A., Tankelevitch, L., Hsueh, C., & Janssen, R. (2026). Scaffolding human-AI collaboration: A field experiment on behavioral protocols and cognitive reframing. *arXiv preprint*, April 2026. https://arxiv.org/abs/2604.08678

Publisher links establish bibliographic eligibility; references are abbreviated for this working review. Check final journal bibliography formatting before submission.
