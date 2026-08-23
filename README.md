# The Square-Root Barrier for Private PCA of Sparse Gaussian Covariances

## Abstract

Sparse covariance makes nonprivate principal component analysis nearly dimension free, even when the leading eigenvector is dense. Whether this remains true under approximate differential privacy was left open by Kumar et al. (COLT 2026). We prove that it does not. For centered Gaussians whose covariance has five nonzeros per row, condition number below two, constant eigengap, and sub-Gaussian scale one, squared-sine error $\Delta$ requires

$$\Omega\\!\left(\frac{1}{\Delta}+\frac{\sqrt d}{\varepsilon\sqrt\Delta}\right)$$

samples under $(\varepsilon,\delta)$-differential privacy, whenever $\delta\lesssim \varepsilon/[\sqrt d\log(2\sqrt d/\varepsilon)]$. Sparse covariance estimation followed by Davis and Kahan matches this rate up to logarithms for $\delta>0$.

The hard family is a diagonally congruence-scaled constant-degree expander. It preserves row sparsity and a uniform spectral gap while its exact dense leading vector encodes $\Theta(d)$ continuous parameters. A stable projector decoder converts PCA error into parameter error. A Gaussian score attack with high-moment privacy transfer then yields the accuracy-dependent square-root barrier. This resolves the lower-bound question on a normalized constant-row-sparse Gaussian subclass of the model identified by Kumar et al.

## Main results

**Theorem (Square-root barrier).** On the normalized constant-row-sparse Gaussian class described above, any $(\varepsilon,\delta)$-differentially private estimator achieving squared-sine error $\Delta$ needs $\Omega(1/\Delta+\sqrt d/(\varepsilon\sqrt\Delta))$ samples, for every $\delta$ at most $\varepsilon/[\sqrt d\log(2\sqrt d/\varepsilon)]$, with pure differential privacy as the endpoint $\delta=0$.

**Matching upper bound.** Estimating the sparse covariance in operator norm and then applying Davis and Kahan matches the rate up to logarithmic factors for $\delta>0$, so the barrier is the truth on this subclass rather than an artifact of one algorithm.

**What is new relative to the prior open question.** Kumar et al. introduced the scale-invariant model for $k$-row-column-sparse covariances and showed that approximate-DP PCA has polylogarithmic dependence on the ambient dimension when the leading eigenvector is also sparse. Without eigenvector sparsity they proved a polynomial lower bound under pure differential privacy. Their approximate-DP hard family has sub-Gaussian scale of order $\sqrt d$, which sits outside the normalized model, and they explicitly left open whether approximate differential privacy admits a polylogarithmic algorithm or instead pays a polynomial ambient-dimensional cost. This paper answers that question in the negative on a normalized subclass, and uses their covariance estimator for the matching upper bound.

**Why the construction works.** Diagonal congruence scaling of a constant-degree expander keeps every row sparse and the spectral gap uniform, while the leading eigenvector stays dense and carries $\Theta(d)$ free continuous parameters. That combination is what makes a score attack bite: the privacy constraint must hide many parameters at once, and the stable projector decoder turns any accurate PCA output back into an accurate estimate of them.

## Scope

The lower bound is stated for a specific normalized Gaussian subclass with five nonzeros per row and constant eigengap, not for the full model. The diagonal congruence operation and the generic score-attack method are classical. The contribution is their spectral combination and the resulting resolution of the lower-bound question on this subclass.

## Keywords

differential privacy, principal component analysis, sparse covariance, lower bounds, score attack, expander graphs, minimax rates, high-dimensional statistics

## Files

- `main_2026-08-10.pdf`, the paper as first published, with its OpenTimestamps proof `main_2026-08-10.pdf.ots`.
- source: `iclr2027_conference.bst`, `iclr2027_conference.sty`, `main_2026-08-10.tex`, `references.bib`.
