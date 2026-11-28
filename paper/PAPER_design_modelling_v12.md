# Design and Modelling of Self-Sorting Compartmentalized Saline Lakes in Endorheic Desert Depressions: Application to the Qattara Depression

**Richard Bélisle (Tabarnakus)**
Independent researcher, Québec, Canada

Preprint, version 1.0 · 28 November 2026


## Abstract

Proposals to channel Mediterranean seawater into Egypt's Qattara Depression have been studied since 1933 and were rejected in May 2026 over aquifer salinization, risk to the Siwa Oasis, petroleum concessions and cost. Every such scheme meets the same constraint: an endorheic basin keeps all the salt it receives. We present the design and modelling of a modular, self-sorting compartmentalized lake in which evaporation, gravity and density-driven exchange separate salt passively across a cascade of cells. We prove three design rules: a flushed inlet cell holds a steady near-marine salinity; a bottom brine trap lowers downstream salinity only if it withdraws water saltier than the downstream cell; and long-term halite deposition equals the salt input. A closed water–salt model on a 30 m terrain model shows that a 50 m³/s module settles into cells at 40 g/L (46 km²), 67 g/L (346 km²) and saturation (728 km²). It needs at least 24.4 m³/s, runs 300 years without salt harvest and recovers at most 39 MW. A bleed of 5.9 m³/s of saturated brine, returned to the sea through the conveyance tunnel for about 14 MW, stops net deposition and removes the lifetime limit. The governing open question is the 160–190 km transfer between natural sub-basins: evaporation is negligible, but seepage violates aquifer protection unless the transfer is sealed. On two other depressions the model transfers but the layout does not: Sebkha Tah has no natural cascade, and Chott Melrhir is compliant only at 16–28.5 m³/s, overlaps two Ramsar sites and lacks a gravity supply. We define pass/fail criteria for an isolated pilot and report a capital envelope only as a bound on the design space.

## 1. Introduction

A body of seawater placed in a hyper-arid depression loses water to the atmosphere at roughly 1.75 m/yr and loses no salt at all. Every cubic metre of Mediterranean water delivered to the Qattara Depression brings about 38 kg of dissolved salts that stay there. A 50 m³/s inflow therefore deposits on the order of 60 Mt of salt per year. Filling the depression to its classical −60 m level would take on the order of 650 m³/s and close to 800 Mt/yr, more than twice the world's annual salt production. Proposals since Ball (1933) have treated this salt as a background nuisance. It is not: it sets the lifetime of the lake, the ecology it can support, the volume that solid deposits remove from the basin, and the pressure on the underlying aquifers.

The depression lies in north-western Egypt, about 20 km east of the Siwa and Jaghbub depressions, and reaches about −133 m. It has attracted hydropower proposals for nearly a century (Ball 1933; Bassler 1970s; El Shafei 2017) and, more recently, interest as a sink for sea-level rise (Hereher 2015). In May 2026 an Egyptian ministerial review rejected the Mediterranean-flooding scenario. It cited groundwater salinization, damage to agricultural land, risk to the Siwa Oasis ecosystem, overlap with 35 petroleum production zones and 8 exploration areas, and cost relative to alternative energy sources (Egypt Cabinet 2026). We take that decision as a design input, not an obstacle to argue around. Any credible proposal must work at a reduced, modular scale, demonstrate aquifer protection, and coexist with existing land users.

**The gap.** Existing analyses model the lake as a single well-mixed reservoir whose salinity rises until evaporation is suppressed. Variants reduce the inflow's salinity upstream by desalination, or export brine by pumped purge. Both treat salt as something to fight with energy. Neither uses the separation mechanisms the site already provides: high evaporation, a stepped topography of nested sub-basins, and the strong density contrasts that saline water develops under evaporation. Elsewhere these mechanisms are managed deliberately. Solar saltworks have run evaporation cascades for centuries, and terminal lakes such as the Salton Sea now use blended-water habitat ponds (USGS 2009). As far as we can tell, no study has assembled them into a lake-scale architecture with a closed water–salt budget (see Section 2).

**Our approach.** We treat the depression as a passive separation machine and the engineer's role as shaping its boundary conditions. Seawater enters a small inlet cell, which flushes continuously and stays near marine salinity. It then crosses sills into progressively saltier cells and ends in a terminal crystallizer, where halite precipitates. Sill depth and width select the exchange regime between cells. Bottom brine traps can divert dense water directly to the terminal cell. Desalination is optional and modular: it serves defined uses (irrigation, targeted habitats) rather than lowering the salinity of the whole inflow. The guiding principle is to adapt to what the environment already provides. The design helps natural processes; it does not override them.

Our main contributions are:

1. **A requirements-based design problem** for seawater-fed endorheic lakes (Section 3): salinity zoning, closure of the salt balance, aquifer protection, energy, coexistence and modularity, each with a testable criterion.
2. **A design concept with three proven design rules** (Section 4). One of them, the brine-trap criterion, gives a field-measurable pass/fail test.
3. **A closed, verified water–salt model coupled to real terrain** (Sections 5–6). It covers 72 baseline simulations and the extension runs, all with step-wise closure checks and independent cross-verification.
4. **A design-space exploration and feasibility envelope** (Sections 7–8). It includes the strategy matrix at equal service, four quantified extensions including a brine bleed that removes the lifetime limit, a transferability test on two other depressions, and a single compliant design point: the Ouest layout at 50 m³/s.
5. **An implementation analysis** (Section 9): validation path, coexistence with the petroleum sector, and governance constraints.

The remainder of the paper is organized as follows. Section 2 reviews precedents. Section 3 states the design problem and its requirements. Section 4 presents the design concept and its rules. Section 5 formulates and verifies the model. Section 6 applies the baseline design to the Qattara terrain. Section 7 explores variants and extensions and tests transferability. Section 8 derives the feasibility envelope and scopes costs. Section 9 discusses limits, validation and implementation constraints, and Section 10 concludes.

## 2. Related Work and Precedents

*Section 1 framed salt as the controlling constraint. We now place the proposed architecture among the schemes that have met that constraint before.*

**Seawater conveyance to sub-sea-level terminal basins.** The Qattara hydropower concept (Ball 1933; Bassler; El Shafei 2017) and its sea-level-rise variant (Hereher 2015) treat the depression as a single reservoir. The closest engineered analogue is the Red Sea–Dead Sea Water Conveyance. It was planned as a pipeline of about 180 km from Aqaba, in which the descent would drive a hydropower plant that in turn powered a desalination plant, with the reject brine discharged into the Dead Sea (RSDSC ESIA; World Bank studies). The project was reported abandoned in June 2021. Both families put desalination brine or raw seawater into one terminal water body. Neither uses the receiving basin's internal structure to separate salt.

**Managed terminal saline lakes.** Several terminal lakes are now operated by compartmentalization. At the Salton Sea, a terminal lake about twice as saline as the ocean, a 50 ha experimental complex of four interconnected shallow ponds fed with blended river and lake water was built in 2006 (USGS 2009). The Species Conservation Habitat programme now extends this over roughly 10,000 acres (SSMP). Partitions of terminal lakes show both the power and the risk of compartmentalization. The rock-fill railroad causeway built across the Great Salt Lake in 1959 split it into a north arm near halite saturation (≈ 317 g/L on average since 1966) and a south arm at ≈ 142 g/L. The salinity of the south arm is now managed through the size and depth of the causeway opening (White, Null & Tarboton 2015), which is a direct analogue of the sill design problem in this paper. The 12 km Kokaral dike (completed 2005, World Bank) separated the North Aral Sea from the South Aral Sea; the north basin's level then rose and its salinity fell enough for fisheries to return. Conversely, the Kara-Bogaz-Gol strait was dammed in 1980, the gulf had dried completely by 1983, and the dam was removed in 1992 (NASA Earth Observatory). These cases show that targeted blending and partitioning work at the scale of tens of square kilometres. They are reactive, however: they slow the degradation of an existing lake rather than design a new one.

**Evaporation cascades and salinity-gradient ponds.** Solar saltworks have long used series of ponds of increasing salinity to fractionate gypsum, halite and bitterns. Salinity-gradient solar ponds store heat at 70–90 °C beneath a stable halocline (e.g., El Paso). Both are mature at the scale of hectares to square kilometres, but they are operated as closed industrial units, not as components of a living lake.

**Stratified exchange through constrictions.** Two-layer exchange flows through sills and contractions are well characterized: maximal exchange, hydraulic control, and arrest by barotropic net flow (Armi & Farmer 1986). Laboratory work has quantified when a submerged sill blocks saline intrusion (Cuthbertson et al. 2017). This literature supplies the physics of the sills in our architecture. It has not been used to *design* the salinity zoning of a terminal lake.

**Positioning.** Our contribution sits where these four clusters meet. We combine the conveyance of the first, the compartmentalization of the second, the fractionation of the third and the exchange hydraulics of the fourth into one designed system with a closed budget. The novelty claim is limited to that combination. A targeted literature review (open action, branch A1) is required before it is stated in the final version.

*In the following section we define the architecture formally and derive the conditions under which passive separation works.*

---

## 3. Design Problem and Requirements

*Section 2 showed that earlier schemes treat the receiving basin as one reservoir. We now state what a compartmentalized design must achieve, so that every later result can be checked against an explicit requirement.*

### 3.1 Design objective

Design a seawater-fed lake module for an endorheic desert depression that maintains defined salinity zones indefinitely, accounts for and confines (or exports) all delivered salt, protects the underlying aquifers, recovers the available head, and can optionally supply freshwater, at a scale compatible with the 2026 national decision (modular, piloted in isolation first).

### 3.2 Functional requirements

| ID | Requirement | Criterion used in this paper |
|---|---|---|
| R1 | Marine inlet zone | Steady inlet-cell salinity 35–45 g/L |
| R2 | Intermediate (brine-shrimp) zone | Steady intermediate-cell salinity 60–120 g/L |
| R3 | Salt accounting and lifetime | Water and salt balances closed (relative residual < 10⁻⁹); no overflow or loss of free water in the terminal cell over the design horizon (≥ 100 yr, target 300 yr) |
| R4 | Aquifer and oasis protection | Saline cells kept away from published aquifer wells and oases (distance reported); freshwater cells allowed closer (shield principle, Section 7) |
| R5 | Energy | Baseline without desalination is net energy-positive; any desalination is supplied by dedicated photovoltaics |
| R6 | Coexistence | Distance to mapped petroleum wells and pipelines reported; footprint conflicts flagged |
| R7 | Modularity | Flows of 10–100 m³/s evaluated; minimum viable flow identified |
| R8 | Verifiability | Reproducible pipeline; non-regression against an independent reference; explicit infeasibility flags (never tuned) |

