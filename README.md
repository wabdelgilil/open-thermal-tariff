# OpenThermalTariff

> **An Open-Source Thermodynamic-Economic Allocation Framework for Centralized Chiller Plant Operations in Multi-Tenant Commercial Buildings**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Paper DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24888287.svg)](https://doi.org/10.5281/zenodo.24888287)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24887785.svg)](https://doi.org/10.5281/zenodo.24887785)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0000--7473--9877-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0000-7473-9877)
[![GitHub Pages](https://img.shields.io/badge/Live-Interactive_Web_App-teal)](https://wabdelgilil.github.io/open-thermal-tariff/)

---

## Overview

Centralized chilled water systems and localized district cooling plants provide superior thermodynamic efficiency compared to decentralized direct expansion (DX) units. However, allocating central cooling costs across autonomous tenants remains one of the most contentious friction points in commercial facility asset management.

**OpenThermalTariff** is an open-access engineering and economic framework that resolves the structural financial deficits caused by the **"Denominator Fallacy"**—the pervasive industry practice of dividing fixed plant overhead by theoretical 100% capacity (8,760 hours/year) rather than actual delivered annual energy (typically 20% to 32% Annual Load Factor in warm climates).

### Key Features
* **Universal Multi-Currency Architecture:** Supports any currency (USD, SAR, AED, EUR, GBP, etc.) across spreadsheets, Python models, and the web app.
* **Discrete 12-Month Engineering ALF Model:** Month-by-month calculation linking operating hours, calendar days, and weather bins.
* **Balance-of-Plant Auxiliary Multiplier ($\psi_{\text{plant}}$):** Accurately accounts for distribution pumping, cooling towers, and water treatment (+18% to +28% above compressor power).
* **Decoupled Two-Part Tariff ($T_{\text{2P}}$):** Separates fixed Capital Recovery Factor ($CRF$) amortizations into a monthly capacity charge ($/TR/month) and volumetric energy consumption ($/kWh_th).
* **Dynamic Electricity Tariff Indexation:** Closed-form thermodynamic pass-through coefficient ($\xi_{\text{elec}} = K_{\text{plant}} / 3.51685$) that automatically adjusts thermal cooling tariffs with utility electricity hikes, guaranteeing zero cash deficit and zero contract disputes.

---

## Repository Structure

```text
open_thermal_tariff/
├── index.html                 <-- Interactive GitHub Pages web app (Client-side, zero build)
├── open_thermal_tariff.py     <-- Pure Python reference computation engine
├── templates/
│   └── Generic_Chiller_Economic_Model.xlsx <-- Universal multi-currency Excel model (5 sheets)
├── docs/
│   ├── A_Thermodynamic_Economic_Allocation_Framework_for_Centralized_Chillers.pdf
│   ├── A_Thermodynamic_Economic_Allocation_Framework_for_Centralized_Chillers.docx
│   └── A_Thermodynamic_Economic_Allocation_Framework_for_Centralized_Chillers.md
├── LICENSE                    <-- MIT License
└── README.md                  <-- Project documentation
```

---

## Quick Start & Usage

### 1. Interactive Web Calculator (GitHub Pages)
The web calculator runs 100% client-side with zero dependencies:
* Host via GitHub Pages: Go to **Settings > Pages > Source: Deploy from a branch (`main` / root)**.
* Live demo allows real-time slider manipulation of plant tonnage, auxiliary multipliers, grid power rates, and electricity escalation sensitivity.

### 2. Universal Excel Template (`templates/Generic_Chiller_Economic_Model.xlsx`)
A formula-driven, transparent calculation model pre-configured with a synthetic 1,000-TR commercial benchmark:
* **`01_Assumptions`:** Set your project currency (e.g. `USD`, `SAR`, `AED`), plant capacity, and utility tariffs.
* **`02_CAPEX_Amortization`:** Equipment registry calculating capital recovery factors (CRF) and annual depreciation.
* **`03_OPEX_Structure`:** Fixed maintenance overhead separated from volumetric utility expenses.
* **`04_Load_Profile_ALF`:** 12-month temperature-bin schedule evaluating the true Annual Load Factor.
* **`05_Tariff_Dashboard`:** Two-Part vs. Flat Rate comparison with break-even radars.

### 3. Python Core Engine (`open_thermal_tariff.py`)
Run the Python reference engine directly without external dependencies:

```bash
python open_thermal_tariff.py
```

```python
from open_thermal_tariff import CentralChillerPlant

plant = CentralChillerPlant(
    nominal_capacity_tr=1000.0,
    peak_coincident_load_tr=850.0,
    nominal_chiller_kw_per_tr=0.720,
    auxiliary_multiplier=1.250,
    electricity_tariff=0.0850,
    currency="USD"
)

results = plant.calculate_tariffs()
print(f"Verified ALF: {results['alf']*100:.2f}%")
print(f"Two-Part Capacity Charge: ${results['model_c_capacity_charge_monthly']:.2f}/TR-month")
print(f"Two-Part Volumetric Rate: ${results['model_c_volumetric_rate']:.4f}/kWh_th")
```

---

## Citation & Academic Reference

If you utilize this framework or companion models in your facility management models, engineering audits, or research publications, please cite the accompanying whitepaper:

```bibtex
@misc{abdelgilil2026open_thermal_tariff_paper,
  author       = {Abdelgilil, Wael},
  title        = {A Thermodynamic-Economic Allocation Framework for Centralized Chiller Plant Operations in Multi-Tenant Commercial Buildings: Mitigating the Denominator Fallacy},
  publisher    = {Zenodo},
  year         = {2026},
  month        = dec,
  doi          = {10.5281/zenodo.24888287},
  url          = {https://doi.org/10.5281/zenodo.24888287}
}
```

---

## License

This project is licensed under the [MIT License](LICENSE).  
The technical whitepaper documentation in `docs/` is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
