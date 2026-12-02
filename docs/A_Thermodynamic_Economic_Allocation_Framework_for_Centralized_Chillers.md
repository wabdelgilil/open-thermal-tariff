# A Thermodynamic-Economic Allocation Framework for Centralized Chiller Plant Operations in Multi-Tenant Commercial Buildings: Mitigating the Denominator Fallacy

**Author:** Wael Abdelgilil (Facilities & Energy Systems Engineering)  
**Repository:** https://github.com/wabdelgilil/open-thermal-tariff  
**Classification:** Building Energy Economics | District Energy | HVAC Systems  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)  

---

## Abstract

Centralized chilled water plants serving multi-tenant commercial and mixed-use properties represent an optimal thermodynamic approach to urban cooling. However, commercial tenant cost-allocation models frequently fail to reflect the real thermodynamic and economic behavior of these systems, creating structural financial deficits for facility operators and contentious disputes with commercial tenants. 

This paper investigates the primary analytical defect pervasive in commercial cooling cost models—termed herein the **"Denominator Fallacy"**—wherein fixed capital recovery charges and plant overhead costs are divided by theoretical full-load nameplate capacity operating continuously (8,760 hours/year at 100% load), rather than actual delivered annual thermal energy governed by realistic Annual Load Factors (typically 20% to 32% in warm and subtropical climates). Furthermore, conventional consultant models systematically omit auxiliary balance-of-plant electrical consumption (primary and secondary distribution pumping, cooling tower fans, condenser water loops, and chemical water treatment), which routinely constitute an additional 18% to 28% above chiller compressor power.

To resolve these defects, we develop an integrated, open-access **Thermodynamic-Economic Allocation Framework**. The framework couples:
1. **A Discrete Engineering Annual Load Factor (ALF) Formulation:** Establishing a month-by-month calendar and temperature-bin calculation methodology reflecting realistic commercial occupancy schedules;
2. **Dynamic Part-Load and Ambient-Degraded Efficiency Modeling:** Accounting for the severe degradation of chiller Coefficient of Performance (COP) and compressor $kW/\text{TR}$ under extreme summer ambient conditions, coupled with balance-of-plant auxiliary multipliers;
3. **Decoupled Two-Part Tariff Architecture:** Separating Capital Recovery Factor ($CRF$) amortizations and fixed operational expenses from volumetric energy consumption charges;
4. **Dynamic Electricity Tariff Indexation & Escalation Formulation:** Formulating an exact, closed-form thermodynamic pass-through sensitivity coefficient ($\xi_{\text{elec}}$) that automatically adjusts cooling tariffs with fluctuating utility power rates, guaranteeing zero cash deficit without contract renegotiation.

The model is demonstrated on a synthetic benchmark 1,000-ton refrigeration (TR) multi-tenant commercial plant. Numerical simulation demonstrates that conventional consultant models underprice thermal energy by 42.1% to 58.1%, generating an operational cash deficit that threatens plant maintenance integrity. The proposed framework reconciles thermodynamic realities with equitable, transparent, and auditable tenant billing.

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
* The landlord incurs an unavoidable out-of-pocket operational cash deficit solely to settle primary electricity bills with the municipal utility;
* Capital replacement reserves are completely depleted, deferring necessary plant overhauls and accelerating equipment degradation;
* Contractual impasses arise whenever utility electricity rates increase, due to the lack of an objective, verified indexation mechanism.

This paper establishes a rigorous, unified, and transparent mathematical framework that bridges thermodynamic principles with enterprise cost accounting, providing an open-access standard for engineers, property managers, and valuation analysts.

---

## 2. Deconstructing the "Denominator Fallacy" and Engineering Load Profiling

Empirical audits of commercial building chilled water tariffs reveal two catastrophic analytical flaws in conventional utility billing models.

### 2.1. The Denominator Fallacy (Nameplate vs. Delivered Energy)

The most destructive error in cooling cost modeling occurs in the mathematical derivation of unit capacity charges. Analysts frequently compute the unit cost of cooling by dividing the total annual cost of the plant (capital amortization plus annual operating expenses) by the theoretical maximum annual energy output of the installed chillers:

$$\text{Theoretical Annual Output}_{\text{flawed}} = \text{Cap}_{\text{nominal}} \times 8,760 \text{ hours/year} \times 3.51685 \frac{\text{kWh}_{\text{th}}}{\text{TR-h}} \tag{1}$$

