---
title: "Dense Constructions and Finite Obstructions for Binary 1-Skew Gray Codes"
author: "Xiuzhi Yang"
date: "December 2026"
geometry: margin=1in
fontsize: 11pt
colorlinks: true
---

# Abstract

We study binary Gray paths and cycles in which consecutive flips use adjacent coordinates in a fixed linear order. Explicit witnesses give a 996-vertex path and a 988-vertex cycle in dimension ten. A 31,528-vertex seed in dimension fifteen, together with a four-fiber lift and a one-copy repair, yields a common asymptotic coverage lower bound of $3941/4096$ for paths and cycles, with explicit bounds in each sufficiently large dimension. Exhaustive enumeration gives the seven-dimensional optima $L_7=118$ and $C_7=104$. Certified finite calculations determine the minimum sizes of boundary path forests through dimension eight and rule out two specified interfaces for ten-dimensional Hamilton cycles. We also give fiber and turn constraints, matching reconfiguration restrictions, and an exact dimension-reduction criterion. The constructions and exclusions do not decide whether a complete path or cycle exists in dimension ten.

# 1. Setting and scope

Write $Q_n$ for the binary cube with coordinate directions $1,\ldots,n$. A 1-skew path is a list of distinct vertices with successive differences equal to the unit vectors $e_{d_i}$, and $|d_{i+1}-d_i|=1$ for each consecutive pair of flips. A 1-skew cycle includes the closing cube edge and satisfies the same condition cyclically, including both turns incident to the closing edge. The coordinate order is linear: there is no wraparound from $n$ to $1$. Throughout, length means vertex count. Let $L_n,C_n$ be the respective maxima, and let $C_n=0$ if no cycle exists. A code is complete if it visits all $2^n$ vertices.

The companion nine-dimensional witness [5] concerns the noncyclic question stated by Brenner et al. [3, §6]. It is not a Hamilton cycle. The present paper deals separately with paths and cycles. Set
$$
\begin{aligned}H_n&=\max\{|P|: P\text{ has a boundary direction at one end}\},\\
B_n&=\max\{|P|: P\text{ has direction }n\text{ at both ends}\}.\end{aligned}
$$
Here a boundary direction is $1$ or $n$, and symmetry makes their single-end maxima equal. A port is an end direction of a path.

# 2. Finite constructions and dense families

**Theorem 1.** One has $L_{10}\ge 996$ and $C_{10}\ge 988$. With $c=3941/4096$, one also has
$$
\begin{aligned}
L_n&\ge c2^n &&(n\ge 15),\\
C_n&\ge c2^n &&(n\ge 17, n\text{ odd}),\\
C_n&\ge c2^n+2n-136 &&(n\ge 18, n\text{ even}).
\end{aligned}
$$
In particular $C_n\ge  c2^n$ for $n\ge 68$ and the lower limits of both maximal coverage ratios are at least $c$.

For dimension ten, let $U$ be the supplied nine-dimensional 494-vertex path word with direction 9 at both ends. The word $V=U^{\rm rev},8,7,6,7$ yields a 498-vertex path with end directions 9 and 7. Replaying $(U,V)$ from zero checks the turns and distinctness, including the four added vertices. The cycle word $U,10,U^{\rm rev},10$ and the path word $V^{\rm rev},10,V$ yield the claimed counts. Their two old-coordinate copies occupy distinct layers, and the representative seam is $9,10,9$.

For the all-dimensional bounds, Appendix A gives the induction, including a repaired even-dimensional cycle. The four seeds are:

| Seed dimension | Vertices | Density |
|:--:|--:|:--:|
| 9 | 488 | $61/64$ |
| 11 | 1964 | $491/512$ |
| 13 | 7876 | $1969/2048$ |
| 15 | 31528 | $3941/4096$ |

The supplied direction words are finite inputs, not assumptions about arbitrary dimensions. Selected independently replayable outputs of the construction include:

| Dimension | Path lower bound | Cycle lower bound |
|:--:|--:|--:|
| 10 | 996 | 988 |
| 11 | 1964 | 1952 |
| 13 | 7876 | 7856 |
| 15 | 31528 | 31504 |
| 16 | 63056 | 62904 |
| 17 | 126112 | 126112 |
| 18 | 252224 | 252124 |
| 20 | 1008896 | 1008800 |

