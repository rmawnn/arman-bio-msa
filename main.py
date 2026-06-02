"""
Main script — run this to see the full alignment demo.
Usage: python main.py
"""

from bio_msa import needleman_wunsch, multiple_alignment, print_matrix

# ---- Example sequences ----
sequences = ["AGCTG", "ACGTG", "AGTC"]

# ---- Header ----
print("=" * 50)
print("  Multiple Sequence Alignment")
print("  Needleman-Wunsch Dynamic Programming")
print("  Student Number: 221201931")
print("  221201931 % 4 = 3 -> Dynamic Programming")
print("=" * 50)

# ---- Show input ----
print("\nInput Sequences:")
for i, seq in enumerate(sequences):
    print(f"  Seq{i + 1}: {seq}")
print("\nScoring: match=+1, mismatch=-1, gap=-2\n")

# ---- Run multiple alignment ----
result = multiple_alignment(sequences)

# ---- Final result ----
print("=" * 50)
print("  FINAL MULTIPLE ALIGNMENT")
print("=" * 50)
for i, seq in enumerate(result):
    print(f"  Seq{i + 1}: {seq}")
print()

# ---- Also show a simple pairwise example ----
print("=" * 50)
print("  SIMPLE PAIRWISE EXAMPLE")
print("=" * 50)
s1 = "GATTACA"
s2 = "GCATGCU"
print(f"\n  Seq1: {s1}")
print(f"  Seq2: {s2}\n")

matrix, aligned1, aligned2 = needleman_wunsch(s1, s2)

print("Score Matrix:")
print_matrix(matrix, s1, s2)

print(f"  Aligned: {aligned1}")
print(f"           {aligned2}")
print(f"  Score:   {matrix[-1][-1]}\n")
