"""Small, auditable helpers for classifier sequence-label curation."""
import pandas as pd


def make_binary_frame(positive_sequences, negative_sequences, split_name, audit):
    """Build a binary sequence table without silently resolving contradictory labels.

    Exact duplicates within a class are collapsed. Sequences present in both
    classes are excluded and explicitly counted in the curation audit.
    """
    pos = set(positive_sequences)
    neg = set(negative_sequences)
    conflicts = pos & neg
    pos_only = sorted(pos - conflicts)
    neg_only = sorted(neg - conflicts)
    rows = (
        [{"sequence": seq, "label": 1} for seq in pos_only]
        + [{"sequence": seq, "label": 0} for seq in neg_only]
    )
    frame = pd.DataFrame(rows, columns=["sequence", "label"])
    if not pos_only or not neg_only:
        raise ValueError(
            f\"{split_name} must retain both classes after removing contradictory labels; \"
            f\"positive={len(pos_only)}, negative={len(neg_only)}, conflicts={len(conflicts)}.\"
        )
    frame = frame.sample(frac=1, random_state=2024).reset_index(drop=True)
    audit[f"{split_name}_positive_unique"] = len(pos)
    audit[f"{split_name}_negative_unique"] = len(neg)
    audit[f"{split_name}_conflicting_label_sequences_removed"] = len(conflicts)
    audit[f"{split_name}_records_after_conflict_filter"] = len(frame)
    return frame
