# Dense Constructions and Finite Obstructions for Binary 1-Skew Gray Codes

**Xiuzhi Yang · December 2026**

[English paper (PDF)](manuscript.pdf) · [LaTeX source](manuscript.tex) · [Editable source](manuscript.md)

This companion paper gives a 996-vertex path and a 988-vertex cycle in dimension ten. A certified dimension-fifteen seed and an explicit induction give a lower limit of 3941/4096 for maximal path and cycle coverage. The paper also gives exact dimension-seven maxima, certified boundary-forest extrema, and obstructions for two specified ten-dimensional interfaces. The dimension-ten Hamilton path and Hamilton cycle questions remain open here. The original nine-dimensional noncyclic counterexample remains at the repository root.

## Reproduction

- [Compact dense-family input](dense_seeds.json) and [independent Python verifier](verify_dense_families.py). With both files in the same directory, run:

  ~~~sh
  python -OO verify_dense_families.py --max-k 2
  ~~~

  The largest replay examines a 1,008,800-vertex cycle in dimension twenty. The induction in Appendix A proves the infinite family; finite replay does not substitute for induction.
- [Certified finite evidence](finite-evidence.zip) contains the ten-dimensional words, enumeration sources, formula generators and twelve LRAT certificates. From the directory where it was unzipped:

  ~~~sh
  python -OO root/verify_finite_boolean.py
  python -OO obstructions/verify_small_boundaries.py
  python -OO obstructions/verify_dimension7.py
  python -OO obstructions/verify_half_lift.py
  (cd search/boundary_forest_evidence && python -OO verify_boundary_forest_evidence.py)
  ~~~

  The last two boundary enumerations use a C++ compiler when invoked by the verification wrappers. No SAT solver is needed to check the retained proofs. The dimension-seven enumeration takes longer than the positive replay.
- Use [SHA256SUMS.txt](SHA256SUMS.txt) to check the public artifacts.

## Build

From the editable source, run Pandoc with the Markdown reader's TeX-math extension to regenerate the LaTeX source. Compile the supplied LaTeX source with XeLaTeX (or Tectonic).

ChatGPT was used to assist the derivations. This manuscript has not been peer reviewed.
