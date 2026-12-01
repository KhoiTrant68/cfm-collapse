# Check of the last-step hypothesis in Prop. heun (b) and (e) — paper B, Appendix C (2026-12-01)

The session model checked this step by step.

**Status of this check.** It is one more model-based audit. It is not the authors' hand check that the "Use of large language models" paragraph waits for. The authors should read it as a guide while they check by hand.

**Sources.** `paper_mechanism/main.tex`:
- §"Trapping near an atom": the definitions of $c_R$ and $\bar\zeta$, and Prop. trap (i).
- §"The Heun sampler": the sampler, Prop. heun, and its proof.
- (eq:offmass) at the start of Appendix C.

## Point 1: the last step returns $x_K=D_{K-1}$ — correct

The sampler takes the Euler step to $\sigma_K=0$ with $d_{K-1}=(x_{K-1}-D_{K-1})/\sigma_{K-1}$:
$$x_K=x_{K-1}+(0-\sigma_{K-1})\,d_{K-1}=x_{K-1}-(x_{K-1}-D_{K-1})=D_{K-1}.$$

The coefficients of (a) were also rechecked for $k\le K-2$. With $\Delta=\sigma_{k+1}-\sigma_k=(r-1)\sigma_k$ and $\tilde x_k=rx_k+(1-r)D_k$, the coefficient of $x_k$ in $x_{k+1}$ is $1+\tfrac{r-1}2+\tfrac{r-1}2=r$. The coefficient of $D_k$ is $\tfrac{1-r}2-\tfrac{(1-r)^2}{2r}=\tfrac{(1-r)(2r-1)}{2r}=\kappa$. The coefficient of $\tilde D_k$ is $\tfrac{1-r}{2r}=\bar\kappa$.

## Point 2: the one-step bound $n_K\le\varrho n_{K-1}+\gamma+\zeta(x_{K-1},\sigma_{K-1})$ — correct

$m^\star(y,\sigma)=\sum_jq_j(y,\sigma)a_j$, so (eq:offmass) gives $|m^\star-a|\le(1-q_i)\delta_i=\zeta(y,\sigma)$. Hence
$$|D(y,\sigma)-a|\le|D-m^\star|+|m^\star-a|\le e(y,\sigma)+\zeta(y,\sigma).$$
At $y=x_{K-1}$, with $x_K=D_{K-1}$ and the added hypothesis,
$$n_K\le e(x_{K-1},\sigma_{K-1})+\zeta(x_{K-1},\sigma_{K-1})\le\varrho n_{K-1}+\gamma+\zeta(x_{K-1},\sigma_{K-1}).$$

**Expository gap (not a mathematical error).** The proof of (b) proves only the step bounds for $k\le K-2$. The last-step clause of (b) is stated but never derived in the proof. It follows in one line from (a) and the first sentence of the proof of (b). Suggested addition, at the end of the proof of (b): "For the last step, $x_K=D_{K-1}$ by (a), so $n_K\le e(x_{K-1},\sigma_{K-1})+\zeta(x_{K-1},\sigma_{K-1})$." This is the authors' proof, so the authors decide whether to add it.

**Notation (nit).** In (b), the last-step clause reuses the letters $\varrho,\gamma$ of the step-$k$ hypothesis. (e) uses separate $\varrho_{K-1},\gamma_{K-1}$, which is clearer.

## Point 3: the induction reaches $n_{K-1}\le R$, and $\bar\zeta$ bounds $\zeta$ at $\sigma_{K-1}$ — correct

**Trap (i) holds at every $\sigma>0$.** If $|x-a|\le R$ and $k\ne i$, then $|x-a_k|\ge g-R>0$ because $R\le g/4$. Then
$$q_k\le q_k/q_i\le\exp\!\big((R^2-(g-R)^2)/(2\sigma^2)\big)=\exp\!\big(-(1-c_R^2)(g-R)^2/(2\sigma^2)\big).$$
Summing over the $N-1$ indices $k\ne i$ and multiplying by $\delta_i$ gives $\zeta\le\bar\zeta(\sigma)$. Nothing in this argument depends on which $\sigma$ is used. $\bar\zeta$ is defined for every $\sigma>0$, and $\sigma_{K-1}>0$. So $\zeta(x_{K-1},\sigma_{K-1})\le\bar\zeta(\sigma_{K-1})$ holds as soon as $n_{K-1}\le R$.

**Induction step, for $k\le K-2$, assuming $n_k\le R$:**
1. Trap (i) at $\sigma_k$ gives $G\le\gamma_k+\bar\zeta(\sigma_k)$.
2. Then (b) gives $\tilde n_k\le(r+(1-r)\varrho_k)R+(1-r)(\gamma_k+\bar\zeta(\sigma_k))=rR+(1-r)(\varrho_kR+\gamma_k+\bar\zeta(\sigma_k))$. This is at most $R$ by the first condition of (e). This step uses $0<r<1$, which holds because $\sigma_{k+1}\in(0,\sigma_k)$ for $k\le K-2$.
3. Trap (i) at $\sigma_{k+1}$ then gives $\tilde G\le\tilde\gamma_k+\bar\zeta(\sigma_{k+1})$.
4. Then $n_{k+1}\le c_kR+(|\kappa_k|+\bar\kappa_k\varrho_k(1-r_k))(\gamma_k+\bar\zeta(\sigma_k))+\bar\kappa_k(\tilde\gamma_k+\bar\zeta(\sigma_{k+1}))$. This is at most $R$ by the second condition of (e).
5. Step 4 uses that every coefficient is nonnegative: $c_k$, $|\kappa_k|+\bar\kappa_k\varrho_k(1-r_k)$, and $\bar\kappa_k$.

Starting from $n_0\le R$ and running $k=0,\dots,K-2$ gives $n_{K-1}\le R$.

**The constants of (b) were rechecked.** Take norms of $x_{k+1}-a=r(x_k-a)+\kappa(D_k-a)+\bar\kappa(\tilde D_k-a)$, use $|D-a|\le e+\zeta$, and substitute the bound on $\tilde n_k$. This gives exactly the stated $c$ and $b$.

## Point 4: on-atom conclusion — correct

From Points 2 and 3, and using $\varrho_{K-1}\ge0$,
$$n_K\le\varrho_{K-1}n_{K-1}+\gamma_{K-1}+\zeta(x_{K-1},\sigma_{K-1})\le\varrho_{K-1}R+\gamma_{K-1}+\bar\zeta(\sigma_{K-1})<g/4.$$
For $k\ne i$:
$$|x_K-a_k|\ge|a_k-a|-n_K\ge g-n_K>3g/4>3n_K.$$
Hence $|x_K-a|<\tfrac13\min_{k\ne i}|x_K-a_k|$.

**Edge case.** When $N=1$, $g=\infty$ and $\bar\zeta\equiv0$. The condition $<g/4$ is then empty and the claim holds trivially.

## Summary

| Point | Result |
|---|---|
| 1. $x_K=D_{K-1}$ (and the coefficients of (a)) | correct |
| 2. Last-step bound in (b) | correct; the proof of (b) does not write out its one-line derivation |
| 3. Induction to $n_{K-1}\le R$; $\zeta\le\bar\zeta$ at $\sigma_{K-1}$ | correct |
| 4. On-atom output in (e) | correct |

No mathematical error was found. One expository gap was found: the last-step clause of (b) is not derived in its proof. It can be closed with one sentence, if the authors choose to add it.
