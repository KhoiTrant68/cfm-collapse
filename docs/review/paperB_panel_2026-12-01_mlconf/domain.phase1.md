## Contract Paraphrase

D1 (methodology_rigor) asks whether the study design, data handling, statistical reporting and reproducibility support meet the bar a top ML conference reviewer would apply. From a domain-accuracy seat, this matters only insofar as the quantities being measured are the right physical and statistical objects for the theory they are meant to speak to; the methodology seat owns the score.

D2 (domain_accuracy) asks whether the claims agree with the current evidence in the field, whether prior work is represented correctly and fairly, and whether domain terms and results are stated without factual error. For a paper about when and why trained diffusion samplers reproduce training images, this covers the theory of the empirical-optimal score, speciation and collapse time scales, generalisation versus memorisation results, and error analysis of learned denoisers and ODE solvers along the sampling trajectory. It also covers whether any theorem is correct, novel relative to known results, and correctly linked to the empirical claims.

D3 (argumentative_coherence) asks whether the central thesis is consistent and whether the evidence supports the claims without logical gaps. From a domain view, the key question is whether measurements described as supporting a theoretical statement actually test it or are merely compatible with it; the devil's advocate and methodology seats own this score.

D4 (cross_disciplinary_relevance) asks whether framing and definitions are accessible to readers from adjacent fields and whether claims that cross fields are substantiated. A domain reader would notice whether statistical-physics vocabulary is introduced with enough care for ML readers; the perspective seat owns the score.

D5 (writing_and_structure) asks about organisation, clarity, figures, tables and fit to venue conventions, including the page limit of a conference main text. The editor seat owns it.

D6 (venue_fit_and_contribution) asks whether the paper fits the target venue and makes an original and significant contribution for its readers. The domain view feeds this through the novelty judgement made under D2, but the editor seat owns the score.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: correct and complete positioning against empirical-optimal-score theory, speciation and collapse-time results, memorisation versus generalisation studies, and denoiser and solver error analysis; correctness, stated assumptions and novelty of any theorem; whether each theoretical claim is tied to evidence that tests it rather than evidence that is only compatible with it; precise use of terms such as collapse, memorisation, landing and noise level.
what_triggers_block: a central claim presented as new is already established by cited or clearly standard prior work without that being acknowledged, or a theorem has a gap or an unstated assumption that changes its conclusion, or measurements are presented as confirming a theorem they do not test, in a way that needs substantial rewriting or new analysis to fix.
what_triggers_warn: prior work is cited but its relation to the paper is understated or imprecise, a key recent reference is missing, a theorem is correct but its link to the main message is loose or its assumptions are only partly stated, or terminology is used inconsistently, in ways fixable by rewriting without new results.
what_triggers_fatal: the paper's main theoretical or empirical claim is shown to be false, or is a restatement of a known result with no added content, so that no revision within the scope of the submission can leave a correct and original core contribution.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