These are lower bounds, not optimality claims. In particular the construction does not imply that either maximum coverage ratio tends to one.

# 3. Exact small-dimensional values and boundary forests

**Theorem 2.** $L_7=118$ and $C_7=104$.

The following exact auxiliary values are computed by exhaustive search.

| $m$ | $H_m$ | $B_m$ | $C_m$ |
|:--:|--:|--:|--:|
| 1 | 2 | 2 | 0 |
| 2 | 4 | 4 | 4 |
| 3 | 8 | 6 | 8 |
| 4 | 16 | 16 | 12 |
| 5 | 32 | 22 | 32 |
| 6 | 58 | 52 | 44 |
| 7 | 118 | 118 | 104 |

Translate the start to zero. At each step append only the previous direction plus or minus one, discarding out-of-range directions and previously visited vertices. For the single-port search, use reversal and coordinate reflection to start with the specified port. A cycle using the largest direction can be rotated and translated to start with that direction; at each prefix check the closing edge and its two incident turns. A cycle not using that direction lies in a smaller cube. For unrestricted paths in dimension seven, reflection reduces the first direction to four possibilities. Their maxima are $118,117,118,117$; the visited-state counts are $18738975,44406001,67475127,75275865$. The independent C++ and Python enumerators provide cross-checks. The 104-vertex cyclic construction is already present in Wilson and Blaum's recurrence [4]; we report a recomputation and do not claim priority for that construction.

Let $f_m$ be the minimum number of components in a spanning path forest of $Q_m$ whose nontrivial paths are 1-skew and have port $m$ at both ends. Isolated vertices are allowed and count as components.

**Theorem 3.** $(f_1,\ldots,f_8)=(1,1,2,1,2,4,4,3)$.

The positive witnesses in dimensions six, seven and eight have component-size lists $(16,16,16,16)$, $(4,4,60,60)$ and $(32,104,120)$, respectively. The negative certificates use the exact encoding in Section 7. To cover isolated vertices, note that a nontrivial same-port path has an odd number of edges, since its directions alternate in parity. Thus a spanning forest has an even number of isolated vertices. At most three components in dimension six or seven with isolates would require two isolates and a path of at least 62 or 126 vertices, contradicting $B_6=52$ or $B_7=118$. In dimension eight, at most two components with isolates cannot span the cube; the smaller cases follow from the same parity observation and the tabulated path bounds. Adding omitted vertices as isolates to any partial forest shows that the maximum number of edges of a nonspanning or spanning such forest is exactly
$$
E_m=2^m-f_m.
$$

# 4. Fiber and turn inequalities

For a Hamilton 1-skew cycle in $Q_n$, let $c_i$ count edges of direction $i$. For $n>m$, fixing the final $n-m$ coordinates cuts the cube into $2^{n-m}$ fibers. Internal cycle edges form paths in each fiber, since a cycle wholly in one fiber would be a separate component. Every nontrivial fragment has port $m$ at both ends. Thus
$$
\sum_{i\le m}c_i\le  E_m2^{n-m},\qquad
\sum_{i>m}c_i\ge  f_m2^{n-m}.
$$
For instance any ten-dimensional Hamilton 1-skew cycle has $c_9+c_{10}\ge 12$ and, by reflection, $c_1+c_2\ge 12$.

A cycle visiting more than one fiber, with $D$ omitted vertices, still has at least $f_m2^{n-m}-D$ edges outside the first $m$ directions. For a complete path and $m=6,7$, a fiber containing a global endpoint has at most $2^m-2$ internal edges: one single spanning fragment would either have a boundary port, contrary to $H_m<2^m$, or contain both global endpoints, contrary to the path visiting other fibers. Each of at most two exceptional fibers therefore adds at most two to the bound on internal edges. The number of external edges is at least $4\cdot 2^{n-m}-5$, or $4\cdot2^{n-m}-3$ if both endpoints are in one fiber.

For a consecutive coordinate interval of size $m$, write $F=2^{n-m}$ and let $X$ count external edges of a cycle visiting multiple fibers. Deleting those edges leaves $X$ fragments, including isolates. A fragment has at least one boundary port, so take $h=H_m$, or $h=B_m$ for an end interval. If $2^{m-1}\le  h\le  2^m$ and $g=2^m-h$, a fiber with $k$ fragments contains at most both $hk$ and $gk+2h-2^m$ vertices: use the separate bounds $0,h,2^m$ for zero, one and at least two fragments. Summing gives $S\le\min(hX,gX+(2h-2^m)F,2^n)$ for the cycle's size $S$. For a path use $h=H_m$ and $X+1$.