### 3.3 Design variables, fixed parameters and constraints

**Design variables:** the inflow $Q$; the layout (choice of sub-basins for C1, C2 and C3); sill and rim levels; the brine-trap setting $(f_w, k)$; the desalinated flow $Q_f$ and wetland area $A_0$; and the salt-harvest rate $R$.

**Fixed parameters:** the shared table of Section 5.2. These are changed only in clearly separated sensitivity runs.

**Feasibility constraints:** $q_{23} > 0$ (the intermediate cell can be sustained), no terminal overflow above its spill level, and no exhaustion of free water in the terminal cell.

### 3.4 Design workflow

The workflow runs in seven steps:
1. Terrain model.
2. Hypsometry and sub-basin merge tree.
3. Candidate layouts.
4. Closed water–salt simulation.
5. Feasibility screening against the constraints of Section 3.3.
6. Variant evaluation at equal service.
7. Feasibility envelope against R1–R8, then pilot criteria.

Each step produces an auditable artefact (Appendix A).

## 4. Design Concept: The Self-Sorting Compartmentalized Lake

*Building on the requirements of Section 3, we now define the system and prove the three properties that govern its design.*

### 4.1 Overview

The system has four elements. The **conveyance** delivers seawater by gravity from the coast. A chain of **cells** follows: an inlet cell (C1), one or more intermediate cells (C2…), and a terminal crystallizer (C3). Cells C1 and C2 are held at fixed levels by **sills**. C3 has a free surface. Optional **bottom brine traps** at sills withdraw dense near-bed water and route it directly to C3. An optional **desalination stream** (Stream B) produces freshwater for defined uses and returns its brine either to external ponds or to a downstream cell.

### 4.2 Notation

| Symbol | Meaning | Units |
|---|---|---|
| $Q$ | Seawater inflow to C1 | km³/yr (or m³/s) |
| $S_{in}$ | Inflow salinity (38 g/L) | g/L ≡ kg/m³ |
| $s_i$ | Salinity of cell $i$ (well mixed) | g/L |
| $A_i, V_i$ | Surface area and volume of cell $i$ | km², km³ |
| $E(S)$ | Net evaporation, decreasing with salinity | m/yr |
| $e_i = E(s_i)\,A_i/10^3$ | Evaporative water loss of cell $i$ | km³/yr |
| $q_{o1}$ | Total outflow of C1 | km³/yr |
| $q_{12}, q_{13}$ | Surface flow C1→C2; trap flow C1→C3 | km³/yr |
| $f_w$ | Fraction of $q_{o1}$ withdrawn by the brine trap | — |
| $k$ | Trap enrichment: trap salinity / $s_1$ | — |
| $q_{23}$ | Outflow C2→C3 | km³/yr |
| $S_{sat}$ | Halite saturation (≈ 320 g/L) | g/L |
| $P$ | Cumulative precipitated halite | Mt |
| $g'$ | Reduced gravity $g\,\Delta\rho/\rho$ | m/s² |

Unit convention: 1 km³ × 1 g/L = 1 Mt.

### 4.3 Definitions

**Definition 1** (Fixed-level cell). *A cell whose level is set by its downstream sill, so that $dV_i/dt = 0$ and its outflow equals inflow minus evaporation.*

**Definition 2** (Terminal cell). *A cell without surface outflow. Its volume obeys $dV_3/dt = \sum q_{\cdot 3} - e_3$, and its area follows the basin hypsometry $A_3 = A(z_3)$ with $V_3 = V(z_3)$.*

**Definition 3** (Bottom brine trap). *A withdrawal at the upstream face of a sill that removes a fraction $f_w$ of the cell's outflow water at salinity $k\,s_1$, $1 \le k \le S_{sat}/s_1$, and routes it to the terminal cell. Salt conservation fixes the salinity of the remaining surface outflow at $s_{surf} = s_1\,(q_{o1} - k\,q_{13})/q_{12}$.*

**Definition 4** (Exchange regime of a sill). *For a sill of depth $h$ between cells whose density difference gives reduced gravity $g'$, the internal long-wave speed is $c \approx \sqrt{g' h}$. A net downstream velocity $u \gtrsim c$ arrests the dense return flow (unidirectional regime). A velocity $u \ll c$ allows two-layer exchange (Armi & Farmer 1986; Cuthbertson et al. 2017).*

### 4.4 Design propositions

**Proposition 1** (Steady salinity of a flushed cell). *A fixed-level cell with inflow $Q$ at salinity $S_{in}$ and evaporation $e$ reaches the steady salinity*
$$s^\ast = S_{in}\,\frac{Q}{Q - e}, \qquad \text{which requires } Q > e .$$
*Proof.* With $dV/dt = 0$ the outflow is $Q - e$. Setting the salt derivative to zero gives $Q\,S_{in} = (Q - e)\,s^\ast$. $\square$

*Corollary 1.1.* An inlet cell stays within a target $s^\ast \le s_{max}$ only if $e \le Q(1 - S_{in}/s_{max})$, which bounds its area at $A_1 \le 10^3\,Q\,(1 - S_{in}/s_{max})/E(s_{max})$. Every unit of inflow diverted to other uses (Stream B) shrinks the marine habitat that flushing can sustain.

**Proposition 2** (Brine-trap criterion). *Let $s_2^{0}$ be the steady salinity of C2 without a trap. With the evaporative loss $e_2$ held fixed, a trap with $f_w > 0$ lowers the steady salinity of C2 if and only if*
$$k > \frac{q_{o1}}{q_{o1} - e_2} = \frac{s_2^{0}}{s_1}.$$
*Proof.* Without a trap, $s_2^{0} = q_{o1}\,s_1/(q_{o1} - e_2)$. With a trap, C2 receives water $q_{o1} - q_{13}$ carrying salt $q_{o1}s_1 - k\,q_{13}s_1$, so $s_2 = s_1(q_{o1} - k q_{13})/(q_{o1} - q_{13} - e_2)$. Cross-multiplying the condition $s_2 < s_2^{0}$ (all denominators positive) gives $(q_{o1} - k q_{13})(q_{o1} - e_2) < q_{o1}(q_{o1} - q_{13} - e_2)$. This reduces to $k\,q_{13}(q_{o1} - e_2) > q_{13}\,q_{o1}$, which is the stated condition since $q_{13} > 0$. $\square$

*Interpretation.* A trap helps only when the water it removes is saltier than the downstream cell would otherwise become. Without stratification ($k = 1$), a trap makes C2 *saltier*: it removes water without removing more salt. Because $E(S)$ decreases with salinity, the criterion is approximate when $e_2$ is allowed to vary. Numerically the correction is below 1 g/L in the cases tested (Section 6). Proposition 2 gives the pilot a direct test: measure $k$ at the trap and compare it with the concentration factor of the downstream cell.

**Proposition 3** (Long-term deposition equals input). *In a cascade whose only salt sink is precipitation in the terminal cell, the dissolved salt inventory is bounded by $S_{sat}\sum_i V_i$. Hence the long-run precipitation rate tends to the input rate $Q\,S_{in}$, independently of cell layout, traps, or any pretreatment that returns its salt to the lake.*
*Proof.* Salt conservation gives $M(t) + P(t) = M(0) + Q S_{in} t$, with $M(t) \le S_{sat}\sum V_i$ bounded. Dividing by $t$ and letting $t \to \infty$ gives $\lim P(t)/t = Q S_{in}$. $\square$

*Corollary 3.1.* Upstream desalination reduces long-run deposition only by the salt it exports *out of the lake system* (external ponds, sea return, deep injection). Remixing permeate into the inflow changes where and when salt is stored, not how much. This turns the solid-salt volume, about $Q\,S_{in}/(\rho_{hal}(1-\phi))$, into a primary sizing constraint of the module.

**Proposition 4** (Equilibrium area of the terminal cell). *At steady state the terminal cell's area satisfies $A_3^\ast = 10^3\,(q_{23} + q_{13})/E(S_{sat})$, ignoring the volume lost to halite.*
*Proof.* Set $dV_3/dt = 0$ in Definition 2 with $s_3 = S_{sat}$. $\square$

*Consequence.* Brine evaporates slowly (≈ 1.25 m/yr against 1.75 m/yr for seawater), so the terminal cell is the largest element of the footprint. Single-rate estimates of lake area therefore understate the total.

### 4.5 Remark: why remixing is the costliest use of separation work

Desalination produces two streams that differ in chemical potential. Remixing them dissipates the Gibbs free energy of mixing, which is at least the minimum work of separation. In an endorheic lake the remixed water then evaporates anyway. By Proposition 3, pretreatment followed by remixing at best delays saturation of a uniform lake and buys no long-run reduction in deposition. Separation work therefore yields most when its product is kept separate: freshwater delivered to uses or targeted habitats, and brine routed to cells built to receive it (Section 7.1).

*In the next section we implement Definitions 1–3 as a time-dependent model with explicit closure checks, and define the strategy matrix used for comparison.*

---

## 5. Model Formulation and Implementation

*Section 4 established the steady-state rules. We now describe the transient model used to quantify them and the protocol for comparing strategies.*

### 5.1 Closed water–salt model

The state variables are the dissolved salt masses $M_1, M_2, M_3$ and the terminal volume $V_3$. $V_1$ and $V_2$ are fixed by sill elevations. At each step:

$$q_{o1} = Q - e_1,\quad q_{13} = f_w\,q_{o1},\quad q_{12} = q_{o1} - q_{13},\quad q_{23} = q_{12} - e_2,$$
$$\frac{dM_1}{dt} = Q\,S_{in} - q_{o1}s_1,\qquad \frac{dM_2}{dt} = q_{12}\,s_{surf} - q_{23}s_2,$$
$$\frac{dM_3}{dt} = q_{23}s_2 + q_{13}\,\min(k s_1, S_{sat}),\qquad \frac{dV_3}{dt} = q_{23} + q_{13} - e_3 .$$

When $M_3/V_3 > S_{sat}$, the excess precipitates: $P \mathrel{+}= M_3 - S_{sat}V_3$, then $M_3 \leftarrow S_{sat}V_3$. A configuration is declared **invalid**, never tuned to pass, if $q_{23} \le 0$ (C2 cannot be sustained) or if a fixed-level cell would need to rise above its sill.

