# A Nine-Dimensional Counterexample to Slater’s Noncyclic 1-Skew Gray Code Conjecture

**Xiuzhi Yang**

The nine-dimensional binary cube admits a Hamilton path in which consecutive flip indices differ by exactly one. This refutes the noncyclic nonexistence assertion for all dimensions \(n\ge7\), as formulated in [Himelfarb and Schwartz, Section II](https://arxiv.org/abs/2411.08233). See also [Brenner et al., SoCG 2026](https://doi.org/10.4230/LIPIcs.SoCG.2026.21).

- [Manuscript PDF](slater-n9-counterexample.pdf) and [LaTeX source](slater-n9-counterexample.tex)
- [Complete transition word](transitions.txt): 511 single-coordinate flips, starting at 0.
- [Nine shorter words](blocks.txt) and [standalone verifier](verify.py): only the Python standard library is required.

Run `python3 verify.py`. The verifier reconstructs all 512 vertices, checks all 510 consecutive flip pairs, and separately checks the proof's three inner-cube partitions. The last vertex is 84 with direction 1 as the least significant bit; it is three bits away from the start. This is a result about the noncyclic conjecture, not a classification of dimensions or a result about all cyclic codes.

ChatGPT was used to assist the derivations. This manuscript has not been peer reviewed.
