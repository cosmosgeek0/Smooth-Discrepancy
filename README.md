# Smooth Discrepancy

## An interlaced digital sequence with bounded smooth discrepancy

[Read the paper](smooth-discrepancy.pdf) · [LaTeX](smooth-discrepancy.tex)

The construction interlaces digits from polynomial residues over a finite field. In dimension two it uses four streams in base five. Exact counts on coarse cells and bounds on the remaining mixed differences give an error estimate uniform in the length of the prefix and the widths of the test functions.

The paper addresses [Chow and Technau’s Question 5.1](https://arxiv.org/html/2409.17006v1#S5.SS4) for arbitrary sequences. The construction does not produce a rotation sequence or decide Littlewood’s conjecture.

## Generate the sequence

[interlaced.py](interlaced.py) computes exact rational coordinates with the Python standard library. Run `python3 interlaced.py` to print the first six points and check the aligned block from index 125 through 249. For example, the point at index 5 is (31/625, 331/625).

The check enumerates all 20 ways to distribute three initial digits among four streams. Each prescription occurs exactly once on this block. The proof for arbitrary blocks and the uniform estimate for smooth tests are in the paper.

To generate a point in three dimensions, use `point(100, d=3, base=7)`. Choose a prime base at least twice the dimension.

These results were developed and written with AI assistance. Independent review is welcome. No priority claim is made.

Correspondence · admin@cosmosgeek.org · b321014@iiit-bh.ac.in