**Evaporation law.** $E(S)$ is linear between 1.75 m/yr at $S \le 38$ g/L and 1.25 m/yr at $S \ge 320$ g/L, following the salinity–evaporation relation for Qattara lagoons (Eizeldin et al.). Calibration of this law is an open item.

**Numerics and closure.** Explicit Euler with $\Delta t = 0.01$ yr (stability requires $\Delta t\,q/V \ll 1$ in every cell). At every reported step we assert
$$\big|Q t - \Delta V_{tot} - \textstyle\int e\,dt\big| \,/\, Qt < 10^{-9}, \qquad \big|M_0 + Q S_{in} t - \sum M_i - P\big| \,/\, (Q S_{in} t) < 10^{-9}.$$
A previous multi-branch model met salt closure but not water closure. Its terminal cell had no water budget, and its trap moved salt without water, leaving an unbalanced 0.58 km³/yr (18.4 m³/s). The formulation above removes both defects (A0 review log, round 3, in the repository).

**Geometry.** In the preliminary runs the terminal cell is prismatic ($A_3 = V_3/h_3$). In the final runs it is replaced by the hypsometric curves $A(z)$ and $V(z)$ of real sub-basins, derived from the Copernicus GLO-30 DEM. Sub-basins and their spill points are identified by priority-flood analysis. Spill points fix the natural cell levels; whether the cells are adjacent is a separate question, answered in Section 6.2.

### 5.2 Shared parameter table

| Parameter | Central value | Range / note | Source |
|---|---|---|---|
| $S_{in}$ | 38.0 g/L | 38.0–38.5 | Eastern Mediterranean |
| $E$ (seawater) | 1.75 m/yr | 1.75–1.80 | Eizeldin et al.; UNIDO |
| $E$ (saturation) | 1.25 m/yr | 1.20–1.25 | Eizeldin et al. |
| $S_{sat}$ | 320 g/L | — | halite |
| Halite density / porosity | 2,160 kg/m³ / 0.25 | porosity uncertain | — |
| Area / volume at −60 m | 12,333 km² / 225 km³ (terrain model) | 11,600–12,100 / 197–209 (historical) | Copernicus GLO-30; UNIDO; Ball 1933 |
| Hydropower | ~0.0024 kWh/m³ per metre of head (η = 0.85) | head 10–44 m at the inlet (Section 6.6) | — |
| SWRO energy | 2.5–3.5 kWh/m³ permeate | recovery 0.45 | SWRO review |
| ED energy | report per m³ treated, per m³ delivered and per kg removed | seawater ED case-specific | Wetsus |
| Trap $(f_w, k)$ | (0.12, 1.5) | (0, —), (0.12, 1.0) | this work |

Energy figures must state their basis (per m³ treated, per m³ delivered, or per kg removed), because confusion between bases produced a factor-of-3.6 error during review (900 MW, not 250 MW, for 100 m³/s at 2.5 kWh/m³).

### 5.3 Hypsometry and cell layout

The DEM processing follows the shared terrain brief. Tiles are mosaicked, areas computed on an equal-area grid, and the connected component of the depression is isolated level by level from the global minimum. Hypsometry is validated against the minimum elevation (−133 to −134 m), A(−60) and V(−60) (UNIDO), and V(0) (1,213–1,340 km³). The sub-basin merge tree supplies candidate cells and spill-point sills. Two or three alternative layouts are compared, based on proximity to the coast, distance from Siwa and Qara, and overlap with petroleum infrastructure.

### 5.4 Verification and reproducibility

Verification proceeds on four levels:
- **Closure.** Every simulation asserts water and salt closure at each accepted step. Across the 72 baseline runs and the extension runs, the largest relative residuals are 6.5 × 10⁻¹² for water and 6.2 × 10⁻¹² for salt.
- **Non-regression.** An independent implementation (branch T) reproduces exactly the prismatic reference of the A0 model at 100 years: 48.7 / 74.3 / 320.0 g/L, $A_3$ = 642.2 km² and 1,855.6 Mt of halite.
- **Independent recomputation.** Key derived quantities were recomputed by hand by branch A0: the wetland permeate demand $Q_f = 2EA_0$ (2.220 m³/s for 20 km²), the minimum viable flow $Q > e_1 + e_2/(1 - f_w)$ (24.35 m³/s), and the hydropower ceiling (39.08 MW at 50 m³/s).
- **Terrain validation** against historical benchmarks (Section 6.1).

The water–salt tests run without geospatial libraries. The terrain and extension tests require GDAL and were executed in the terrain branch environment only.

## 6. Application to the Qattara Depression: Baseline Design

*Section 5 defined the closed model and the layout procedure. We now report its results on the real terrain (Copernicus GLO-30, 1″; full pipeline, tests and outputs in the `qattara_hypsometry` package).*

### 6.1 Terrain validation

| Benchmark | Terrain model | Reference | Status |
|---|---|---|---|
| Minimum elevation | −135.78 m (26.733°E, 29.393°N) | −133 to −134 m; −136 m (ASTER) | within ±3 m |
| A(−60 m) | 12,333 km² | 11,600–12,100 km² | +2.8 % vs. upper bound |
| V(−60 m) | 225.3 km³ | 197–209 km³ | +7.8 % to +12.7 % |
| V(0 m) | 1,213 km³ | 1,213–1,340 km³ | in range |

The volume at −60 m is the benchmark furthest from the historical surveys. Smoothing sensitivity (−0.03 km³) is far too small to explain it. The likely causes are differences in vertical datum (a 1 m shift is worth about 12 km³ at this level) and in survey resolution. The Siwa depression stays hydraulically separate up to 0 m. The Qara and Moghra depressions connect to the main basin at about −46 m and −11.8 m respectively.

### 6.2 Natural sub-basins and candidate layouts

Priority-flood analysis yields a merge tree of nested sub-basins. Three layouts were tested, named after the location of their key cells. The Moghra layout was rejected: its inlet cell floods the Moghra landmark and at least one published aquifer well, in direct conflict with the national reclamation programme.

**Empirical Observation 1** (Inlet and terminal cells are far apart). *In every layout the candidate inlet cells lie in the north-east of the depression, near the coast, while the terminal water body forms in the deep south-western basin near Qara. The straight-line distance between the inlet group and the terminal group is about 160–190 km. The raster flow path along the depression floor is 56–384 km.* Natural spill points therefore define cell *levels* but not *adjacency*. Moving water between cells requires either an engineered conveyance across the floor or diked compartments built inside the south-western basin (Section 9).

**Empirical Observation 2** (Natural cells are shallow). *The natural inlet and intermediate cuvettes have mean depths of 1.1 m (Ouest C1), 2.9 m (Ouest C2) and 4.9 m (Est C1).* These are below the depth (about 4 m) at which wind mixing is expected to allow stable stratification. In these cells the trap enrichment $k$ should be close to 1 until measured otherwise.

### 6.3 Equilibrium of the modules (fixed bed)

| Layout | Q (m³/s) | $A_1 / A_2 / A_3$ at equilibrium (km²) | $s_1 / s_2$ (g/L) | Total (km²) | Halite at 100 yr (Mt) | Saturation (yr) |
|---|---|---|---|---|---|---|
| Ouest | 10 | — | — | — | — | infeasible: C2 cannot be sustained |
| Ouest | 25 | 45.8 / 345.9 / 164 | 42.3 / 204 | 556 | 2,586 | 15.5 |
| **Ouest** | **50** | **45.8 / 345.9 / 728** | **40.0 / 67.3** | **1,119** | **2,498** | **52.8** |
| Ouest | 100 | 45.8 / 345.9 / 1,979 | 39.0 / 46.7 | 2,371 | 3,929 | 63.8 |
| Est | 10 | 20.6 / 45.8 / 161 | 42.9 / 58.6 | 227 | 983 | 22.6 |
| Est | 50 | 20.6 / 45.8 / 1,169 | 38.9 / 38.5 | 1,235 | 525 | 91.2 |
| Est | 100 | 20.6 / 45.8 / 2,430 | 38.4 / 36.9 | 2,496 | 3,011 | 72.6 |

All 72 simulations (3 layouts × 4 flows × 3 trap settings × 2 bed models) passed step-wise closure checks. The largest relative residuals are 5.9 × 10⁻¹² for water and 6.2 × 10⁻¹² for salt. The prismatic reference case of Section 5 is reproduced exactly.

The Ouest layout at 50 m³/s is retained as the working configuration. It is the only tested case that yields both a marine inlet zone (40 g/L) and a distinct intermediate zone (67 g/L, within the brine-shrimp range). The Est layout supports lower flows but provides almost no intermediate zone at 50 m³/s ($s_2 \approx s_1$). The total equilibrium area for Ouest at 50 m³/s (1,119 km²) is within 2 % of the prismatic estimate (1,100 km²). Its partition differs, however: a much smaller inlet cell (46 km² against 200 km²) and a larger terminal cell (725 km² against 645 km²).

### 6.4 Test of Proposition 2 (brine trap)

**Empirical Observation 3** (Trap criterion confirmed). *In all 9 viable configurations, the sign of the change in $s_2$ produced by the central trap ($f_w = 0.12$, $k = 1.5$) matches Proposition 2.* The trap lowers $s_2$ exactly when $1.5$ exceeds the computed threshold $s_2^0/s_1$, which ranges from 1.03 to 3.91. Where the trap helps, the gain is at most 2.6 g/L. Where it does not (Ouest at 25 and 50 m³/s; Moghra at 25 m³/s), it raises $s_2$ by 1.4 to 39 g/L.

The brine trap is therefore a second-order element. The geometry of the cells (areas and sill levels) sets the salinity zoning, and the trap should be kept as an option to be validated in the field, not as a core component.

### 6.5 Halite displacement and module lifetime

When the volume of porous halite deposited in the terminal cell displaces brine, the Ouest module at 50 m³/s still runs for 300 years, with its footprint growing to 1,144 km² at 100 years. At 100 m³/s the terminal cell overflows its sill after 91.5 years. At 25 m³/s the terminal cuvette fills with salt and loses its free water after about 90 years. These results confirm Corollary 3.1 on real terrain: solid salt sets a finite module lifetime, and the lifetime depends on flow in both directions (too much flow overflows, too little fills).

### 6.6 Conveyance and head

