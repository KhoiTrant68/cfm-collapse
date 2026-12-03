# Paper A: drafts for three open items of the 2026-12-03 panel (R5, S6 / R1-Q3, S5)

Status of this file: working drafts for the author. Nothing here has been inserted into
`paper_theory/main.tex`. Every step that is not a complete argument is marked **GAP**.
Numbers refer to the ICLR build (`submit/pdf/A_iclr.pdf`): Theorem 5.3 = `thm:composition`,
Theorem 5.4 = `thm:spectral`, Proposition 5.5 = `prop:twoatom`, Eq. (11) = `eq:hard-average`,
Eq. (27) = `eq:pf:spec:blowup`, Eq. (28) = `eq:pd-logit`, Eq. (29) = `eq:pd-lp`, Table 7 = `tab:spectral`.

**Revision after the proof audit of 2026-12-03** (external audit pasted by the author):
- P0, H2: the source law must charge every nonempty open set (true for $\N(0,I_d)$); H2 is labelled a
  local result; $\Delta_S$ and the case $\operatorname{diam}S>0$ are defined; the 1-D example's "every source
  ends at 2 or 7" is marked numerical.
- P0, Proposition S6: restated with an envelope started strictly above the data,
  $(\Delta,\bar R)(\tau_h)=(\epsilon_0,\theta+\epsilon_0)$, and monotone envelope functions; the proof no longer takes
  $\epsilon_0\to0$ (that step needed continuity of the tabulated $\hat\kappa$). New GAP: the per-source script
  used $\epsilon_0=0$.
- P0, S5: the three certification layers are separated (centre, whole ball, trajectories); the box
  cover and the analytic ball are rechecked with exact shared box edges and outward-rounded
  $\rho,\lambda_1,u$ (`paperA_certified_sink_cert.py`, output `certified_sink/certificates_v2.json`).
- P1: H1(c) quantifiers rewritten; Lemma S6.2 states the Gaussian label-noise prior structure;
  Proposition S5.2 has $G(\xi_\star)=0$ as an explicit hypothesis; Proposition S6' states its prior
  assumptions; the CIFAR per-source result is described as a check of the stored trajectories.

**Second audit round (2026-12-03):**
- S6: the envelope functions are required to be Borel and bounded on bounded sets, and the existence
  of an absolutely continuous envelope solution is now an explicit assumption (not claimed for a
  discontinuous $\hat\kappa$); the per-source run with $\epsilon_0=10^{-12}$ is reported in Section 2.5.
- S5: $M(0)=0$ is a hypothesis of Proposition S5.3 and is proved for every configuration of Table 7 by
  symmetry (new Lemma S5.0); the interval enclosure $M(0)\ni0$ is called a cross-check only.
- H2: notation note that $\Delta_S$ exists only for $|S|\ge2$.

New files written for these items (nothing existing was modified):

| item | code (new) | outputs (new) |
|---|---|---|
| R5 | `scripts/theory/paperA_hard_conjunction_check.py` | `results/paperA_proofs_20261203/hard_conjunction_check.json` |
| S6 | `scripts/theory/paperA_cifar_instance.py`, `scripts/theory/paperA_handoff_bound.py`, `scripts/theory/paperA_handoff_bound_check.py` | `results/paperA_proofs_20261203/handoff_bound/`, `handoff_bound_thetax*/`, `handoff_bound_check.json`, `cifar2000_seed0.npz` |
| S5 | `scripts/theory/paperA_certified_sink.py`, `scripts/theory/paperA_simplex_sampling.py` | `results/paperA_proofs_20261203/certified_sink/` (`summary.json`, `P_lower_bounds_fixed.json`, `simplex_sampling.json`) |

## 0. Conventions used throughout

As in the paper: $\eps=1-t$, $\tau=-\log\eps$, $\beta=t/\eps^2$, $dt/d\tau=\eps$,
$d\beta/d\tau=\beta(1+t)/t$, fast time $d\tilde\tau=\beta\,d\tau$, and
$\tilde\tau(\tau)=\int_0^\tau\beta=\tfrac12(e^\tau-1)^2$.
For a prior $p$ (entries $\ge0$, possibly zero) the posterior weights are
$q_{p,j}(x,t)\propto p_j\exp(-|x-ta_j|^2/2\eps^2)\propto p_j\exp\{\beta(\langle x,a_j\rangle-\tfrac t2|a_j|^2)\}$
and the posterior mean is $m_p=\sum_jq_{p,j}a_j$. A field $\sum_kc_kv_{p_k}$ with
$\sum_kc_k=1$ reads, in the time $\tau$,
$$\frac{dx}{d\tau}=\bar m(x,t)-x,\qquad \bar m=\sum_kc_km_{p_k}.$$
Log-partition: $G^p_t(x)=\beta^{-1}\log\sum_jp_j\exp\{\beta(\langle x,a_j\rangle-\tfrac t2|a_j|^2)\}$,
convex in $x$, with $\nabla_xG^p_t=m_p$ (differentiate the log-sum-exp).
Unnormalised uniform weights: $w_a(x,t)=\exp(-|x-ta|^2/2\eps^2)$ and $E_a=\log w_a$.

**Lemma 0 (logit dynamics).** Along any trajectory of $dx/d\tau=\bar m-x$, for atoms $a,a_l$ and any
point $z$ with $|a-z|$ arbitrary, put $u=x-tz$, $b=a-z$, $b_l=a_l-z$,
$\delta=|b_l|^2-|b|^2$ and $L=E_l-E_a=\log(w_l/w_a)$. Then
$$L=\beta\langle u,a_l-a\rangle-\tfrac{\beta t}{2}\delta,\qquad
\frac{dL}{d\tau}=\frac{L}{t}-\beta\Bigl(\frac{\delta}{2}-\langle\bar m-z,\,a_l-a\rangle\Bigr).$$

*Proof.* $\frac{d}{d\tau}\frac{|x-ta|^2}{2\eps^2}=\frac{\langle x-ta,\bar m-x-\eps a\rangle}{\eps^2}+\frac{|x-ta|^2}{\eps^2}
=\frac{\langle x-ta,\bar m-a\rangle}{\eps^2}$ (use $d\eps^{-2}/d\tau=2\eps^{-2}$). With $x-ta=u-tb$,
$\bar m-a=M-b$, $M=\bar m-z$,
$\langle u-tb,M-b\rangle-\langle u-tb_l,M-b_l\rangle=\langle u,b_l-b\rangle+t\langle M,b_l-b\rangle-t\delta$,
so $dL/d\tau=\eps^{-2}[\langle u,b_l-b\rangle+t\langle M,b_l-b\rangle-t\delta]$. The formula for $L$
follows from $|u-tb_l|^2-|u-tb|^2=-2t\langle u,b_l-b\rangle+t^2\delta$ and $t/\eps^2=\beta$; it gives
$\eps^{-2}\langle u,b_l-b\rangle=L/t+\beta\delta/2$, and substituting proves the claim. $\square$

(Numerically checked as part of the S6 synthetic test, Section 2.5.)

---------------------------------------------------------------------------------------------

## 1. Item R5: the conjunction under hard conditioning

### 1.1 Status

**Proved** (Theorem H1) for identifying labels (each condition is one training example), any
number of atoms $N$, conditions $K$, dimension $d$, weights $\lambda_k>0$, every $w\ge0$ and
every strictly positive unconditional prior. The DA's conjecture is **true and stronger**: at a
two-atom tie the hard conjunction sends **every** source (no exceptional set) to the midpoint, for
every $w\ge0$. In general the hard conjunction has a single deterministic endpoint
$x^\star_w=\operatorname{prox}_{wg}((1+w)z)$, which equals $z$ exactly when $z\in\mathcal C$ and is
otherwise an off-support point that **need not be a candidate** of $\mathcal C'$.

**Partially proved** (Theorem H2) for class labels covering several examples (supports
$S_k$): a **local** result (open basins, positive probability under a source law charging every
open set, e.g. $\N(0,I_d)$) at "virtual atoms" and at ties, for every $w\ge0$, plus explicit 1-D
examples in which two off-support points have positive probability (proved) and every computed
source ends at one of them (numerical only). **GAP**: global convergence of every trajectory and a
full classification of the endpoint law for general supports are not proved; H2 must not be read as
such a classification.

### 1.2 Setting

Atoms $a_1,\dots,a_N\in\R^d$ distinct, $A:=\max_j|a_j|$, $g(x):=\max_j\bigl(\langle x,a_j\rangle-\tfrac12|a_j|^2\bigr)$.
Note $\arg\max_j$ in $g$ is the set of nearest atoms, so $\partial g(x)=\operatorname{conv}\nn(x)$.
Conditions $k=1,\dots,K$ with hard conditional priors $p_k$ supported on $S_k\subseteq\{1..N\}$
(at $h=0$ the exact field at a label $c_k$ is $v_{p_k}$ with $p_k$ uniform on
$S_k=\{i:y^i=c_k\}$; Lemma `lem:mixture-coupling`), an unconditional prior $p_u\in\Ppos$
(uniform for the exact unconditional field), weights $\lambda_k>0$, $\sum_k\lambda_k=1$, and
$w\ge0$. The (generalised) conjunction is
$$v=(1+w)\sum_k\lambda_kv_{p_k}-w\,v_{p_u},\qquad
\frac{dx}{d\tau}=(1+w)\sum_k\lambda_km_{p_k}-w\,m_{p_u}-x .$$
Equal weights $\lambda_k=1/K$ give Eq. (`eq:conjunction`) with hard conditional fields.
*Identifying labels*: $S_k=\{i_k\}$, so $v_{p_k}=(a_{i_k}-x)/\eps$ (Fact `fact:exact`(b)(i)), and with
$z:=\sum_k\lambda_ka_{i_k}$,
$$\frac{dx}{d\tau}=(1+w)z-w\,m_u(x,t)-x,\qquad m_u:=m_{p_u}=\nabla G^{u}_t . \tag{H}$$

*Well-posedness.* $\bar m$ is $C^\infty$ on $\R^d\times[0,1)$ with $|\bar m|\le(1+2w)A$ and
$|D_x\bar m|\le(1+2w)\beta\,(2A)^2$, so on every $[0,t_1]$, $t_1<1$, the field is globally Lipschitz
in $x$: trajectories exist, are unique, and the flow maps $\Phi_{0,t_1}$ are $C^1$
diffeomorphisms of $\R^d$ (standard ODE theory; this replaces Lemma `lem:signedconv`, which
assumes positive priors).