Let $t_k$ count turns crossing between directions $k$ and (k+1) in a complete cycle. Because $2c_i=t_{i-1}+t_i$ with $t_0=t_n=0$, and every $c_i$ is even, every $t_k$ is a multiple of four. Cut the direction word into maximal runs on the two sides of $k$. Each side has $t_k/2$ runs and their lengths in edges are at most $B_k-1$ and $B_{n-k}-1$, respectively. Therefore
$$
t_k\ge4\left\lceil\frac{2^{n-1}}{B_k+B_{n-k}-2}\right\rceil.
$$
The central bounds for $n=10,11,12,13,14$ are $52,60,84,100,144$, respectively (using either central cut for odd (n)). In dimension $2m$, the elementary bound $B_m\le 2^m$ alone implies $t_m\ge 2^m+4$ for $m\ge 2$. For complete paths put $a=k,b=n-k,Q=B_a+B_b-2$. If the end directions are on opposite sides and $t_k=2r-1$, use $2^n-1\le (r-1)Q+H_a+H_b-2$. If both end directions are on side $a$ and $t_k=2r$, use $2^n-1\le  rQ+2H_a-B_a-1$. These follow by applying the single-port bound to the first and last runs.

# 5. Two obstructed interfaces in dimension ten

In integer coordinates consider the triples of groups
$$
\begin{aligned}
\mathcal G_1&=(\{0,1,2,3\},\{8,9,10,11\},\{28,29,30,31\}),\\
\mathcal G_2&=(\{0,1,2,3\},\{4,5,6,7\},\{12,13,14,15\}).
\end{aligned}
$$
For either triple, the certified claim is that a spanning forest of six nontrivial 1-skew paths in $Q_9$, with end directions 9 and endpoint set equal to the union of the three groups, can pair endpoints only within the same group. No internal matching or edge is held fixed. Section 7 describes the encoding and label constraint.

Consequently, a ten-dimensional cycle crossing between two layers at exactly such a set cannot be Hamiltonian: crossing edges preserve the endpoint label, so the three groups cannot lie on one cycle. Within either layer there can be no isolated vertex in a Hamilton cycle, since each vertex has only one edge in the crossing direction. The obstruction persists under translation and the corresponding reflected coordinate order. The crossings used by the supplied 988-vertex cycle at its lowest direction yield the second interface after reflection and translation. The result excludes completion preserving that interface, not completion in general.

The no-isolates and dimensional restrictions are essential. A supplied seven-dimensional forest for the second interface pairs $(0,1),(2,3),(4,12),(5,13),(6,14),(7,15)$ and has component sizes $66,30,8,8,8,8$. Lifting it into a nine-dimensional layer, adding directions 8 and 9 at each end, and filling the other vertices with isolates gives a nine-dimensional counterexample to removing the no-isolates condition. A broader nine-dimensional interface search was inconclusive and is not part of the certificate.

# 6. Matching structure and exact reduction for complete cycles

A legal spanning degree-two subgraph is the union of its even-direction and odd-direction perfect matchings. If one matching is fixed, any alternating cycle in the symmetric difference of two compatible choices of the other matching uses adjacent directions after compressing the moving direction parity. Indeed the two choices adjacent to fixed direction $j$ can differ only by choosing $j-1,j+1$. The other coordinates remain fixed, so the compressed cycle is simple, and the cyclic turn rule survives. Its length is a multiple of four: directions alternate in parity and each coordinate is flipped an even number of times.

Identify matchings with bijections between the two Hamming parity classes. The components of their union are the cycles of the composite permutation on one class. Replacing a matching on a $2s$-vertex alternating cycle changes the sign of the permutation by $(-1)^{s-1}=-1$, as $s$ is even. Two Hamilton cycles sharing one matching therefore differ on an even number of nonempty alternating cycles. The same argument applies to complete paths sharing a perfect matching and the same endpoints: close the near-perfect matching with the same formal endpoint edge.

