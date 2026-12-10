# OpenProblemBench

**Version v0.3.1 | Released 2026-12-11**

OpenProblemBench contains 81 literature-grounded open problems in mathematics and theoretical physics. Each task gives the research context, a self-contained problem statement, and references.

## Benchmark

| Discipline | Problems |
|---|---:|
| Mathematics | 43 |
| Theoretical physics | 38 |
| Total | 81 |

Each task is stored as a README under [problems/](problems/). Cite the benchmark version when reporting results. See the [changelog](CHANGELOG.md) for changes to the problem set.

## Evaluation results

Four solvers ran on all 81 tasks in the web-enabled Codex/Harbor harness. Three judges independently assessed each of the 324 submissions. The solve rate is the share of the 81 tasks on which all three judges voted closed. The research-value column averages the judges' 1–5 ratings, giving each problem equal weight.

| Solver | Unanimously closed | Solve rate | Mean research value |
|---|---:|---:|---:|
| GPT-6.1-Sol | 14 | 17.3% | 1.71 |
| DeepSeek-Flash | 8 | 9.9% | 2.02 |
| GLM-5.3 | 3 | 3.7% | 1.66 |
| Kimi-K3 | 1 | 1.2% | 1.69 |

The panel agreed on closure for 26 submissions across 15 distinct problems. In 27 submissions (8.3%), one or two judges voted closed.

| Solver | GLM-5.3 closed votes | Qwen3.8-Max closed votes | Kimi-K3 closed votes |
|---|---:|---:|---:|
| GPT-6.1-Sol | 16 | 15 | 17 |
| DeepSeek-Flash | 11 | 11 | 13 |
| GLM-5.3 | 9 | 3 | 12 |
| Kimi-K3 | 1 | 3 | 7 |

Download the [solver summary](results/solver_summary.csv), [solver-by-judge counts](results/solver_judge_matrix.csv), and [list of unanimously closed submissions](results/unanimous_closures.csv).

## Solver and judge protocol

The solver and judge instructions below are the respective Harbor tasks' instruction.md files. The judge instruction loads the referee skill in the review workspace.

- [Solver instruction](protocol/solver-instruction.md)
- [Judge instruction](protocol/review-instruction.md)
- [Open research referee skill](protocol/open-research-referee/SKILL.md) with its [supporting files](protocol/open-research-referee/)

## Problem index