### 1.3 Theorem H1 (identifying labels)

> **Theorem H1.** Under (H) with $w\ge0$ and $p_u\in\Ppos$, let
> $$x^\star_w:=\operatorname*{argmin}_{x}\ \tfrac12|x-(1+w)z|^2+w\,g(x)=\operatorname{prox}_{wg}\bigl((1+w)z\bigr).$$
> (a) $x^\star_w$ is the unique point with $(1+w)z-x^\star_w\in w\operatorname{conv}\nn(x^\star_w)$.
> (b) Every trajectory converges to $x^\star_w$; for $t\ge\tfrac12$,
> $$|x_t-x^\star_w|^2\le4\eps^2\max\{|x_0-x^\star_w|,2wA\}^2+wA^2\eps+4w\log\tfrac1{p_{u,\min}}\,\eps^2\log\tfrac1{2\eps}.$$
> Hence the endpoint law from every source law is $\delta_{x^\star_w}$.
> (c) The following are equivalent: (i) there exists $w_0>0$ with $x^\star_{w_0}=z$; (ii) $x^\star_w=z$ for every $w\ge0$; (iii) $z\in\operatorname{conv}\nn(z)$, i.e. $z\in\mathcal C$. (At $w=0$, $x^\star_0=z$ holds always, so $w=0$ alone does not imply (iii).)
> (d) $x^\star_w$ is a training atom $\iff$ $z$ is a training atom.
> (e) (Two-atom tie, the DA's case.) If $K=2$, $\lambda=(\tfrac12,\tfrac12)$, $z=(a+b)/2$ and
> $\nn(z)=\{a,b\}$ (in any dataset containing $a,b$), every source converges to the midpoint $z$, for
> every $w\ge0$: $\Pr(X_1=z)=1$. If $N=2$ and $p_u$ is uniform (the exact unconditional field), the
> rate improves to $|x_t-tz|\le\eps|x_0|$, exactly as for $w=0$.

*Proof.*

**Setup.** Put $c:=(1+w)z$, $\Phi(x):=\tfrac12|x-c|^2+wg(x)$, $1$-strongly convex and continuous,
so it has a unique minimiser $x^\star:=x^\star_w$, and $0\in\partial\Phi(x^\star)=x^\star-c+w\,\partial g(x^\star)$.
Write $m^\star:=(c-x^\star)/w\in\partial g(x^\star)=\operatorname{conv}\nn(x^\star)$ when $w>0$;
for $w=0$, $x^\star=z$ and (H) is $dx/d\tau=z-x$, so all claims are immediate
($x_t=\eps x_0+tz$, Eq. (11)). Assume $w>0$. Put $D(\tau)=|x(\tau)-x^\star|$ and
$\eta(t):=\tfrac{\eps}{2}A^2+\tfrac{\eps^2}{t}\log\tfrac{1}{p_{u,\min}}$.

**Step 1 (part (a)).** By convexity, $x$ minimises $\Phi$ iff $0\in\partial\Phi(x)$ iff
$c-x\in w\,\partial g(x)=w\operatorname{conv}\nn(x)$; the minimiser is unique.

**Step 2 (the soft-max is uniformly close to $g$).** Since $-\tfrac t2|a_j|^2=-\tfrac12|a_j|^2+\tfrac\eps2|a_j|^2$,
$G^u_t(x)=\beta^{-1}\log\sum_jp_{u,j}e^{\beta(h_j(x)+\eps|a_j|^2/2)}$ with $h_j(x)=\langle x,a_j\rangle-\tfrac12|a_j|^2$.
A weighted log-sum-exp lies between $\max_j(h_j+\eps|a_j|^2/2)+\beta^{-1}\log p_{u,\min}$ and
$\max_j(h_j+\eps|a_j|^2/2)$, hence
$$-\beta^{-1}\log\tfrac1{p_{u,\min}}\ \le\ G^u_t(x)-g(x)\ \le\ \tfrac\eps2A^2\qquad\forall x .$$
The oscillation of $G^u_t-g$ over $\R^d$ is therefore at most $\eta(t)$ ($\beta^{-1}=\eps^2/t$).

**Step 3 (a one-sided monotonicity inequality).** For every $x$:
$\langle x-x^\star,\nabla G^u_t(x)-m^\star\rangle\ge-\eta(t)$. Indeed convexity of $G^u_t$ gives
$\langle\nabla G^u_t(x),x-x^\star\rangle\ge G^u_t(x)-G^u_t(x^\star)$ and $m^\star\in\partial g(x^\star)$
gives $-\langle m^\star,x-x^\star\rangle\ge g(x^\star)-g(x)$; adding,
the left side is $\ge(G^u_t-g)(x)-(G^u_t-g)(x^\star)\ge-\eta(t)$ by Step 2.

**Step 4 (energy inequality).** By (H) and $c=x^\star+wm^\star$,
$\frac{dx}{d\tau}=-(x-x^\star)-w(m_u-m^\star)$, so by Step 3
$$\tfrac12\tfrac{d}{d\tau}D^2=-D^2-w\langle x-x^\star,m_u-m^\star\rangle\le-D^2+w\,\eta(t).$$
For $\tau\le\tau_0:=\log2$ use instead $|m_u-m^\star|\le2A$ (both lie in $\operatorname{conv}\{a_j\}$):
$\frac{d}{d\tau}D\le-D+2wA$, so $D(\tau_0)\le\max\{D(0),2wA\}$.

**Step 5 (integration).** For $\tau\ge\tau_0$ we have $t\ge\frac12$, so
$\eta\le\tfrac12A^2e^{-s}+2\log\tfrac1{p_{u,\min}}e^{-2s}$ at time $s$, and
$$D^2(\tau)\le e^{-2(\tau-\tau_0)}D^2(\tau_0)+2w\int_{\tau_0}^\tau e^{-2(\tau-s)}\eta(s)\,ds .$$
Using $e^{-2(\tau-\tau_0)}=4\eps^2$, $\int_{\tau_0}^\tau e^{-2(\tau-s)}e^{-s}ds\le e^{-\tau}=\eps$ and
$\int_{\tau_0}^\tau e^{-2(\tau-s)}e^{-2s}ds=\eps^2(\tau-\tau_0)=\eps^2\log\tfrac1{2\eps}$ gives (b);
the right side tends to $0$, so $x_t\to x^\star$ for every $x_0$.

**Step 6 (part (c)).** Fix $w>0$. By Step 1, $x^\star_w=z$ iff $c-z=wz\in w\operatorname{conv}\nn(z)$ iff
$z\in\operatorname{conv}\nn(z)$, a condition that does not involve $w$. Hence (i)$\Rightarrow$(iii) (take
$w=w_0$), (iii)$\Rightarrow$ $x^\star_w=z$ for every $w>0$, and $x^\star_0=z$ always, which gives (ii);
(ii)$\Rightarrow$(i) is immediate.

**Step 7 (part (d)).** Atoms are distinct, so $\nn(a_j)=\{a_j\}$. If $x^\star=a_j$, Step 1 gives
$(1+w)z-a_j=wa_j$, i.e. $z=a_j$. Conversely if $z=a_j$ then $z\in\operatorname{conv}\nn(z)$ and
$x^\star=z$ by (c).

**Step 8 (part (e)).** $z=(a+b)/2\in\operatorname{conv}\{a,b\}=\operatorname{conv}\nn(z)$, so
$x^\star_w=z$ by (c) and (b) applies. For $N=2$ write $\nu=(a-b)/2$ and
$\tanh$-form: $m_u=z+\nu\tanh(\beta\langle x-tz,\nu\rangle+B_u)$ with $B_u=\tfrac12\log(p_{u,a}/p_{u,b})$.
With $u=\langle x-tz,\hat\nu\rangle$: $du/d\tau=-u-w|\nu|\tanh(\beta|\nu|u+B_u)$ and
$P^\perp(x-tz)$ obeys $d/d\tau=-\,\cdot$. For $B_u=0$, $u\,du/d\tau\le-u^2$, so
$|x_t-tz|\le\eps|x_0|$ (at $t=0$, $x-tz=x_0$). $\square$

**Remarks.** (i) The DA's slope heuristic is the case $N=2$: in the profile coordinate the hard
conjunction is $F(\zeta)=-w\tanh(\zeta+B_u)$, slope $-w\operatorname{sech}^2B_u<0$, and Theorem H1(e)
upgrades the local statement to a global one with no exceptional set. (ii) *The candidate set
fails under hard conditioning.* Example: atoms $0,1.5,2$ on the line, conjunction of $0$ and $2$
($z=1$, $\nn(1)=\{1.5\}$). Then $x^\star_w=1-w/2$ for $0\le w\le\frac12$ (the virtual point
$(1+w)z-w\cdot1.5$ inside the Voronoi cell of $1.5$, not in $\mathcal C'=\{0,0.75,1.5,1.75,2\}$),
and $x^\star_w=0.75$ (the tie of $0$ and $1.5$) for $w\ge\frac12$. So for $0<w<\frac12$ the
endpoint is a deterministic point that is neither an atom nor a candidate: the template (S1)
of Section 5, whose limits lie in $\mathcal C'$, is specific to positive priors. (iii) For
$w\in[-1,0)$ (negative guidance) the field is a positive combination but the priors are not
positive; not analysed here.

### 1.4 Theorem H2 (labels covering several examples)

> **Theorem H2 (local result).** Let $p_k$ have supports $S_k$ (pairwise disjoint, as for class labels), $p_u\in\Ppos$, $w\ge0$, and let the source law $\pi_0$ give positive mass to every nonempty open set (true for $\pi_0=\N(0,I_d)$, the source of the paper, which has an everywhere positive density). H2 identifies limits that attract open sets of sources; it does **not** classify the endpoint law (see GAP below).
> (a) (Gradient structure.) $\frac{dx}{d\tau}=-\nabla\Psi_t(x)$ with
> $\Psi_t=\tfrac12|x|^2+wG^{u}_t-(1+w)\sum_k\lambda_kG^{p_k}_t$, a difference of convex functions
> converging uniformly to $\Psi=\tfrac12|x|^2+wg_u-(1+w)\sum_k\lambda_kg_k$,
> $g_k(x)=\max_{j\in S_k}h_j(x)$.
> (b) (Virtual atoms.) For a choice $J=(j_1,\dots,j_K,j_u)$, $j_k\in S_k$, let
> $\Omega_J$ be the open set of $x$ whose nearest atom in $S_k$ is $a_{j_k}$ uniquely for every $k$
> and whose nearest atom in $\{a_j\}$ is $a_{j_u}$ uniquely, and
> $v_J:=(1+w)\sum_k\lambda_ka_{j_k}-wa_{j_u}$. If $v_J\in\Omega_J$, the initial points converging to $v_J$
> contain a nonempty open set, so $\Pr(X_1=v_J)>0$ under $\pi_0$.
> (c) (Ties.) Let $j_k\in S_k$, $z:=\sum_k\lambda_ka_{j_k}$, suppose $a_{j_k}$ is the unique nearest
> atom of $S_k$ to $z$ for each $k$, and $z\in\operatorname{conv}\nn(z)$ (nearest atoms in the whole
> set). Then the initial points converging to $z$ contain a nonempty open set, for every $w\ge0$.
> In particular a two-class conjunction ($\lambda=(\frac12,\frac12)$) at a tie $z=(a+b)/2$ with
> $a\in S_1$, $b\in S_2$, $\nn(z)=\{a,b\}$ has $\Pr(X_1=z)>0$ for every $w\ge0$.

*Proof.*

**Setup.** $\nabla G^{p}_t=m_p$ for every prior (zero entries allowed), which gives (a);
uniform convergence $G^{p_k}_t\to g_k$ is Step 2 of Theorem H1 with $p_{\min}$ the least positive
entry of $p_k$. For (b) and (c) fix a centre $\bar x$ ($=v_J$ or $z$) and $\rho>0$, and let
$U=B(\bar x,2\rho)$. *Notation:* the gap $\Delta_S$ below is defined only for supports with $|S|\ge2$;
for $|S|=1$ the posterior of that prior is the single atom and no gap is needed.

**Step 1 (concentration of the class posteriors).** For prior $p$ supported on $S$ and atoms
$j,j^\star\in S$, $q_{p,j}/q_{p,j^\star}=(p_j/p_{j^\star})\exp\{-\tfrac{t^2}{2\eps^2}(|x/t-a_j|^2-|x/t-a_{j^\star}|^2)\}$.
If $a_{j^\star}$ is the unique nearest atom of $S$ to every point of $U$ with gap
$\gamma=\inf_{y\in U}\min_{j\in S\setminus j^\star}(|y-a_j|^2-|y-a_{j^\star}|^2)>0$. Explicitly: if $|S|=1$
there is nothing to prove ($m_p=a_{j^\star}$). If $|S|\ge2$, so $\operatorname{diam}S>0$, define the
squared-distance gap at the centre $\Delta_S:=\min_{j\in S\setminus j^\star}(|\bar x-a_j|^2-|\bar x-a_{j^\star}|^2)>0$.
For $y\in U$, $|y-a_j|^2-|y-a_{j^\star}|^2=\Delta_{S,j}+2\langle\bar x-y,a_j-a_{j^\star}\rangle$ with
$|\langle\bar x-y,a_j-a_{j^\star}\rangle|\le2\rho\operatorname{diam}S$, so $\rho\le\Delta_S/(8\operatorname{diam}S)$ gives
$\gamma\ge\Delta_S-4\rho\operatorname{diam}S\ge\Delta_S/2$. Then for $x/t\in U$:
$|m_p-a_{j^\star}|\le\operatorname{diam}(S)\,|S|\,\max_j\tfrac{p_j}{p_{j^\star}}\,e^{-t^2\gamma/2\eps^2}=:e_S(t)$,
which is nonincreasing for $t\ge\frac12$ and tends to $0$.

**Step 2 (part (b)).** On $\{x/t\in U\}$, $\frac{dx}{d\tau}=v_J-x+r(x,t)$ with
$|r|\le(1+w)\sum_k\lambda_ke_{S_k}(t)+w\,e_{A}(t)=:e(t)$. So $\frac{d}{d\tau}|x-v_J|\le-|x-v_J|+e(t)$.
Choose $t_1\ge\frac12$ with $e(t)<\rho/2$ and $(\rho+\eps|v_J|)/t\le2\rho$ for $t\ge t_1$ (the latter
gives $x/t\in U$ when $|x-v_J|\le\rho$). Then $B(v_J,\rho)$ is forward invariant after $t_1$, and
$|x-v_J|\le e^{-(\tau-\tau_1)}\rho+\int_{\tau_1}^\tau e^{-(\tau-s)}e(s)ds\to0$.

**Step 3 (part (c)).** On $\{x/t\in U\}$, $\frac{dx}{d\tau}=(1+w)z-wm_u-x+r$ with
$|r|\le(1+w)\sum_k\lambda_ke_{S_k}(t)=:e(t)$. Steps 2--3 of Theorem H1 with $x^\star=m^\star=z$ (valid
because $z\in\partial g(z)$) give $\langle x-z,m_u-z\rangle\ge-\eta(t)$ for all $x$, hence
$\tfrac12\tfrac{d}{d\tau}|x-z|^2\le-|x-z|^2+w\eta(t)+|x-z|e(t)$. Choose $t_1$ with
$w\eta(t)+\rho e(t)<\rho^2/2$ and $(\rho+\eps|z|)/t\le2\rho$ for $t\ge t_1$. At $|x-z|=\rho$ the right
side is negative, so $B(z,\rho)$ is forward invariant after $t_1$ and $|x-z|^2\to0$ as in Step 5 of H1.
For the two-class tie: $\nn(z)=\{a,b\}$ and disjoint classes make $a$ (resp. $b$) the unique
nearest atom of $S_1$ (resp. $S_2$) to $z$, and $z\in\operatorname{conv}\{a,b\}$.

**Conclusion.** In (b) and (c), the states at time $t_1$ in the open ball converge to the centre.
For $t_1<1$ the field is smooth on $\R^d\times[0,t_1]$ and globally Lipschitz in $x$ there, so the
flow map $\Phi_{0,t_1}$ is a diffeomorphism of $\R^d$ and the set of initial points
$\Phi_{0,t_1}^{-1}(B(\bar x,\rho))$ is open and nonempty. By the hypothesis on $\pi_0$ it has positive
$\pi_0$-probability. $\square$

**Examples (computed, Section 1.5).**
(E1) $S_1=\{0,10\}$, $S_2=\{4\}$, uniform unconditional on $\{0,4,10\}$, $\lambda=(\frac12,\frac12)$:
the two class-conjunction ties are $2=(0+4)/2$ and $7=(4+10)/2$, both in $\mathcal C$ with $\nn=\{0,4\}$ and
$\{4,10\}$; by H2(c) both attract open sets for every $w\ge0$, so each has positive probability
(proved). Heuristically, the cell analysis of H2(b) gives no other stable equilibrium of the limit
flow on the line and the point $5$ (tie of the class-1 examples) repels; this is **not** a proof that
every trajectory converges. Numerically every computed source ends at $2$ or $7$, so in this example
no endpoint was a training atom (numerical observation, not a theorem).
(E2) $S_1=\{0,6\}$, $S_2=\{2\}$, extra unlabelled atom $1.4$, $w=\frac12$: $v_J=1-0.4w=0.8$ lies in
the Voronoi cell of $1.4$ (a virtual atom, H2(b)) and $4=(2+6)/2$ is a tie (H2(c)).

**GAP (H2).** Convergence of every trajectory for general supports (the analogue of (S1)) and the
statement "the endpoint law is supported on the virtual atoms and ties" are not proved: $\Psi_t$
is not convex, and the energy argument needs control of $\partial_\tau\Psi_t$ for priors with zero
entries (Lemma `lem:signedconv` uses $p\in\Ppos$). In E1 the claim "every source ends at 2 or 7" is
numerical only.

### 1.5 Numerical verification (R5)

Script `scripts/theory/paperA_hard_conjunction_check.py`, output
`results/paperA_proofs_20261203/hard_conjunction_check.json`. LSODA, rtol $10^{-10}$, to
$\tau=14$ ($\eps=8\cdot10^{-7}$); prox computed independently by the dual QP on the simplex (SLSQP).

* **Theorem H1, 16 random instances** ($d\in\{1,..,4\}$, $N\in\{2,..,7\}$, $K\ge2$ conditions,
  equal or random $\lambda$, random positive $p_u$), $w\in\{0,0.3,1,3,10\}$, 6 sources each
  (scales 1 to 11): every endpoint (at $\tau=12$, $\eps=6\cdot10^{-6}$) lies within $2.6\cdot10^{-4}$ of the
  independently computed $x^\star_w$ (consistent with the $O(\eps|x_0|)$, $O(\sqrt{w\eps})$ terms of the
  bound); the squared error never exceeds $0.25\times$ the bound of H1(b) at any of 120 checkpoints per
  trajectory (the factor $0.25$ is attained at $w=0$, where the bound is $4\eps^2|x_0-z|^2$ and the error is
  exactly $\eps^2|x_0-z|^2$); the characterisation (a) holds (dual weights vanish off $\nn(x^\star)$); and
  "$x^\star_w=z\iff z\in\mathcal C$" agrees with an independent NNLS test in every case with $w>0$.
* **Two-atom tie inside a larger set** (4 datasets in $d=3$, 5 extra atoms, tie not at the origin,
  $w\in\{0,0.5,2,20\}$, 8 sources each): $|x^\star_w-z|\le2\cdot10^{-10}$ (prox solver accuracy) and every
  endpoint within $5.7\cdot10^{-5}$ of $z$.
* **Non-candidate limit** (atoms $0,1.5,2$; conjunction of $0,2$): prox gives $x^\star=0.9,0.8,0.75,0.75,0.75$ at
  $w=0.2,0.4,0.5,1,3$, matching $1-w/2$ / $0.75$.
* **Theorem H2 examples** (81 sources $x_0\in[-6,14]$, $\tau=12$): E1 at $w=0,0.5,2$: endpoints $\{2:25,\ 7:56\}$,
  no training atom; E2 at $w=\frac12$: endpoints $\{0.8:25,\ 4:56\}$ (virtual atom $0.8$ and tie $4$).

### 1.6 Suggested LaTeX insertion (R5)

At the `TODO(author): R5` comment (after Eq. (11), `eq:hard-average`), replace "Our later results
assume strictly positive priors and say nothing about this regime" by a pointer, and add to
Appendix B ("Hard conditioning", `\subsection{Hard conditioning}`, after Proposition `prop:uncond`):

```latex
\begin{proposition}[Hard conjunction]\label{prop:hardconj}
\emph{Setting.} $h=0$, identifying labels $y^{i_1},\dots,y^{i_K}$, weights $\lambda_k>0$ summing to one,
$z=\sum_k\lambda_ka_{i_k}$, $p_u\in\Ppos$, $w\ge0$, and
$v=(1+w)\sum_k\lambda_kv_{e_{i_k}}-w\,v_{p_u}$; $g(x)=\max_j(\langle x,a_j\rangle-|a_j|^2/2)$.
\emph{Conclusion.} Every trajectory converges to $x^\star_w=\operatorname{prox}_{wg}((1+w)z)$, the unique
point with $(1+w)z-x^\star_w\in w\operatorname{conv}\nn(x^\star_w)$; $x^\star_w=z$ for all $w\ge0$ iff
$z\in\mathcal C$, and $x^\star_w$ is an atom iff $z$ is. In particular at a two-atom tie the hard
conjunction sends every source to the midpoint for every $w\ge0$.
\end{proposition}
```
and in the main text (Section 5.5 or the Limitations) one sentence: "Under hard conditioning the
conjunction needs no threshold: at a two-atom tie it sends every source to the midpoint for every
$w\ge0$ (Proposition~\ref{prop:hardconj}); the label-noise threshold $w_c\to0$ as $B\to\infty$ is
consistent with this limit." Theorem H2 is best kept as a remark with Example E1 ("with class labels
the conjunction can have several off-support endpoints and none on the training set"), flagged as
local.

---------------------------------------------------------------------------------------------

## 2. Item S6 / R1-Q3: an explicit bound for the CIFAR-10 two-atom handoff

### 2.1 Status

**Proved**: an explicit comparison bound (Proposition S6) for how far the full-field profile
variable $\zeta=s=r\beta\langle x-tz,e\rangle$ can drift from the reduced two-atom one after the
handoff, in terms of computable per-pair/per-source quantities (handoff tolerance, the geometry
$\rho_l=|a_l-z|/r$, $\alpha_l=\langle a_l-z,e\rangle/r$, $B$, $w$, time), plus robust barrier tests
(Corollary S6) and a proof of the single-atom retention rule (Proposition S6').
**Checked per source** (floating point): all $59{,}390$ archived pair handoffs pass the barrier tests
with the computed values and give the same class as the replay; 0 sources lie within the bound of
the basin boundary. This shows that every *stored* trajectory passes the test; it does **not** prove
that every exact trajectory is classified correctly, because the handoff states come from a
floating-point integration and the test itself is evaluated in floating point.
**GAP**: the archived handoff state itself is a floating-point state of the first-stage integration
(rtol $10^{-6}$); the bound concerns the continuation only, and its evaluation is not interval-verified.

### 2.2 Setting and notation

Pair $(i,j)$, $z=(a_i+a_j)/2$, $r=|a_i-a_j|/2$, $e=(a_i-a_j)/2r$, $S=\{i,j\}$, off-pair set
$O=\{l\ne i,j\}$; hypothesis $\nn(z)=S$, i.e. $\rho_l:=|a_l-z|/r>1$ for $l\in O$ (margin
$\rho_{\min}^2\ge3.2$ for all CIFAR pairs). $\alpha_l:=\langle a_l-z,e\rangle/r$,
$\alpha_{\max}=\max_O|\alpha_l|$, $\rho_{\max}=\max_O\rho_l$. Priors: $p_1,p_2$ the label-noise priors
at $y^i,y^j$ (bandwidth $h$, $B=|y^i-y^j|^2/4h^2$), $p_3$ uniform; coefficients
$c=(\frac{1+w}2,\frac{1+w}2,-w)$, $w\ge0$; $B_1=B$, $B_2=-B$, $B_3=0$. Profile variable
$s=r\beta q$, $q=\langle x-tz,e\rangle$ (the paper's $\zeta$; `cifar_pair_profile.py` uses the same
$s$). $F=F_w$ of Eq. (`eq:composition-mean`), $s_u=\operatorname{arccosh}\sqrt{w/w_c}$ for $w>w_c$.
$\mu_k$ = off-pair mass of posterior $k$, $R^u:=\sum_{l\in O}w_l/(w_i+w_j)=\mu_3/(1-\mu_3)$,
$K_c:=(1+w)e^{2B}+w$, and
$$g(\sigma):=\min_{l\in O}\Bigl[\tfrac12(\rho_l^2-1)-F(\sigma)\bigl(\alpha_l-\tanh\sigma\bigr)\Bigr].$$
The stored handoff rule guarantees $\mu_k<\mathrm{tol}$ for all three posteriors, so
$R^u(\tau_h)<\theta:=\mathrm{tol}/(1-\mathrm{tol})$.

### 2.3 Statements

> **Lemma S6.1 (exact profile equation with remainder).** Along every trajectory
> $$\frac{ds}{d\tau}=\frac st+r^2\beta F(s)+r\beta\langle\omega,e\rangle,\qquad
> \omega:=\bar m-z-rF(s)e=\sum_kc_k\sum_{l\in O}q_{k,l}\,(a_l-\bar a_k),\quad \bar a_k=z+r\tanh(s+B_k)e,$$
> and $|\langle\omega,e\rangle|\le r(\alpha_{\max}+1)\sum_k|c_k|\mu_k$,
> $|\omega|\le r(\rho_{\max}+1)\sum_k|c_k|\mu_k$.

> **Lemma S6.2 (prior comparison).** Assume $p_1,p_2$ are the Gaussian label-noise priors of the
> paper at the queries $y^i,y^j$ (kernel $K_h$, so $p_{1,l}\le p_{1,i}$, $p_{2,l}\le p_{2,j}$ for every $l$, and
> $p_{1,i}/p_{1,j}=p_{2,j}/p_{2,i}=e^{2B}$), and $p_3$ is uniform. Then $\mu_k\le e^{2B}R^u$ ($k=1,2$),
> $\mu_3\le R^u$; hence $\sum_k|c_k|\mu_k\le K_cR^u$. The lemma uses this structure and does not hold
> for arbitrary priors.

> **Lemma S6.3 (off-pair odds).** For $l\in O$ let $\Lambda_l=\log(w_l/(w_i+w_j))$ and
> $\kappa_l=\tfrac12(|a_l-z|^2-r^2)-\langle\bar m-z,\,a_l-\bar a_3\rangle$. Then
> $\frac{d\Lambda_l}{d\tau}=\frac{\Lambda_l+H}{t}-\beta\kappa_l$ with $H\in[0,\log2]$ the entropy of the
> uniform pair-conditional posterior, and, whenever $R^u\le\frac12$,
> $\frac{dR^u}{d\tau}\le-\beta(\min_l\kappa_l)R^u$. Moreover $\min_l\kappa_l\ge r^2[g(s)-K_c(\rho_{\max}+1)^2R^u]$.

> **Proposition S6 (post-handoff comparison).** Let $\tau_h$ be a time with $R^u(\tau_h)\le\theta$, let
> $\hat s$ solve the reduced equation $d\hat s/d\tau=\hat s/t+r^2\beta F(\hat s)$, $\hat s(\tau_h)=s(\tau_h)$, and fix
> $T<\infty$ and two envelope functions of $(\tau,\Delta,\bar R)$:
> $\Phi(\tau,\Delta)\ge\sup\{F'(\sigma):|\sigma-\hat s(\tau)|\le\Delta\}$, locally Lipschitz and nondecreasing in $\Delta$
> (e.g. $\Phi=F'(\hat s)+\|F''\|_\infty\Delta$, the choice of the script), and
> $\hat\kappa(\tau,\Delta,\bar R)\le\inf\{g(\sigma):|\sigma-\hat s(\tau)|\le\Delta\}-K_c(\rho_{\max}+1)^2\bar R$,
> nonincreasing in $\Delta$ and in $\bar R$, Borel measurable in $(\tau,\Delta,\bar R)$ and bounded on bounded
> sets (it need not be continuous; the script's $\hat\kappa$ is a finite-cell step function of the
> continuous quantities $\hat s(\tau),\Delta,\bar R$, hence Borel). Fix $\epsilon_0>0$ and **assume** that an
> absolutely continuous solution $(\Delta,\bar R)$ on $[\tau_h,T]$ exists (a solution of the integrated
> equations; existence is not claimed for a discontinuous $\hat\kappa$ in general, and in practice it
> is the numerically integrated envelope that is used) of
> $$\Delta'=\Bigl(\tfrac1t+r^2\beta\,\Phi(\tau,\Delta)\Bigr)\Delta+r^2\beta K_c(\alpha_{\max}+1)\bar R,\qquad \Delta(\tau_h)=\epsilon_0,$$
> $$\bar R'=-r^2\beta\,\hat\kappa(\tau,\Delta,\bar R)\,\bar R,\qquad \bar R(\tau_h)=\theta+\epsilon_0,$$
> and suppose $\bar R\le\frac12$ on $[\tau_h,T]$. Then $|s-\hat s|<\Delta$ and $R^u<\bar R$ on $[\tau_h,T]$.
> (The envelope starts strictly above the data, so no limit $\epsilon_0\to0$ is taken; $\epsilon_0$ may be
> any positive number, e.g. at the floating-point resolution.)
> In words: the shift of $\zeta$ caused by the neglected off-pair field is at most $\Delta$, driven by
> $r^2\beta K_c(\alpha_{\max}+1)\theta\,e^{-\int r^2\beta\hat\kappa}$ and amplified only by the reduced
> dynamics' own rate $1/t+r^2\beta F'$. If $\hat\kappa\ge\kappa_0>0$ along the way, the total injected
> drift is at most $K_c(\alpha_{\max}+1)\theta/\kappa_0$ in units of $s$.

> **Corollary S6 (robust classification).** Under the hypotheses of Proposition S6, at a time $\tau_1$:
> (i) if $a:=|\hat s|+\Delta<s_u$, $\ a/t+r^2\beta F(a)+r^2\beta K_c(\alpha_{\max}+1)\bar R<0$ and
> $\inf_{|\sigma|\le a}g(\sigma)>K_c(\rho_{\max}+1)^2\bar R$, the full trajectory converges to the midpoint $z$;
> (ii) if $\sigma_0:=|\hat s|-\Delta>s_u$ (or $>0$ when $w\le w_c$),
> $\inf_{\sigma\ge\sigma_0}F(\sigma)>K_c(\alpha_{\max}+1)\bar R$ and
> $\inf_{\pm\sigma\ge\sigma_0}g(\sigma)>K_c(\rho_{\max}+1)^2\bar R$ (sign of $\hat s$), the full trajectory converges
> to $a_i$ ($\hat s>0$) or $a_j$ ($\hat s<0$).

> **Proposition S6' (single-atom retention).** For a field $\sum_kc_kv_{p_k}$ ($\sum c_k=1$; all
> posteriors defined on the same atom set $\{a_j\}$; priors otherwise arbitrary, with $p_{k,\star}>0$; one of
> them the uniform prior, whose weights are all positive), suppose at some time all posteriors put mass $>1-\mathrm{tol}$ on the same
> atom $a_\star$, $\mathrm{tol}<\frac12$, and
> $\bigl(\sum_k|c_k|\bigr)\frac{\mathrm{tol}}{1-\mathrm{tol}}D_\star<\frac{d_\star}2$, with
> $d_\star=\min_{j\ne\star}|a_j-a_\star|$, $D_\star=\max_j|a_j-a_\star|$. Then $x_t\to a_\star$.

### 2.4 Proofs

*Proof of Lemma S6.1.* **Setup.** $L=\operatorname{span}\{e\}$; by Step 1 of the proof of Theorem 5.4
(Eq. (28)), the posterior of prior $k$ conditioned on $S$ is the two-atom posterior with log-odds
$\log(p_{k,i}/p_{k,j})+\langle\xi,a_i-a_j\rangle=2B_k+2s$ (here $\xi=\beta qe$, $\langle\xi,a_i-a_j\rangle=2r\beta q$),
so its mean is $\bar a_k$. **Step 1.** By the decomposition in Step 2 of that proof,
$m_k=(1-\mu_k)\bar a_k+\sum_{l\in O}q_{k,l}a_l$, hence $\bar m=\sum_kc_k\bar a_k+\omega$ and
$\sum_kc_k\bar a_k=z+rF(s)e$ ($\sum c_k=1$, definition of $F_w$). **Step 2.** $dq/d\tau=\langle\bar m-x-\eps z,e\rangle=\langle\bar m-z,e\rangle-q$
and $d\beta/d\tau=\beta(1+t)/t$ give $ds/d\tau=r\beta q/t+r\beta\langle\bar m-z,e\rangle$, which is the
claim. **Step 3.** $|\langle a_l-\bar a_k,e\rangle|\le r(|\alpha_l|+1)$ and $|a_l-\bar a_k|\le r(\rho_l+1)$. $\square$

*Proof of Lemma S6.2.* $\frac{q_{k,l}}{q_{k,i}+q_{k,j}}=\frac{p_{k,l}w_l}{p_{k,i}w_i+p_{k,j}w_j}\le\frac{p_{k,l}}{\min(p_{k,i},p_{k,j})}\frac{w_l}{w_i+w_j}$.
For $k=1$, $p_{1,l}\le p_{1,i}$ (the kernel is maximal at $y^i$) and $p_{1,i}/p_{1,j}=e^{2B}$; symmetrically for
$k=2$; $k=3$ is uniform. Sum over $l$ and use $\mu_k\le\sum_lq_{k,l}/(q_{k,i}+q_{k,j})$. $\square$

*Proof of Lemma S6.3.* $\Lambda_l=E_l-\log(e^{E_i}+e^{E_j})$, so $\dot\Lambda_l=\sum_{a\in S}\varrho_a\dot L_{l,a}$ with
$\varrho$ the uniform pair-conditional weights. Lemma 0 with the midpoint $z$ ($\delta=|a_l-z|^2-r^2$ for both
$a\in S$) gives $\dot\Lambda_l=\frac1t\sum_a\varrho_aL_{l,a}-\beta(\frac\delta2-\langle\bar m-z,a_l-\bar a_3\rangle)$,
and $\sum_a\varrho_aL_{l,a}=\Lambda_l+H(\varrho)$ because $L_{l,a}-\Lambda_l=-\log\varrho_a$. Then
$\dot R^u=\sum_le^{\Lambda_l}\dot\Lambda_l$; if $R^u\le\frac12$ every $\Lambda_l\le\log R^u\le-\log2\le-H$, so
the first term is $\le0$. Finally
$\kappa_l/r^2=\tfrac12(\rho_l^2-1)-F(s)(\alpha_l-\tanh s)-\langle\omega,a_l-\bar a_3\rangle/r^2$ and Lemmas
S6.1--S6.2 bound the last term by $K_c(\rho_{\max}+1)^2R^u$. $\square$

*Proof of Proposition S6.* **Setup.** Along the given envelope $(\Delta,\bar R)$ put
$\phi(\tau):=\Phi(\tau,\Delta(\tau))$ and $k(\tau):=\hat\kappa(\tau,\Delta(\tau),\bar R(\tau))$; these are now fixed
functions of $\tau$ (bounded and measurable on $[\tau_h,T]$: $\tau\mapsto(\tau,\Delta(\tau),\bar R(\tau))$ is continuous and
$\Phi,\hat\kappa$ are Borel, so the compositions are Borel; boundedness holds because $\Delta,\bar R$ are
bounded on the compact interval), and $(\Delta,\bar R)$ solves the *linear* system with coefficients
$\phi,k$. Let $T^\ast$ be the supremum of $\tau\le T$ such that $|s-\hat s|<\Delta$ and $R^u<\bar R$ on
$[\tau_h,\tau]$. Both hold at $\tau_h$ ($0<\epsilon_0$, $R^u(\tau_h)\le\theta<\theta+\epsilon_0$), and all four functions are
continuous, so $T^\ast>\tau_h$. **Step 1.** On $[\tau_h,T^\ast)$, $s(\tau)\in[\hat s-\Delta,\hat s+\Delta]$ and
$R^u\le\bar R\le\frac12$, so Lemma S6.3 and the definition of $\hat\kappa$ give $\min_l\kappa_l\ge r^2k(\tau)$ and
$\dot R^u\le-r^2\beta kR^u$, while $\dot{\bar R}=-r^2\beta k\bar R$. Hence $R^u/\bar R$ is nonincreasing and
$R^u\le\frac{\theta}{\theta+\epsilon_0}\bar R<\bar R$ on $[\tau_h,T^\ast)$. **Step 2.** With $e=s-\hat s$, Lemma S6.1,
Lemma S6.2 and the mean value theorem ($F(s)-F(\hat s)=F'(\sigma)e$ with $|\sigma-\hat s|\le|e|<\Delta$, so
$\operatorname{sign}(e)(F(s)-F(\hat s))\le\phi|e|$; only an upper bound of $F'$ is needed) give, for the upper
Dini derivative, $D^+|e|\le(\frac1t+r^2\beta\phi)|e|+r^2\beta K_c(\alpha_{\max}+1)R^u$. With $u:=\Delta-|e|$,
$D_+u\ge(\frac1t+r^2\beta\phi)u+r^2\beta K_c(\alpha_{\max}+1)(\bar R-R^u)\ge(\frac1t+r^2\beta\phi)u$, and
$u(\tau_h)=\epsilon_0>0$; by Grönwall's inequality for Dini derivatives,
$u(\tau)\ge\epsilon_0\exp\int_{\tau_h}^\tau(\frac1t+r^2\beta\phi)\,d\tau'>0$ (the exponent is finite: $\phi$ is bounded
and $1/t$, $\beta$ are bounded on $[\tau_h,T]$, $\tau_h>0$). So $|e|<\Delta$ on $[\tau_h,T^\ast)$, with a
positive margin. **Step 3.** If $T^\ast<T$, the two strict inequalities hold on $[\tau_h,T^\ast]$ with
margins bounded below ($u\ge\epsilon_0e^{-C}$, $\bar R-R^u\ge\frac{\epsilon_0}{\theta+\epsilon_0}\bar R$, and $\bar R$ is
bounded below on the compact interval), so by continuity they hold slightly beyond $T^\ast$,
contradicting maximality. Hence $T^\ast=T$. $\square$
The last sentence of the statement follows from $\bar R\le(\theta+\epsilon_0)e^{-\kappa_0r^2(\tilde\tau-\tilde\tau_h)}$ and
$\int r^2\beta\bar R\,d\tau\le(\theta+\epsilon_0)/\kappa_0$ when $k\ge\kappa_0$.

*Remark (why no limit is needed).* An earlier draft took $\epsilon_0\to0$ and invoked continuous
dependence on initial data; that step needs continuity of $\hat\kappa$, which the tabulated lower bound
of the script does not have. Starting the envelope at $(\epsilon_0,\theta+\epsilon_0)$ makes the statement
exact for every $\epsilon_0>0$, and the bound used in practice is that envelope for a tiny $\epsilon_0$.
**Numerics with $\epsilon_0>0$ (done).** The first run integrated the envelope from $(0,\theta)$. It was rerun
as the statement requires, from $(\epsilon_0,\theta+\epsilon_0)$ with $\epsilon_0=10^{-12}$
(`paperA_handoff_bound.py --eps0 1e-12`, output `results/paperA_proofs_20261203/handoff_bound_eps0_1e-12/`):
all $59{,}390$ stored handoffs again pass the barrier test, every per-source class is identical to the
first run and to the replay, and the largest $\Delta$ at decision is $3.05\cdot10^{-5}$. The remaining
limitation is unchanged: the handoff states and the envelope integration are floating point, so the
result is that every stored trajectory passes the post-handoff test, not that every exact trajectory
is certified.

*Proof of Corollary S6.* (i) From $\tau_1$ on, while $|s|\le a$ and $R^u\le\bar R(\tau_1)$:
$\min_l\kappa_l\ge r^2\kappa_0$ with $\kappa_0:=\inf_{|\sigma|\le a}g-K_c(\rho_{\max}+1)^2\bar R(\tau_1)>0$, so $R^u$
decreases. At $|s|=a$, by oddness of $F$,
$\frac{d|s|}{d\tau}\le\frac at+r^2\beta\bigl(F(a)+K_c(\alpha_{\max}+1)\bar R(\tau_1)\bigr)$; the bracket is negative
by hypothesis and the right side decreases in $\tau$ ($1/t\downarrow$, $\beta\uparrow$), so $|s|\le a$ for all
later times. Then $R^u\le\bar R(\tau_1)e^{-\kappa_0r^2(\tilde\tau-\tilde\tau_1)}\to0$; $q=s/(r\beta)\to0$;
$\eta=P^\perp(x-z)$ obeys $\dot\eta=-\eta+P^\perp\omega$ with $|\omega|\to0$, so $\eta\to0$; and
$x-z=qe+\eta-\eps\langle z,e\rangle e\to0$. (ii) Take $\hat s>0$. While $s\ge\sigma_0$ and $R^u\le\bar R(\tau_1)$:
$ds/d\tau\ge r^2\beta(F(s)-K_c(\alpha_{\max}+1)R^u)\ge r^2\beta c_1>0$ and $R^u$ decreases (same argument), so
$s$ increases forever and $s\ge\sigma_0+c_1r^2(\tilde\tau-\tilde\tau_1)\to\infty$. Then
$\dot q=rF(s)+\langle\omega,e\rangle-q$ with $F(s)\to1$, $\omega\to0$ gives $q\to r$, $\eta\to0$, so $x\to z+re=a_i$. $\square$

*Proof of Proposition S6'.* **Setup.** $\Lambda^{(k)}_j:=\log(q_{k,j}/q_{k,\star})=\log(p_{k,j}/p_{k,\star})+L_{j,\star}$ with
$L_{j,\star}=\log(w_j/w_\star)$, so $\dot\Lambda^{(k)}_j=\dot L_{j,\star}$ for every prior: the prior enters only as a
constant. Lemma 0 with $z=a=a_\star$ ($\delta=|a_j-a_\star|^2$) gives
$\dot L_{j,\star}=L_{j,\star}/t-\beta\kappa'_j$, $\kappa'_j=\frac12|a_j-a_\star|^2-\langle\bar m-a_\star,a_j-a_\star\rangle$.
**Step 1 (start).** One of the priors is uniform (the unconditional one), and for it
$e^{L_{j,\star}}=q_{u,j}/q_{u,\star}<\mathrm{tol}/(1-\mathrm{tol})<1$, so $L_{j,\star}<0$ for all $j\ne\star$ at the handoff.
(For a family without a uniform prior, add the hypothesis $w_j<w_\star$, i.e. $|x-ta_\star|<|x-ta_j|$, at the handoff.)
**Step 2 (bootstrap).** While all $\kappa'_j>0$ and $L_{j,\star}\le0$, every $L_{j,\star}$ and every $\Lambda^{(k)}_j$ decreases,
so $R'_k=\sum_{j\ne\star}e^{\Lambda^{(k)}_j}$ stays below its initial value $<\theta=\mathrm{tol}/(1-\mathrm{tol})$, and
$|\bar m-a_\star|=|\sum_kc_k\sum_{j\ne\star}q_{k,j}(a_j-a_\star)|\le\sum_k|c_k|\mu'_kD_\star<\bigl(\sum_k|c_k|\bigr)\theta D_\star<d_\star/2$,
so $\kappa'_j\ge|a_j-a_\star|(\frac12|a_j-a_\star|-|\bar m-a_\star|)>0$. The strict inequalities persist, hence
hold for all time. **Conclusion.** $\kappa'_j\ge d_\star(\frac{d_\star}2-(\sum_k|c_k|)\theta D_\star)>0$ uniformly, so
$\Lambda^{(k)}_j\to-\infty$, $\bar m\to a_\star$ and, from $dx/d\tau=\bar m-x$, $x\to a_\star$. $\square$

### 2.5 Numerical verification and per-source check (S6)

**Synthetic test of Proposition S6** (`paperA_handoff_bound_check.py`; full field integrated with
Radau rtol $10^{-12}$; handoff at a deliberately large tolerance $10^{-2}$ or $10^{-4}$ so that the effect
is measurable; $d=4$, $N=7$, $B=1$, $w/w_c\in\{0.5,2,5\}$, 12 random datasets):

34 cases had a handoff (the others ended at an off-pair atom first); at every one of the stored
output times (up to 211 per case): **0 violations** of $|s_{\rm full}-\hat s|\le\Delta$ or $R^u\le\bar R$;
$\max|s_{\rm full}-\hat s|/\Delta=0.135$ and $\max R^u/\bar R=0.93$, so the bound is valid and not
grossly pessimistic. Output `results/paperA_proofs_20261203/handoff_bound_check.json`.

**CIFAR-10 per-source check** (`paperA_handoff_bound.py`). Rebuilds the $N=2000$ instance from the
local CIFAR-10 batches (`paperA_cifar_instance.py`; the pair radii, margins and label distances agree
with all 20 archived pairs to $<5\cdot10^{-14}$), computes $\rho_l,\alpha_l$ for every pair, reads every archived
handoff $(\tau_h,q_h)$ of the six replayed groups, integrates $(\hat s,\Delta,\log\bar R)$ (LSODA,
rtol $10^{-10}$), with $\Phi=F'(\hat s)+\sup|F''|\Delta$ and $\hat\kappa$ from a rigorous cell table of $g$ (the
min over atoms is concave in $F$, so its minimum over an $F$-interval is attained at an endpoint),
and applies Corollary S6 (i)/(ii).

| group (archived) | handoffs | certified by Cor. S6 | same class as replay | undecided |
|---|---:|---:|---:|---:|
| selected (8 pairs, tol $10^{-12}$) | 20,464 | 20,464 | 20,464 | 0 |
| random (12 pairs) | 6,683 | 6,683 | 6,683 | 0 |
| handoff $10^{-9}$ | 9,244 | 9,244 | 9,244 | 0 |
| rtol $10^{-8}$ | 9,390 | 9,390 | 9,390 | 0 |
| handoff $10^{-9}$, large $w$ | 6,749 | 6,749 | 6,749 | 0 |
| rtol $10^{-8}$, large $w$ | 6,860 | 6,860 | 6,860 | 0 |
| **total** | **59,390** | **59,390** | **59,390** | **0** |

(19,129 midpoint, 40,261 atom.) Largest shift bound at the decision time: $\Delta\le3.0\cdot10^{-5}$ in $s$
(a near-zero subcritical handoff); typical $\Delta$ is $10^{-11}$--$10^{-9}$. So **no source lies within the
post-handoff shift of the basin boundary.** Robustness (same computation with the off-pair odds at handoff
inflated): $\theta\times10^3$: 59,389 certified, 1 undecided, 0 disagreements; $\theta\times10^6$ (odds $10^{-6}$ for the
$10^{-12}$ groups, $10^{-3}$ for the $10^{-9}$ groups): 0 disagreements, 2 undecided in the $10^{-12}$ groups and
6,224 undecided in the $10^{-9}$ groups (there the bound becomes uninformative). Single-atom rule
(Prop. S6'): $\max_\star(1+2w)\theta D_\star/(d_\star/2)\le2.7\cdot10^{-7}$ at the largest $w$ with
$\mathrm{tol}=10^{-9}$, so the rule is a theorem for every archived first-stage atom decision.
Outputs: `handoff_bound/summary.json`, `handoff_bound/per_source.csv` (one row per handoff),
`handoff_bound_thetax1000/`, `handoff_bound_thetax1e+06/`.

### 2.6 Remaining gaps (S6)

1. The first-stage (pre-handoff) integration is floating point with rtol $10^{-6}$; its error is not
   bounded. Proposition S6 takes the archived state as exact. (The paper's tolerance sweeps remain the
   only evidence for this part.)
2. The comparison system and the barrier inequalities are evaluated in floating point (LSODA,
   rtol $10^{-10}$), not with interval arithmetic. The shift bounds $\Delta$ (typically $10^{-11}$--$10^{-9}$)
   lie below the tolerance of the reduced integration itself, so the certification is only as good as that
   floating-point integration; the robustness runs show it survives a $10^3$-fold larger neglected mass.
3. Below threshold the paper's rule "every nonzero projection goes to the atom on its side" is now
   justified per source by Corollary S6(ii) for all archived subcritical handoffs, but not as a theorem
   for the full field.

### 2.7 Suggested LaTeX insertion (S6)

At the `TODO(author): S6 / R1-Q3` comment, replace "Both rules are heuristics ... is not proved for the
full field." by: "Both rules are justified a posteriori. After the handoff, the profile variable of the
full field differs from the two-atom one by at most $\Delta(\tau)$ of Proposition~\ref{prop:handoff}, which is
driven by $r^2\beta K_c(\alpha_{\max}+1)\theta e^{-\int r^2\beta\hat\kappa}$, with $\theta=10^{-12}/(1-10^{-12})$ and
$\hat\kappa$ computed from the distances of the other images to the midpoint; every one of the $59{,}390$
handoffs passes the robust barrier tests of Corollary~\ref{cor:handoff} with the class of the replay, so no
source lies within the bound of the basin boundary (floating-point evaluation). The single-atom rule is
exact once $(1+2w)\theta D_\star<d_\star/2$ (Proposition~\ref{prop:retention}), which holds with ratio at most
$3\cdot10^{-7}$." Put Lemma S6.1--S6.3, Proposition S6, Corollary S6 and Proposition S6' after Step 3 of the
proof of Theorem 5.4 (they use Eq. (28) and the decomposition of Step 2), or as a new subsection
"Two-atom handoff" in Appendix F.2 before "Guided label averaging on CIFAR-10".

---------------------------------------------------------------------------------------------

## 3. Item S5: a certified sink test for Theorem 5.4

### 3.1 Status

**Proved**: (i) an a-posteriori trapping criterion for hyperbolic sinks in the general setting of
Theorem 5.4 that needs only $|\mathcal R|,|\mathcal E|$ (not $|D\mathcal R|$), with explicit constants from
Step 2 (Proposition S5.2); (ii) for the Table 7 configurations ($S=A$, exact blow-up), an explicit
initial-ball criterion that yields a **certified positive lower bound on $\Pr(X_1=z)$ without any numerical
integration** (Proposition S5.3). **Computed with interval arithmetic** (mpmath.iv, 80-bit, outward
rounding): negative definiteness of $\Gamma(0)$, certified trapping radii, and the probability lower bounds
for every sink row of Table 7, including the simplex rows at $1.1$ and $2w_c$ that the sampling check
cannot resolve. **A-posteriori per source** (floating-point trajectories): the counts of Table 7 are
reproduced by the certified test from $\tilde\tau=10^2$ (or $10^3$) on.
**GAP**: the per-source test applies to floating-point trajectories (not interval-integrated); the
certified lower bounds are far below the sampled fractions (they certify positivity, not the value).

### 3.2 Statements

> **Lemma S5.1 (Lipschitz bound for $\Gamma$).** If every atom of $S$ has $|a-z|=R_S$, then for all
> $\xi,\xi'\in L$: $\|\Gamma(\xi)-\Gamma(\xi')\|\le2R_S^3\sum_k|c_k|\,|\xi-\xi'|$ (for unit spheres, $C=2\sum_k|c_k|=2(1+2w)$ for the
> conjunction).

> **Proposition S5.2 (a-posteriori trapping ball; general Theorem 5.4 setting).** Let $\xi_\star$ be an
> **equilibrium profile, $G(\xi_\star)=0$** (this hypothesis is necessary: negative definiteness of $\Gamma$ on a
> ball does not by itself give a rest point inside it), and let $\rho>0$, $\lambda_1>0$ with
> $\lambda_{\max}\Gamma(\xi)\le-\lambda_1$ on $\bar B:=\{|\xi-\xi_\star|\le\rho\}$. Let
> $\tau_0$ be such that for all $\tau\ge\tau_0$, $\xi\in\bar B$, $|\eta|\le r_\eta$:
> $|\mathcal R|\le\delta_R(\tau)$, $|\mathcal E|\le\delta_E(\tau)$, with $\delta_R,\delta_E$ nonincreasing, tending to $0$,
> and $\delta_R(\tau_0)<\lambda_1\rho$, $\delta_E(\tau_0)<r_\eta$. Then every trajectory with
> $|\xi(\tau_0)-\xi_\star|<\rho$, $|\eta(\tau_0)|<r_\eta$ converges to $z$ with $\xi\to\xi_\star$.
> Explicit admissible bounds (from Step 2 of the proof of Theorem 5.4, valid when $t\ge\frac12$,
> $r_\eta D_A\le\delta_{\min}/8$, $\eps|P_{L^\perp}z|D_A\le\delta_{\min}/16$):
> $$\delta_R(\tau)=\frac{\eps^2}{t^2}(|\xi_\star|+\rho)+\delta_E(\tau),\qquad
> \delta_E(\tau)=\Bigl(\sum_k|c_k|\Bigr)D_A\,N\,e^{\Lambda+D_A(|\xi_\star|+\rho)}\,e^{-\beta\delta_{\min}/16}.$$
> If $S=A$ (all Table 7 configurations), $\mathcal E\equiv0$ and $\mathcal R=(\eps^2/t^2)\xi$, and the criterion reads:
> $|\xi(\tau_0)-\xi_\star|<\rho$ and $\eps^2/t^2<\lambda_1\rho/(|\xi_\star|+\rho)$ at $\tau_0$ (for $\xi_\star=0$:
> $\eps^2/t^2<\lambda_1$).

> **Proposition S5.3 (certified basin lower bound for $S=A$, $z=0$, $\xi_\star=0$).** Assume $M(0)=0$ and
> $\lambda_{\max}\Gamma(\xi)\le-\lambda_1<0$ for $|\xi|\le\rho$. Then every source with
> $|x_0|<\rho\sqrt{e\lambda_1}$ converges to $z$, and $\Pr(X_1=z)\ge\Pr\bigl(|N(0,I_d)|^2<e\lambda_1\rho^2\bigr)$.
> With Lemma S5.1 and a certified $\lambda_t$ with $\Gamma(0)\preceq-\lambda_t$, one may take
> $\rho=2\lambda_t/3C$, $\lambda_1=\lambda_t/3$.

### 3.3 Proofs

*Proof of Lemma S5.1.* $\Gamma(\xi)=\sum_kc_k\Cov_{\pi_k(\xi)}(P_La)$ and, for an exponential family,
$D_\xi\Cov_{\pi(\xi)}[h]=\E_\pi[\langle a-\bar a,h\rangle(a-\bar a)(a-\bar a)^\top]$ (third central moment). For a unit $u$,
$|u^\top D\Cov[h]u|\le\max_a|\langle a-\bar a,h\rangle|\,\E\langle a-\bar a,u\rangle^2\le|h|\cdot2R_S\cdot R_S^2$, since
$|a-\bar a|\le2R_S$ ($\bar a\in\operatorname{conv}S$, all $a$ on the sphere of radius $R_S$ about $z$) and
$\E|a-\bar a|^2=R_S^2-|\bar a-z|^2\le R_S^2$. Integrate along the segment. $\square$

*Proof of Proposition S5.2.* **Setup.** Eq. (27): $d\xi/d\tilde\tau=G(\xi)+\mathcal R$, $d\eta/d\tau=-\eta+\mathcal E$, and
$G(\xi_\star)=0$ by hypothesis, so $G(\xi)=G(\xi)-G(\xi_\star)=\int_0^1\Gamma(\xi_\star+s(\xi-\xi_\star))(\xi-\xi_\star)\,ds$.
**Step 1.** On $\bar B$ (convex, so the segment stays in it), $\langle\xi-\xi_\star,G(\xi)\rangle=\int_0^1\langle\xi-\xi_\star,\Gamma(\xi_\star+s(\xi-\xi_\star))(\xi-\xi_\star)\rangle ds\le-\lambda_1|\xi-\xi_\star|^2$,
so while $(\xi,\eta)\in\bar B\times\{|\eta|\le r_\eta\}$: $\frac{d}{d\tilde\tau}|\xi-\xi_\star|\le-\lambda_1|\xi-\xi_\star|+\delta_R(\tau)$ and
$\frac{d}{d\tau}|\eta|\le-|\eta|+\delta_E(\tau)$. **Step 2 (invariance).** At $|\xi-\xi_\star|=\rho$ the first right side is
$\le-\lambda_1\rho+\delta_R(\tau_0)<0$, at $|\eta|=r_\eta$ the second is $<0$ (bounds nonincreasing), so the strict
sublevel set is forward invariant. **Step 3 (convergence).** Gronwall:
$|\xi-\xi_\star|\le e^{-\lambda_1(\tilde\tau-\tilde\tau_0)}\rho+\int e^{-\lambda_1(\tilde\tau-\sigma)}\delta_R\,d\sigma\to0$ and likewise $\eta\to0$;
$x-z=\beta^{-1}\xi-\eps P_Lz+\eta\to0$. **Step 4 (constants).** Step 2 of the proof of Theorem 5.4 shows that, under the
stated conditions on $t,r_\eta,\eps$, the off-$S$ mass of each posterior is
$\le N e^{\Lambda+D_A\max_K|\xi|}e^{-\beta\delta_{\min}/16}$ for $\xi$ in a compact $K$ (here $\bar B$), and that
$P_L(\bar m-M(\xi))$ and $\mathcal E$ are sums of off-$S$ contributions, each bounded by $|c_k|$ times the off-$S$ mass times
$\max|a_j-\E_{\pi_k}a|\le D_A$. This gives $\delta_E$ and $\delta_R$; both are nonincreasing for $t\ge\frac12$
($\eps^2/t^2\downarrow$, $\beta\uparrow$). For $S=A$, Step 2 of that proof gives $\mathcal E=0$, $\mathcal R=(\eps^2/t^2)\xi$. $\square$

Remark: the panel suggested a ball that is invariant "once $|\mathcal R|,|D\mathcal R|$ are below the $\delta$ of Step 4".
For sinks the Lyapunov--Perron machinery is not needed; $|\mathcal R|$ alone suffices, with the explicit
$\lambda_1$ of a certified ball.

*Lemma S5.0 ($M(0)=0$ for every configuration of Table 7, by symmetry).* At $\xi=0$ each posterior is
its prior, so $M(0)=\sum_kc_k\sum_jp_{k,j}a_j$. (i) *Regular simplices* (triangle, $d=2$; simplex, $d=8$):
the $n$ unit atoms satisfy $\sum_ja_j=0$; the conditional prior $k$ has weights $\propto e^{B}$ on $a_k$ and
$1$ elsewhere, so its mean is $\frac{e^Ba_k+\sum_{j\ne k}a_j}{e^B+n-1}=\frac{(e^B-1)a_k}{e^B+n-1}$; the $n$
conditionals have equal coefficients $(1+w)/n$, so their sum is $\frac{(1+w)(e^B-1)}{n(e^B+n-1)}\sum_ka_k=0$,
and the uniform prior has mean $\frac1n\sum_ja_j=0$. (ii) *Products* (rectangle, $d=2$; box, $d=8$): atoms
$a_\sigma=(\sigma\odot h)/|h|$ for $\sigma\in\{\pm1\}^d$; the two conditional priors are $\propto e^{\pm\langle\sigma,b\rangle}$,
which are product measures with means $\pm(h\odot\tanh b)/|h|$, entered with equal coefficients $(1+w)/2$,
so they cancel; the uniform prior has mean $0$. Hence $M(0)=0$ exactly. The interval enclosure
$M(0)\ni0$ computed by the script is only a cross-check of the implementation: an enclosure containing
$0$ does not by itself prove that the value is $0$. $\square$

*Proof of Proposition S5.3.* **Setup.** For $S=A$ and $z=0$: $dx/d\tau=M(\beta x)-x$ exactly (Step 2 of
Theorem 5.4), and $M(0)=0$ by hypothesis (for Table 7 by Lemma S5.0), so
$M(\beta x)=\int_0^1\Gamma(s\beta x)\,\beta x\,ds$. **Step 1.** If $|\beta x|\le\rho$ then
$\langle x,M(\beta x)\rangle=\int_0^1\langle x,\Gamma(s\beta x)\beta x\rangle ds\le-\lambda_1\beta|x|^2$, so
$\frac{d}{d\tau}|x|\le-(1+\lambda_1\beta)|x|$. **Step 2.** Let $T^\ast=\sup\{\tau:|\beta x|\le\rho\text{ on }[0,\tau]\}$;
$T^\ast>0$ because $\beta(0)=0$. On $[0,T^\ast)$, $|x(\tau)|\le|x_0|e^{-\tau-\lambda_1\tilde\tau(\tau)}$ and
$|\beta x|\le(e^{2\tau}-e^\tau)|x_0|e^{-\tau}e^{-\lambda_1(e^\tau-1)^2/2}=y\,e^{-\lambda_1y^2/2}|x_0|\le|x_0|/\sqrt{e\lambda_1}<\rho$
($y=e^\tau-1$). So $T^\ast=\infty$ and $x\to0$. **Step 3.** With $\Gamma(0)\preceq-\lambda_t$ and Lemma S5.1,
$\lambda_{\max}\Gamma(\xi)\le-\lambda_t+C|\xi|$; maximising $\rho^2(\lambda_t-C\rho)$ gives $\rho=2\lambda_t/3C$. $\square$

### 3.4 Computation (S5)

**What is certified, and how (three separate layers).**
1. *Equilibrium and spectrum at the centre*: $M(0)=0$ (equivalently $G(0)=0$) is **proved by symmetry**
   (Lemma S5.0); the interval enclosure $M(0)\ni0$ is a cross-check only. $\Gamma(0)\preceq-\lambda_t$ is
   certified by interval Cholesky of $-(\Gamma(0)+\lambda_tI)$.
2. *Negative definiteness on the whole ball* $\{|\xi|\le\rho\}$, by one of two routes:
   (a) *analytic*: Lemma S5.1 gives $\lambda_{\max}\Gamma(\xi)\le-\lambda_t+C|\xi|$, and $\rho,\lambda_1$ are computed
   in interval arithmetic with outward rounding (`paperA_certified_sink_cert.py`, fix (2));
   (b) *box cover* ($d=2$): boxes whose union is exactly the square $[-\rho,\rho]^2\supset$ disc, each
   certified by an interval enclosure of $\Gamma$ over the whole box. The first run built box edges
   independently per box in floating point, which can leave one-ulp gaps between adjacent boxes; the
   recheck `paperA_certified_sink_cert.py` (fix (1)) uses one shared edge array with $e_{n_b}=\rho$ exactly,
   and skips a box only when it is certainly outside the disc.
3. *Per-source trajectories* (floating point, not certified): whether a computed trajectory enters the
   certified ball. This layer is evidence, not proof (gap 1 below).
The probability lower bounds of Proposition S5.3 use only layers 1--2 and the initial ball
$|x_0|<\rho\sqrt{e\lambda_1}$; $u=e\lambda_1\rho^2$ is enclosed in intervals and its lower endpoint used (fix (3)).

*Recheck result* (`certified_sink/certificates_v2.json`, 64 s): with fixes (1)--(3), all 8 sink rows are
re-certified; every box cover of the first run passes again with the same $(\rho,\lambda_1)$, and the
lower bounds, now rounded down, are triangle $7.415\cdot10^{-6}$, $2.937\cdot10^{-3}$, $1.868\cdot10^{-2}$
($1.1$, $2$, $5w_c$); simplex $1.257\cdot10^{-39}$, $1.446\cdot10^{-29}$, $2.024\cdot10^{-25}$; rectangle
$4.551\cdot10^{-4}$; box $7.484\cdot10^{-38}$. These replace the values in the table below (which agree
to the printed digits). They prove that each basin has positive probability; they are not estimates
of the basin size (e.g. the simplex basin at $1.1w_c$ is not of probability near $10^{-39}$).

`scripts/theory/paperA_certified_sink.py` (output `results/paperA_proofs_20261203/certified_sink/summary.json`):
exact configurations enclosed in intervals (regular simplices via the Helmert basis, products via
$\pm h/|h|$), interval priors; $\Gamma(0)$ certified $\preceq-\lambda_t$ ($\lambda_t=(1-10^{-6})|\lambda_{\max}|$) by interval
Cholesky; analytic radius from Lemma S5.1; for $d=2$ a box cover ($24\times24$ boxes over the disc)
certifying $\Gamma(\text{box})\preceq-\lambda_1$ for larger $\rho$; lower bound of Proposition S5.3 with the
$\chi^2_d$ cdf evaluated in intervals. Per-source: the sources and protocol of
`spectral_criterion_check.py` (seed 11) integrated at two tolerances (rtol $10^{-8}$ and $10^{-10}$);
a source counts as certified-trapped at $\tilde\tau$ when $|\xi|\le\rho(\kappa)/2$ with
$\kappa=\eps^2/t^2$ and the two computed states differ by less than $\rho(\kappa)/2$.

Certified quantities ($\Gamma(0)\preceq-\lambda_t$ certified by interval Cholesky in every sink row;
$M(0)\ni0$ certified; atom norms $=1$ enclosed):

| config | $w$ | $\lambda_t$ | certified ball $(\rho,\lambda_1)$ | certified $\Pr(X_1=z)\ge$ | Table 7 ($\tilde\tau=10^4$) | rerun proxy / certified-trapped at $\tilde\tau=10^2$; $10^3$; $10^4$ |
|---|---|---:|---|---:|---:|---|
| triangle | $1.1w_c$ | 0.0268 | boxes (0.0202, 0.0134) | $7.4\cdot10^{-6}$ | 0.0010 | .0020/0 ; .0020/.0020 ; .0020/.0020 |
| triangle | $2w_c$ | 0.268 | boxes (0.127, 0.134) | $2.9\cdot10^{-3}$ | 0.1396 | .1445/.1445 (all) |
| triangle | $5w_c$ | 1.074 | boxes (0.227, 0.268) | $1.9\cdot10^{-2}$ | 0.6865 | .6821/.6821 (all) |
| simplex | $1.1w_c$ | 0.0103 | analytic (2.98e-4, 3.45e-3) | $1.3\cdot10^{-39}$ | 0 | 0/0 (all) |
| simplex | $2w_c$ | 0.103 | analytic (1.71e-3, 3.45e-2) | $1.4\cdot10^{-29}$ | 0 | 0/0 (all) |
| simplex | $5w_c$ | 0.414 | analytic (2.81e-3, 0.138) | $2.0\cdot10^{-25}$ | 0.0186 | .0190/.0190 (all) |
| rectangle | $w=5$ | 0.0563 | boxes (0.109, 0.0281) | $4.6\cdot10^{-4}$ | 0.2461 | .2461/.2354 ; .2461/.2461 ; .2461/.2461 |
| box | $w=5$ | 0.0141 | analytic (4.26e-4, 4.69e-3) | $7.5\cdot10^{-38}$ | 0.0020 | .0039/0 ; .0020/.0020 ; .0020/.0020 |

Non-sink rows (triangle/simplex at $0.5,0.9w_c$; rectangle and box at $w=1$) have a positive eigenvalue of
$\Gamma(0)$ (float) and are not tested. Reading: from $\tilde\tau=10^3$ on, **every source counted by the
$|\xi|<5$ proxy is certified-trapped**, and the two tolerances never disagree on the proxy class. At
$\tilde\tau=10^2$ the proxy over-counts in two rows; in the box row the extra proxy source is exactly the one
that later leaves (Table 7: $0.0039\to0.0020$), which the certified test does not count. **Larger simplex
samples** (`paperA_simplex_sampling.py`, $65{,}536$ new sources per row, seeds 20261203+k): at $2w_c$ one source
is certified-trapped (fraction $1.5\cdot10^{-5}$, Clopper--Pearson 95% $[3.9\cdot10^{-7},8.5\cdot10^{-5}]$); at
$1.1w_c$ none (95% upper bound $5.6\cdot10^{-5}$). Together with the certified positive lower bounds this
shows the simplex basins at $1.1$ and $2w_c$ are nonempty but of probability below $\approx10^{-4}$, which
2048 sources cannot resolve. (The `P_lower_bound` field in `certified_sink/summary.json` for $d=8$ was
computed with a cancellation-prone formula; the corrected values above are in
`certified_sink/P_lower_bounds_fixed.json`, produced by the fixed `chi2_cdf_lower`.)

### 3.5 Remaining gaps (S5)

1. Per-source certification uses floating-point trajectories (RK4 in phase 1, RK45 in phase 2). A
   validated integrator up to the entry time would close this; the tolerance comparison is evidence,
   not proof.
2. The certified lower bounds of Proposition S5.3 are orders of magnitude below the sampled
   fractions (they come from a ball around the single source $x_0=0$). They settle positivity of the
   basin for every sink row (in particular the simplex rows at $1.1$ and $2w_c$, where the sample is empty),
   not its size.
3. The rerun of the Table 7 protocol does not reproduce the archived counts bit for bit (e.g. triangle
   $2w_c$: $0.1445$ vs $0.1396$; $1.1w_c$: $0.0020$ vs $0.0010$), although phase 1 and the seed are identical; the
   differences are within sampling error. Likely cause (not verified): the simplex orientation from
   `np.linalg.svd` differs across library versions, which rotates the atoms relative to the fixed sources.
4. Proposition S5.2 for $S\subsetneq A$ is stated with explicit constants but not run on any
   configuration (none of Table 7 has off-tie atoms; the CIFAR pairs are handled by Section 2 instead).

### 3.6 Suggested LaTeX insertion (S5)

At the `TODO(author): S5` comment (Appendix F.2, "Spectral criterion"), replace the TODO by:
"For the sink rows we also give a certified test. Since $S=A$, a source converges to $z$ as soon as
$|\xi|<\rho$ at a time with $\eps^2/t^2<\lambda_1$, where $\Gamma\preceq-\lambda_1$ on $\{|\xi|\le\rho\}$
(Proposition~\ref{prop:certsink}); $\lambda_1$ and $\rho$ are certified by interval arithmetic. Every source counted in
Table~\ref{tab:spectral} at $\tilde\tau=10^4$ passes this test from $\tilde\tau=10^3$ on, and Proposition~\ref{prop:certsink}(b)
gives the certified lower bounds of Section 3.4 for $\Pr(X_1=z)$, positive also in the simplex rows at $1.1$ and
$2w_c$." Put Lemma S5.1 and Propositions S5.2--S5.3 after Step 7 of the proof of Theorem 5.4 as a remark
("Certified version of (a)"), and add the per-row bounds as a column or a footnote to Table 7.
