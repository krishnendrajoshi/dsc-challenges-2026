"""
vectorized_ops.py — High-Performance NumPy Mathematical Kernels
Data Science Club (DSC KLE) — Sprint Challenge Week 2

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN (e.g. "01FE25BCS085").
2. Implement the functions marked with # TODO:
   - euclidean_distance_vectorized(a, b)
   - pairwise_distance_matrix(X)
   - fit_ols(X, y)
3. Run the local self-grader:
   python verify_submission.py
   or
   pytest test_vectorized_ops.py -v
"""

import hashlib
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER (Set your actual university USN before running tests)
# ==============================================================================
STUDENT_USN = "01FE25BCS415"  # e.g., "01FE25BCS122" or "01FE26BCI049"


def get_student_seed(usn: str) -> int:
    """Generates a deterministic integer seed from a student USN."""
    h = hashlib.md5(usn.strip().upper().encode("utf-8")).hexdigest()
    return int(h[:8], 16) % 100000


def euclidean_distance_loop(a: np.ndarray, b: np.ndarray) -> float:
    """Computes Euclidean distance using pure Python loops (slow baseline)."""
    assert len(a) == len(b), "Arrays must be of identical length"
    total = 0.0
    for i in range(len(a)):
        diff = a[i] - b[i]
        total += diff * diff
    return float(total ** 0.5)


def euclidean_distance_vectorized(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.linalg.norm(a - b))


def pairwise_distance_matrix(X: np.ndarray) -> np.ndarray:
   diff = X[:, np.newaxis, :] - X[np.newaxis, :, :]
   return np.linalg.norm(diff, axis=2)


def fit_ols(X: np.ndarray, y: np.ndarray) -> np.ndarray:
   theta = np.linalg.pinv(X) @ y
   return theta.reshape(-1)