| Layout | Coast–inlet (km) | Highest point (m) | Head sea–C1 (m) | Mean gradient (m/km) |
|---|---|---|---|---|
| Ouest | 79.9 | 222 | 43.6 | 0.55 |
| Est | 66.0 | 151 | 10.2 | 0.16 |

A gravity tunnel carrying 50 m³/s on these gradients needs an internal diameter of about 6 m (Ouest) or 8 m (Est), using Manning's equation with n = 0.014. The head available at the inlet cell is well below the 60 m assumed in earlier scoping: about 18.6 MW for Ouest and 4.4 MW for Est at 50 m³/s. A further 16.6 MW is available for Ouest between C1 and C2, but only if that transfer is engineered.

*Section 7 explores how far the baseline can be extended.*

### 6.7 Inter-cell transfer losses (order of magnitude)

*Script `a0_transit_losses.py`; steady-state cell balances (Propositions 1–2) with the fixed Ouest areas; E(S) from the shared table.*

The transfer C1 → C2 (≈ 41.8 m³/s) and the trap line C1 → C3 (≈ 5.7 m³/s) are taken as open channels over L = 160 km. The main channel has a surface width of 40 m and a wetted perimeter of 50 m; the trap line 15 m and 20 m. Evaporation follows E(S) along the channel. Seepage is a uniform rate over the wetted area and leaves at channel salinity. Seepage-rate classes follow the reductions reported for lined canals: concrete linings stop about 90 % of seepage and geomembranes about 99 % (USBR). Applied to an assumed 100–300 mm/day for unlined channels on sand or sabkha, this gives about 10–30 mm/day for concrete and 1–3 mm/day for geomembrane. The unlined rate is a pilot measurement objective (Section 9.2), not a literature value. Egyptian field data place lining gains in the same range: an 81 % reduction of seepage in lined against unlined canal sections at Nakada.

| Seepage (mm/day) | Lining class | Transit loss (% of C1 outflow) | $s_2$ (g/L) | $A_3$ (km²) | Salt to ground (Mt/yr) | R2 | R4 |
|---|---|---|---|---|---|---|---|
| 0 | closed conduit | 1.0 (evaporation only) | 68.3 | 716 | 0 | ✓ | ✓ |
| 1 | geomembrane | 1.3 | 68.4 | 713 | 0.18 | ✓ | marginal |
| 10 | concrete | 3.8 | 69.5 | 684 | 1.8 | ✓ | ✗ |
| 50 | degraded lining | 14.7 | 75.6 | 556 | 9.0 | ✓ | ✗ |
| 100 | unlined | 28.3 | 87.1 | 398 | 17.9 | ✓ | ✗ |
| 300 | unlined, permeable | C2 not sustained | — | — | — | ✗ | ✗ |

Four findings follow.
1. **Evaporation along a lined channel is negligible:** about 0.5 m³/s, or about 1 % of flow, which raises $s_2$ by about 1 g/L against the lossless case.
2. **The water budget is robust:** R2 holds until seepage reaches about 170 mm/day.
3. **The aquifer requirement binds first.** At geomembrane rates the seepage (≈ 0.13 m³/s) is already of the same order as the volume discharged to the unlined produced-water lagoons identified as the main pollution source of the Moghra aquifer (≈ 0.08 m³/s in the area studied).
4. **The compliant transfer is therefore a closed conduit** (≈ 6 m diameter carries ≈ 48 m³/s at the available gradient) or a double-lined channel with leak detection.

**Closed-conduit sensitivity** (script `a0_conduit_sensitivity.py`; full-pipe gravity flow, Manning n = 0.012, L = 160 km, available head C1 → C2 = 38.85 m, design flow 41.8 m³/s). Costs are scaled by cross-section from two anchors: 40 M USD/km for a ≈ 10 m urban rail tunnel at the low end of an international compilation (Barcelona, 2010 USD), and 279 M USD/km for the 11 m California Delta Conveyance tunnel (20.1 B USD for 72 km).

| Diameter (m) | Capacity at full gradient (m³/s) | Head loss at 41.8 m³/s (m) | Residual head (m) | C1 → C2 turbine (MW) | Cost (B USD) |
|---|---|---|---|---|---|
| 5 | 29.6 | 77.5 | infeasible | — | 1.6–9.2 |
| 6 | 48.1 | 29.3 | 9.5 | 3.4 | 2.3–13.3 |
| 7 | 72.6 | 12.9 | 26.0 | 9.3 | 3.1–18.1 |
| 8 | 103.6 | 6.3 | 32.5 | 11.6 | 4.1–23.6 |

The diameter should be chosen for capacity margin, not for energy. Moving from 6 m to 8 m recovers about 8 MW of extra head for an additional 1.8–10 B USD, which no realistic power price repays. Above about 6 m the head remaining for the C1 → C2 turbine grows only slowly. A **double-lined channel with leak detection** costs far less: lining at 18–26 USD/m² (prices reported for canal lining in Egypt, Elkamhawy et al. 2021) over ≈ 8 km² of wetted area, plus earthworks, comes to ≈ 0.2–0.45 B USD, or ≈ 0.5–1 B USD with double lining. Its seepage, however, depends on liner integrity: lining efficiency falls sharply once liners deteriorate (Elkamhawy et al. 2021). This is the central cost–risk trade-off of the design: a channel at roughly a tenth of the cost of a conduit, against R4 compliance that must be maintained rather than built in. Integrity is highly sensitive to small defects: a lining with 1 % crack area has been reported to leak at about 70 % of the unlined rate.

**Integrity over 160 km and 50 years.** If the channel variant is retained, integrity is a monitored design function, not an assumed property. The design adopts the practice of hazardous-liquid impoundments:
- **Double liner with drainage.** Two geomembranes are separated by a drainage geonet that drains to sumps at regular intervals, so that leakage through the primary liner is captured and measured before it reaches the ground.
- **Electrical leak-location surveys** (water-lance, arc and spark methods, ASTM D7703, D7953 and D7240) at construction and at each periodic dewatering. In tests on a double-lined facility, leaks in the primary liner could be located to within about 10 mm, while leaks in the secondary liner could be detected but not located (Darilek & Parra).
- **A line of conductivity piezometers along both banks.** The channel carries 40 g/L water, so any leak into fresher pore water is self-tracing.
- **Isolation gates every 10–20 km.** A failed reach can then be drained, located and repaired without stopping the module, with flow temporarily bypassed or reduced.

The 50-year integrity requirement is therefore expressed as two measurable criteria: sump inflow below a design leakage rate per km, and no conductivity rise in the bank piezometers. Breaching either triggers repair of the reach. The pilot must demonstrate both on a lined test reach before the channel variant can be preferred over the conduit.



## 7. Design Variants and Extensions

*Section 6 fixed a baseline. This section explores the design space around it: first the alternative desalination strategies, then four extensions derived from the baseline results, each quantified on the real terrain.*

### 7.1 Strategy matrix at equal service

Strategies are compared at equal service: a specified habitat salinity range and area, and a specified freshwater delivery. They are not compared only at equal intake.

| Code | Strategy | Role in the paper |
|---|---|---|
| (a) | Zoned lake fed with raw seawater | **Baseline** (net energy positive) |
| (b) | Pretreatment with remixing into the inflow | Variant; defensible only if a service requires lower salinity across the whole flow |
| (c) | Two streams: Stream A raw to lake, Stream B desalinated to uses; brine to external ponds | Variant |
| (c′) | As (c), with desalination brine routed into C2/C3 | Removes external ponds; trades marine-cell area for freshwater (Corollary 1.1) |
| (d) | Targeted freshwater to a habitat mosaic (lagoons at 10–20 g/L, marshes) | Module added to (a) or (c′) |
| (u) | Uniform single basin | Reference for the effect of compartmentalization |

**Targeted habitat sizing (strategy d).** A lagoon of area $A_L$ held at salinity $s_L$ by a blend of seawater $Q_s$ and freshwater $Q_f$ at salinity $s_f$ satisfies two balances: $Q_s + Q_f = E(s_L)A_L/10^3 + Q_{out}$ and $Q_s S_{in} + Q_f s_f = Q_{out}s_L$. For $A_L = 20$ km², $s_L = 15$ g/L, $Q_s = 1$ m³/s and $s_f = 0.5$ g/L, this gives $Q_f \approx 2.7$ m³/s and $Q_{out} \approx 2.6$ m³/s (cross-checked independently by branch A1). Target salinities are starting hypotheses to be tested, not prescriptions. Species-richness minima in brackish water (Remane 1934) suggest favouring distinct marine, brackish and freshwater habitats over uniform dilution.



---

### 7.2 Derived extensions

The four extensions below follow from the main architecture and from the terrain results. They are proposed as directions for follow-up work, not as validated components. Each is stated with the physical constraint that bounds it.

**Extension A — Inverted cascade: freshwater habitats upstream of the saline chain.** Progressive partial desalination from pond to pond cannot by itself produce freshwater habitats. Every open pond evaporates and concentrates what remains, staged partial desalination costs no less energy than a single reverse-osmosis pass, and the extracted salt must still leave the water (Proposition 3). The viable form desalinates once, at the inlet, and delivers the permeate to freshwater wetlands placed *upstream* of the saline cascade. Each wetland overflows continuously into a brackish lagoon, which drains to the marine cell and finally to the crystallizer. The result is a full salinity gradient, from freshwater to brackish, marine and hypersaline, in which each habitat flushes the next. By Proposition 1, a wetland fed at salinity $s_f$ holds a steady salinity $s = s_f\,Q/(Q - EA)$. Keeping $s \le 2 s_f$ therefore requires a throughflow at least equal to evaporation ($Q \ge 2EA$). At $E = 1.75$ m/yr and 3 kWh/m³ of permeate, evaporation alone costs about 0.6 MW of continuous power per km² of wetland, and about 1.2 MW/km² with the throughflow. By comparison, the total hydropower of a 50 m³/s module is at most 39 MW (Extension C). Freshwater habitats are therefore bounded to tens of km² per module and supplied by dedicated solar power. They complement the brackish lagoons of strategy (d) rather than replacing the saline cells.

