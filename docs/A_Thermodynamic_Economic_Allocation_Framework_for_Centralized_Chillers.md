# A Thermodynamic-Economic Allocation Framework for Centralized Chiller Plant Operations in Multi-Tenant Commercial Buildings: Mitigating the Denominator Fallacy

**Author:** Wael Abdelgilil (Facilities & Energy Systems Engineering)  
**DOI:** https://doi.org/10.5281/zenodo.24887785 (Version v1.0.0: `10.5281/zenodo.24887786`)  
**Repository:** https://github.com/wabdelgilil/open-thermal-tariff  
**Interactive Calculator:** https://wabdelgilil.github.io/open-thermal-tariff/  
**Classification:** Building Energy Economics | District Energy | HVAC Systems  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)  

---

## Abstract

Centralized chilled water plants serving multi-tenant commercial and mixed-use properties represent an optimal thermodynamic approach to urban cooling. However, commercial tenant cost-allocation models frequently fail to reflect the real thermodynamic and economic behavior of these systems, creating structural financial deficits for facility operators and contentious disputes with commercial tenants.

This paper investigates the primary analytical defect pervasive in commercial cooling cost models—termed herein the **"Denominator Fallacy"**—wherein fixed capital recovery charges and plant overhead costs are divided by theoretical full-load nameplate capacity operating continuously (8,760 hours/year at 100% load), rather than actual delivered annual thermal energy governed by realistic Annual Load Factors (typically 20% to 32% in warm and subtropical climates). Furthermore, conventional consultant models systematically omit auxiliary balance-of-plant electrical consumption (primary and secondary distribution pumping, cooling tower fans, condenser water loops, and chemical water treatment), which routinely constitute an additional 18% to 28% above chiller compressor power.

To resolve these defects, we develop an integrated, open-access **Thermodynamic-Economic Allocation Framework**. The framework couples:
1. **A Discrete Engineering Annual Load Factor (ALF) Formulation:** Establishing a month-by-month calendar and load-ratio methodology reflecting realistic commercial occupancy schedules;
2. **Dynamic Part-Load and Ambient-Degraded Efficiency Modeling:** Accounting for seasonal and high-ambient compressor specific power ($kW_{\text{e}}/\text{TR}$) coupled with a balance-of-plant auxiliary power multiplier ($\psi_{\text{plant}}$);
3. **Decoupled Two-Part Tariff Architecture:** Separating multi-lifespan Capital Recovery Factor ($\text{CRF}$) amortizations and fixed operational expenses from volumetric energy consumption charges;
4. **Dynamic Electricity Tariff Indexation & Escalation Formulation:** Formulating an exact, closed-form thermodynamic pass-through sensitivity coefficient ($\xi_{\text{elec}}$) that automatically adjusts cooling tariffs with fluctuating utility power rates, guaranteeing zero cash deficit without contract renegotiation.

The model is demonstrated on a synthetic benchmark 1,000-ton refrigeration (TR) multi-tenant commercial plant. Numerical simulation demonstrates that conventional consultant models underprice thermal energy by **60.8%** ($0.0318 vs. $0.0813 per $\text{kWh}_{\text{th}}$), recovering only **39.16%** of total costs and generating an immediate out-of-pocket cash deficit of **-$81,205/year** on direct utilities and maintenance alone. The proposed framework reconciles thermodynamic realities with equitable, transparent, and fully auditable tenant billing.

**Keywords:** District Cooling, Sub-metering, Chiller Plant Economics, Tenant Cost Allocation, Denominator Fallacy, Annual Load Factor (ALF), Auxiliary Power Multiplier, Electricity Tariff Indexation, Building Energy Modeling.

---

## 1. Introduction

Centralized chilled water systems and localized district cooling plants provide superior operational efficiency, equipment redundancy, and load-diversity benefits compared to decentralized direct expansion (DX) or packaged rooftop units. In multi-tenant office complexes, high-rise commercial towers, and mixed-use retail centers, centralizing the cooling infrastructure reduces tenant space requirements, lowers aggregate acoustic emissions, and optimizes maintenance protocols.

Despite these physical and thermodynamic advantages, the economic mechanism for allocating central cooling costs across autonomous tenants remains one of the most contentious friction points in commercial real estate asset management. In contrast to municipal electricity and water utilities—where consumption is metered directly at the utility boundary under regulated public tariffs—chilled water represents a secondary, landlord-produced utility. The landlord purchases primary electrical energy, municipal water, water treatment chemicals, and capital equipment, converting electrical energy into thermal energy ($\text{kWh}_{\text{th}}$ or Ton-Hours) delivered via a hydronic piping network to tenant-controlled air handling units (AHUs) and fan coil units (FCUs).

```mermaid
flowchart LR
    A["Primary Utility<br/>(Electricity Grid & Water)"] --> B["Central Chiller Plant<br/>(Chillers, Pumps, Towers)"]
    B --> C["Hydronic Distribution Network<br/>(Piping & Thermal Losses)"]
    C --> D["Tenant Sub-Meters<br/>(BTU / Energy Meters)"]
    D --> E["Tenant Occupied Zones<br/>(Cooling Load Demand)"]
```

When landlords and tenants negotiate cooling tariffs, commercial valuation models prepared by external engineering consultants frequently exhibit severe mathematical and thermodynamic distortions. These distortions almost universally understate the true cost of delivered chilled water, leading to scenarios where:
* The landlord incurs an unavoidable out-of-pocket operational cash deficit solely to settle primary electricity bills and routine maintenance contracts;
* Capital replacement reserves are completely depleted, deferring necessary plant overhauls and accelerating equipment degradation;
* Contractual impasses arise whenever utility electricity rates increase, due to the lack of an objective, verified indexation mechanism.

