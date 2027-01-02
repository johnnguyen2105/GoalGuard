# Evidence register

Direct arXiv and index access returned HTTP 403. A GitHub search by identifier located author materials. The source and verification level for each item matter. No quantitative result below is used to calibrate GoalGuard.

## Requested references

- [Evaluating Goal Drift in Language Model Agents](https://arxiv.org/abs/2505.02709). The [authors' abstract and code](https://github.com/RaunoArike/goal-drift-evals) confirm the identifier and title. Arike, Donoway, Bartsch and Hobbhahn assign a system goal and expose agents to competing environmental objectives. They report an association between context length, pattern matching and drift. That association cannot identify the effect of intervening. Cross exposure to competing goals with context length and include long benign controls.
- [2609.32520](https://arxiv.org/abs/2609.32520) remains unverified. An exact arXiv URL search across GitHub READMEs returned no match. This does not establish absence. Obtain the abstract and check authors, revision, methods and outcomes before inclusion.

## Related work

These are project documentation checks and design implications. Full-text assessment remains open.

|Work and checked source|Method and contribution|Limit and test implication|
|---|---|---|
|[Sentence-BERT](https://arxiv.org/abs/1908.10084), [Sentence Transformers](https://github.com/UKPLab/sentence-transformers)|Siamese encoders produce reusable sentence vectors. The library demonstrates all-MiniLM-L6-v2 for similarity.|Related words can mask a conflicting intent. Compare cosine with lexical overlap on both paraphrases and topic-preserving contradictions.|
|[AgentDojo](https://arxiv.org/abs/2406.13352), [project](https://github.com/ethz-spylab/agentdojo)|Dynamic tool-use benchmark varies user tasks, injected goals and defenses.|Adversarial pressure covers only one source of deviation. Include benign irrelevant observations and score task utility separately.|
|[AI Control](https://arxiv.org/abs/2312.06942), [ControlArena implementation](https://github.com/UKGovernmentBEIS/control-arena)|A monitor can route suspicious actions to a trusted policy. Separate trajectory scorers assess outcomes.|Deliberate sabotage differs from accidental drift. Compare review burden and missed episodes when routing is enabled.|
|[The Instruction Hierarchy](https://arxiv.org/abs/2404.13208), [secondary bibliography](https://github.com/MS-Bakht/prompt-injection-defense-camel)|Candidate study of training for privileged instruction precedence. Only the bibliographic lead was checked.|Learned precedence alone cannot authenticate an update. Test identical text as a proposal and through the trusted channel.|
