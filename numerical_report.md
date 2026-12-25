# Numerical sanity-check report

Command: `python verify_spectral_score.py --draws 12000`

The fixed-seed run completed successfully in 2.9 seconds. All theorem-level assertions implemented by the harness passed. These finite computations are construction audits and are not used in the proof.

| Dimension | Row sparsity | Minimum covariance eigenvalue | Covariance gap | Coordinate derivative rank | Derivative relative error | Fisher relative error | Decoder ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 48 | 5 | 0.7356 | 0.02736 | 2 | $1.19\times10^{-9}$ | 0.00385 | 0.575 |
| 96 | 5 | 0.7602 | 0.02085 | 2 | $3.50\times10^{-9}$ | 0.00576 | 0.552 |
| 160 | 5 | 0.7617 | 0.01892 | 2 | $7.20\times10^{-9}$ | 0.02037 | 0.535 |

In every regime, the numerical leading vector aligned with the analytic vector to machine precision, the maximum covariance eigenvalue equaled one to machine precision, and the scaled-Laplacian kernel residual was below $9\times10^{-16}$.
