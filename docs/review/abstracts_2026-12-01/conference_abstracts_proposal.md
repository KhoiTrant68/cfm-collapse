# Proposed conference abstracts (abstract-only mode, EN only), 2026-12-01

These are proposals. Nothing here has been put into either paper. The authors decided on English only, not the skill's default zh-TW + EN pair.

**Length.** The skill's conference regime is 200–500 words with 5–7 keywords. ICLR and NeurIPS ask only for a single paragraph, so these drafts sit at the lower end of the range.

**Claims.** Each claim and number is taken from the current text of the paper; no new claim is added. Where a draft moves away from the current abstract, the change is listed under "Changes against the current abstract", together with the review item it serves.

## Paper A (ICLR layout), 189 words (below the 200-word floor of the regime; the venue asks only for one paragraph)

Flow-matching samplers trained on a finite dataset approximate an exact regression target: the
conditional velocity field of the empirical data law, whose flow returns training examples. We ask
which interventions on this exact field can move its endpoints off the training set, for priors that
are strictly positive on a common finite support, as under Gaussian label noise. The conjunction of
compositional generation, a signed combination of three fields, sends positive probability to the
midpoint of two training examples exactly above an explicit threshold on the guidance weight, and at
hyperbolic profiles a spectral test decides in any dimension whether such a blend occurs. At a tie
between two examples, a blend requires subtracting a field with intermediate prior log-odds, which a
negative prompt against one of the two examples lacks. By contrast, positive mixtures of fields,
bounded nonnegative guidance schedules of bounded variation, and fixed affine combinations of two
fields only reweight the training examples, extending known fixed-strength results. All statements
concern the exact field: in our experiments in dimension at most two, standard velocity networks
miss these blends, and whether trained compositional samplers reach them is open.

**Keywords:** flow matching; exact velocity field; memorisation; classifier-free guidance;
compositional generation; negative prompts

**Changes against the current abstract:**
- **First sentence.** The opening question is replaced by a statement that the object of study is the regression target (R4: frame the work as a theory of the regression target).
- **Sign rule.** The sentence adds that a negative prompt against one example lacks the required log-odds (Contribution 2 of the paper).
- **Glosses.** "hyperbolic profiles" and "intermediate prior log-odds" keep the paper's own terms; they are not glossed. S14 asks for a plain-language gloss, but a correct gloss needs the authors' definitions, so the authors should decide whether to add one.

## Paper B (NeurIPS and ICLR layouts), 217 words

Flow and diffusion models trained on a finite dataset sometimes copy training images and sometimes
produce new ones. The exact minimiser of the training loss returns only training images, so a sample
that is not a copy comes from the error of the learned field. We separate two decisions inside this
error by swapping the trained denoiser of class-conditional EDM models of CIFAR-10 for the exact
denoiser partway through sampling, in both directions. Run first down to σ ≈ 1, the network's state
already fixes which training image the exact denoiser then reaches, for at least 83% of samples on
each of the three swapped models (one of them undertrained; lowest 95% interval [80.4, 85.5]%); on
the public model this level is close to where the exact posterior at noised test images
concentrates. Run second, from the exact denoiser's state, a model that memorises lands on a
training image from every swap level, whereas the public model lands half of its samples only after
half of its images are chosen, from a swap level between s = 0.148 and s = 1.132 depending on the
copy criterion. The public model thus fixes an image and does not reach it. A per-trajectory landing
condition states what this requires of the late field; our measurements do not test it.

**Keywords:** diffusion models; flow matching; memorisation; training-data copying; exact denoiser;
EDM

**Changes against the current abstract:**
- **Two decisions named up front.** The abstract now says at the start that the swaps separate two decisions, so "choice" and "landing" are introduced before the numbers.
- **"Thus" sentence.** The final finding sentence is split into its own sentence.
- **Numbers and scope.** Every number and scope qualifier is unchanged: the 83% figure, its interval, "one undertrained", "on the public model", and the range 0.148–1.132.

**Open item that may change this abstract:** R13 (DA CRITICAL), the disjoint-reference control E1. If E1 shows that the =L clock follows the geometry of the training set, the clause "the network's state already fixes which training image …" must change to match the registered outcome.
