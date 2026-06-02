"""
Example: How to use arman-bio-msa after installing it.

Install first:
    pip install arman-bio-msa

Then run:
    python example_usage.py
"""

from bio_msa import needleman_wunsch, multiple_alignment, print_matrix

# ---- Example 1: Pairwise alignment ----
print("Example 1: Pairwise Alignment\n")

seq1 = "AGTACG"
seq2 = "ACATAG"

matrix, aligned1, aligned2 = needleman_wunsch(seq1, seq2)

print(f"Sequence 1: {seq1}")
print(f"Sequence 2: {seq2}\n")

print("Score Matrix:")
print_matrix(matrix, seq1, seq2)

print(f"Aligned 1: {aligned1}")
print(f"Aligned 2: {aligned2}")
print(f"Score:     {matrix[-1][-1]}\n")

# ---- Example 2: Custom scoring ----
print("Example 2: Custom Scoring\n")

matrix, a1, a2 = needleman_wunsch("ATCG", "ACG", match=2, mismatch=-1, gap=-3)
print(f"Aligned: {a1}")
print(f"         {a2}\n")

# ---- Example 3: Multiple alignment ----
print("Example 3: Multiple Sequence Alignment\n")

sequences = ["ATCGT", "ATGT", "AACGT", "ATCG"]

result = multiple_alignment(sequences)

print("Final Alignment:")
for i, seq in enumerate(result):
    print(f"  Seq{i + 1}: {seq}")
print()