**Extension B — Raised rims and hydrogeological zoning.** The natural cuvettes are shallow (1–3 m mean depth, Section 6.2). Raising their rims with dikes increases depth, and therefore stratification stability (beyond about 4 m), thermal buffering and habitat value. Two constraints apply. On flat terrain a raised rim mainly adds area, and with it evaporation and the inflow required. And dikes around undersaturated cells must be built of clay or rock fill, since halite dissolves in contact with undersaturated water. The terrain results also suggest a zoning principle: **place freshwater cells near aquifers and oases, and saline cells as far from them as possible.** Seepage from a freshwater cell recharges rather than salinizes the aquifer below, so freshwater cells can act as a hydraulic shield around sensitive zones. In this reading the Moghra sub-basin, closest to the coast (about 65 km) and over the Moghra aquifer, is unsuitable as a saline inlet but plausible as the site of a small freshwater wetland (10–20 km²). Filling its full 138 km² with freshwater would cost about 80 MW in evaporation alone, so the remaining freshwater is better delivered to the planned irrigation area.

**Extension C — Head recovery and module lifetime.** The total hydraulic head is fixed by sea level and the level of the final water body. The recoverable power is bounded by $P_{max} = \rho g Q\,(0 - z_{final})\,\eta$: about 39 MW for the Ouest layout at 50 m³/s ($z_3 \approx -91$ m) and about 70 MW at 100 m³/s. Placing turbines at every drop (sea→C1, C1→C2, C2→C3) and grading the inter-cell conveyance recovers this bound without exceeding it. Module lifetime, limited by halite filling (Section 6.5), is not a hard limit. A 50-year review horizon leaves time to adapt the operation. The southern Dead Sea offers an operating precedent: about 20 Mt of salt precipitates each year in Pond 5 (about 80 km²), raising its floor by about 20 cm per year, and an industrial salt-harvesting programme transfers that salt to the northern basin to stabilize the level (ICL). A 50 m³/s module deposits about three times that mass. Mechanical harvesting can therefore extend module life indefinitely, at a cost to be quantified; a brine bleed returned to the sea does the same without handling solid salt (Extension D).

**Extension D — A salt pathway portfolio.** No market absorbs the ≈ 60 Mt/yr of NaCl delivered by a 50 m³/s module; this is about a quarter of world production. The salt therefore needs pathways sized for its *volume* first, with pathways for its *value* as additions. The terrain results (Section 7.3) change which volume pathway comes first.

*Volume pathways* (each can take the full flux, over the horizon stated):

1. **In-situ deposition in the terminal cell.** This is the default behaviour of the crystallizer and needs no handling. At 50 m³/s the Ouest terminal storage absorbs the deposit for more than 300 years (Section 7.3, T4). It is therefore the volume pathway for the first three centuries, and the other pathways are needed only beyond that horizon or at higher inflow.
2. **Harvest and stack in place**, as practised at Dead Sea Pond 5. At a bulk density of 1.3 t/m³ and 15 m stacks, the established flux needs ≈ 3.1 km² of new terrace per year. Near the crystallizer, however, only **25.5 km²** pass the siting filters (outside the cells and the connected 0 m basin, slope below 2 %, more than 10 km from documented wells, no perched hollows). This holds ≈ 8.3 years of output. Stacking is therefore not a volume pathway at Qattara unless the terraces move far from C3 or the salt leaves the depression.
3. **Closed-loop return to the sea.** The full salt input equals **5.94 m³/s** of brine at 320 g/L. The return route follows the transfer path C3–C2–C1 and the coastal axis, **463 km** in total, about twice the length assumed in earlier drafts. With a 3 m pipe laid in the conveyance tunnel, pumping costs **13.8 MW** (35 % of the 39.1 MW head ceiling; Darcy f = 0.012, η = 0.8). A 2.5 m pipe costs 22.5 MW and a 2 m pipe exceeds the ceiling. A surface route over the coastal crest (+222 m) costs 32–40 MW, 83–102 % of the ceiling, and is not viable. The pipe must therefore share the tunnel. Before the diffuser, the brine is diluted with seawater: to 70 g/L, the salinity of ordinary SWRO outfalls, this takes 46.4 m³/s, a low-head flow (≈ 3 MW at 5 m of head). Two supply options exist for the brine. Redissolving harvested halite requires a dedicated water supply, which the closed balances do not include. **Drawing saturated brine directly from C3 (a brine bleed) avoids harvesting altogether** (proposed here, modelled in Section 7.3). A bleed $b = Q S_{in}/S_{sat}$ exports the whole salt input once C3 first saturates. Net halite deposition then falls to zero after a short transient, and the equilibrium area of C3 shrinks by $b/E(S_{sat}) \approx$ 150 km² at unchanged inflow. The module becomes a flow-through lake with an unlimited lifetime, at the price of ≈ 14 MW of pumping and an outfall permit. Constraints common to both options: outfall dilution and diffuser design, and a permit under the Mediterranean regional framework. This pathway is the system's long-run relief valve.
4. **Salt terraces as ground for bifacial photovoltaics** (proposed here). Halite has a high albedo, which raises the rear-side yield of bifacial modules; reported bifacial gains range from about 3 % to nearly 30 % depending on ground reflectance. Because the terraces cannot absorb the salt volume (item 2), they are sized by the photovoltaic need instead. At ≈ 40 MWp/km², the 25.5 km² of admissible terraces carry at most 1.02 GWp. Desalination stream B (≈ 0.7 GWp) needs 17.5 km² on at least two parcels, which is about 5.7 years of salt output at 15 m. A 10 km² freshwater wetland needs 1.2 km². The salt that the lake produces thus becomes the platform for the energy that the freshwater requires, over a few years of harvest rather than as a permanent sink. Corrosion of structures, soiling, settlement and dissolution by runoff are the main unknowns, to be tested at pilot scale.

*Value pathways* (fractional):

5. **Salt-based building** following the local *kershef* tradition. The Shali fortress in Siwa (12th century) was built of salt blocks set in salt-rich mud. It suffered heavy damage from three days of rain in 1926, so the use is restricted to dry, protected elements such as berms, tracks and covered structures.
6. **Chlor-alkali and soda-ash chemistry**, together with the bittern fractions (Mg, K, Br).
7. **Electrochemical carbon removal using brine.** Speculative and energy-intensive.

The recommended baseline is therefore (1) + (4): in-situ deposition in C3 for the first three centuries, and a limited harvest of ≈ 20 km² of terraces as photovoltaic ground. Pathway (3), as a brine bleed, is the long-run relief valve: it is the only pathway shown to remove the lifetime limit without handling solid salt. Pathway (2) at volume scale is not available at Qattara, and (5)–(7) are opportunistic. Because the 50 m³/s module needs no harvest within 300 years, all of these pathways can be tested on the pilot before any is committed at scale.

### 7.3 Quantification of the extensions on real terrain

*Terrain-branch extension runs (T1–T4) and addendum 2 (T5–T8), 28 Nov 2026; closure residuals below 7 × 10⁻¹² and 1.3 × 10⁻¹² respectively.*

| Extension | Result (Ouest layout, 50 m³/s unless stated) |
|---|---|
| B — rims | A mean depth of 4 m needs a raise of +2.90 m on C1 and +1.08 m on C2. Steady salinities are unchanged (40.03 / 67.31 g/L), because the areas are fixed by the vertical-wall assumption and only residence times change. Dike length is 94 km for C1 and 445 km for C2, about **540 km** in total including the shores of internal islands (about 330 km of outer rim only). The module needs at least **Q > 24.35 m³/s**, with or without rims, so that C2 can be sustained ($Q > e_1 + e_2/(1-f_w)$). |
| A — freshwater wetlands | A wetland of 20 km² held at 1 g/L needs $Q_f = 2EA_0 =$ 2.22 m³/s of permeate, or 24.0 MW of continuous power (≈ 1.2 MW/km², as derived above). It slightly lowers downstream salinity (−0.9 g/L in C1, −2.5 g/L in C2). The Moghra relief holds it only as two separate reaches (12 + 8 km²) with two controlled outlets. A single 10 km² wetland fits near the Ouest inlet. The Moghra wetland lies 2–5 km from the published aquifer wells, which is consistent with the freshwater-shield principle but depends on permeability and on the piezometric gradient. The SWRO concentrate that produces this permeate (≈ 2.7 m³/s at ≈ 69 g/L) is outside the model domain and must be routed to C2/C3 (strategy c′). |
| C — head | The model gives $P_{max} =$ 39.1 MW at 50 m³/s and 70.8 MW at 100 m³/s. Recovery with branch flows reaches 36.6 MW and 69.9 MW. Rims redistribute head between steps without changing the total. Only the sea→C1 step (18.6 MW) is available at the tunnel outlet; the remainder requires engineered inter-cell transfers. |
| C — salt harvesting | A sustainable regime requires an average harvest equal to the salt input, i.e. **100 % of $Q S_{in}$ (≈ 60 Mt/yr at 50 m³/s, about three times Dead Sea Pond 5)**, as Proposition 3 predicts. Within a 300-year horizon, however, the Ouest module at 50 m³/s needs **no harvest**: its terminal storage absorbs the deposit. At 100 m³/s, at least 52 Mt/yr (43 % of input) is needed to avoid overflow. At 25 m³/s, at least 24.4 Mt/yr (81 %) is needed to avoid filling the terminal basin. |
| D — concentrate routing (T5) | The SWRO plant feeding a 10 km² wetland draws 2.47 m³/s of seawater and rejects 1.36 m³/s of concentrate at 68.7 g/L. Routing it to C2 or to C3 adds **33.15 km²** to C3 at 100 years. In C2 it raises salinity by only 0.14 g/L, and C1 is unchanged. Halite differs by 0.6 Mt per century between the two destinations. Strategy c′ is therefore confirmed: the concentrate stays inside the module at a modest area cost. |
| D — salt return (T6) | 5.94 m³/s of saturated brine; route 463 km; static lift 91.5 m through the tunnel against 313.7 m over the crest. Pumping: 3 m pipe 13.8 MW, 2.5 m 22.5 MW, 2 m 52.2 MW (tunnel); 32.5–65.9 MW over the surface. Dilution before the diffuser: 46.4 m³/s of seawater to 70 g/L, 133.6 m³/s to 50 g/L. |
| D — terraces (T7) | Established flux 59.9 Mt/yr; 2,498 Mt precipitated in the first century. 15 m stacks need 3.07 km²/yr. Admissible area within 5 km of the C3 shore: **25.50 km² in 107 polygons** (largest 17.15 km² on the west flank), i.e. **8.3 years** of output at 15 m. PV ceiling 1.02 GWp. |
| D — brine bleed (T9, A0) | Bleed from C3 at its own salinity, started at first saturation (year 52.8), on the branch-T Ouest storage curve. Without bleed, the A0 implementation reproduces the branch-T runs to 2 × 10⁻¹⁴ (fixed bed and sediment displacement). **Full bleed, b = 5.94 m³/s:** deposition after year 290 is **0 Mt/yr** (against 59.9 without bleed); halite stays at ≈ 385 Mt, deposited during the transient as C3 shrinks; A3 = **578 km²** at 300 years (727.6 without bleed); total area ≈ 970 km²; level −94.4 m (−91.45 without bleed), so the head ceiling rises slightly; pumping ≈ 14.1 MW. Half bleed (2.97 m³/s): 30 Mt/yr, A3 = 653 km², 4.8 MW. Residuals below 3.3 × 10⁻¹². |

