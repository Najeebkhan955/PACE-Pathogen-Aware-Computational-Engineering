# PACE 90-descriptor feature-engine specification

## Representation and ordering

The feature engine in `code/original_PACE/features.py` returns a fixed, ordered 90-element vector:

| Feature family | Count | Ordering |
|---|---:|---|
| Global descriptors | 28 | `GLOBAL_NAMES` |
| Amino-acid composition (AAC) | 20 | `AA` order: ACDEFGHIKLMNPQRSTVWY |
| Composition–transition (CTD) | 42 | Seven attributes, each with three composition and three transition descriptors |
| **Total** | **90** | `GLOBAL_NAMES + AAC names + CTD_NAMES` |

The seven CTD attributes are hydrophobicity, van der Waals volume, polarity, polarizability, charge, secondary-structure propensity, and solvent-accessibility propensity. Each contributes C1–C3 composition values and T12, T13, and T23 transition frequencies. Transition values are adjacent-pair frequencies over the sequence.

## Compatibility-sensitive charge field

The historical column name `net_charge_pH7` is retained unchanged because serialized feature matrices and trained models may depend on its exact position and identifier. The implementation calls `net_charge(seq)`, whose default is `pH=7.4`; therefore the field is calculated at pH 7.4, not pH 7.0. The name is a legacy identifier and must not be interpreted as the calculation pH.

The charge calculation includes N- and C-terminal contributions and side-chain ionization terms defined by `PKA_SIDE`, `PK_NTERM`, and `PK_CTERM` in the source module. No feature column is renamed in this documentation correction.

## Instability-like descriptor

`instability_like` is a custom adjacent-residue Boman-score difference descriptor. For a sequence with residues a1,…,an, it is zero for n < 2; otherwise it is the arithmetic mean of |B(ai) − B(ai+1)| over i = 1,…,n−1, where B(ai) is the residue-specific value in the source module's `BOMAN` dictionary.

This is a custom relative descriptor, not the Guruprasad instability index; it must not be labelled or interpreted as that standard index.

## Verification expectations

The source definitions establish the expected family counts (28 + 20 + 42 = 90) and ordering. A numerical regeneration of archived matrices is a separate verification task: it requires the exact archived input sequence order, feature-generation environment (including the Biopython isoelectric-point implementation), and archived matrix files. Source-code inspection alone does not constitute successful matrix reproduction. Archived feature matrices and trained-model inputs must remain unchanged.

Run the source module's built-in smoke check from the repository root:

```bash
python code/original_PACE/features.py
```

The smoke check prints the generated vector length and selected descriptors; it is not a comparison against an archived feature matrix.
