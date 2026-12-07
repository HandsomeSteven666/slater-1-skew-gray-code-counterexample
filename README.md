# A Nine-Dimensional Counterexample to Slater’s Noncyclic 1-Skew Gray Code Conjecture

**Xiuzhi Yang**

The nine-dimensional binary cube admits a Hamilton path in which consecutive flip indices differ by exactly one. This refutes the noncyclic nonexistence assertion for all dimensions \(n\ge7\), as formulated in [Himelfarb and Schwartz, Section II](https://arxiv.org/abs/2411.08233). See also [Brenner et al., SoCG 2026](https://doi.org/10.4230/LIPIcs.SoCG.2026.21).

- [Manuscript PDF](slater-n9-counterexample.pdf) and [LaTeX source](slater-n9-counterexample.tex)
- [Complete transition word](transitions.txt): 511 single-coordinate flips, starting at 0.
- [Nine shorter words](blocks.txt) and [standalone verifier](verify.py): only the Python standard library is required.

Run `python3 verify.py`. The verifier reconstructs all 512 vertices, checks all 510 consecutive flip pairs, and separately checks the proof's three inner-cube partitions. The last vertex is 84 with direction 1 as the least significant bit; it is three bits away from the start. This is a result about the noncyclic conjecture, not a classification of dimensions or a result about all cyclic codes.

## High-dimensional follow-up

[Latest English paper and reproducibility archive](supplements/iterated-insertions/): the iterated insertion gives a common asymptotic coverage lower bound of **35515/36864 (about 96.3406%)**. The new exclusions in dimensions ten and eleven apply only to specified matching families; complete higher-dimensional codes remain unclassified.

[English paper, source and verification evidence](supplements/high-dimensional-codes/) for the ten-dimensional lower bounds (996 path vertices and 988 cycle vertices), the high-dimensional coverage lower bound of 3941/4096, and the certified finite obstructions. This does not resolve the existence of a complete code in dimension ten.

ChatGPT was used to assist the derivations. This manuscript has not been peer reviewed.