The 50 m³/s module therefore sits in a favourable band. It runs three centuries on stored capacity, which leaves the 50-year review horizon ample room to bring salt harvesting in progressively, and it has enough flow above the 24 m³/s minimum to sustain both saline cells. Addendum 2 adds one correction to the earlier salt baseline: local stacking cannot take the salt volume, so the first-centuries pathway is the crystallizer itself, and the long-run one is a brine bleed returned to the sea through the tunnel.

### 7.4 Transferability to other coastal depressions

The same pipeline (DEM, merge tree, closed balances, shared parameters) was run on two other depressions below sea level near a coast. The aim was to test whether the method, rather than the Qattara layout, transfers. Both sites use the Qattara parameters (evaporation 1.75–1.25 m/yr, inflow at 38 g/L, 12 % trap withdrawal, enrichment factor 1.5). Rain, wadi inflow, groundwater exchange and permits are outside the model.

| Site | Terrain | Natural three-cell cascade | Compliant inflow window | Constraints |
|---|---|---|---|---|
| Sebkha Tah (Morocco) | Minimum −63.4 m (GLO-30) against −88.7 m (Skadi); the extremes diverge, but the fill curves agree (≈ 364 km², 17.7 km³ at 0 m) | **None** among 7–9 significant nodes at two resolutions | Undefined | Lowest sea-to-depression pass +24.4 m, 11.2 km from the Atlantic; Khnifiss National Park at 6.8 km, Ramsar 209 at 20.5 km |
| Chott Melrhir (Algeria) | ≈ 3,765 km² and 24–29 km³ at −20 m; the 0 m component joins Merouane (7,467 km², 140 km³) | 11 of 267 geometric combinations have a zoning window | Best layout (57/40/29): **15.8–28.5 m³/s**; at 25 m³/s, 42.5 / 66.2 / 320 g/L over 559 km² | Gabès corridor 327 km with a crest at **+88.9 m** (no gravity supply); overlaps **Ramsar 1296 and 1054**; 1.7 km from Ourir |

Three findings follow. First, the model transfers: the eight Melrhir runs that reach 300 years match their analytic fixed-bed equilibria, as the Qattara runs do. Whether the brine-trap criterion (Proposition 2) holds there was not tested separately. Second, the *layout* does not transfer by default. Tah has no natural sequence of disjoint sub-basins and would need dikes to create one. At Melrhir, a narrow window exists, but above it the intermediate cell is diluted below R2 (46 g/L at 50 m³/s), not over-concentrated. Third, the binding constraints at both sites lie outside the water–salt model: no gravity conveyance, protected wetlands, and settlements close to the shore. Qattara is therefore an unusually favourable case. It combines a deep depression, a natural cascade, a gravity tunnel route and few settlements. The method is transferable as a screening tool, not as a ready layout. At Melrhir, any module would have to be designed as an enhancement of the existing Ramsar wetland, which is a different design objective.

## 8. Feasibility Envelope and Cost Scoping

*Sections 6–7 produced a set of configurations. We now screen them against the requirements of Section 3 and scope the cost of the compliant design point.*

### 8.1 Feasibility envelope (Ouest layout, fixed bed)

| Q (m³/s) | Feasibility | R1: $s_1$ (g/L) | R2: $s_2$ (g/L) | R3: lifetime without harvest | Harvest needed for 300 yr | Verdict |
|---|---|---|---|---|---|---|
| 10 | infeasible ($Q < 24.35$) | — | — | — | — | ✗ |
| 25 | feasible | 42.3 ✓ | 204 ✗ (hypersaline) | ≈ 90 yr (terminal basin fills) | ≥ 24.4 Mt/yr (81 %) | ✗ (R2) |
| **50** | **feasible** | **40.0 ✓** | **67.3 ✓** | **> 300 yr** | **none** | **✓ design point** |
| 100 | feasible | 39.0 ✓ | 46.7 ✗ (too fresh) | ≈ 91.5 yr (overflow) | ≥ 52 Mt/yr (43 %) | ✗ (R2, R3) |

Other layouts fail one requirement each. Est at 50 m³/s gives no intermediate zone ($s_2 \approx 38.5$ g/L, R2 ✗). Moghra floods an aquifer landmark and published wells with saline water (R4 ✗) and overflows at 100 m³/s. **The Ouest layout at 50 m³/s is the only tested configuration meeting R1–R3 simultaneously.** The envelope is narrow in flow. Below about 25 m³/s the intermediate cell turns hypersaline or dries; above about 100 m³/s it freshens and the terminal cell overflows within a century.

The lifetime results are non-monotonic in flow: too little flow fills the terminal basin with salt, too much makes it overflow. This is a direct consequence of Proposition 3 (deposition equals input) combined with the hypsometry of the terminal sub-basin.

*This subsection scopes the capital cost of the design point. All figures are order-of-magnitude estimates for one 50 m³/s module (Ouest layout) and are to be refined once the dike lengths and wetland sizes (terrain addendum) are available.*

### 8.2 Capital cost envelope

| Item | Basis | Estimate (USD) |
|---|---|---|
| Gravity tunnel, ~80 km, 6–8 m internal diameter | cross-section scaling between 40 M USD/km (≈ 10 m, Barcelona) and 279 M USD/km (11 m, Delta Conveyance) | 1.2–11.8 B |
| Inter-cell transfer, ~160 km (Section 6.7): (i) double-lined channel with leak detection; (ii) 6–7 m closed conduit | (i) lining 18–26 USD/m² (Egypt, Elkamhawy et al. 2021) plus earthworks; (ii) cross-section scaling as for the tunnel | (i) 0.5–1 B; (ii) 2.3–18 B |
| Stream B SWRO, ~1.35 Mm³/day | large-plant capital cost 700–1,400 USD per m³/day | 1–1.5 B |
| Photovoltaics for SWRO (~0.7 GWp) | utility-scale PV | 0.5–1 B |
| Dikes, ~540 km (Ouest C1 + C2, ~1–3 m high, clay/rock fill) | ≈ 1.2 M USD/km, from the USBR Salton Sea habitat-pond unit price (13,473 USD/acre, including 18,800 ft of embankment per 500 acres), uplifted for inflation | 0.6–1.0 B |
| Hydropower (up to ~37 MW recoverable), salt-harvesting fleet (dredgers ~USD 50 M each, Dead Sea Pond 5; deferrable within a 300-year storage horizon at 50 m³/s), studies, pilot | — | 0.5–1.5 B |
| Contingency | 30 % on the low sum, 50 % on the high sum (megaproject norm) | — |
| **Total per module** | | **≈ 6–27 B with variant (i); ≈ 8–52 B with variant (ii)** |
| *Deferrable: brine-return pipe, 3 m, ≈ 463 km (Extension D), not needed within 300 years at 50 m³/s* | *2–6 M USD/km, bracketing the Great Man-Made River phase-one contracts (USD 3.3 B for 1,900 km of 1.6–4 m PCCP, completed 1993) after inflation; corrosion-resistant lining for saturated brine and space in the tunnel are upward risks* | *≈ 1–3 B, outside the total* |

Unit costs are order-of-magnitude anchors taken from the primary sources cited, not engineering estimates. This envelope is not justified by the hydropower or the freshwater service alone; it is reported to bound the design space, not to argue for construction. Hydropower cannot repay it. At 20–40 MW, it recovers a few percent of the cost of capital, which is consistent with the cost objection raised in the 2026 review. A module is justifiable only on its combined value: freshwater (about 490 Mm³/yr, or about 49,000 ha of drip irrigation), managed habitat, bittern minerals, aquifer protection and remediation of petroleum lagoons. Per Section 7.1 and the shared rule, baseline economics excludes NaCl sales.

## 9. Discussion

### 9.1 Main finding and design responses

**Main finding.** The depression can sort its own salt into stable zones, but its natural relief does not supply those zones side by side. The terrain gives the levels (spill points at −43.6, −82.4 and −91 m in the Ouest layout). It does not give the adjacency. The engineering problem therefore moves from "where to place sills" to "how to move water between cells 160 km apart without losing it on the way".

**Two design responses, to be compared:**
1. **Floor conveyance.** A lined channel of about 160 km from the inlet cells to the south-western basin. It doubles as a long linear habitat and recovers about 17 MW of additional head, at the cost of evaporation along the route (about 0.9 m³/s per 100 m of channel width over 160 km; Section 6.7), seepage across sabkha (the binding risk, Section 6.7) and construction. A closed gravity conduit of about 6 m diameter carries the ≈ 42 m³/s transfer on the available gradient (≈ 0.24 m/km; Manning n = 0.012) with no evaporation and negligible seepage.
2. **Diked compartments inside the south-western basin.** The conveyance brings seawater directly to the deep basin (longer tunnel or open-floor channel), and all cells are built there by dikes. This requires dikes of clay or rock fill, not halite, wherever the cell is undersaturated.

**The inter-cell transfer is the open engineering question that can invalidate the design.** Section 6.7 shows that it cannot break the water budget at realistic loss rates: requirement R2 holds up to about 170 mm/day of seepage. It breaks R4 well before that. Even a geomembrane-lined channel (≈ 1–3 mm/day) leaks a volume comparable to the produced-water lagoons already identified as the main pollution source of the Moghra aquifer, and a concrete-lined channel leaks ten times more. The transfer must therefore be designed as a sealed system: a closed conduit, or a double-lined channel with leak detection. Its losses must be measured on the pilot before any module is committed. For the channel variant, the integrity regime of Section 6.7 (double liner with sumps, electrical leak location, bank piezometers, isolable reaches) is part of the design, not an operational afterthought. Until then, every result of Sections 6–8 is conditional on this assumption.

