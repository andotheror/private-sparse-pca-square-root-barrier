Numerical supplement for "Private PCA of Sparse Gaussian Covariances with and without Known Support"

Run:
python verify_spectral_score.py --draws 12000

Dependencies:
Python 3, NumPy, SciPy, and NetworkX.

The script samples fixed-seed random 4-regular graphs and encoded parameters in dimensions 48, 96, and 160. It checks covariance sparsity and conditioning, the exact leading vector, coordinate derivative rank, finite-difference derivatives, the Gaussian Fisher identity, selected score moments, and local decoder scaling. Assertions make the process fail if any reported numerical tolerance is violated. The script is a finite sanity check and is not part of the theorem proof.