A legal square flip replaces two opposite edges of one matching on a cube square by its other two edges, holding the other matching fixed. The set of degree-two covers made solely of 4- and 8-cycles is invariant under such flips. A cycle using minimum and maximum directions $(a,c)$ has at least $4(c-a)$ edges, by the turn divisibility above. An 8-cycle therefore uses exactly three consecutive directions and, up to reversal and rotation, has word $(a,b,c,b,a,b,c,b)$. A legal square flip must exchange directions $j-1,j+1$ with fixed direction $j$ at all corners. If it meets an 8-cycle, it cannot exchange its middle direction because the fixed directions at that edge's ends differ. It thus acts on the exterior directions of that cycle's three-coordinate cube and splits it into two 4-cycles. Otherwise the flip merges two 4-cycles into an 8-cycle. This rules out that reconfiguration method from a square tiling, not longer alternating flips or arbitrary Hamilton cycles.

For an exact reduction of a cycle in $Q_n$, put $m=n-1$, define
$$
T(y)=\sum_{i=1}^{m} y_i(e_i+e_{i+1}),\qquad
s_q=\sum_{i=q}^m e_i,\quad s_n=0.
$$
Here $T$ is an isomorphism to the even-weight subspace, and the $s_q$ are in $Q_m$. Choose a direction parity $p$, and let $k_p(a)$ be the element of ${a,a+1}$ of parity $p$, with $ell_p(a)$ the other element. If $y_j$ is an ordinary Hamilton Gray cycle in $Q_m$ with flip directions $a_j$, lift it by
$$
x_{2j}=T(y_j),\qquad x_{2j+1}=T(y_j)+e_{k_p(a_j)}.
$$
This is a Hamilton 1-skew cycle if and only if $i$ $|ell_p(a_j)-k_p(a_{j+1})|=1$ cyclically, and (ii) $y_j+s_{k_p(a_j)}$ enumerates $Q_m$ without repetition. Indeed paired flips give $e_{a_j}+e_{a_j+1}$, so the even-time vertices enumerate the even-weight subspace. Translation by $e_n$ identifies the odd-time vertices using $T(s_q)=e_q+e_n$. Every Hamilton 1-skew cycle can be read this way starting at an even-weight vertex, because its flip parities alternate. Small exact checks distinguish the two requirements: the seam test alone admits eight candidates for lifting $Q_3$ to $Q_4$, none complete; sixteen candidates lift $Q_4$ to full 1-skew cycles in $Q_5$ under the enumeration convention in the verifier.

# 7. Certificates and reproducibility

The finite path-forest formula chooses, at each vertex, either an adjacent pair of incident directions or a single edge of direction $m$. Edge choices must agree at their endpoints. This specifies internal vertices and endpoints, with no isolates. Prescribe the endpoint count separately on the two Hamming parity classes; a paired-port path has one endpoint of each parity. The direction parity of $m$ gives a perfect matching, and the other parity gives a matching missing the endpoints. Orient each component from its even-weight endpoint. A binary rank on even-weight vertices starts at zero at an endpoint and increases at each directed two-step transition, with arithmetic overflow forbidden. This excludes cycles. Conversely the two-step positions along every path supply valid ranks, since there are at most $2^{m-1}$ even vertices. XOR translation permits the normalization of one even endpoint to zero where used. For interface exclusions, propagate the group label of each even endpoint along this orientation and require a different group at some odd endpoint. This expresses precisely the forbidden cross-group pairing.

The evidence archive supplies the formula generator, compressed LRAT proofs, proof checker, enumeration code, explicit words and independent replay tools. The seed verifier is separate from the search. The absence of a search result is not used in any of the exclusions. See the repository supplement README for the commands and the distinction between the compact construction package and the certified finite evidence.

# 8. Open questions

It remains open here whether dimension ten admits a complete 1-skew path or cycle, whether complete paths occur in infinitely many dimensions, and whether either sequence of optimal coverage ratios tends to one. The finite interface and reconfiguration obstructions must not be read as global nonexistence theorems. We do not make a priority claim for independently known constructions or for exhaustive-search records outside the cited, verified scope.

# AI-use disclosure

ChatGPT was used to assist the derivations. This manuscript has not been peer reviewed.

# References

