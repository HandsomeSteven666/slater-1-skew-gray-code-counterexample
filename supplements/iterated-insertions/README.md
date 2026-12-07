# Iterated Local Insertions in Binary 1-Skew Gray Codes

**Xiuzhi Yang · 7 December 2026**

- [English paper (PDF)](iterated-insertions.pdf) · [LaTeX source](iterated-insertions.tex)
- [Reproducibility archive](iterated-insertions-evidence.zip) · [SHA-256 checksums](SHA256SUMS.txt)

This follow-up proves a common asymptotic lower bound of **35515/36864 ≈ 96.3406%** for paths and cycles. It gives the exact limiting density of the prescribed fixed-seed lift, and shows why that lift and its stated closing operations cannot produce complete codes. The ten- and eleven-dimensional exclusions concern specified square-switch matching families, not arbitrary codes. Dimension-ten complete paths and the classification of higher-dimensional complete codes remain unresolved by these results.

The archive contains the finite inputs, exact checkers, and detailed technical proofs (Chinese). It omits unresolved global search logs and does not duplicate the earlier full evidence archive. To replay, check the outer file checksum, unzip into a fresh directory, run `sha256sum -c MANIFEST.sha256`, then run `bash replay.sh`. The script needs Python 3.10+ and a C++17 compiler; it does not need a SAT solver or Internet access. Run checks without Python optimization or C++ `-DNDEBUG`. Some checks generate local outputs, so verify the manifest first. Finite replay verifies the premises and bounded certificates; the all-dimensional result uses the induction in the paper.

The [standalone nine-dimensional counterexample](../../slater-n9-counterexample.pdf) and the [earlier high-dimensional paper](../high-dimensional-codes/manuscript.pdf) are preserved.

ChatGPT was used to assist the derivations. This manuscript has not been peer reviewed.