**Scope conditions:**
1. Cells are well mixed. The trap enrichment $k$ is imposed rather than resolved, and the shallow natural cells argue for $k \approx 1$.
2. The salinity–evaporation law $E(S)$ is linear and remains to be calibrated (Eizeldin et al.).
3. Seepage from the cells is not modelled until hydrogeological data exist. Losses on the inter-cell transfer are bounded separately in Section 6.7 and are not fed back into the cell simulations.
4. Halite filling is treated as a loss of volume only, with no spatial redistribution of the deposit.
5. The surface model includes dunes and sabkha artefacts, and EGM2008 approximates local mean sea level.

### 9.2 Validation path and pass/fail criteria

**Validation path.** A 10 m³/h bench comes first. It is followed by an isolated pilot basin disconnected from the depression: about 1 ha for halocline and trap tests, then about 10 km² for cell dynamics. Only then is a module built.

**Pass/fail criteria for the pilot:**
- trap: $k > s_2^0/s_1$ (Proposition 2, confirmed numerically in Section 6.4);
- sill: bottom-intake salt flux at least 30 % above that of a full-depth opening;
- stratification: Richardson-number stability under representative wind;
- transfer: measured unlined seepage on site sabkha; on a lined test reach, sump leakage below the design rate per km, and no conductivity rise in the bank piezometers over the test period.

### 9.3 Interfaces with existing land users: the petroleum sector

*The design rules of Section 4 constrain the lake itself. This subsection addresses the constraint that the 2026 review placed on its surroundings.*

**Baseline condition.** The Western Desert is Egypt's largest crude-producing region, and petroleum operations already exist inside the depression (e.g., the El Faras field, on sabkha terrain). In the Abu Gharadig Basin, south-east of the depression, produced water is discharged to unlined lagoons. These lagoons are the main source of pollution of the Moghra aquifer and promote saltwater intrusion into it (Abd Algalil et al.). Near Qattara, Moghra groundwater exceeds 10,000 ppm and is widely used by the oil industry. Further east it supports irrigation and the national reclamation programme. The relevant baseline is therefore a desert aquifer already under saline stress from current activity, not a pristine one.

**Scale limit.** Regional water injection for petroleum operations is estimated at 0.5–1.4 m³/s, assuming 1–3 m³ injected per m³ of oil; this must be confirmed with operators. That is one to two orders of magnitude below the desalination brine of a 50 m³/s module (~19 m³/s). Petroleum infrastructure cannot absorb the project's brine. Only the final bitterns (~1–2 m³/s per module) are of comparable magnitude.

**Five levers.** Within that limit the project offers the sector services rather than risks:

- **L1 — Remediation.** Produced water is received into lined hypersaline cells, removing a documented salinization source.
- **L2 — Substitution.** Sulfate-depleted seawater (nanofiltration sulfate-removal units, in use offshore since 1987) replaces Moghra withdrawals for waterflooding. The nanofiltration reject feeds the gypsum fraction.
- **L3 — Reduced-salinity injection.** Desalinated water at 2,000–8,000 ppm TDS for sandstone reservoirs, with the Clair Ridge development as commercial precedent. This option is excluded from baseline economics.
- **L4 — Data.** Well logs, cores and formation-water chemistry supply the hydrogeological characterization the aquifer-risk assessment requires.
- **L5 — Deep disposal of final bitterns** into non-productive saline formations, as a last-resort brine pathway. Scaling incompatibility and induced seismicity must be assessed, and the trade-off against bittern mineral value is explicit.

Each lever is a hypothesis requiring operator data. None enters the baseline balance.

---

### 9.4 Benefits and costs by sector

| Sector | Benefits | Costs and risks |
|---|---|---|
| Water | Freshwater supply; freshwater cells as aquifer shield (Ext. B) | Energy-intensive; brine management |
| Energy | 20–40 MW of hydropower; thermal storage in salinity-gradient ponds | Net consumer once desalination runs; PV dependence |
| Biodiversity | Habitat mosaic from fresh to hypersaline; stopover for migratory birds | Loss of existing desert habitat (the depression is a cheetah range); anoxic zones; invasive species and disease vectors |
| Agriculture | Irrigation; seawater halophytes | Soil salinization if drainage fails |
| Minerals | Gypsum, Mg, K, Br | ~60 Mt/yr of unmarketable NaCl to confine or harvest |
| Petroleum | Remediation of produced-water lagoons; data partnership (Section 9.3) | Footprint conflicts with concessions |
| Society | Construction and operation jobs; tourism | Consent of the Qara and Siwa communities and of Bedouin land users |

### 9.5 Governance constraints

1. **National decision.** The May 2026 rejection is recent. The credible route is an isolated pilot, disconnected from the depression, that demonstrates aquifer protection before any connection.
2. **Transboundary aquifer.** The Nubian Sandstone Aquifer System is shared by Chad, Egypt, Libya and Sudan. These states signed a Strategic Action Programme in 2013, and a joint authority has existed since 1992. Seepage or injection affecting the aquifer is therefore a matter for that framework, not for Egypt alone. The Libyan Jaghbub depression lies about 20 km west of Siwa.
3. **Legacy ordnance.** The Western Desert holds an estimated 17 million mines and unexploded ordnance from the Second World War. Most of them are concentrated between the Qattara Depression and El Alamein, precisely along the candidate conveyance route. Clearance is both a cost item and a question of international cooperation.
4. **Petroleum concessions.** Concession holders (EGPC and international partners) hold contractual rights over parts of the footprint. Any agreement involves several parties.
5. **Financing and control.** The source of capital determines conditions and control. The Red Sea–Dead Sea conveyance shows that a financed, studied scheme can still be abandoned for political reasons.
6. **Transferability to other coastal depressions (Sebkha Tah, Chott Melrhir).** It should take the form of independent national modules sharing methods, standards and pilot data, not physical interconnection. Section 7.4 shows that neither site offers a ready layout: Tah lacks a natural cascade, and Melrhir overlaps Ramsar sites 1296 and 1054 and needs a pumped crossing of a +89 m crest. Any intervention at Melrhir must enhance, not replace, the existing wetland.

## 10. Conclusion

We set out to design a seawater-fed lake for an endorheic desert depression that does not end in a saturated salt pan. The design answer is a cascade of cells in which evaporation, gravity and density do the separation, and engineering supplies only the geometry. Three proven rules govern it: flushing holds a near-marine inlet zone; a bottom brine trap helps only when the water it withdraws is saltier than the cell downstream; and long-term salt deposition always equals salt input. The last rule turns the solid-salt volume into a primary sizing constraint and shows that pretreatment followed by remixing never reduces long-run deposition.

Modelled on the real terrain of the Qattara Depression with closed balances, the design has a single compliant point among those tested: the Ouest layout at 50 m³/s. It provides a 40 g/L marine zone, a 67 g/L intermediate zone and a 728 km² crystallizer over 1,119 km², with three centuries of terminal storage and up to 39 MW of recoverable head. The terrain also changed the design problem. Natural sub-basins fix cell levels but lie 160–190 km apart, so the inter-cell transfer becomes the main open engineering question. Freshwater habitats, raised rims and a portfolio of salt pathways extend the concept. Each is quantified and bounded, none is required for the baseline. For salt, the crystallizer itself is the volume pathway for three centuries; local terraces serve as photovoltaic ground rather than as a salt sink; and a brine return through the tunnel (≈ 14 MW) is the long-run relief valve.

The next step is not a lake but a pilot: an isolated basin, disconnected from the depression, that measures trap enrichment, halocline stability under wind and seepage. Applied to two other coastal depressions, the same pipeline shows that the design rules transfer but the layout does not. Sebkha Tah has no natural cascade, and Chott Melrhir is compliant only in a narrow inflow window and conflicts with protected wetlands. The method is best read as a screening tool for such sites.

## Appendix A — Reproducibility

| Artefact | Content |
|---|---|
| `a0_bilan_ferme.py`, `a0_bilan_ferme_resultats.json` | A0 closed water–salt model (prismatic reference), recalibration of earlier energy figures |
| `a0_transit_losses.py` | Order-of-magnitude inter-cell transfer losses (Section 6.7) |
| `qattara_hypsometry` (branch T) | DEM pipeline (Copernicus GLO-30), hypsometry, priority-flood merge tree, cell model on real terrain, 72 scenarios, tests |
| `qattara_hypsometry` extensions (branch T) | Rims (T1), freshwater wetlands (T2), head recovery (T3), salt harvesting (T4) |
| `qattara_hypsometry` addendum 2 (branch T) | Concentrate routing (T5), salt-return profile and pumping (T6), terrace siting and PV ceiling (T7), transferability to Tah and Melrhir (T8); `src.salt_pathways`, `src.transfer_sites`, georeferenced profiles and polygons (GeoPackage) |
| `a0_brine_bleed.py`, `a0_brine_bleed_results.json` | Terminal-cell brine bleed on the branch-T Ouest storage curve, with non-regression against the branch-T runs (Extension D, T9) |
| `a0_conduit_sensitivity.py` | Closed-conduit diameter sensitivity: capacity, head loss, residual head, cost (Section 6.7) |
| Briefs | Task briefs for the terrain and extension runs, available on request |

Terrain data: produced using Copernicus WorldDEM-30 © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA. Infrastructure: © OpenStreetMap contributors, ODbL.

## Code and Data Availability

All scripts, inputs, outputs and tests listed in Appendix A are released with this preprint in the project repository and its archived release. The terrain pipeline regenerates every terrain-derived figure from public data; the A0 models run with the Python standard library.

## Author Contributions and Analysis Branches

R. Bélisle conceived the project, set the design objectives, proposed the main design ideas (passive self-sorting between cells, freshwater habitats, raised rims, the salt pathways and the transferability test), coordinated the work and is responsible for the content.

*Analysis branches and transparency.* The analysis was run as a set of independent computational branches, labelled A0, A1, A2, DA, RC and T, plus two further reviewers. Each branch received the same objectives and parameters and worked without sight of the others' intermediate conclusions; their results were then compared and reconciled in written review rounds, and disagreements were resolved by recomputation. A0 wrote the closed water–salt models, the transfer, conduit and brine-bleed analyses and the manuscript text; T implemented the terrain pipeline and the extension runs; the others reviewed drafts and recomputed key quantities. All branches are generative AI systems. Their identity is deliberately not reported, so that the results can be judged on their reproducibility alone and not on the reputation of any tool. The branch labels are reported to show that several independent analyses were compared. Every reported number is produced by code released with the paper, and the core water–salt results were cross-checked between two independent implementations (A0 and T). No AI system is listed as an author.