1. G. S. Himelfarb and M. Schwartz, “Improved Constructions of Skew-Tolerant Gray Codes,” *IEEE Transactions on Information Theory* **71** (2025), 8017–8028. [DOI](https://doi.org/10.1109/TIT.2025.3592490). The four-fiber recurrence in Appendix A uses Construction E.
2. E. L. Wilmer and M. D. Ernst, “Graphs Induced by Gray Codes,” *Discrete Mathematics* **257** (2002), 585–598. [Full text](https://homes.cs.washington.edu/~mernst/pubs/graycodes-dm2002.pdf). Its supercomposite restrictions are not restrictions on every 1-skew path.
3. S. Brenner, P. Gregor, T. Mütze and F. Verciani, “On Minimum Venn Diagrams,” *42nd International Symposium on Computational Geometry*, LIPIcs **367** (2026), 21:1–21:18, §6. [DOI](https://doi.org/10.4230/LIPIcs.SoCG.2026.21).
4. J. A. Wilson and M. Blaum, “Skew-tolerant Gray codes,” US Patent 7019673 B2 (2006), Table II. [Patent](https://patents.google.com/patent/US7019673B2/en).
5. X. Yang, “A Nine-Dimensional Counterexample to Slater's Noncyclic 1-Skew Gray Code Conjecture,” unpublished manuscript and exact replay data (2026). [Pinned companion repository](https://github.com/HandsomeSteven666/slater-1-skew-gray-code-counterexample/tree/79da136654470c292fff851b5deb65da19868b21).

# Appendix A. Four-fiber induction and one-copy repair

We use integer cube labels with direction $d$ toggling bit $d-1$. Translations are XOR translations. Arithmetic on vertex lists below is understood entrywise; the displayed coordinate blocks occupy disjoint bits.

## A.1. Seed conditions

Let $R=L+2$, $m=L+R+1$, $L\ge1$. A seed $A=(a_0,\ldots,a_{s-1})$ in $Q_m$ starts at zero, has end directions $m,1$, and starts with the $R+1$ directions $m,m-1,\ldots,L+1$. Put
$$
h=\sum_{i=L+1}^{m-1}2^i,\qquad
f_j=h+\sum_{i=L-j}^{L-1}2^i\quad(1\le j\le L),\qquad
F=\{f_1,\ldots,f_L\}.
$$
Require $V(A)\cap F=\varnothing$. The prefix gives $a_r=\sum_{i=m-r}^{m-1}2^i$ for $0\le r\le R+1$, in particular $a_R=h$ and $a_{R+1}=h+2^L$.

## A.2. One lift

Insert a low bit and a high bit. Each old vertex $x$ now has four copies $2x+u+bv$ with $u,v\in\{0,1\}$ and $b=2^{m+1}$. If $A_*=(a_1,\ldots,a_{s-1})$, the cyclic list
$$
B=(0,\ 2A+b,\ 2\operatorname{rev}(A)+1+b,\ 2A+1,\ 2\operatorname{rev}(A_*))
$$
uses four disjoint fibers with $s$ vertices each. Interior directions are the old ones plus one. The two low-bit seams have triple $(2,1,2)$, and the interior high-bit seam has triple $(m+1,m+2,m+1)$. The final vertex is $2a_1=2^m$, so the closing direction is $m+1$; its adjacent directions are $m$ and $m+2$. The list therefore gives a legal cycle of size $4s$.

To obtain a path $A^+$, remove the final $R-1$ vertices of the linear list $B$ (the vertices $2a_{R-1},\ldots,2a_1$). The retained endpoint is $2h$, entered in direction $L+2$. Append $2f_1,\ldots,2f_L,2f_L+1$. These points have unused old projections in $F$, and their incoming directions are $L+1,L,\ldots,2,1$. Thus the path is simple and legal with $4s-(R-1)+(L+1)=4s$ vertices. The initial high flip followed by the first copy retains the new descending prefix $m+2,m+1,\ldots,L+2$. The new parameters are $m+2,L+1,R+1$. The new forbidden points are $b+2f_j$ for $1\le j\le L$, and $b+2f_L+1$; their high bit is one and their old projections were forbidden. The appended tail has high bit zero. Consequently the forbidden condition persists.

## A.3. Projection and the selected copy

Let $A_k$ be the path after $k$ lifts from $A_0=A$. It has size $s4^k$ in dimension $m+2k$, and end directions $m+2k,1$. The original projection is
$$
\pi_k(v)=\lfloor v/2^k\rfloor\bmod 2^m.
$$
Every new forbidden point projects at one step to an old forbidden point. Every inserted tail point likewise projects at one step to an old forbidden point. Induction therefore gives $\pi_k(V(A_k))\subseteq V(A_0)\cup F$. Thus any unused original point outside $F$ is permanently unoccupied in all fibers.

For $k\ge1$ put
$$
h_k=\sum_{i=m+k}^{m+2k-2}2^i,\quad
\mathcal R_k=\{u+2^kx+h_k: 0\le u<2^k,\ u\equiv1\bmod2,\ 0\le x<2^m\}.
$$
An empty sum is zero. This region selects the outer low bit one, the outer high bit zero, and all inner high bits one. It intersects the outer third full copy and just the final point of the outer appended tail. In the outer third copy, each inner high bit one selects a full first or second copy at that level, not the trimmed fourth copy or its tail. Hence the occupied set in the region is precisely
$$
\{u+2^ka+h_k: 0\le u<2^k,\ u\equiv1\bmod2,\ a\in V(A_0)\}
\ \cup\ \{e_k\},\qquad e_k=(2^k-1)+2^kf_L+h_k.
$$
The formula for the endpoint follows by iterating the new forbidden-point formula and then taking the final low-bit append. In particular the only occupied point in the region with original projection $f_L$ is $e_k$. For $u=1$, every inner low bit is zero; this selects the first, forward copy at every inner layer. Therefore $\phi_k(x)=1+2^k x+h_k$ embeds one contiguous forward copy of the entire seed. Its zero-based first index is $2s4^{k-1}+k$: the outer third copy begins at $2s4^{k-1}+1$, and the first copy starts one position in at each of the remaining $k-1$ levels.

## A.4. Repair at one copy and closing the cycle

Take a finite repaired path $P_0$ with $V(P_0)\subseteq V(A_0)$, the same endpoint vertices and directions, and $|P_0|=s-\delta$. Also take a simple 1-skew connector $T$ of $t$ edges starting at $f_L$, with end directions $1,m$, disjoint from $V(P_0)$, and ending at some $z\notin V(A_0)\cup F$. On each unmodified $A_k$ replace just the selected copy $\phi_k(A_0)$ by $\phi_k(P_0)$. Call the result $P_k$. This preserves both local seams and all global endpoints, and removes exactly $\delta$ vertices.

From $e_k$, append three direction lists, where $W(T)$ is the direction word:
$$
(2,\ldots,k),\qquad (d+k:d\in W(T)),\qquad (m+k+1,\ldots,m+2k).
$$
The first list sets the inner low bits to zero, stays in $\mathcal R_k$ over $f_L$, and meets the old path only at $e_k$. It ends at $\phi_k(f_L)$, also when the list is empty for $k=1$. The second runs along $\phi_k(T)$, avoids the retained subpath in this copy, and cannot meet another copy with different low bits. The old global endpoint has different low bits when $k>1$, and when $k=1$ it is the starting point and is not revisited. The third list stays over the permanently vacant point $z$ and flips distinct upper bits. The first and third lists project to $f_L$ and $z$, respectively; the simple connector meets these projections only at its endpoints. Thus no new repeated vertex occurs. At the new joins the directions progress from $1$ to $2$ (if the first list is nonempty), from $k$ to $k+1$, and from $m+k$ to $m+k+1$; if $k=1$ the first two joins are replaced by $1,2$. The first and final directions of the extended path both equal $m+2k$.

The extended path has $s4^k-\delta+t+2k-1$ vertices. Join it to its reversed copy in a new high layer, closing with two new high-direction edges. Each seam is $(m+2k,m+2k+1,m+2k)$, and the layers are disjoint. In dimension $n=m+2k+1$ this gives
$$
2(s4^k-\delta+t+2k-1)=\frac{s}{2^m}2^n+2n+2t-2m-4-2\delta .
$$
The unmodified construction gives the paths of size $s4^k$ for all $k\ge0$ and the corresponding odd-dimensional cycles for $k\ge1$. Doubling the unmodified path with a single seam at its highest-direction end gives the even-dimensional paths of the same density.

The specified finite seed of dimension fifteen has $s=31528$, $L=6$, $R=8$, $\delta=76$ and $t=25$. Its repair deletes precisely the zero-based ranges $[3593,3624]$ and $[3788,3831]$ inclusive, with replacement seam triples $(6,5,6)$ and $(7,6,7)$. The direction word, deletion indices and connector word are in the compact construction evidence. Substitution gives Theorem 1.