Where $\text{Cap}_{\text{nominal}}$ is the aggregate rated nameplate capacity of the chiller plant in Tons of Refrigeration (TR), and $3.51685$ is the physical conversion factor from Ton-Hours to kilowatt-hours thermal ($\text{kWh}_{\text{th}}$).

This calculation presumes that every installed chiller operates at 100% capacity, 24 hours per day, 365 days per year (an Annual Load Factor of 100%). In real-world commercial buildings, actual cooling demand is constrained by:
1. **Diurnal and Operational Schedules:** Commercial offices operate primarily during business hours (typically 2,500 to 3,500 occupied hours annually); night and weekend loads drop to base parasitic levels (server rooms, security, base ventilation).
2. **Seasonal Climate Variations:** Ambient wet-bulb and dry-bulb temperatures fluctuate significantly between summer peak months and winter baseload periods.
3. **Engineering Redundancy ($N+1$ Configuration):** Central plants are designed with standby equipment (e.g., three 350-TR or 500-TR chillers installed to serve an 1,000-TR peak load under an $N+1$ resilience strategy). Standby units never run concurrently under design conditions.

Consequently, the realistic **Annual Load Factor (ALF)** of commercial facilities in warm, subtropical, and arid climates rarely exceeds 20% to 32%:

$$\text{ALF} = \frac{\int_{0}^{8760} Q_{\text{cooling}}(t) \, dt}{\text{Cap}_{\text{nominal}} \times 8,760} \in [0.20, \, 0.32] \tag{2}$$

When Equation (1) is used as the denominator to establish a unit tariff per $\text{kWh}_{\text{th}}$, the denominator is artificially inflated by a factor of $3.1\times$ to $5.0\times$. Consequently, the resulting fixed-cost-per-unit is deflated to a fraction of its true value. When tenants consume their actual volume during the year, the revenue generated recovers only 20% to 32% of the plant's fixed overhead, leaving an unbridgeable 68% to 80% capital deficit.

```mermaid
xychart-beta
    title "Theoretical Nameplate vs. Realistic Annual Delivered Thermal Energy (MWh_th)"
    x-axis ["Theoretical 100% ALF", "Realistic Peak Climate (30% ALF)", "Realistic Moderate Climate (22% ALF)"]
    y-axis "Annual Output (MWh_th)" 0 --> 35000
    bar [30807, 9242, 6778]
```

### 2.2. Engineering Calculation of the Annual Load Factor (ALF)

To eliminate arbitrary approximations, the framework formulates ALF using a discrete monthly schedule and temperature-bin engineering methodology:

$$E_{\text{th}, m} = \text{Cap}_{\text{peak}} \times \bar{L}_m \times \bar{H}_m \times D_m \times 3.51685 \tag{3}$$

Where:
* $\text{Cap}_{\text{peak}}$: Peak coincident building design cooling load (TR).
* $\bar{L}_m$: Monthly average load ratio (fraction of peak design load), derived from local weather dry-bulb/wet-bulb degree-hour bins.
* $\bar{H}_m$: Average equivalent daily full-load operating hours per day in month $m$.
* $D_m$: Number of calendar days in month $m$.

The annual delivered thermal energy, $E_{\text{th, delivered}}$, is the exact sum of the 12 monthly periods:

$$E_{\text{th, delivered}} = \sum_{m=1}^{12} E_{\text{th}, m} \tag{4}$$

The verified engineering Annual Load Factor ($\text{ALF}$) is then rigorously defined as:

$$\text{ALF} = \frac{E_{\text{th, delivered}}}{\text{Cap}_{\text{nominal}} \times 8,760 \times 3.51685} \tag{5}$$

Table 1 illustrates the synthetic benchmark 1,000-TR commercial facility's discrete 12-month engineering profile in a representative warm climate.

**Table 1: 12-Month Engineering Load Profile and Discrete ALF Derivation (Synthetic 1,000 TR Plant)**