This paper establishes a rigorous, unified, and transparent mathematical framework that bridges thermodynamic principles with enterprise cost accounting, providing an open-access standard for engineers, property managers, and valuation analysts.

---

## 2. Deconstructing the "Denominator Fallacy" and Engineering Load Profiling

Empirical audits of commercial building chilled water tariffs reveal two catastrophic analytical flaws in conventional utility billing models.

### 2.1. The Denominator Fallacy (Nameplate vs. Delivered Energy)

The most destructive error in cooling cost modeling occurs in the mathematical derivation of unit capacity charges. Analysts frequently compute the unit cost of cooling by dividing total annual plant expenses (capital amortization plus annual operating expenses) by the theoretical maximum annual energy output of the installed chillers:

$$\text{Theoretical Annual Output}_{\text{flawed}} = \text{Cap}_{\text{nominal}} \times 8,760 \text{ hours/year} \times 3.5168528 \frac{\text{kWh}_{\text{th}}}{\text{TR-h}} \tag{1}$$

Where $\text{Cap}_{\text{nominal}}$ is the aggregate rated duty capacity of the chiller plant in Tons of Refrigeration (TR), and $3.5168528$ is the exact physical conversion factor from Ton-Hours to kilowatt-hours thermal ($\text{kWh}_{\text{th}}$).

This calculation presumes that every installed chiller operates at 100% capacity, 24 hours per day, 365 days per year (an Annual Load Factor of 100%). In real-world commercial buildings, actual cooling demand is bounded by:
1. **Diurnal and Operational Schedules:** Commercial offices operate primarily during occupied business hours (typically 3,000 to 4,800 operating hours annually); night and weekend loads drop to minimal baseload levels (server rooms, security, core ventilation).
2. **Seasonal Climate Variations:** Ambient dry-bulb and wet-bulb temperatures fluctuate significantly between summer peak months and winter baseload periods.
3. **Design Safety Margin & Diversity:** Central plants are sized for coincident peak summer design loads plus safety margin (e.g., 1,000 TR nominal duty capacity serving an 850 TR peak coincident building load, with optional $N+1$ standby capacity held in reserve).

Consequently, the realistic **Annual Load Factor (ALF)** of commercial facilities in warm, subtropical, and arid climates rarely exceeds 20% to 32%:

$$\text{ALF} = \frac{\int_{0}^{8760} Q_{\text{cooling}}(t) \, dt}{\text{Cap}_{\text{nominal}} \times 8,760} \in [0.20, \, 0.32] \tag{2}$$

When Equation (1) is used as the denominator to establish a unit tariff per $\text{kWh}_{\text{th}}$, the denominator is artificially inflated by a factor of $3.1\times$ to $5.0\times$. Consequently, the resulting fixed-cost-per-unit is deflated to a fraction of its true value. When tenants consume their actual annual volume, collected revenue recovers only 20% to 32% of the plant's fixed overhead, leaving an unbridgeable 68% to 80% capital deficit.

```mermaid
xychart-beta
    title "Theoretical Nameplate vs. Realistic Annual Delivered Thermal Energy (MWh_th)"
    x-axis ["Theoretical 100% ALF", "Benchmark Plant (25% ALF)", "Moderate Climate (20% ALF)"]
    y-axis "Annual Output (MWh_th)" 0 --> 35000
    bar [30808, 7702, 6162]
```

### 2.2. Engineering Calculation of the Annual Load Factor (ALF)

To eliminate arbitrary approximations, the framework formulates ALF using a discrete 12-month calendar and load-ratio engineering schedule:

$$E_{\text{th}, m} = \text{Cap}_{\text{peak}} \times \bar{L}_m \times \bar{H}_m \times D_m \times 3.5168528 \tag{3}$$

Where:
* $\text{Cap}_{\text{peak}}$: Peak coincident building design cooling load (TR).
* $\bar{L}_m$: Monthly average load ratio during active operating hours (fraction of peak design load), derived from local weather dry-bulb/wet-bulb degree-hour bins.
* $\bar{H}_m$: Average active daily operating hours per day in month $m$.
* $D_m$: Number of calendar days in month $m$.

The annual delivered thermal energy, $E_{\text{th, delivered}}$, is the exact sum of the 12 monthly periods:

$$E_{\text{th, delivered}} = \sum_{m=1}^{12} E_{\text{th}, m} \tag{4}$$

The verified engineering Annual Load Factor ($\text{ALF}$) is then rigorously defined as:

$$\text{ALF} = \frac{E_{\text{th, delivered}}}{\text{Cap}_{\text{nominal}} \times 8,760 \times 3.5168528} \tag{5}$$

Table 1 illustrates the synthetic benchmark 1,000-TR commercial facility ($\text{Cap}_{\text{peak}} = 850\ \text{TR}$) across all 12 calendar months, matching the companion Excel model (`04_Load_Profile_ALF`) and Python reference engine to exact precision.

**Table 1: 12-Month Engineering Load Profile and Discrete ALF Derivation (Synthetic 1,000 TR Plant, 850 TR Peak Load)**

