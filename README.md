# Private PCA of Sparse Gaussian Covariances with and without Known Support

Sparse covariance makes nonprivate principal component analysis nearly dimension free, even when the leading eigenvector is dense. Whether this remains true under approximate differential privacy was left open by Kumar et al. (COLT 2026). We prove that it does not. For centered Gaussians whose covariance has five nonzeros per row, condition number below two, constant eigengap, and sub-Gaussian scale one, squared-sine error $\Delta$ requires $$ \Omega\!\left(\frac1\Delta+\frac{\sqrt d}{\varepsilon\sqrt\Delta}\right) $$ samples under $(\varepsilon,\delta)$-differential privacy, whenever $\delta\lesssim \varepsilon/\sqrt d$. Sparse covariance estimation followed by Davis–Kahan matches this rate up to logarithms for $\delta>0$. The hard family is a diagonally congruence-scaled constant-degree expander. It preserves row sparsity and a uniform spectral gap while its exact dense leading vector encodes $\Theta(d)$ continuous parameters. A stable projector decoder converts PCA error into parameter error. A Gaussian score attack gives the lower bound. More generally, for a public covariance mask of maximum row size $5\le k\le d$, we obtain the minimax rate $\widetilde\Theta(k/\Delta+\sqrt{kd}/(\varepsilon\sqrt\Delta))$ at constant gap for $0<\delta\lesssim\varepsilon/\sqrt d$. When the support is unknown and $k\le\sqrt d$, the ordinary sampling term increases to $k^2/\Delta$ while the privacy term stays unchanged. For larger sparsity we show that the dense privacy cost remains necessary until the entrywise detection threshold, and determine the rate up to logarithms whenever $\varepsilon\ge\sqrt{\Delta/k}$. A private test and an influence correction allow the algorithm to threshold covariance products without releasing the support.

Research question: Does row sparsity of the covariance matrix make differentially private PCA nearly dimension free? A dense leading eigenvector can force a square-root dependence on dimension even with a constant eigengap.

[Read the paper](main.pdf) · [DOI](https://doi.org/10.5281/zenodo.25691443) · [Paper page](https://mltheory.dev/p/the-square-root-barrier-for-private-pca-of-sparse-gaussian-covariances.html) · [Numerical supplement](supplement_README.txt)

Keywords: differential privacy, principal component analysis, sparse covariance, minimax rates

## First release

The dated August files and their OpenTimestamps proof preserve the first release. The TeX source and bibliography in this repository correspond to that release.
