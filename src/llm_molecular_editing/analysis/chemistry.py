"""Molecular normalization and diversity calculations for figure data."""

from __future__ import annotations

from collections import Counter
from functools import lru_cache
from math import fsum

import numpy as np
from rdkit import Chem, DataStructs, RDLogger
from rdkit.Chem import rdFingerprintGenerator

FPGEN = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
RDLogger.DisableLog("rdApp.error")
DIVERSITY_DEFINITION = (
    "1 - mean pairwise Morgan Tanimoto over all valid candidate observations, "
    "retaining duplicates and excluding self-pairs"
)


@lru_cache(maxsize=100_000)
def canonical(smiles: str) -> str:
    """Return canonical isomeric SMILES, or empty text for invalid input."""
    mol = Chem.MolFromSmiles(str(smiles or ""))
    return Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True) if mol else ""


def diversity(smiles_values) -> tuple[int, int, int, float, float]:
    """Calculate unique rate and observation-weighted Tanimoto diversity.

    Invalid SMILES are excluded. Every pair of distinct output observations
    contributes, including identical structures with distance zero. Self-pairs
    are excluded. Fewer than two valid observations have diversity zero.
    """
    supplied = [str(x) for x in smiles_values if str(x).strip()]
    valid = [canonical(x) for x in supplied]
    valid = [x for x in valid if x]
    frequencies = Counter(valid)
    unique = sorted(frequencies)
    rate = len(unique) / len(valid) if valid else 0.0
    if len(unique) < 2:
        return len(supplied), len(valid), len(unique), rate, 0.0
    fps = [FPGEN.GetFingerprint(Chem.MolFromSmiles(x)) for x in unique]
    counts = np.asarray([frequencies[x] for x in unique], dtype=np.int64)
    # Weight each unique-structure pair by its number of observation pairs.
    # Same-structure observation pairs contribute zero distance but remain in
    # the denominator. This is exactly the expanded all-pairs calculation.
    distance_sum = fsum(
        int(counts[i])
        * float(
            np.dot(
                counts[:i],
                1.0 - np.asarray(DataStructs.BulkTanimotoSimilarity(fp, fps[:i])),
            )
        )
        for i, fp in enumerate(fps)
        if i
    )
    pair_count = len(valid) * (len(valid) - 1) // 2
    return (
        len(supplied),
        len(valid),
        len(unique),
        rate,
        distance_sum / pair_count,
    )
