"""
OpenThermalTariff — Core Computational Engine
Open-Source Thermodynamic-Economic Allocation Framework for Central Chiller Plants.

License: MIT License
Repository: https://github.com/wabdelgilil/open-thermal-tariff
"""

from dataclasses import dataclass, field
from typing import List, Dict, Tuple

THERMAL_KW_PER_TR = 3.5168528

@dataclass
class AssetCategory:
    name: str
    cost: float
    life_years: int
    salvage_value: float = 0.0

    def capital_recovery_factor(self, discount_rate: float) -> float:
        if discount_rate <= 0:
            return 1.0 / self.life_years
        i = discount_rate
        n = self.life_years
        return (i * ((1.0 + i) ** n)) / (((1.0 + i) ** n) - 1.0)

    def annual_amortization(self, discount_rate: float) -> float:
        crf = self.capital_recovery_factor(discount_rate)
        return self.cost * crf

@dataclass
class MonthlySchedule:
    month_name: str
    calendar_days: int
    daily_run_hours: float
    average_load_ratio: float

@dataclass
class CentralChillerPlant:
    name: str = "Generic 1,000 TR Commercial Plant"
    currency: str = "USD"
    nominal_capacity_tr: float = 1000.0
    peak_coincident_load_tr: float = 850.0
    nominal_chiller_kw_per_tr: float = 0.720
    auxiliary_multiplier: float = 1.250
    electricity_tariff: float = 0.0850 # Currency per kWh_e
    water_chem_cost_per_kwh_th: float = 0.0018
    discount_rate_wacc: float = 0.060
    
    capex_assets: List[AssetCategory] = field(default_factory=list)
    fixed_opex_annual: float = 145000.0
    monthly_schedule: List[MonthlySchedule] = field(default_factory=list)

    def __post_init__(self):
        if not self.capex_assets:
            self.capex_assets = [
                AssetCategory("Chillers (3x Units)", 1450000.0, 20),
                AssetCategory("Cooling Towers & Condenser Loops", 380000.0, 15),
                AssetCategory("Pumping Station (Primary & Secondary)", 320000.0, 15),
                AssetCategory("Hydronic Piping & Risers", 520000.0, 25),
                AssetCategory("MCC Switchgear & BMS Automation", 350000.0, 15),
                AssetCategory("Tenant BTU Sub-Meters", 180000.0, 10),
            ]
        if not self.monthly_schedule:
            self.monthly_schedule = [
                MonthlySchedule("January", 31, 10.0, 62000.0 / (self.peak_coincident_load_tr * 31 * 10.0)),
                MonthlySchedule("February", 28, 10.5, 68000.0 / (self.peak_coincident_load_tr * 28 * 10.5)),
                MonthlySchedule("March", 31, 12.0, 125000.0 / (self.peak_coincident_load_tr * 31 * 12.0)),
                MonthlySchedule("April", 30, 13.0, 172000.0 / (self.peak_coincident_load_tr * 30 * 13.0)),
                MonthlySchedule("May", 31, 14.0, 238000.0 / (self.peak_coincident_load_tr * 31 * 14.0)),
                MonthlySchedule("June", 30, 15.0, 262000.0 / (self.peak_coincident_load_tr * 30 * 15.0)),
                MonthlySchedule("July", 31, 16.0, 344000.0 / (self.peak_coincident_load_tr * 31 * 16.0)),
                MonthlySchedule("August", 31, 16.0, 348000.0 / (self.peak_coincident_load_tr * 31 * 16.0)),
                MonthlySchedule("September", 30, 14.5, 248000.0 / (self.peak_coincident_load_tr * 30 * 14.5)),
                MonthlySchedule("October", 31, 13.0, 162000.0 / (self.peak_coincident_load_tr * 31 * 13.0)),
                MonthlySchedule("November", 30, 11.5, 95000.0 / (self.peak_coincident_load_tr * 30 * 11.5)),
                MonthlySchedule("December", 31, 10.0, 65991.0 / (self.peak_coincident_load_tr * 31 * 10.0)),
            ]

    @property
    def total_plant_kw_per_tr(self) -> float:
        return self.nominal_chiller_kw_per_tr * self.auxiliary_multiplier

    @property
    def plant_system_cop(self) -> float:
        return THERMAL_KW_PER_TR / self.total_plant_kw_per_tr

    @property
    def pass_through_sensitivity(self) -> float:
        """Physical ratio of electrical energy to delivered thermal energy: xi = K_plant / 3.51685"""
        return self.total_plant_kw_per_tr / THERMAL_KW_PER_TR

    def calculate_annual_delivered_thermal_energy(self) -> Tuple[float, float]:
        """Returns (annual_delivered_kwh_th, annual_delivered_ton_hours)"""
        tot_ton_hours = 0.0
        for m in self.monthly_schedule:
            m_ton_hours = self.peak_coincident_load_tr * m.average_load_ratio * m.daily_run_hours * m.calendar_days
            tot_ton_hours += m_ton_hours
        tot_kwh_th = tot_ton_hours * THERMAL_KW_PER_TR
        return tot_kwh_th, tot_ton_hours

    def calculate_alf(self) -> float:
        """Evaluates verified Annual Load Factor (ALF)"""
        tot_kwh_th, _ = self.calculate_annual_delivered_thermal_energy()
        theoretical_max_kwh_th = self.nominal_capacity_tr * 8760.0 * THERMAL_KW_PER_TR
        return tot_kwh_th / theoretical_max_kwh_th

    def calculate_capex_totals(self) -> Tuple[float, float]:
        """Returns (total_capex, annualized_amortization)"""
        tot_c = sum(a.cost for a in self.capex_assets)
        tot_ann = sum(a.annual_amortization(self.discount_rate_wacc) for a in self.capex_assets)
        return tot_c, tot_ann

    def calculate_annual_opex(self) -> Tuple[float, float, float]:
        """Returns (fixed_opex, variable_opex, total_opex)"""
        tot_kwh_th, tot_trh = self.calculate_annual_delivered_thermal_energy()
        plant_kwh_e = tot_trh * self.total_plant_kw_per_tr
        elec_cost = plant_kwh_e * self.electricity_tariff
        water_chem_cost = tot_kwh_th * self.water_chem_cost_per_kwh_th
        var_opex = elec_cost + water_chem_cost
        return self.fixed_opex_annual, var_opex, self.fixed_opex_annual + var_opex

    def calculate_tariffs(self) -> Dict[str, float]:
        """Evaluates and compares Model A, Model B, and Model C"""
        tot_kwh_th, _ = self.calculate_annual_delivered_thermal_energy()
        theoretical_max_kwh_th = self.nominal_capacity_tr * 8760.0 * THERMAL_KW_PER_TR
        _, ann_capex = self.calculate_capex_totals()
        fixed_opex, var_opex, tot_opex = self.calculate_annual_opex()
        total_incurred_cost = ann_capex + tot_opex

        # Model A: Flawed Consultant Model
        # Assumes theoretical 100% capacity denominator and no auxiliary power
        var_opex_flawed = (theoretical_max_kwh_th / THERMAL_KW_PER_TR) * self.nominal_chiller_kw_per_tr * self.electricity_tariff
        model_a_unit_rate = (ann_capex + fixed_opex + var_opex_flawed) / theoretical_max_kwh_th
        model_a_annual_rev = model_a_unit_rate * tot_kwh_th
        model_a_net_balance = model_a_annual_rev - total_incurred_cost
        model_a_cash_deficit = model_a_annual_rev - tot_opex

        # Model B: Proposed Single Flat All-In Rate
        model_b_unit_rate = total_incurred_cost / tot_kwh_th
        model_b_annual_rev = model_b_unit_rate * tot_kwh_th

        # Model C: Proposed Decoupled Two-Part Tariff
        capacity_charge_monthly = (ann_capex + fixed_opex) / (12.0 * self.peak_coincident_load_tr)
        volumetric_rate = var_opex / tot_kwh_th
        model_c_annual_cap_rev = capacity_charge_monthly * 12.0 * self.peak_coincident_load_tr
        model_c_annual_vol_rev = volumetric_rate * tot_kwh_th
        model_c_total_rev = model_c_annual_cap_rev + model_c_annual_vol_rev

        return {
            "alf": self.calculate_alf(),
            "delivered_energy_kwh_th": tot_kwh_th,
            "total_incurred_cost": total_incurred_cost,
            # Model A
            "model_a_unit_rate": model_a_unit_rate,
            "model_a_annual_rev": model_a_annual_rev,
            "model_a_net_balance": model_a_net_balance,
            "model_a_cash_deficit": model_a_cash_deficit,
            # Model B
            "model_b_unit_rate": model_b_unit_rate,
            "model_b_annual_rev": model_b_annual_rev,
            # Model C
            "model_c_capacity_charge_monthly": capacity_charge_monthly,
            "model_c_volumetric_rate": volumetric_rate,
            "model_c_total_rev": model_c_total_rev,
            # Sensitivity
            "pass_through_sensitivity_xi": self.pass_through_sensitivity,
        }

    def simulate_electricity_escalation(self, new_electricity_tariff: float) -> Dict[str, float]:
        """Calculates dynamic tariff adjustment under utility electricity escalation"""
        delta_p = new_electricity_tariff - self.electricity_tariff
        xi = self.pass_through_sensitivity
        delta_t = delta_p * xi
        
        tot_kwh_th, tot_trh = self.calculate_annual_delivered_thermal_energy()
        plant_kwh_e = tot_trh * self.total_plant_kw_per_tr
        
        delta_power_bill = delta_p * plant_kwh_e
        delta_revenue = delta_t * tot_kwh_th
        net_variance = delta_revenue - delta_power_bill

        return {
            "delta_p": delta_p,
            "delta_t": delta_t,
            "delta_power_bill": delta_power_bill,
            "delta_revenue": delta_revenue,
            "net_variance": net_variance, # Verified 0.00
        }

