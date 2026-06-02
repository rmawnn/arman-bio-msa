# ============================================================
# Multiple Sequence Alignment using Dynamic Programming
# Algorithm: Needleman-Wunsch
# Student Number: 221201931
# 221201931 % 4 = 3 -> Dynamic Programming
# ============================================================


def needleman_wunsch(seq1, seq2, match=1, mismatch=-1, gap=-2):
    """
    Align two sequences using the Needleman-Wunsch algorithm.
    Returns: (score_matrix, aligned_seq1, aligned_seq2)
    """
    rows = len(seq1) + 1
    cols = len(seq2) + 1

    # Create score matrix filled with zeros
    matrix = [[0] * cols for _ in range(rows)]

    # Initialize first row and column with gap penalties
    for i in range(rows):
        matrix[i][0] = i * gap
    for j in range(cols):
        matrix[0][j] = j * gap

    # Fill the matrix cell by cell
    for i in range(1, rows):
        for j in range(1, cols):
            # Diagonal: match or mismatch
            if seq1[i - 1] == seq2[j - 1]:
                diag = matrix[i - 1][j - 1] + match
            else:
                diag = matrix[i - 1][j - 1] + mismatch

            # Up: gap in seq2
            up = matrix[i - 1][j] + gap

            # Left: gap in seq1
            left = matrix[i][j - 1] + gap

            # Pick the best score
            matrix[i][j] = max(diag, up, left)

    # Traceback: start from bottom-right, go to top-left
    aligned1 = ""
    aligned2 = ""
    i = rows - 1
    j = cols - 1

    while i > 0 or j > 0:
        if i > 0 and j > 0:
            if seq1[i - 1] == seq2[j - 1]:
                score = match
            else:
                score = mismatch

            if matrix[i][j] == matrix[i - 1][j - 1] + score:
                # Came from diagonal: take both characters
                aligned1 = seq1[i - 1] + aligned1
                aligned2 = seq2[j - 1] + aligned2
                i -= 1
                j -= 1
                continue

        if i > 0 and matrix[i][j] == matrix[i - 1][j] + gap:
            # Came from above: gap in seq2
            aligned1 = seq1[i - 1] + aligned1
            aligned2 = "-" + aligned2
            i -= 1
        else:
            # Came from left: gap in seq1
            aligned1 = "-" + aligned1
            aligned2 = seq2[j - 1] + aligned2
            j -= 1

    return matrix, aligned1, aligned2


def print_matrix(matrix, seq1, seq2):
    """Print the score matrix with sequence labels."""
    # Column header
    header = "       "
    for ch in seq2:
        header += f"  {ch}  "
    print(header)

    # Each row
    for i in range(len(matrix)):
        if i == 0:
            label = "  "
        else:
            label = seq1[i - 1] + " "
        row_str = label
        for val in matrix[i]:
            row_str += f"{val:4d} "
        print(row_str)
    print()


def multiple_alignment(sequences, match=1, mismatch=-1, gap=-2):
    """
    Progressive multiple sequence alignment.
    Aligns the first two sequences, then adds each remaining
    sequence one by one.
    Returns: list of aligned sequences
    """
    if len(sequences) < 2:
        return list(sequences)

    # Step 1: Align the first two sequences
    matrix, a1, a2 = needleman_wunsch(
        sequences[0], sequences[1], match, mismatch, gap
    )

    print(f"--- Aligning: {sequences[0]} vs {sequences[1]} ---\n")
    print("Score Matrix:")
    print_matrix(matrix, sequences[0], sequences[1])
    print(f"  Aligned: {a1}")
    print(f"           {a2}\n")

    result = [a1, a2]

    # Step 2: Add remaining sequences one by one
    for k in range(2, len(sequences)):
        # Use first sequence without gaps as reference
        reference = result[0].replace("-", "")
        new_seq = sequences[k]

        matrix, aligned_ref, aligned_new = needleman_wunsch(
            reference, new_seq, match, mismatch, gap
        )

        print(f"--- Adding: {new_seq} (against {reference}) ---\n")
        print("Score Matrix:")
        print_matrix(matrix, reference, new_seq)
        print(f"  Aligned: {aligned_ref}")
        print(f"           {aligned_new}\n")

        # Adjust all previous sequences to match new gaps
        updated = []
        for old_seq in result:
            new_old = ""
            old_idx = 0
            for ch in aligned_ref:
                if ch == "-":
                    new_old += "-"
                else:
                    if old_idx < len(old_seq):
                        new_old += old_seq[old_idx]
                    old_idx += 1
            # Add any remaining characters
            while old_idx < len(old_seq):
                new_old += old_seq[old_idx]
                old_idx += 1
            updated.append(new_old)

        updated.append(aligned_new)
        result = updated

    return result
