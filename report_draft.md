# Project Report: Multiple Sequence Alignment Using Dynamic Programming

**Student Number:** 221201931  
**Algorithm:** Dynamic Programming (`221201931 % 4 = 3`)  
**Package Name:** arman-bio-msa

---

## 1. Introduction

This project implements Multiple Sequence Alignment (MSA) using the
Needleman-Wunsch dynamic programming algorithm. The implementation is written
in pure Python with no external dependencies. It is packaged as a Python
library (`arman-bio-msa`) that can be installed from PyPI using `pip install
arman-bio-msa`.

## 2. Student Number and Selected Algorithm

My student number is **221201931**. According to the project rules, the
algorithm is determined by:

```
student_number % 4 = algorithm_number
221201931 % 4 = 3
```

Algorithm 3 corresponds to **Dynamic Programming**. Therefore, I implemented
the Needleman-Wunsch algorithm, which is the standard dynamic programming
approach for global sequence alignment.

## 3. Multiple Sequence Alignment

Multiple Sequence Alignment (MSA) is the process of aligning three or more
biological sequences (DNA, RNA, or protein) together. The goal is to arrange
the sequences so that similar characters line up in the same columns. Where
sequences differ in length or content, gaps (`-`) are inserted.

MSA is used in bioinformatics to:
- Find conserved regions across species
- Study evolutionary relationships
- Predict protein structure and function

## 4. Dynamic Programming

Dynamic Programming (DP) is a method for solving complex problems by breaking
them into smaller, overlapping sub-problems. Each sub-problem is solved once,
and the answer is stored in a table so it does not need to be recalculated.

In sequence alignment, the "table" is a score matrix. Each cell represents the
best alignment score for a prefix of the two sequences. By filling the entire
table, we find the optimal global alignment.

## 5. Needleman-Wunsch Algorithm

The Needleman-Wunsch algorithm (1970) finds the optimal global alignment
between two sequences. It has three steps:

1. **Initialize** the score matrix
2. **Fill** the matrix using a scoring rule
3. **Traceback** to recover the aligned sequences

## 6. Scoring System

The alignment uses three scores:

| Event    | Score |
|----------|-------|
| Match    | +1    |
| Mismatch | -1    |
| Gap      | -2    |

- **Match (+1):** reward when two characters are the same
- **Mismatch (-1):** penalty when two characters are different
- **Gap (-2):** penalty for inserting a gap (`-`) in either sequence

## 7. Matrix Initialization

We create a matrix with `(len(seq1) + 1)` rows and `(len(seq2) + 1)` columns.
The extra row and column represent the empty sequence.

- First column: `0, -2, -4, -6, ...` (each row adds one gap penalty)
- First row: `0, -2, -4, -6, ...` (each column adds one gap penalty)

Example for `seq1 = "AG"` and `seq2 = "AC"`:

```
        A    C
    0   -2   -4
A  -2
G  -4
```

## 8. Matrix Filling

For each cell `[i][j]`, we calculate three possible scores:

1. **Diagonal** (`matrix[i-1][j-1]`):  
   Add +1 if `seq1[i-1] == seq2[j-1]` (match), or -1 (mismatch)

2. **Up** (`matrix[i-1][j]`):  
   Add -2 (gap in seq2)

3. **Left** (`matrix[i][j-1]`):  
   Add -2 (gap in seq1)

We take the **maximum** of these three values. This guarantees each cell
contains the best possible alignment score up to that position.

## 9. Traceback

After the matrix is filled, we start from the **bottom-right** cell and trace
back to the **top-left** cell:

- If the best score came from the **diagonal**: align both characters
- If from **above**: take seq1 character and put a gap in seq2
- If from the **left**: put a gap in seq1 and take seq2 character

We build the aligned sequences from right to left as we trace back.

## 10. Progressive Multiple Alignment

To align more than two sequences, we use a simple progressive strategy:

1. Align Sequence 1 and Sequence 2 using Needleman-Wunsch
2. Take Sequence 3 and align it against Sequence 1 (without gaps)
3. Insert any new gaps into all previously aligned sequences at the same
   positions
4. Repeat for each remaining sequence

This is simple and works well for small numbers of sequences.

## 11. Problems Faced

- **Traceback logic:** Understanding which direction to follow during traceback
  was the most challenging part. When multiple directions give the same score,
  we prioritize diagonal (match/mismatch) first.

- **Gap propagation:** When adding a new sequence, any new gaps introduced must
  be inserted into all previously aligned sequences at the correct positions.
  This required careful index tracking.

- **Progressive alignment order:** The result can change depending on the order
  of input sequences. For this project, we simply process them in the given
  order, which is acceptable for a small number of sequences.

- **PyPI packaging:** Learning how to create `pyproject.toml`, build the
  package, and upload to PyPI was a new experience. Testing on TestPyPI first
  was very helpful to avoid mistakes on the real PyPI.

## 12. Conclusion

The Needleman-Wunsch algorithm is a fundamental dynamic programming method for
sequence alignment in bioinformatics. This project demonstrates the complete
algorithm: matrix initialization, filling, and traceback. Progressive alignment
extends it to multiple sequences in a straightforward way.

The implementation uses only standard Python with no external libraries. It is
published as `arman-bio-msa` on PyPI and can be installed with:

```bash
pip install arman-bio-msa
```