if __name__ == "__main__":
    plant = CentralChillerPlant()
    results = plant.calculate_tariffs()
    
    print("=" * 70)
    print("OpenThermalTariff Reference Engine — Synthetic 1,000 TR Verification")
    print("=" * 70)
    print(f"Plant ALF: {results['alf']*100:.2f}% (Delivered: {results['delivered_energy_kwh_th']:,.2f} kWh_th)")
    print(f"Total Incurred Plant Cost: ${results['total_incurred_cost']:,.2f}")
    print("-" * 70)
    print(f"Model A (Flawed Consultant): ${results['model_a_unit_rate']:.4f}/kWh_th -> Annual Deficit: ${results['model_a_net_balance']:,.2f}")
    print(f"Model A Direct Cash Bleed:   ${results['model_a_cash_deficit']:,.2f}")
    print(f"Model B (Proposed Flat Rate): ${results['model_b_unit_rate']:.4f}/kWh_th -> Full Cost Recovery: 100.0%")
    print(f"Model C (Two-Part Tariff):    CC: ${results['model_c_capacity_charge_monthly']:.2f}/TR-mo | VC: ${results['model_c_volumetric_rate']:.4f}/kWh_th")
    print(f"Pass-Through Sensitivity ξ:   {results['pass_through_sensitivity_xi']:.6f} kWh_e / kWh_th")
    
    # Test escalation
    sim = plant.simulate_electricity_escalation(0.090333)
    print("-" * 70)
    print(f"Electricity Escalation Test: ΔP = +${sim['delta_p']:.6f} -> ΔTariff = +${sim['delta_t']:.6f}")
    print(f"ΔPower Bill = ${sim['delta_power_bill']:,.2f} | ΔRevenue = ${sim['delta_revenue']:,.2f}")
    print(f"Net Variance on Operator: ${sim['net_variance']:.2f} (Verified Perfect Neutrality)")
    print("=" * 70)