| ID | Problem |
|---|---|
| [ORB-MATH-01](problems/ORB-MATH-01/README.md) | Irrationality and arithmetic nature of the Euler–Mascheroni constant |
| [ORB-MATH-02](problems/ORB-MATH-02/README.md) | Griffiths' 1969 positive-polynomial problem at the level of Chern forms: pointwise (weak) positivity of Schur forms for Griffiths-positive vector bundles |
| [ORB-MATH-03](problems/ORB-MATH-03/README.md) | Algebraicity of Weil classes on polarized abelian varieties of Weil type |
| [ORB-MATH-04](problems/ORB-MATH-04/README.md) | Quillen's conjecture $Q_n$: are all projective modules over the localization of a regular local ring at a regular parameter free? |
| [ORB-MATH-05](problems/ORB-MATH-05/README.md) | Binary Goldbach conjecture: is every even integer greater than 2 a sum of two primes? |
| [ORB-MATH-06](problems/ORB-MATH-06/README.md) | The Gorenstein bimodule conjecture: is a finite-dimensional algebra selfinjective exactly when its regular bimodule is Gorenstein projective? |
| [ORB-MATH-08](problems/ORB-MATH-08/README.md) | The Tate conjecture for divisors on surfaces over a finite field in Kahn's affine-open reformulation |
| [ORB-MATH-09](problems/ORB-MATH-09/README.md) | The motivic t-structure conjecture: existence of a non-degenerate tensor- and realization-compatible t-structure on Voevodsky's category of geometric motives |
| [ORB-MATH-10](problems/ORB-MATH-10/README.md) | Arithmetic nature of the odd Riemann zeta values: irrationality of $\zeta(2m+1)$ for $m\geq 2$ |
| [ORB-MATH-11](problems/ORB-MATH-11/README.md) | The Gorenstein Symmetric Conjecture for Artin Algebras |
| [ORB-MATH-12](problems/ORB-MATH-12/README.md) | The Bost conjecture: is the $\ell^1$-assembly map an isomorphism for every countable discrete group? |
| [ORB-MATH-13](problems/ORB-MATH-13/README.md) | Does every connected Cayley graph on a finite group have a Hamiltonian cycle? (The Cayley graph Hamiltonicity conjecture) |
| [ORB-MATH-14](problems/ORB-MATH-14/README.md) | Unconditional uniform boundedness of preperiodic points for unicritical polynomials $z^d+c$ over number fields |
| [ORB-MATH-15](problems/ORB-MATH-15/README.md) | The 11/8-conjecture (Matsumoto): $b_2\ge\frac{11}{8}\|\sigma\|$ for closed smooth spin 4-manifolds |
| [ORB-MATH-16](problems/ORB-MATH-16/README.md) | The generalized Chern conjecture: is the Euler characteristic an obstruction to flat structures on closed aspherical manifolds? |
| [ORB-MATH-17](problems/ORB-MATH-17/README.md) | The optimal universal constant in linear lower bounds for the crossing number of composite knots |
| [ORB-MATH-19](problems/ORB-MATH-19/README.md) | The Collatz (3n+1) conjecture, equivalently the nonvanishing of the arrival coefficients in Masetti's iterative functional equation |
| [ORB-MATH-20](problems/ORB-MATH-20/README.md) | Bilinear Bochner–Riesz means: the $\delta=0$ bilinear disc multiplier in one dimension and the $L^2\times L^\infty\to L^2$ smoothness threshold in higher dimensions |
| [ORB-MATH-21](problems/ORB-MATH-21/README.md) | Exact value of the univalent Bloch–Landau constant $U$ |
| [ORB-MATH-22](problems/ORB-MATH-22/README.md) | The Arithmetic Persistence Conjecture: does arithmetic hyperbolicity persist under extension of the base field? |
| [ORB-MATH-23](problems/ORB-MATH-23/README.md) | Are all star flows multisingular hyperbolic? The full characterization of star flows beyond dimension 3 |
| [ORB-MATH-24](problems/ORB-MATH-24/README.md) | The Weinstein conjecture for closed contact manifolds of dimension at least five |
| [ORB-MATH-25](problems/ORB-MATH-25/README.md) | The strong Weinstein conjecture: existence of null-homologous Reeb links on closed contact manifolds |
| [ORB-MATH-27](problems/ORB-MATH-27/README.md) | Existence of global energy-admissible weak solutions of the incompressible Euler equations for arbitrary initial data in the energy space |
| [ORB-MATH-28](problems/ORB-MATH-28/README.md) | The Penrose inequality for general (non-time-symmetric) asymptotically flat initial data sets |
| [ORB-MATH-30](problems/ORB-MATH-30/README.md) | Parametrization of the volume conjecture for hyperbolic knots beyond the figure-eight knot |
| [ORB-MATH-31](problems/ORB-MATH-31/README.md) | Is Axiom A dense in the $C^1$ topology among diffeomorphisms of compact surfaces? (Smale's problem, surface case) |
| [ORB-MATH-32](problems/ORB-MATH-32/README.md) | Existence of finite projective planes of non-prime-power order (the prime power conjecture) |
| [ORB-MATH-33](problems/ORB-MATH-33/README.md) | Sawin's coupling question for the entropy approach to Frankl's union-closed sets conjecture |
| [ORB-MATH-34](problems/ORB-MATH-34/README.md) | Graph-restrictiveness of semiprimitive groups with a regular normal nilpotent subgroup: the exceptional cases where 2 or 3 divides the degree (the Potočnik–Spiga–Verret conjecture) |
| [ORB-MATH-35](problems/ORB-MATH-35/README.md) | Is every line graph $\{1\star(\chi'(G)-3),\,3\}$-choosable? |
| [ORB-MATH-36](problems/ORB-MATH-36/README.md) | Growth rate of the higher-dimensional Erdős–Szekeres function $ES_d(n)$ for fixed $d\ge 3$ (Füredi's conjecture) |
| [ORB-MATH-37](problems/ORB-MATH-37/README.md) | The strong Atiyah conjecture for groups with bounded torsion |
| [ORB-MATH-38](problems/ORB-MATH-38/README.md) | Ryser's conjecture: full transversals in Latin squares of odd order |
| [ORB-MATH-39](problems/ORB-MATH-39/README.md) | Clustered colouring of graphs excluding a fixed minor: the Norin–Scott–Seymour–Wood conjecture $\chi_\star(\mathcal{M}_H)\le 2\,\overline{td}(H)-2$ |
| [ORB-MATH-41](problems/ORB-MATH-41/README.md) | Bouchet's 6-flow conjecture for flow-admissible signed graphs |
| [ORB-MATH-42](problems/ORB-MATH-42/README.md) | Tutte's 3-Flow Conjecture |
| [ORB-MATH-43](problems/ORB-MATH-43/README.md) | Existence of a polynomial pivot rule for the simplex method (the combinatorial core of Smale's Problem 9) |
| [ORB-MATH-44](problems/ORB-MATH-44/README.md) | The 4/3-Conjecture for the Integrality Gap of the Subtour (Held–Karp) Relaxation of the Metric Traveling Salesman Problem |
| [ORB-MATH-45](problems/ORB-MATH-45/README.md) | Schalekamp–Williamson–van Zuylen conjecture: is the integrality gap of the subtour LP attained on half-integral vertices? |
| [ORB-MATH-83](problems/ORB-MATH-83/README.md) | Exact value of the Bloch constants for planar harmonic mappings |
| [ORB-MATH-85](problems/ORB-MATH-85/README.md) | Hammersley's program for the existence of critical exponents of two-dimensional self-avoiding walks: worm super-multiplicativity, two-layer slab asymptotics, and ratio-of-ratios decay |
| [ORB-MATH-86](problems/ORB-MATH-86/README.md) | The generalized Ritt problem: computing the essential prime components of a radical differential ideal |
| [ORB-PHYS-47](problems/ORB-PHYS-47/README.md) | Rigorous, assumption-free equivalence of the two contour prescriptions in superstring perturbation theory (low spacetime dimensions, stub-free intermediate-state sums, and controlled integral interchanges) |
| [ORB-PHYS-48](problems/ORB-PHYS-48/README.md) | Coexistence of infinite $+$ and $-$ clusters in the Ising model on the square matching lattice $\mathbb{Z}_*^2$ for all subcritical temperatures |
| [ORB-PHYS-49](problems/ORB-PHYS-49/README.md) | Symmetry algebra underlying the transfer-matrix degeneracies of the eight-vertex model at elliptic roots of unity |
| [ORB-PHYS-50](problems/ORB-PHYS-50/README.md) | Finite non-Abelian gluing variety and the classification of directly empirically significant regional gauge symmetries in Yang–Mills theory |
| [ORB-PHYS-51](problems/ORB-PHYS-51/README.md) | A fault-tolerance threshold theorem for adiabatic quantum computation under simultaneous decoherence and control errors |
| [ORB-PHYS-53](problems/ORB-PHYS-53/README.md) | Is the quantum capacity of a general quantum channel uncomputable? |
| [ORB-PHYS-54](problems/ORB-PHYS-54/README.md) | Scheme-independent quark-gluon decomposition of the nucleon mass in QCD and the physical role of the trace anomaly |
| [ORB-PHYS-56](problems/ORB-PHYS-56/README.md) | Exact fixed-magnetization partition functions and Helmholtz fluctuation-induced forces beyond one dimension and beyond the Gaussian fixed point |
| [ORB-PHYS-57](problems/ORB-PHYS-57/README.md) | Exact critical manifold of the five-probability inhomogeneous bow-tie lattice: full-domain proof and rigorous foundation of the negative-probability balancing construction |
| [ORB-PHYS-58](problems/ORB-PHYS-58/README.md) | Exact solution and exact critical temperature of the spin-one Ising model on the honeycomb lattice |
| [ORB-PHYS-59](problems/ORB-PHYS-59/README.md) | Complete classification of maximum-velocity quantum circuits: the two-qubit conjecture and the general local-dimension problem |
| [ORB-PHYS-60](problems/ORB-PHYS-60/README.md) | Constructive derivation of the monomer–topological-defect correspondence from the Grassmann-integral representation of the two-dimensional classical dimer model |
| [ORB-PHYS-61](problems/ORB-PHYS-61/README.md) | Explicit identification of the local and Fourier inverse Kasteleyn matrices for the critical Z-invariant Ising model on periodic isoradial graphs |
| [ORB-PHYS-62](problems/ORB-PHYS-62/README.md) | Universal validity of Pauling's residual entropy estimate for regular graphs with growing degree |
| [ORB-PHYS-63](problems/ORB-PHYS-63/README.md) | Edge fluctuations of the melting domain wall in the XXZ spin-1/2 chain at nonzero anisotropy: the Saenz–Tracy–Widom conjecture |
| [ORB-PHYS-64](problems/ORB-PHYS-64/README.md) | Griffiths–Kelly–Sherman-type correlation inequalities for the eight-vertex model with non-uniform vertex weights |
| [ORB-PHYS-65](problems/ORB-PHYS-65/README.md) | Analytic evaluation of the square-lattice k-coloring entropy W(k) beyond the exactly solved k=3 ice point: higher-cycle algebra, non-Eulerian subgraphs for k>3, and finite-width Toeplitz transfer-matrix recursions |
| [ORB-PHYS-66](problems/ORB-PHYS-66/README.md) | Explicit closed-form evaluation of the partial partition functions of the three-coloring model with domain wall boundary conditions in the general elliptic case |
| [ORB-PHYS-67](problems/ORB-PHYS-67/README.md) | Proof of the inhomogeneous eigenvalue conjecture for the supersymmetric eight-vertex model on a strip with open boundary conditions (Hagendorf–Liénardy Conjecture 5.1) |
| [ORB-PHYS-68](problems/ORB-PHYS-68/README.md) | Universality of the critical finite-size free-energy correction with central charge $c=1$ in non-solvable Ashkin–Teller and eight-vertex models |
| [ORB-PHYS-69](problems/ORB-PHYS-69/README.md) | Isomorphism classification of three-generator Sklyanin algebras over fields of characteristic 3 and over fields without a nontrivial cubic root of unity |
| [ORB-PHYS-70](problems/ORB-PHYS-70/README.md) | Proof of the Kotousov–Lukyanov conjectures for the scaling-limit norms of Bethe states in the critical XXZ Heisenberg chain |
| [ORB-PHYS-71](problems/ORB-PHYS-71/README.md) | Iterated binary fusion versus single m-fold fusion for families of modules over the enlarged periodic Temperley–Lieb algebra |
| [ORB-PHYS-72](problems/ORB-PHYS-72/README.md) | Rigorous proof of the universal MPS–Bethe-state overlap formula for orthogonal and symplectic rational spin chains |
| [ORB-PHYS-73](problems/ORB-PHYS-73/README.md) | Exact critical coupling of the q-state Potts model on the kagome lattice |
| [ORB-PHYS-74](problems/ORB-PHYS-74/README.md) | Rigorous justification of the replica coordinate Bethe ansatz for the log-gamma polymer: Bethe-string norms, completeness, and analytic continuation in replica number |
| [ORB-PHYS-75](problems/ORB-PHYS-75/README.md) | Analytic origin of the $1/\log(LM)$ finite-size correction to the four-state Potts spin-cluster crossing probability |
| [ORB-PHYS-76](problems/ORB-PHYS-76/README.md) | Deletion–contraction recurrences for local flows and tensions on non-orientable surfaces |
| [ORB-PHYS-77](problems/ORB-PHYS-77/README.md) | Completing the approximability classification of the parameterized Tutte polynomial at rational points with $(x-1)(y-1)\notin[0,1]$ |
| [ORB-PHYS-78](problems/ORB-PHYS-78/README.md) | Arbitrary-width structure of the Potts partition-function-zero accumulation locus on self-dual square-lattice strips (the Chang–Shrock conjecture) |
| [ORB-PHYS-79](problems/ORB-PHYS-79/README.md) | Pair-correlation functions of the two-dimensional integrable N-state chiral Potts model |
| [ORB-PHYS-80](problems/ORB-PHYS-80/README.md) | Fermionic sum sides for $\mathcal{W}_r$ minimal-model characters and $r$-cylindric partition generating functions at ranks $r\geq 4$ |
| [ORB-PHYS-81](problems/ORB-PHYS-81/README.md) | Explicit fermionic-type character formulas for Feigin–Stoyanovsky type subspaces of standard $\mathfrak{sl}(\ell+1,\mathbb{C})^{\sim}$-modules in rank $\ell\geq 3$ |
| [ORB-PHYS-82](problems/ORB-PHYS-82/README.md) | Integrality of singular values of the generalized lambda function $\Lambda_k=W_{[k,2,1]}$ in the excluded regime $\delta=\gcd(k,N)>1$ with $3\mid\delta$ or $N/\delta$ a prime power |
| [ORB-PHYS-87](problems/ORB-PHYS-87/README.md) | Whether the coherent channel-discrimination bias $p_s^{\rm coh}(\mathcal{N}^0,\mathcal{N}^1)-\tfrac{1}{2}$ is a metric on the space of quantum channels |
| [ORB-PHYS-88](problems/ORB-PHYS-88/README.md) | Rigorous verification of the Yang–Baxter equation for the elliptic R-matrix of the XX spin chain in a staggered magnetic field |
| [ORB-PHYS-89](problems/ORB-PHYS-89/README.md) | Completing the exact solution of the one-dimensional $J_1$–$J_2$ frustrated Potts chain: subleading transfer-matrix spectrum, correlation-level status of the field-driven mapping, and noninteger $q$ |
| [ORB-PHYS-90](problems/ORB-PHYS-90/README.md) | Direct derivation of the surface–corner scaling function $\Theta_{s,c}(x)$ and rigorous proof of the series–CFT identity for the critical Ising rectangle |
