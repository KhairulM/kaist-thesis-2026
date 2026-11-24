contract_role: domain

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Coverage has notable holes, a subsection makes claims without any citation"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewed from the domain-accuracy lens of multi-agent RL and quadrotor pursuit–evasion. The closest prior work (Roncero et al., AgilePE, the two Gavin papers, OPEN, PSTO) is described accurately and with care, the Gavin "approaching a Nash equilibrium" quote is handled fairly, and the positioning against AGen, Cheng et al., Neural-Fly and ESN-OA is precise. The holes are in the general literature behind the two gap claims, not in the drone literature.

### S1: Precise positioning against the nearest systems
**Evidence Anchor**: table: Table 2.1 (tab:interception-comparison)
The comparison table and the paragraphs before it distinguish opponent type, model, adaptation, exploitability and hardware for each system. The closing paragraph of Section 2.5.5 scopes the contribution to the combination rather than to any single part.

### S2: Careful treatment of equilibrium language
**Evidence Anchor**: text: Section 2.5.3 "A plateau alone, however, does not measure"
The thesis separates training-curve plateaus from equilibrium and defines exploitability as an empirical lower bound, which is the correct reading.

### W1: The literature on attacking frozen policies and approximating best responses is missing
**Severity**: Major
**Evidence Anchor**: text: Section 2.3.2 "This is the fraction of evaluated episodes in which the trained attacker"
**Confidence**: 4 — the works below are standard in multi-agent RL.
RQ2's method, training a fresh opponent against a frozen policy and reporting its success, is established outside drones: adversarial policies against frozen deep-RL victims (Gleave et al., ICLR 2020), the same approach against superhuman Go agents (Wang et al., ICML 2023), and learned approximate best responses as an exploitability estimate (Timbers et al., IJCAI 2022). The gap claim is correctly scoped to "the reviewed studies", but without these works a committee member may read the measurement itself as new. They also offer practical guidance relevant to Methodology W2, such as attacker restarts and reporting the maximum over attackers. Fix: cite them in Section 2.3.2 and present the thesis's contribution as applying this measurement to quadrotor self-play pursuers.

### W2: The Opponent Modeling subsection cites nothing, and online adaptation in RL is not reviewed
**Severity**: Major
**Evidence Anchor**: absence: Section 2.3.4 Opponent Modeling — expected citations for the opponent-modeling concepts it defines; checked every sentence of the subsection for a cite command and found none
**Confidence**: 5 — direct inspection. He et al. (2016) and Albrecht and Stone (2018) are in additions.bib but are never cited.
The second gap ("no opponent model that adapts online") is argued only against drone systems. Opponent modeling and adaptation have a large general literature: explicit opponent models in deep RL (He et al., ICML 2016), the survey by Albrecht and Stone (2018), learning that anticipates the opponent's learning (LOLA, Foerster et al., 2018), and fast online adaptation of a learned policy through a latent estimated from recent history (RMA, Kumar et al., 2021). RMA is especially close in structure: an estimate inferred online from a short history and fed to the policy. Fix: give Section 2.3.4 citations, add a short paragraph on online adaptation in RL, and state why the RLS readout differs from a learned history encoder like RMA's. That last point also answers the future-work item on recurrent estimators.

### W3: The cited Roncero et al. version should be stated, and v4 differs
**Severity**: Minor
**Evidence Anchor**: text: Section 4.1.2 "with their reward and episode endings, their sampler and their training budget"
**Confidence**: 5 — compared arXiv v3 with v4 of the cited paper.
The reimplementation, the name AMSPBH, the Hedge naming and both quotes follow arXiv v3. v4, accepted at RA-L, renames the method AMSPB-P (hard PFSP with uniform exploration), changes the closing-speed threshold and evader per-step reward, and drops the quotes. The bibliography now prints v3. Add one sentence in Section 4.1.2 saying the baseline follows v3 and noting what v4 changes.

### W4: CTBR transfer is stated more strongly than the cited evidence
**Severity**: Minor
**Evidence Anchor**: text: Section 3.1.2 "CTBR is the interface that gives learned quadrotor policies both agility and reliable transfer to hardware"
**Confidence**: 3 — the cited benchmark compares abstractions and reports more robust transfer for CTBR, which is weaker than "reliable".
Suggest "is the interface that benchmark comparisons found to transfer most robustly".

### W5: Differential flatness is asserted without a citation
**Severity**: Minor
**Evidence Anchor**: text: Section 2.1.1 "Quadrotor models are differentially flat under common assumptions"
**Confidence**: 5 — no cite in the sentence or paragraph.
Cite Mellinger and Kumar (2011) or Faessler et al. (2018), both already in the bibliography.

### Suggested references

~~~yaml suggested-references
- title: "Adversarial Policies: Attacking Deep Reinforcement Learning"
  authors: ["Gleave, A.", "Dennis, M.", "Wild, C.", "Kant, N.", "Levine, S.", "Russell, S."]
  year: 2020
  doi: null
  arxiv_id: "1905.10615"
- title: "Adversarial Policies Beat Superhuman Go AIs"
  authors: ["Wang, T. T.", "Gleave, A."]
  year: 2023
  doi: null
  arxiv_id: null
- title: "Approximate Exploitability: Learning a Best Response"
  authors: ["Timbers, F.", "Bard, N.", "Lockhart, E.", "Lanctot, M."]
  year: 2022
  doi: null
  arxiv_id: null
- title: "Opponent Modeling in Deep Reinforcement Learning"
  authors: ["He, H.", "Boyd-Graber, J.", "Kwok, K.", "Daume III, H."]
  year: 2016
  doi: null
  arxiv_id: null
- title: "Autonomous agents modelling other agents: A comprehensive survey and open problems"
  authors: ["Albrecht, S. V.", "Stone, P."]
  year: 2018
  doi: "10.1016/j.artint.2018.01.002"
  arxiv_id: null
- title: "Learning with Opponent-Learning Awareness"
  authors: ["Foerster, J.", "Chen, R. Y.", "Al-Shedivat, M.", "Whiteson, S.", "Abbeel, P.", "Mordatch, I."]
  year: 2018
  doi: null
  arxiv_id: "1709.04326"
- title: "RMA: Rapid Motor Adaptation for Legged Robots"
  authors: ["Kumar, A.", "Fu, Z.", "Pathak, D.", "Malik, J."]
  year: 2021
  doi: null
  arxiv_id: "2107.04034"
~~~