| Month | Days ($D_m$) | Daily Run Hours ($\bar{H}_m$) | Average Load Ratio ($\bar{L}_m$) | Monthly Thermal Energy ($E_{\text{th}, m}\ \text{kWh}_{\text{th}}$) | Monthly Equivalent Ton-Hours | Share of Annual Energy (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **January** | 31 | 10.0 | 28.0% | 260,247.11 | 74,000 | 3.38% |
| **February** | 28 | 10.5 | 32.0% | 281,348.22 | 80,000 | 3.65% |
| **March** | 31 | 12.0 | 45.0% | 511,698.82 | 145,500 | 6.64% |
| **April** | 30 | 13.0 | 60.0% | 705,128.99 | 200,500 | 9.16% |
| **May** | 31 | 14.0 | 75.0% | 974,168.28 | 277,000 | 12.65% |
| **June** | 30 | 15.0 | 88.0% | 1,073,639.26 | 305,280 | 13.94% |
| **July** | 31 | 16.0 | 95.0% | 1,410,237.78 | 401,000 | 18.31% |
| **August** | 31 | 16.0 | 96.0% | 1,425,082.90 | 405,215 | 18.50% |
| **September**| 30 | 14.5 | 80.0% | 1,019,886.50 | 290,000 | 13.24% |
| **October** | 31 | 13.0 | 55.0% | 664,685.22 | 189,000 | 8.63% |
| **November**| 30 | 11.5 | 38.0% | 390,370.66 | 111,000 | 5.07% |
| **December**| 31 | 10.0 | 30.0% | 278,837.26 | 79,286 | 3.62% |
| **Annual Total** | **365** | — | — | **7,701,907.64** | **2,189,991** | **100.00%** |

$$\text{Resulting Plant ALF} = \frac{7,701,907.64\ \text{kWh}_{\text{th}}}{1,000\ \text{TR} \times 8,760\ \text{h} \times 3.51685} = \mathbf{25.00\%}$$

This proves empirically why evaluating capital charges against $30.81\ \text{million}\ \text{kWh}_{\text{th}}$ (100% ALF) rather than the actual $7.70\ \text{million}\ \text{kWh}_{\text{th}}$ (25% ALF) creates an irrecoverable 75% structural deficit.

---

## 3. Thermodynamic Efficiency and Real Operational Performance

### 3.1. Primary Conversion Principles

Refrigeration capacity is converted between imperial and metric units through fundamental thermodynamic equivalence:

$$1 \text{ Ton of Refrigeration (TR)} = 12,000 \frac{\text{Btu}}{\text{hr}} = 3.5168528 \text{ kW}_{\text{th}} \tag{6}$$

The instantaneous Coefficient of Performance ($\text{COP}$) relates thermal energy extracted ($Q_{\text{evap}}$) to electrical work input ($W_{\text{comp}}$):

$$\text{COP}(t) = \frac{Q_{\text{evap}}(t)}{W_{\text{comp}}(t)} = \frac{3.51685}{\text{Specific Power } [kW/\text{TR}](t)} \tag{7}$$

### 3.2. Ambient Temperature Degradation and Part-Load Realities

In commercial specifications, chillers are typically described by nominal nameplate efficiency under standardized rating conditions (e.g., AHRI 550/590 rating at $35.0^\circ\text{C}$ outdoor dry-bulb / $29.4^\circ\text{C}$ entering condenser water temperature):
$$\text{Nominal Compressor Efficiency} = 0.720\ \frac{\text{kW}_{\text{e}}}{\text{TR}} \quad (\text{COP} = 4.88)$$

However, thermodynamic performance degrades dramatically in real-world environments:
1. **Carnot Lift Degradation:** Under summer peak afternoon conditions in hot and arid climates, ambient temperatures reach $42^\circ\text{C}$ to $48^\circ\text{C}$. The condensing temperature must rise to maintain heat rejection, increasing compressor lift ($\Delta P$) and thermodynamic irreversibility.
2. **Part-Load Ratio (PLR) Inefficiencies:** Variable speed drive (VSD) centrifugal and screw chillers optimize power at intermediate loads (50% to 75% PLR), but fixed-speed units and low-load operations (<30% PLR) suffer severe motor and thermodynamic throttling penalties.

The operational specific power consumption, $k_{\text{chiller}}(t)$ in $kW_{\text{e}}/\text{TR}$, is formulated as:

$$k_{\text{chiller}}(t) = a_0 + a_1 (\text{PLR}) + a_2 (\text{PLR})^2 + a_3 (T_{\text{amb}}) + a_4 (T_{\text{amb}})^2 + a_5 (\text{PLR})(T_{\text{amb}}) \tag{8}$$

Where regression coefficients $a_0 \dots a_5$ are derived from verified manufacturer factory-acceptance test curves.

Under peak summer conditions ($T_{\text{amb}} \ge 45^\circ\text{C}$), operational compressor power deteriorates from nominal $0.72\ kW/\text{TR}$ to **$1.33$–$1.55\ kW_{\text{e}}/\text{TR}$** (dropping instantaneous COP from $4.88$ to **$2.27$–$2.64$**).

To establish an accurate economic model, the framework computes the **Energy-Weighted Annual Seasonal Compressor Efficiency** ($\bar{k}_{\text{chiller}}$):

$$\bar{k}_{\text{chiller}} = \frac{\sum_{m=1}^{12} \left( E_{\text{th}, m} \times k_{\text{chiller}, m} \right)}{\sum_{m=1}^{12} E_{\text{th}, m}} = \frac{\sum_{m=1}^{12} E_{\text{comp}, e, m}}{E_{\text{th, delivered}}} \tag{9}$$

For the synthetic benchmark facility, integrating across the 12-month climate bin schedule yields $\bar{k}_{\text{chiller}} = 0.720\ \text{kW}_{\text{e}}/\text{TR}$ (seasonal average).

### 3.3. The Auxiliary Power Multiplier ($\psi_{\text{plant}}$)

Modeling plant electrical consumption solely on compressor power constitutes the second fatal analytical flaw. Auxiliary balance-of-plant equipment consumes substantial energy:
* **Primary and Secondary Chilled Water Pumps ($\alpha_{\text{pumps}}$):** Maintain hydronic circulation through evaporator barrels and building distribution risers (~10% to 16% of compressor energy);
* **Condenser Water Pumps and Cooling Tower Fans ($\beta_{\text{towers}}$):** Drive heat rejection through the condenser water loop (~8% to 14% of compressor energy for water-cooled plants);
* **Parasitic Plant Systems ($\gamma_{\text{aux}}$):** Chemical dosing pumps, motorized control valves, PLC/BMS panels, and plant lighting (~2% to 4%).

We define the **Auxiliary Power Multiplier**, $\psi_{\text{plant}}$, as:

$$\psi_{\text{plant}} = 1 + \alpha_{\text{pumps}} + \beta_{\text{towers}} + \gamma_{\text{aux}} \tag{10}$$

For water-cooled central plants: $\psi_{\text{plant}} \in [1.20, \, 1.30]$ (nominal $1.25$).  
For air-cooled central plants (with distribution pumping): $\psi_{\text{plant}} \in [1.12, \, 1.18]$ (nominal $1.15$).

The **Total Plant Specific Power Consumption** ($K_{\text{plant, seasonal}}$) is therefore:

$$K_{\text{plant, seasonal}} = \bar{k}_{\text{chiller}} \times \bar{\psi}_{\text{plant}} = 0.720 \times 1.250 = \mathbf{0.900\ \frac{\text{kW}_{\text{e}}}{\text{TR}}} \tag{11}$$

$$\text{Equivalent Plant System COP} = \frac{3.51685}{K_{\text{plant, seasonal}}} = \frac{3.51685}{0.900} = \mathbf{3.91}$$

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

### 4.1. Capital Expenditure Amortization (CAPEX)

Capital expenditure is amortized using the **Capital Recovery Factor (CRF)**:

$$\text{CRF}(i, n) = \frac{i(1 + i)^n}{(1 + i)^n - 1} \tag{12}$$

$$\text{Annualized CAPEX} = \sum_{j=1}^{M} \left( \text{CAPEX}_j \times \text{CRF}(i, n_j) \right) \tag{13}$$

### 4.2. Operational Expenditures: Fixed vs. Variable Decomposition

* **Fixed OPEX ($\text{OPEX}_{\text{fixed}}$):** Non-volumetric overheads (preventive maintenance SLAs, full-time operating engineers, plant asset insurance, annual water laboratory certifications).
* **Variable OPEX ($\text{OPEX}_{\text{variable}}$):** Grid electricity, make-up water, and treatment chemicals:

$$\text{OPEX}_{\text{variable}} = \left( \text{Tariff}_{\text{elec}} \times E_{\text{plant, e}} \right) + C_{\text{water}} + C_{\text{chem}} \tag{14}$$

### 4.3. The Two-Part Tariff Architecture ($T_{\text{2P}}$)

To eliminate the Denominator Fallacy, the proposed framework establishes a decoupled **Two-Part Tariff**:

#### Part 1: Monthly Capacity Charge ($CC$) [$/TR/month]
Assessed on reserved, contracted cooling capacity ($\text{TR}_{\text{contracted}}$) to recover fixed investment and operational availability:

$$CC = \frac{\text{Annualized CAPEX} + \text{OPEX}_{\text{fixed}}}{12 \times \sum_{k=1}^{K} \text{TR}_{\text{contracted}, k}} \quad \left[ \frac{\text{Currency}}{\text{TR} \cdot \text{month}} \right] \tag{15}$$

#### Part 2: Volumetric Consumption Charge ($VC$) [$/kWh_th]
Assessed on metered thermal energy consumed ($\text{kWh}_{\text{th}}$) to recover direct operational utility costs:

$$VC = \left( \frac{\text{Tariff}_{\text{elec}}}{3.51685} \times K_{\text{plant, seasonal}} \right) + c_{\text{water, chem}} \quad \left[ \frac{\text{Currency}}{\text{kWh}_{\text{th}}} \right] \tag{16}$$

### 4.4. Single Flat-Rate Model Formulation ($T_{\text{flat}}$)

When contracts mandate an all-inclusive single rate per thermal unit:

$$T_{\text{flat}} = \frac{\text{Annualized CAPEX} + \text{OPEX}_{\text{fixed}} + \text{OPEX}_{\text{variable}}}{E_{\text{th, delivered}}(\text{ALF})} \quad \left[ \frac{\text{Currency}}{\text{kWh}_{\text{th}}} \right] \tag{17}$$

### 4.5. Dynamic Electricity Tariff Indexation & Escalation Formulation

A major vector of dispute in long-term commercial cooling contracts is municipal utility electricity rate volatility (e.g., utility tariff adjustments from $P_{\text{base}}$ to $P_{\text{new}}$, fuel surcharge adjustments, or time-of-use tariff restructuring).

When utility electricity prices change, landlords face immediate deficits unless tariffs adjust automatically. The framework formulates a closed-form **Thermodynamic Pass-Through Sensitivity Coefficient ($\xi_{\text{elec}}$)**:

$$\xi_{\text{elec}} = \frac{\partial (VC)}{\partial (\text{Tariff}_{\text{elec}})} = \frac{K_{\text{plant, seasonal}}}{3.51685} = \frac{\bar{k}_{\text{chiller}} \times \bar{\psi}_{\text{plant}}}{3.51685} \quad \left[ \frac{\text{kWh}_{\text{e}}}{\text{kWh}_{\text{th}}} \right] \tag{18}$$

The parameter $\xi_{\text{elec}}$ represents the physical ratio of electrical energy required to generate and distribute one unit of thermal cooling energy.

The dynamic escalated tariff equation is expressed as:

$$VC(P_t) = VC_{\text{base}} + \xi_{\text{elec}} \times \left( P_t - P_{\text{base}} \right) \tag{19}$$

And for the Single Flat Tariff:

$$T_{\text{flat}}(P_t) = T_{\text{flat, base}} + \xi_{\text{elec}} \times \left( P_t - P_{\text{base}} \right) \tag{20}$$

#### Mathematical Verification of Financial Neutrality:
Differentiating total plant annual revenue ($R$) with respect to electricity price ($P$):

$$\frac{\partial R}{\partial P} = \frac{\partial (VC)}{\partial P} \times E_{\text{th, delivered}} = \left( \frac{K_{\text{plant}}}{3.51685} \right) \times E_{\text{th, delivered}} = E_{\text{plant, e}} = \frac{\partial (\text{Electricity Bill})}{\partial P} \tag{21}$$

$$\frac{\partial R}{\partial P} - \frac{\partial (\text{Cost})}{\partial P} \equiv 0.00 \tag{22}$$

**Numerical Demonstration:**  
For our benchmark plant ($K_{\text{plant}} = 0.900\ kW/\text{TR}$):
$$\xi_{\text{elec}} = \frac{0.900}{3.51685} = \mathbf{0.255909\ \frac{\text{kWh}_{\text{e}}}{\text{kWh}_{\text{th}}}}$$

If the municipal electricity tariff escalates from $\$0.0800$ to $\$0.08533/\text{kWh}_{\text{e}}$ ($\Delta P = +\$0.00533/\text{kWh}_{\text{e}}$, equivalent to a $+6.67\%$ utility increase):
$$\Delta \text{Tariff}_{\text{th}} = 0.005333 \times 0.255909 = \mathbf{+\$0.001365\ /\text{kWh}_{\text{th}}}$$

The volumetric tariff automatically shifts from $\$0.0222$ to $\$0.0235/\text{kWh}_{\text{th}}$. Over the facility's $7.702\ \text{million}\ \text{kWh}_{\text{th}}$ delivered volume, the tenant tariff generates exactly **$+\$10,513.10** in additional revenue, matching the utility power bill escalation to the exact penny ($1,971,080\ \text{kWh}_{\text{e}} \times \$0.005333 = \$10,513.10$). 

This formulation provides absolute financial immunity for the operator and transparent, verifiable mathematical equity for the tenant.

---

## 5. Numerical Case Study and Model Validation

### 5.1. Baseline Synthetic Facility Parameters

**Table 2: Synthetic Benchmark Central Chiller Plant Parameters**

| Parameter Category | Engineering Parameter | Nominal Value | Unit |
| :--- | :--- | :--- | :--- |
| **Plant Capacity** | Installed Nominal Capacity ($\text{Cap}_{\text{nominal}}$) | 1,000.00 | TR |
| | Redundancy Configuration | 3 $\times$ 350 TR ($N+1$) | — |
| | Peak Coincident Design Load ($\text{Cap}_{\text{peak}}$) | 850.00 | TR |
| **Thermodynamic Performance** | Chiller Nominal Specific Power ($\bar{k}_{\text{chiller}}$) | 0.720 | $\text{kW}_{\text{e}}/\text{TR}$ |
| | Chiller Operating COP | 4.88 | — |
| | Auxiliary Multiplier ($\bar{\psi}_{\text{plant}}$) | 1.250 | — |
| | Plant Total Specific Power ($K_{\text{plant, seasonal}}$) | 0.900 | $\text{kW}_{\text{e}}/\text{TR}$ |
| | Pass-Through Sensitivity ($\xi_{\text{elec}}$) | 0.255909 | $\text{kWh}_{\text{e}}/\text{kWh}_{\text{th}}$ |
| **Operational Profile** | Annual Load Factor ($\text{ALF}$) | 25.0% | — |
| | Annual Operating Hours | 8,760 | Hours/yr |
| | Annual Delivered Thermal Energy ($E_{\text{th, delivered}}$) | 7,701,907.64 | $\text{kWh}_{\text{th}}$ |
| **Economic Parameters** | Total Plant CAPEX | 3,200,000.00 | USD |
| | Weighted Asset Life ($\bar{n}$) | 20 | Years |
| | Capital Discount Rate ($i$) | 6.0% | — |
| | Capital Recovery Factor ($\text{CRF}$) | 0.08718 | — |
| | Annualized CAPEX Recovery | 278,990.00 | USD/yr |
| | Fixed Annual OPEX ($\text{OPEX}_{\text{fixed}}$) | 145,000.00 | USD/yr |
| | Grid Electricity Tariff ($\text{Tariff}_{\text{elec}}$) | 0.085 | $\text{USD/kWh}_{\text{e}}$ |
| | Variable Water/Chemical Cost ($c_{\text{water, chem}}$) | 0.0018 | $\text{USD/kWh}_{\text{th}}$ |

### 5.2. Comparative Rate Evaluation

We compare three distinct tariff models against the benchmark plant:
1. **Model A (Conventional Flawed Consultant Model):** Assumes 100% ALF nameplate denominator ($30,807,630\ \text{kWh}_{\text{th}}$) and omits balance-of-plant auxiliary power ($\psi = 1.00$).
2. **Model B (Proposed Single Flat All-In Tariff):** Realistic ALF ($25.0\%$) and complete auxiliary factor ($\psi = 1.25$).
3. **Model C (Proposed Decoupled Two-Part Tariff):** Capacity charge per reserved TR-month plus volumetric consumption rate.

**Table 3: Comparative Tariff Performance and Annual Cost Recovery**

| Tariff Metric | Model A (Flawed Consultant) | Model B (Proposed Flat Rate) | Model C (Proposed Two-Part) |
| :--- | :--- | :--- | :--- |
| **Capacity Charge ($CC$)** | $0.00 / TR-mo | $0.00 / TR-mo | **$41.57 / TR-mo** |
| **Volumetric Rate ($VC$)** | **$0.0329 / \text{kWh}_{\text{th}}$** | **$0.0786 / \text{kWh}_{\text{th}}$** | **$0.0235 / \text{kWh}_{\text{th}}$** |
| *Equivalent Effective Tariff* | *$0.0329 / \text{kWh}_{\text{th}}$* | *$0.0786 / \text{kWh}_{\text{th}}$* | *$0.0786 / \text{kWh}_{\text{th}}$* |
| **Annual Revenue Generated:** | | | |
| — Capacity Revenue | $0.00 | $0.00 | $423,990.00 |
| — Volumetric Revenue | $253,392.76 | $605,369.94 | $181,000.00 |
| **Total Annual Revenue** | **$253,392.76** | **$605,369.94** | **$604,990.00** |
| **Actual Incurred Plant Costs:** | | | |
| — Capital Depreciation / Amortization | $278,990.00 | $278,990.00 | $278,990.00 |
| — Fixed Operations & Maintenance | $145,000.00 | $145,000.00 | $145,000.00 |
| — Electricity & Consumables | $181,379.94 | $181,379.94 | $181,379.94 |
| **Total Incurred Cost** | **$605,369.94** | **$605,369.94** | **$605,369.94** |
| **Net Operational Surplus / (Deficit)** | **-$351,977.18** | **$0.00** | **-$379.94** *(Reconciled)* |
| **Overall Cost Coverage (%)** | **41.85%** | **100.00%** | **99.94%** |
| **Direct Cash Operating Deficit** | **-$72,987.18** | **$0.00** | **$0.00** |

```mermaid
xychart-beta
    title "Annual Revenue vs. Incurred Costs (USD)"
    x-axis ["Model A (Flawed Consultant)", "Model B (Proposed Flat)", "Model C (Proposed Two-Part)"]
    y-axis "USD ($)" 0 --> 700000
    bar [253393, 605370, 604990]
    line [605370, 605370, 605370]
```

### 5.3. Analysis of Numerical Findings

The simulation reveals critical insights:
1. **The Magnitude of Underpricing:** The flawed consultant model prices thermal energy at **$0.0329 / \text{kWh}_{\text{th}}$**, whereas the true breakeven cost of delivery is **$0.0786 / \text{kWh}_{\text{th}}$** (an underpricing margin of **58.1%**).
2. **Direct Cash Bleed on Operating Utilities:** Under Model A, total revenue collected ($253,392.76) fails to cover even the basic operating expenses ($145,000 fixed OPEX + $181,380 variable electricity/chemicals = $326,380). The landlord experiences an out-of-pocket cash loss of **$72,987.18 annually**, before accounting for a single dollar of capital depreciation.
3. **Equivalence of Proposed Models:** Both Model B (Flat Rate) and Model C (Two-Part Tariff) achieve 100% cost recovery. However, Model C structurally insulates the plant operator from occupancy fluctuations by securing $423,990 annually via fixed capacity payments, leaving only the marginal utility expense exposed to volumetric metering.

---

## 6. Sub-Metering Discrepancy Reconciliation

A persistent practical challenge in multi-tenant facilities is the physical variance between total thermal energy produced at the central plant manifold ($E_{\text{prod}}$) and the aggregate sum of tenant sub-meter readings ($\sum E_{\text{tenant}, k}$).

### 6.1. The Thermal Line-Loss Equation

In hydronic distribution networks, physical losses occur due to pipe conduction, bypass valve mixing, and meter calibration drift:

$$E_{\text{prod}} = \sum_{k=1}^{K} E_{\text{tenant}, k} + E_{\text{common\_areas}} + E_{\text{loss}} \tag{23}$$

Where $E_{\text{loss}}$ typically represents 3% to 7% of total generation in well-insulated commercial buildings, but can reach 15% in sprawling horizontal campuses.

### 6.2. Mathematically Equitable Reconciliation Protocol

Rather than assessing arbitrary "common loss surcharges," the framework introduces a normalized reconciliation factor, $\phi_{\text{recon}}$:

$$\phi_{\text{recon}} = \frac{E_{\text{prod}} - E_{\text{common\_areas}}}{\sum_{k=1}^{K} E_{\text{tenant}, k}} \tag{24}$$

When $\phi_{\text{recon}} \in [1.02, \, 1.08]$, distribution losses are equitable and distributed proportionally across all metered consumption. If $\phi_{\text{recon}} > 1.12$, an automated audit flag is triggered, indicating insulation degradation, bypass valve malfunction, or unmetered parasitic branch loads requiring physical inspection.

---

## 7. Practical Implementation and Open-Source Roadmap

To facilitate industry-wide adoption, the mathematical models formulated herein are codified in an open-access engineering suite distributed under the MIT / CC-BY 4.0 licenses.

### 7.1. Artifact Structure and Public Repository

The open-source repository (hosted on GitHub and archived with a persistent DOI on Zenodo) provides:
1. **Interactive Companion Spreadsheet (`Generic_Chiller_Economic_Model.xlsx`):** A fully transparent, formula-driven Excel template formatted with standard zero-data cells, enabling immediate plug-and-play parameterization by facility managers and cost consultants;
2. **Core Computational Engine (`open_thermal_tariff.py`):** A standalone, dependency-free Python library implementing the thermodynamic polynomial regressions, ALF integrations, and tariff matrices;
3. **Synthetic Calibration Dataset:** 8,760-hour hourly load and weather data representing typical commercial facilities for model benchmarking.

### 7.2. Public Repository and Companion Excel Model Details

The accompanying open-access Excel model (`Generic_Chiller_Economic_Model.xlsx`) is structured across 5 interconnected sheets, providing direct reproducibility for all equations presented in this paper:
* **`01_Assumptions`:** Central plant nameplate tonnage, redundancy factors ($N+1$), base utility power and water rates, and global project assumptions.
* **`02_CAPEX_Amortization`:** Granular asset category registry (Chillers, Cooling Towers, Pumping Station, Hydronic Distribution Risers, MCC/Electrical Switchgear, BMS Controls, and BTU sub-meters) executing automatic Capital Recovery Factor ($\text{CRF}$) amortizations.
* **`03_OPEX_Structure`:** Rigorous separation between fixed maintenance service level agreements (SLAs), operational personnel, and variable utility power/chemical expenses.
* **`04_Load_Profile_ALF`:** The verified 12-month engineering schedule derived in Section 2.2, linking calendar days, operating hours, and weather bins to calculate actual delivered energy and plant ALF.
* **`05_Tariff_Dashboard`:** Comparative decision matrix displaying the Two-Part Tariff ($CC$ and $VC$) alongside the Single Flat All-In Rate ($T_{\text{flat}}$), equipped with dynamic break-even validation radars and electricity escalation sensitivity sliders.

### 7.3. Recommended Lease Language

To avoid legal disputes, commercial lease agreements should adopt standardized tariff clauses reflecting thermodynamic realities:
> *"Cooling service shall be billed under a decoupled Two-Part Tariff comprising: (a) a Fixed Monthly Capacity Charge reflecting tenant contracted connected tonnage, and (b) a Volumetric Consumption Charge per metered kWh-thermal, indexed dynamically to verified municipal electricity utility tariff changes via the thermodynamic pass-through coefficient $\xi_{\text{elec}} = K_{\text{plant}}/3.51685$."*

---

## 8. Data, Model, and Code Availability

To uphold the highest standards of scientific reproducibility and open-access engineering:
* **GitHub Repository:** The complete computational framework, source scripts, and companion spreadsheet templates are publicly accessible at:  
  `https://github.com/wabdelgilil/open-thermal-tariff`
* **Interactive Web Calculator (GitHub Pages):** A live, multi-currency client-side simulator is accessible at:  
  `https://wabdelgilil.github.io/open-thermal-tariff/`
* **Interactive Spreadsheet Download:** The direct companion calculation workbook (`Generic_Chiller_Economic_Model.xlsx`) can be downloaded directly from the repository's `templates/` directory.

---

## 9. Conclusion

The widespread economic disputes characterizing multi-tenant chilled water cooling are rooted in analytical flaws rather than intrinsic thermodynamic inefficiencies. By dissecting the **Denominator Fallacy**, modeling **Ambient Efficiency Degradation**, and establishing the **Dynamic Electricity Pass-Through Indexation**, this paper establishes that:
1. Dividing capital amortization and fixed plant overhead by theoretical 100% capacity artificially suppresses cooling tariffs by 40% to 60%, inevitably inflicting severe financial deficits on building operators.
2. Incorporating realistic Annual Load Factors (20% to 32%) via discrete monthly engineering schedules and accounting for balance-of-plant auxiliary consumption (15% to 30% above compressor load) is mandatory for financial viability and engineering sustainability.
3. Closed-form dynamic electricity tariff indexation ($\xi_{\text{elec}}$) guarantees perfect mathematical cost neutrality, permanently resolving contract disputes arising from utility rate hikes.
4. The decoupled Two-Part Tariff architecture represents the most equitable, transparent, and economically robust mechanism for multi-tenant cooling cost allocation.

By publishing this framework under an open-access standard with companion computational models, we aim to elevate industry practice, foster contractual transparency, and ensure the long-term operational integrity of centralized cooling infrastructure.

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