| Month | Days ($D_m$) | Daily Run Hours ($\bar{H}_m$) | Avg Load Ratio ($\bar{L}_m$) | Monthly Ton-Hours ($\text{TR-h}$) | Delivered Thermal Energy ($E_{\text{th}, m}\ \text{kWh}_{\text{th}}$) | Share of Annual Energy (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **January** | 31 | 10.0 | 23.53% | 62,000 | 218,044.87 | 2.83% |
| **February** | 28 | 10.5 | 27.21% | 68,000 | 239,145.99 | 3.11% |
| **March** | 31 | 12.0 | 39.53% | 125,000 | 439,606.60 | 5.71% |
| **April** | 30 | 13.0 | 51.89% | 172,000 | 604,898.68 | 7.85% |
| **May** | 31 | 14.0 | 64.52% | 238,000 | 837,010.97 | 10.87% |
| **June** | 30 | 15.0 | 68.50% | 262,000 | 921,415.43 | 11.96% |
| **July** | 31 | 16.0 | 81.59% | 344,000 | 1,209,797.36 | 15.71% |
| **August** | 31 | 16.0 | 82.54% | 348,000 | 1,223,864.77 | 15.89% |
| **September** | 30 | 14.5 | 67.07% | 248,000 | 872,179.49 | 11.32% |
| **October** | 31 | 13.0 | 47.29% | 162,000 | 569,730.15 | 7.40% |
| **November** | 30 | 11.5 | 32.40% | 95,000 | 334,101.02 | 4.34% |
| **December** | 31 | 10.0 | 25.04% | 65,991 | 232,080.63 | 3.01% |
| **Annual Total** | **365** | — | — | **2,189,991** | **7,701,875.98** | **100.00%** |

$$\text{Resulting Plant ALF} = \frac{7,701,875.98\ \text{kWh}_{\text{th}}}{1,000\ \text{TR} \times 8,760\ \text{h} \times 3.5168528} = \mathbf{25.00\%}$$

This proves empirically why evaluating capital charges against $30,807,630.53\ \text{kWh}_{\text{th}}$ (100% ALF) rather than the actual delivered $7,701,875.98\ \text{kWh}_{\text{th}}$ (25.00% ALF) inflates the denominator by exactly **$4.00\times$** and creates an irrecoverable 75% capital-recovery deficit.

---

## 3. Thermodynamic Efficiency and Real Operational Performance

### 3.1. Primary Conversion Principles

Refrigeration capacity is converted between imperial and metric units through fundamental thermodynamic equivalence:

$$1 \text{ Ton of Refrigeration (TR)} = 12,000 \frac{\text{Btu}}{\text{hr}} = 3.5168528 \text{ kW}_{\text{th}} \tag{6}$$

The instantaneous Coefficient of Performance ($\text{COP}$) relates thermal energy extracted ($Q_{\text{evap}}$) to electrical work input ($W_{\text{comp}}$):

$$\text{COP}(t) = \frac{Q_{\text{evap}}(t)}{W_{\text{comp}}(t)} = \frac{3.5168528}{\text{Specific Power } [\text{kW}_{\text{e}}/\text{TR}](t)} \tag{7}$$

### 3.2. Ambient Temperature Degradation and Part-Load Realities

In commercial equipment submittals, chillers are typically advertised by standardized AHRI 550/590 full-load or Integrated Part Load Value (IPLV) ratings (e.g., $0.58\text{–}0.62\ \text{kW}_{\text{e}}/\text{TR}$ full-load for water-cooled centrifugal chillers at $29.4^\circ\text{C}$ entering condenser water, or $0.95\text{–}1.15\ \text{kW}_{\text{e}}/\text{TR}$ for air-cooled chillers at $35.0^\circ\text{C}$ dry-bulb).

However, real-world field performance degrades substantially relative to idealized laboratory conditions:
1. **Carnot Lift Degradation:** During peak summer afternoons in hot and arid climates, outdoor dry-bulb temperatures reach $42^\circ\text{C}$ to $48^\circ\text{C}$ and wet-bulb temperatures surge. The condensing temperature must rise to maintain heat rejection, increasing compressor pressure lift ($\Delta P$) and thermodynamic irreversibility. Under extreme ambient conditions, field specific power increases to $0.90\text{–}1.10\ \text{kW}_{\text{e}}/\text{TR}$ for water-cooled plants and **$1.33\text{–}1.55\ \text{kW}_{\text{e}}/\text{TR}$** (COP $2.27\text{–}2.64$) for air-cooled chillers.
2. **Part-Load Ratio (PLR) and Low-Load Penalties:** While variable speed drive (VSD) chillers optimize efficiency at intermediate loads (50% to 75% PLR), fixed-speed machines, fouling factors, and low-load operations (<30% PLR) incur mechanical friction, surge-avoidance, and throttling losses.

The instantaneous compressor specific power consumption, $k_{\text{chiller}}(t)$ in $\text{kW}_{\text{e}}/\text{TR}$, is formulated as a bi-quadratic polynomial function of Part Load Ratio ($\text{PLR}$) and ambient/condenser temperature ($T_{\text{amb}}$):

$$k_{\text{chiller}}(t) = a_0 + a_1 (\text{PLR}) + a_2 (\text{PLR})^2 + a_3 (T_{\text{amb}}) + a_4 (T_{\text{amb}})^2 + a_5 (\text{PLR})(T_{\text{amb}}) \tag{8}$$

Where regression coefficients $a_0 \dots a_5$ are derived from certified manufacturer performance curves.

To establish an accurate annual financial baseline, the framework computes the **Energy-Weighted Annual Seasonal Compressor Efficiency** ($\bar{k}_{\text{chiller}}$):

$$\bar{k}_{\text{chiller}} = \frac{\sum_{m=1}^{12} \left( E_{\text{th}, m} \times k_{\text{chiller}, m} \right)}{\sum_{m=1}^{12} E_{\text{th}, m}} = 3.5168528 \times \frac{\sum_{m=1}^{12} E_{\text{comp}, e, m}}{E_{\text{th, delivered}}} \quad \left[\frac{\text{kW}_{\text{e}}}{\text{TR}}\right] \tag{9}$$

For the synthetic benchmark water-cooled plant operating in a warm climate, integrating field part-load and summer ambient degradation across all 12 months yields a representative seasonal compressor specific power of **$\bar{k}_{\text{chiller}} = 0.720\ \text{kW}_{\text{e}}/\text{TR}$** (effective seasonal compressor $\text{COP} = 4.88$).

### 3.3. The Auxiliary Power Multiplier ($\psi_{\text{plant}}$)

Modeling plant electrical consumption solely from compressor power constitutes the second fatal analytical defect. Auxiliary balance-of-plant equipment consumes substantial electricity:
* **Primary and Secondary Chilled Water Pumps ($\alpha_{\text{pumps}}$):** Maintain hydronic circulation through evaporator barrels and building distribution risers (~10% to 16% of compressor energy);
* **Condenser Water Pumps and Cooling Tower Fans ($\beta_{\text{towers}}$):** Drive heat rejection through the condenser water loop (~8% to 14% of compressor energy for water-cooled plants; $0$ for air-cooled plants);
* **Parasitic Plant Systems ($\gamma_{\text{aux}}$):** Chemical dosing pumps, motorized control valves, PLC/BMS panels, and plant room lighting (~2% to 4%).

We define the **Auxiliary Power Multiplier**, $\psi_{\text{plant}}$, as:

$$\psi_{\text{plant}} = 1 + \alpha_{\text{pumps}} + \beta_{\text{towers}} + \gamma_{\text{aux}} \tag{10}$$

Typical verified engineering ranges are $\psi_{\text{plant}} \in [1.20, \, 1.30]$ (nominal $1.25$) for water-cooled central plants and $\psi_{\text{plant}} \in [1.12, \, 1.18]$ (nominal $1.15$) for air-cooled central plants with distribution pumping.

The **Total Plant Specific Power Consumption** ($K_{\text{plant, seasonal}}$) is therefore:

$$K_{\text{plant, seasonal}} = \bar{k}_{\text{chiller}} \times \bar{\psi}_{\text{plant}} = 0.720 \times 1.250 = \mathbf{0.900\ \frac{\text{kW}_{\text{e}}}{\text{TR}}} \tag{11}$$

$$\text{Equivalent Plant System COP} = \frac{3.5168528}{K_{\text{plant, seasonal}}} = \frac{3.5168528}{0.900} = \mathbf{3.91}$$

---

## 4. Economic Cost Formulation and Rate Architecture

```mermaid
flowchart TD
    TotalCost["Total Annual Plant Cost<br/>(TAC)"] --> CapexRec["Capital Recovery<br/>(Annualized CAPEX)"]
    TotalCost --> FixedOpex["Fixed OPEX<br/>(Non-Volumetric)"]
    TotalCost --> VarOpex["Variable OPEX<br/>(Volumetric)"]
    
    CapexRec --> CapTariff["Capacity Charge<br/>($/TR/Month)"]
    FixedOpex --> CapTariff
    VarOpex --> ConsTariff["Consumption Charge<br/>($/kWh_th)"]
    
    CapTariff --> TwoPart["Two-Part Tariff Model<br/>(Equitable Allocation)"]
    ConsTariff --> TwoPart
```

### 4.1. Multi-Lifespan Capital Expenditure Amortization (CAPEX)

Central plant equipment consists of heterogeneous asset classes with distinct economic lifespans (e.g., BTU sub-meters at 10 years, cooling towers and pumps at 15 years, chillers at 20 years, and distribution piping risers at 25 years). Capital expenditure is amortized using the **Capital Recovery Factor (CRF)** at discount rate / WACC ($i$) over each asset class's useful life ($n_j$):

$$\text{CRF}(i, n_j) = \frac{i(1 + i)^{n_j}}{(1 + i)^{n_j} - 1} \tag{12}$$

$$\text{Annualized CAPEX} = \sum_{j=1}^{M} \left( \text{CAPEX}_j \times \text{CRF}(i, n_j) \right) \tag{13}$$

### 4.2. Operational Expenditures: Fixed vs. Variable Decomposition

* **Fixed OPEX ($\text{OPEX}_{\text{fixed}}$):** Non-volumetric overheads incurred regardless of instantaneous tenant cooling load (comprehensive OEM preventive maintenance SLAs, resident operating engineers, plant asset insurance, statutory pressure-vessel inspections, and periodic water quality / Legionella testing).
* **Variable OPEX ($\text{OPEX}_{\text{variable}}$):** Resource costs directly proportional to delivered thermal energy:

$$\text{OPEX}_{\text{variable}} = \left( \text{Tariff}_{\text{elec}} \times E_{\text{plant, e}} \right) + C_{\text{water}} + C_{\text{chem}} \tag{14}$$

### 4.3. The Two-Part Tariff Architecture ($T_{\text{2P}}$)

To eliminate the Denominator Fallacy, the framework establishes a decoupled **Two-Part Tariff**:

#### Part 1: Monthly Capacity Charge ($CC$) [Currency / TR / month]
Assessed on contracted/allocated peak cooling capacity ($\text{TR}_{\text{contracted}}$) to recover annualized capital amortization and fixed operational availability:

$$CC = \frac{\text{Annualized CAPEX} + \text{OPEX}_{\text{fixed}}}{12 \times \sum_{k=1}^{K} \text{TR}_{\text{contracted}, k}} \quad \left[ \frac{\text{Currency}}{\text{TR} \cdot \text{month}} \right] \tag{15}$$

#### Part 2: Volumetric Consumption Charge ($VC$) [Currency / $\text{kWh}_{\text{th}}$]
Assessed on metered thermal energy consumed ($\text{kWh}_{\text{th}}$) to recover direct utility electricity, make-up water, and water treatment chemicals:

$$VC = \left( \frac{\text{Tariff}_{\text{elec}}}{3.5168528} \times K_{\text{plant, seasonal}} \right) + c_{\text{water, chem}} \quad \left[ \frac{\text{Currency}}{\text{kWh}_{\text{th}}} \right] \tag{16}$$

### 4.4. Single Flat-Rate Model Formulation ($T_{\text{flat}}$)

When commercial leases mandate an all-inclusive single rate per thermal unit:

$$T_{\text{flat}} = \frac{\text{Annualized CAPEX} + \text{OPEX}_{\text{fixed}} + \text{OPEX}_{\text{variable}}}{E_{\text{th, delivered}}(\text{ALF})} \quad \left[ \frac{\text{Currency}}{\text{kWh}_{\text{th}}} \right] \tag{17}$$

> **Volume Risk Advisory:** Under a Single Flat Rate, the operator bears 100% of occupancy and load-volume risk. If tenant occupancy drops below the baseline ALF, capital and fixed OPEX recovery immediately falls into deficit.

### 4.5. Dynamic Electricity Tariff Indexation & Escalation Formulation

A frequent source of friction in multi-year commercial cooling agreements is municipal utility electricity rate volatility (tariff revisions from $P_{\text{base}}$ to $P_t$, fuel surcharges, or commercial tier adjustments).

To prevent uncompensated utility deficits without requiring contract renegotiation, the framework formulates a closed-form **Thermodynamic Pass-Through Sensitivity Coefficient ($\xi_{\text{elec}}$)**:

$$\xi_{\text{elec}} = \frac{\partial (VC)}{\partial (\text{Tariff}_{\text{elec}})} = \frac{K_{\text{plant, seasonal}}}{3.5168528} = \frac{\bar{k}_{\text{chiller}} \times \bar{\psi}_{\text{plant}}}{3.5168528} \quad \left[ \frac{\text{kWh}_{\text{e}}}{\text{kWh}_{\text{th}}} \right] \tag{18}$$

The parameter $\xi_{\text{elec}}$ represents the exact physical ratio of electrical energy required to generate and distribute one unit of thermal cooling energy.

The dynamically indexed volumetric tariff and flat tariff equations are expressed as:

$$VC(P_t) = VC_{\text{base}} + \xi_{\text{elec}} \times \left( P_t - P_{\text{base}} \right) \tag{19}$$

$$T_{\text{flat}}(P_t) = T_{\text{flat, base}} + \xi_{\text{elec}} \times \left( P_t - P_{\text{base}} \right) \tag{20}$$

#### Mathematical Proof of Financial Neutrality:
Differentiating total plant annual revenue ($R$) with respect to utility electricity price ($P$):

$$\frac{\partial R}{\partial P} = \frac{\partial (VC)}{\partial P} \times E_{\text{th, delivered}} = \left( \frac{K_{\text{plant, seasonal}}}{3.5168528} \right) \times E_{\text{th, delivered}} = E_{\text{plant, e}} = \frac{\partial (\text{Electricity Bill})}{\partial P} \tag{21}$$

$$\frac{\partial R}{\partial P} - \frac{\partial (\text{Cost})}{\partial P} \equiv 0.00 \tag{22}$$

**Numerical Demonstration (Aligned with Benchmark Baseline):**  
For our benchmark plant ($K_{\text{plant, seasonal}} = 0.900\ \text{kW}_{\text{e}}/\text{TR}$):
$$\xi_{\text{elec}} = \frac{0.900}{3.5168528} = \mathbf{0.255911\ \frac{\text{kWh}_{\text{e}}}{\text{kWh}_{\text{th}}}}$$

If the municipal electricity tariff escalates from the baseline **$0.085000** to **$0.090333/$\text{kWh}_{\text{e}}$** ($\Delta P = +\$0.005333/\text{kWh}_{\text{e}}$, equivalent to a $+6.27\%$ utility rate hike):
$$\Delta \text{Tariff}_{\text{th}} = 0.005333 \times 0.255911 = \mathbf{+\$0.001365\ /\text{kWh}_{\text{th}}}$$

The volumetric tariff automatically shifts from **$0.023552** to **$0.024917/$\text{kWh}_{\text{th}}$** (and the Flat Rate shifts from **$0.081287** to **$0.082652/$\text{kWh}_{\text{th}}$**). Across the facility's $7,701,875.98\ \text{kWh}_{\text{th}}$ delivered thermal volume, the adjusted tariff generates exactly **$+\$10,511.30$** in additional revenue—matching the utility power bill increase ($1,970,991.90\ \text{kWh}_{\text{e}} \times \$0.005333 = \$10,511.30$) with **$0.00 variance**.

---

## 5. Numerical Case Study and Model Validation

### 5.1. Baseline Synthetic Facility Parameters and Asset Registry

The operational, thermodynamic, and capital asset parameters of the synthetic benchmark 1,000-TR commercial office facility are itemized in Tables 2 and 3.

**Table 2: Synthetic Benchmark Central Chiller Plant Parameters**

| Parameter Category | Engineering Parameter | Value | Unit |
| :--- | :--- | :--- | :--- |
| **Plant Capacity** | Installed Nominal Duty Capacity ($\text{Cap}_{\text{nominal}}$) | 1,000.00 | TR |
| | Plant Configuration | 2 $\times$ 500 TR Duty (+15% margin) | — |
| | Peak Coincident Design Load ($\text{Cap}_{\text{peak}}$) | 850.00 | TR |
| **Thermodynamic Performance** | Seasonal Compressor Specific Power ($\bar{k}_{\text{chiller}}$) | 0.720 | $\text{kW}_{\text{e}}/\text{TR}$ |
| | Seasonal Compressor Operating COP | 4.88 | — |
| | Auxiliary Power Multiplier ($\bar{\psi}_{\text{plant}}$) | 1.250 | — |
| | Plant Total Specific Power ($K_{\text{plant, seasonal}}$) | 0.900 | $\text{kW}_{\text{e}}/\text{TR}$ |
| | Effective Plant System COP | 3.91 | — |
| | Pass-Through Sensitivity ($\xi_{\text{elec}}$) | 0.255911 | $\text{kWh}_{\text{e}}/\text{kWh}_{\text{th}}$ |
| **Operational Profile** | Verified Annual Load Factor ($\text{ALF}$) | 25.00% | — |
| | Annual Delivered Thermal Energy ($E_{\text{th, delivered}}$) | 7,701,875.98 | $\text{kWh}_{\text{th}}$ |
| | Annual Plant Electrical Energy ($E_{\text{plant, e}}$) | 1,970,991.90 | $\text{kWh}_{\text{e}}$ |
| **Economic Parameters** | Total Plant Capital Expenditure (CAPEX) | 3,200,000.00 | USD |
| | Capital Discount Rate / WACC ($i$) | 6.0% | %/yr |
| | Effective Composite CRF (Multi-Lifespan) | 0.093645 | — |
| | Multi-Asset Annualized CAPEX Recovery | 299,662.64 | USD/yr |
| | Fixed Annual OPEX ($\text{OPEX}_{\text{fixed}}$) | 145,000.00 | USD/yr |
| | Base Grid Electricity Tariff ($\text{Tariff}_{\text{elec}}$) | 0.0850 | $\text{USD/kWh}_{\text{e}}$ |
| | Variable Water & Chemical Cost ($c_{\text{water, chem}}$) | 0.0018 | $\text{USD/kWh}_{\text{th}}$ |

**Table 3: Multi-Lifespan CAPEX Asset Registry ($i = 6.0\%$ WACC)**

| Asset Category | Capital Cost (USD) | Life ($n_j$, yrs) | CRF ($i, n_j$) | Annualized Charge (USD/yr) |
| :--- | :---: | :---: | :---: | :---: |
| Centrifugal / VSD Water-Cooled Chillers | 1,450,000.00 | 20 | 0.087185 | 126,417.61 |
| Induced Draft Cooling Towers & Condenser Loop | 380,000.00 | 15 | 0.102963 | 39,125.85 |
| Primary & Secondary Variable-Speed Pumps | 320,000.00 | 15 | 0.102963 | 32,948.08 |
| Hydronic Distribution Risers, Headers & Valves | 520,000.00 | 25 | 0.078227 | 40,677.89 |
| MCC Switchgear, Electrical Panels & BMS | 350,000.00 | 15 | 0.102963 | 36,036.97 |
| Tenant Thermal Energy Sub-Meters (BTU) | 180,000.00 | 10 | 0.135868 | 24,456.23 |
| **Total Plant Capital Assets** | **3,200,000.00** | — | **0.093645** | **299,662.64** |

### 5.2. Comparative Rate Evaluation

We compare three tariff models against the benchmark plant (reproducing the exact output of `Generic_Chiller_Economic_Model.xlsx` and `open_thermal_tariff.py`):
1. **Model A (Conventional Flawed Consultant Model):** Divides fixed charges by theoretical 100% ALF nameplate output ($30,807,630.53\ \text{kWh}_{\text{th}}$) and omits balance-of-plant auxiliary power ($\psi = 1.00$) and water/chemical consumables.
2. **Model B (Proposed Single Flat All-In Tariff):** Uses actual delivered energy at $25.00\%$ ALF ($7,701,875.98\ \text{kWh}_{\text{th}}$) and complete auxiliary factor ($\psi = 1.25$).
3. **Model C (Proposed Decoupled Two-Part Tariff):** Monthly Capacity Charge per contracted TR (850 TR peak allocation) plus volumetric consumption charge per metered $\text{kWh}_{\text{th}}$.

**Table 4: Comparative Tariff Performance and Annual Cost Recovery**

| Tariff Metric | Model A (Flawed Consultant) | Model B (Proposed Flat Rate) | Model C (Proposed Two-Part) |
| :--- | :--- | :--- | :--- |
| **Capacity Charge ($CC$)** | $0.00 / TR-mo | $0.00 / TR-mo | **$43.59 / TR-mo** |
| **Volumetric Rate ($VC$)** | **$0.0318 / $\text{kWh}_{\text{th}}$** | **$0.0813 / $\text{kWh}_{\text{th}}$** | **$0.0236 / $\text{kWh}_{\text{th}}$** |
| *Equivalent Effective Tariff* | *$0.0318 / $\text{kWh}_{\text{th}}$* | *$0.0813 / $\text{kWh}_{\text{th}}$* | *$0.0813 / $\text{kWh}_{\text{th}}$* |
| **Annual Revenue Generated:** | | | |
| — Capacity Revenue | $0.00 | $0.00 | $444,662.64 |
| — Volumetric Revenue | $245,192.65 | $626,060.32 | $181,397.69 |
| **Total Annual Revenue** | **$245,192.65** | **$626,060.32** | **$626,060.32** |
| **Actual Incurred Plant Costs:** | | | |
| — Multi-Asset CAPEX Amortization | $299,662.64 | $299,662.64 | $299,662.64 |
| — Fixed Operations & Maintenance | $145,000.00 | $145,000.00 | $145,000.00 |
| — Electricity ($167,534.31) & Water/Chem ($13,863.38) | $181,397.69 | $181,397.69 | $181,397.69 |
| **Total Incurred Cost** | **$626,060.32** | **$626,060.32** | **$626,060.32** |
| **Net Annual Operational Balance** | **-$380,867.67** | **$0.00** | **$0.00** |
| **Overall Cost Coverage (%)** | **39.16%** | **100.00%** | **100.00%** |
| **Direct Operational Cash Deficit (Excl. CAPEX)** | **-$81,205.04** | **$0.00** | **$0.00** |

```mermaid
xychart-beta
    title "Annual Revenue vs. Actual Incurred Costs (USD)"
    x-axis ["Model A (Flawed Consultant)", "Model B (Proposed Flat)", "Model C (Proposed Two-Part)"]
    y-axis "USD ($)" 0 --> 700000
    bar [245193, 626060, 626060]
    line [626060, 626060, 626060]
```

### 5.3. Analysis of Numerical Findings

The simulation reveals three decisive economic findings:
1. **Severe Systemic Underpricing:** The flawed consultant model prices thermal energy at **$0.0318 / $\text{kWh}_{\text{th}}$**, whereas the true full-cost break-even rate is **$0.0813 / $\text{kWh}_{\text{th}}$**—an underpricing error of **60.8%**.
2. **Immediate Out-of-Pocket Cash Bleed:** Under Model A, annual revenue collected (**$245,192.65**) fails to cover even direct cash operating expenses (**$145,000.00** fixed OPEX + **$181,397.69** electricity and water/chemicals = **$326,397.69**). The facility operator incurs an unavoidable cash loss of **-$81,205.04/year** before recovering a single dollar of the **$299,662.64/year** capital amortization.
3. **Full Reconciliation & Risk Insulation:** Both Model B and Model C achieve exact **100.00%** cost recovery (**$0.00** variance). Crucially, Model C secures **$444,662.64/year** via fixed monthly capacity payments, insulating the operator from tenant vacancy or reduced operating schedules while billing tenants strictly at marginal utility cost (**$0.0236 / $\text{kWh}_{\text{th}}$**) for actual metered consumption.

---

## 6. Sub-Metering Discrepancy Reconciliation

A persistent practical challenge in multi-tenant facilities is the physical variance between total thermal energy produced at the central plant manifold ($E_{\text{prod}}$) and the aggregate sum of tenant sub-meter readings ($\sum E_{\text{tenant}, k}$).

### 6.1. The Thermal Line-Loss Equation

In hydronic distribution networks, physical losses arise from insulated pipe conduction heat gain, three-way bypass valve mixing, and BTU meter calibration drift:

$$E_{\text{prod}} = \sum_{k=1}^{K} E_{\text{tenant}, k} + E_{\text{common\_areas}} + E_{\text{loss}} \tag{23}$$

Where $E_{\text{loss}}$ typically represents 3% to 7% of total generation in well-insulated high-rise buildings, and up to 12%–15% in sprawling horizontal campuses.

### 6.2. Mathematically Equitable Reconciliation Protocol

Rather than assessing arbitrary "common loss surcharges," the framework introduces a normalized reconciliation factor, $\phi_{\text{recon}}$:

$$\phi_{\text{recon}} = \frac{E_{\text{prod}} - E_{\text{common\_areas}}}{\sum_{k=1}^{K} E_{\text{tenant}, k}} \tag{24}$$

When $\phi_{\text{recon}} \in [1.02, \, 1.08]$, hydronic distribution losses fall within normal engineering tolerances and are allocated proportionally across metered tenant consumption. If $\phi_{\text{recon}} > 1.12$, an automated engineering audit flag is triggered to investigate pipe insulation degradation, passing control valves, failed ultrasonic meters, or unmetered parasitic branches.

---

## 7. Practical Implementation and Open-Source Companion Suite

To facilitate industry-wide adoption and 100% computational reproducibility, every equation and table in this paper is implemented in an open-source engineering suite distributed under the MIT and CC BY 4.0 licenses.

### 7.1. Open-Source Suite Components

The public repository hosts three fully synchronized, currency-agnostic tools:
1. **Universal Multi-Currency Excel Model (`templates/Generic_Chiller_Economic_Model.xlsx`):** A formula-driven, 5-sheet workbook pre-populated with the benchmark plant and supporting user-selectable currencies (`USD`, `SAR`, `AED`, `EUR`, `GBP`, etc.):
   * **`01_Assumptions`:** Global plant sizing, currency selection, thermodynamic efficiencies, and utility rates.
   * **`02_CAPEX_Amortization`:** Multi-lifespan 6-category asset registry executing automatic $\text{CRF}$ amortization.
   * **`03_OPEX_Structure`:** Separation between fixed maintenance SLAs and volumetric utility expenses.
   * **`04_Load_Profile_ALF`:** Discrete 12-month engineering schedule evaluating actual delivered energy and ALF.
   * **`05_Tariff_Dashboard`:** Side-by-side comparison of Models A, B, and C plus a live electricity escalation neutrality simulator.
2. **Pure Python Computational Engine (`open_thermal_tariff.py`):** A standalone, zero-dependency Python module implementing all thermodynamic, ALF, CRF, tariff, and escalation models for integration into property management (PropTech) and BMS billing pipelines.
3. **Interactive Client-Side Web Calculator (`index.html`):** A static web application deployed on GitHub Pages enabling engineers and property managers to adjust capacity, ALF, WACC, currency, and electricity rates interactively in the browser.

### 7.2. Recommended Commercial Lease Language

To eliminate billing ambiguity and contractual disputes, multi-tenant lease agreements should adopt standardized tariff clauses anchored in thermodynamic principles:
> *"Cooling service shall be billed under a decoupled Two-Part Tariff comprising: (a) a Fixed Monthly Capacity Charge per contracted ton of refrigeration recovering verified plant capital amortization and fixed maintenance overhead, and (b) a Volumetric Consumption Charge per metered kWh-thermal, indexed dynamically to verified municipal electricity utility tariff revisions via the thermodynamic pass-through coefficient $\xi_{\text{elec}} = K_{\text{plant, seasonal}} / 3.5168528$."*

---

## 8. Data, Model, and Code Availability

To uphold scientific reproducibility and open engineering standards:
* **Permanent Archive (Zenodo DOI):** https://doi.org/10.5281/zenodo.24887785 (Release `v1.0.0`: https://doi.org/10.5281/zenodo.24887786)
* **GitHub Public Repository:** https://github.com/wabdelgilil/open-thermal-tariff
* **Interactive Web Calculator (GitHub Pages):** https://wabdelgilil.github.io/open-thermal-tariff/
* **Companion Multi-Currency Spreadsheet:** `templates/Generic_Chiller_Economic_Model.xlsx` (available directly in the repository)
* **Licensing:** Source code and templates are released under the **MIT License**; this whitepaper is released under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

---

## 9. Conclusion

The widespread economic disputes characterizing multi-tenant chilled water cooling are rooted in analytical defects rather than intrinsic thermodynamic inefficiencies. By dissecting the **Denominator Fallacy**, modeling **Seasonal & Auxiliary Plant Specific Power**, and establishing **Closed-Form Dynamic Electricity Pass-Through Indexation**, this paper demonstrates that:
1. Dividing capital amortization and fixed plant overhead by theoretical 100% capacity artificially suppresses cooling tariffs by 40% to 61%, inevitably inflicting severe operational cash deficits on building operators.
2. Incorporating realistic Annual Load Factors (20% to 32%) via discrete 12-month engineering schedules and accounting for balance-of-plant auxiliary consumption (15% to 30% above compressor power) is mandatory for asset solvency and long-term maintenance integrity.
3. Closed-form dynamic electricity tariff indexation ($\xi_{\text{elec}} = K_{\text{plant, seasonal}}/3.5168528$) guarantees exact mathematical cost neutrality ($\partial R / \partial P - \partial C / \partial P \equiv 0.00$), permanently eliminating contract disputes triggered by utility rate escalations.
4. The decoupled Two-Part Tariff architecture provides the most equitable, transparent, and financially resilient framework for multi-tenant central cooling allocation.

---

## References

1. **ASHRAE.** (2022). *ANSI/ASHRAE/IES Standard 90.1-2022: Energy Standard for Sites and Buildings Except Low-Rise Residential Buildings*. American Society of Heating, Refrigerating and Air-Conditioning Engineers, Atlanta, GA.
2. **AHRI.** (2020). *AHRI Standard 550/590 (I-P) with Addendum 1: Performance Rating of Water-Chilling and Heat Pump Water-Heating Packages Using the Vapor Compression Cycle*. Air-Conditioning, Heating, and Refrigeration Institute, Arlington, VA.
3. **International District Energy Association (IDEA).** (2019). *District Cooling Best Practice Guide*. IDEA, Westborough, MA.
4. **CIBSE.** (2021). *CIBSE Guide F: Energy Efficiency in Buildings*. Chartered Institution of Building Services Engineers, London, UK.
5. **Hartman, T.** (2001). *All-variable speed centrifugal chiller plants*. *ASHRAE Journal*, 43(9), 43–51.
6. **Hydronics Industry Alliance.** (2020). *Commercial HVAC Energy and Water Efficiency Comparisons*. Building Services Research and Information Association (BSRIA).
7. **Taylor, S. T.** (2012). *Optimizing design & control of chilled water plants: Part 5: Optimized control*. *ASHRAE Journal*, 54(6), 56–74.
8. **Erbs, D. G., Klein, S. A., & Beckman, W. A.** (1982). *Estimation of degree-days and ambient temperature bin data for building energy calculations*. *ASHRAE Transactions*, 88(2), 455–471.