## References

- `Ball1933Qattara` — Ball, J. (1933). The Qattara Depression of the Libyan Desert and the possibility of its utilisation for power-production. *Geographical Journal*, 82(4), 289–314.
- `ElShafei2017Qattara` — El Shafei, A. (2017). *Study of Qattara depression and its hydropower potential*. MSc thesis, American University in Cairo.
- `Hereher2015Qattara` — Hereher, M. E. (2015). Capacity assessment of the Qattara Depression as a sink for global sea-level rise. *Geocarto International*.
- `Eizeldin2022SaltyLagoons` — Eizeldin, M., Abdel Azeem, H. S., El-Didy, S. M. (2022). Hydrological and hydrogeological evaluation of proposed massive salty lagoons in Western Desert in Egypt. Authorea preprint, doi:10.22541/au.167095339.93756860/v1. See also Abdel Azeem, H. S. (2017), *Hydrological and Hydrogeological Evaluation of Massive Salty Lagoons (Case Study: Qattara Depression)*, MSc thesis, Cairo University.
- `Murray1979Qattara` — Murray, J. J. (1979). Hydroelectric power generation and mineral recovery in the Qattara Depression of Egypt. *Energy* 4(3), 463–468. doi:10.1016/0360-5442(79)90073-2.
- `Bassler_Qattara` — Bassler, F. Qattara feasibility studies (1964–1975; first study 1973 for the German Federal Ministry of Economics; Joint Venture Qattara study from 1975). Unpublished reports; context in UNIDO (Atallah 1980) and the Qattara, Hydro-Electric and Renewable Energy Resources Projects Authority (established 1976).
- `EgyptCabinet2026Qattara` — Egypt Cabinet Media Center (12 May 2026), as reported by Ahram Online, Egypt Today, Business Today Egypt.
- `UNIDO_HydroEgypt` — UNIDO. Hydro-electric energy in Egypt (Qattara −60 m table).
- `RSDSC_ESIA` — Royal HaskoningDHV / World Bank. Red Sea–Dead Sea Water Conveyance Study, ESIA Phase I.
- `USGS2009SaltonSHP` — USGS (2009). Salton Sea Ecosystem Monitoring Project. OFR 2009-1276. doi:10.3133/ofr20091276.
- `SSMP_SCH` — Salton Sea Management Program, Species Conservation Habitat project.
- `Armi1986Exchange` — Armi, L. & Farmer, D. M. (1986). Maximal two-layer exchange through a contraction with barotropic net flow. *J. Fluid Mech.* 164, 27–51. doi:10.1017/S0022112086002458.
- `Farmer1986Sill` — Farmer, D. M. & Armi, L. (1986). Maximal two-layer exchange over a sill and through the combination of a sill and contraction with barotropic flow. *J. Fluid Mech.* 164.
- `Cuthbertson2017Sill` — Cuthbertson et al. (2017). Blockage of saline intrusions in restricted, two-layer exchange flows across a submerged sill obstruction. *Environ. Fluid Mech.* doi:10.1007/s10652-017-9523-2.
- `Remane1934Brackish` — Remane, A. (1934). Die Brackwasserfauna. *Verh. Dtsch. Zool. Ges.* 1934, 34–74. (Species minimum at 5–8 ‰.)
- `AbdAlgalil_Moghra` — Abd Algalil, Elsheikh & Fattah. Environmental impacts of water disposal associated with crude oil production on El-Moghra aquifer, Abu El-Gharadig Basin. *IJESR*.
- `ClairRidge_LoSal` — Robbana, E., et al. (2012). Low salinity enhanced oil recovery — laboratory to day one field implementation — LoSal EOR into the Clair Ridge project. SPE-161750-MS, Abu Dhabi International Petroleum Conference and Exhibition. Summary in *J. Pet. Technol.*: UK field benefits from reduced-salinity enhanced-oil-recovery implementation.
- `DuPont_SRU` — Sulfate-removal nanofiltration for injection water (since 1987).
- `CopernicusDEM_GLO30` — Copernicus DEM GLO-30 (ESA/Airbus), attribution per licence.
- `ICL_SaltHarvest_Pond5` — ICL Dead Sea. Salt harvesting project, Pond 5 (~20 Mt/yr, ~80 km², ~20 cm/yr floor rise). ICL sustainability reports 2018–2022.
- `DeltaConveyance2024Cost` — California Delta Conveyance Project, cost-benefit update (USD 20.1 B; 72 km, 11 m). 
- `Caldera2017SWROLearning` — Caldera, U. & Breyer, C. (2017). Learning curve for seawater reverse osmosis desalination plants: capital cost trend of the past, present, and future. *Water Resources Research*.
- `Kim2019SWROEnergy` — Kim, J., Park, K., Yang, D. R., Hong, S. (2019). A comprehensive review of energy consumption of seawater reverse osmosis desalination plants. *Applied Energy* 254, 113652.
- `IAEA2013NSAS_SAP` — Chad, Egypt, Libya, Sudan: Strategic Action Programme for the Nubian Sandstone Aquifer System (2013); Joint Authority constitution (1992).
- `MineActionReview_Egypt` — Mine Action Review, *Clearing the Mines* (Egypt), 2018–2025.
- `Ramsar1296_ChottMelghir` — Ramsar Site 1296, Chott Melghir.
- `Rovero2009SiwaSalt` — Rovero, L., Tonietti, U., Fratini, F., Rescic, S. (2009). The salt architecture in Siwa oasis – Egypt (XII–XX centuries). *Construction and Building Materials* 23(7), 2492–2503. doi:10.1016/j.conbuildmat.2009.02.003.
- `Sun2018Bifacial` — Sun, X., Khan, M. R., Deline, C., Alam, M. A. (2018). Optimization and performance of bifacial solar modules: a global perspective. *Applied Energy* 212, 1601–1610 (arXiv:1709.10026).
- `NASA_KaraBogazGol` — NASA Earth Observatory, Overview of the Zaliv Kara-Bogaz-Gol (dam completed 1980, destroyed 1992).
- `USBR1997CanalLining` — Swihart, J. & Haynes, J. (1997). Deschutes canal-lining demonstration project, year 5 durability report. U.S. Bureau of Reclamation R-97-01 (concrete linings ≈ 90 %, geomembranes ≈ 99 % seepage reduction).
- `White2015GSLCauseway` — White, J. S., Null, S. E., Tarboton, D. G. (2015). How do changes to the railroad causeway in Utah's Great Salt Lake affect water and salt flow? *PLOS ONE* 10(12), e0144111. doi:10.1371/journal.pone.0144111.
- `WorldBank2005Kokaral` — World Bank (2005). Saving a corner of the Aral Sea (Syr Darya Control and Northern Aral Sea project; Kok-Aral dam completed August 2005).
- `Lu2001SolarPond` — Lu, H., Walton, J. C., Swift, A. H. P. (2001). Desalination coupled with salinity-gradient solar ponds. *Desalination* 136(1–3), 13–23. See also Reid et al. (1992), *El Paso Solar Pond Test Project*, USBR (pond at 72 °C in summer 1985).
- `Elkamhawy2021CanalLining` — Elkamhawy, E., Zelenakova, M., Abd-Elaty, I. (2021). Numerical canal seepage loss evaluation for different lining and crack techniques in arid and semi-arid regions: a case study of the River Nile, Egypt. *Water* 13, 3135. doi:10.3390/w13213135.
- `USBR_SaltonEmbankment` — U.S. Bureau of Reclamation. *Restoration of the Salton Sea*, Vol. 2: Embankment Designs and Optimization Study, Appendix 2F, Construction Cost Estimates and Unit Price Derivations.
- `ENR_GMR_PhaseI` — Engineering News-Record. Take a tour of the world's megaprojects: Great Man-Made River project (phase one, USD 3.3 B for 1,900 km of 1.6–4 m prestressed concrete pipe, completed 1993).
- `TransitCosts_Tunnels` — International compilation of tunnel cost per km (2010 USD), e.g. Barcelona Sants–La Sagrera, 40 M USD/km; the California Delta Conveyance Project for the high anchor.
- `Doornbusch2021MultistageED` — Doornbusch, G. J., et al. (2021). Multistage electrodialysis for desalination of natural seawater. *Desalination* 505, 114973. doi:10.1016/j.desal.2021.114973. (Natural seawater at ≈ 27 g/L desalinated continuously to 1.9 g/L at ≈ 3 kWh/m³ over 18 days.)
- `DarilekParra_ELL` — Darilek, G. T. & Parra, J. O. The electrical leak location method for geomembrane liners. U.S. EPA. See also ASTM D7703 (water lance), D7953 (arc testing), D7240 (spark testing).
- `Nakada_CanalLining` — Ahmed, H., Gaber, M., Mohamed, H., El Sadek, W. (2025). Quantifying seepage and evaporation loss reductions through canal lining: a field study from Nakada, Egypt. *JES: Journal of Engineering Sciences* (Assiut University) 53(5), 199–214. doi:10.21608/jesaun.2025.378449.1489. (81 % seepage reduction, lined against unlined sections.)
- `ElMinia_CanalLining` — Canal-lining field study, Al-Khofoog canal (El-Minia, Western Desert margin), *J. Eng. Sci.* (Egypt), citing Shivakumar for the seepage of a lining with 1 % crack area.
- `Ramsar1054_ChottMerouane` — Ramsar Site 1054, Chott Merouane et Oued Khrouf. https://rsis.ramsar.org/ris/1054
- `Ramsar209_Khnifiss` — Ramsar Site 209, Baie de Khnifiss (Morocco). https://rsis.ramsar.org/ris/209
- `TerrainTiles_Skadi` — Mapzen/AWS Terrain Tiles (Skadi), Registry of Open Data on AWS. https://registry.opendata.aws/terrain-tiles/
- `GeoNames` — GeoNames geographical database, CC BY 4.0. https://www.geonames.org/
- `WDPA` — UNEP-WCMC & IUCN. World Database on Protected Areas (WDPA), Protected Planet.
- `MEM_GuideGeolMaroc_v6` — Ministère de l'Énergie, des Mines et de l'Environnement (Maroc). Nouveaux guides géologiques et miniers du Maroc, vol. 6 (Tarfaya–Laâyoune).
