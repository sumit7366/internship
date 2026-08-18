"""
Week 2 - Strategic Tax Planning Simulator
Sumit Kumar | YuvaIntern | Virtual Income Tax Analysis Intern
Task: Model tax-saving strategies for hypothetical firm TechSolve Pvt. Ltd.
"""

class TaxPlanningScenario:
    """Models tax position for TechSolve Pvt. Ltd. (FY 2024-25)"""

    def __init__(self):
        self.gross_income = 8_00_00_000      # ₹8 crore turnover
        self.business_profit = 1_20_00_000   # ₹1.2 crore net profit (pre-deductions)
        self.new_employees = 12              # hired during year (for 80JJAA)
        self.avg_salary_new = 3_60_000       # avg annual salary new hires
        self.export_income = 40_00_000       # SEZ eligible export income
        self.asset_value = 25_00_000         # assets eligible for depreciation
        self.rd_expenditure = 5_00_000       # R&D spend u/s 35

    def deduction_80jjaa(self) -> float:
        """30% of additional wages for 3 years for new employees."""
        additional_wages = self.new_employees * self.avg_salary_new
        return additional_wages * 0.30

    def deduction_10aa(self) -> float:
        """SEZ export income exemption (100% for eligible units)."""
        return self.export_income

    def deduction_depreciation(self) -> float:
        """Accelerated depreciation at 40% for computers/IT equipment."""
        return self.asset_value * 0.40

    def deduction_35(self) -> float:
        """Section 35: 100% deduction on R&D revenue expenditure."""
        return self.rd_expenditure

    def total_deductions(self) -> dict:
        d = {
            "80JJAA (New Employment)": self.deduction_80jjaa(),
            "10AA (SEZ Export)": self.deduction_10aa(),
            "Section 32 (Depreciation)": self.deduction_depreciation(),
            "Section 35 (R&D)": self.deduction_35(),
        }
        return d

    def tax_without_planning(self, rate: float = 0.22) -> float:
        """Base corporate tax at 22% (Section 115BAA)."""
        return self.business_profit * rate * 1.04  # + 4% health cess

    def tax_with_planning(self, rate: float = 0.22) -> float:
        deductions = sum(self.total_deductions().values())
        taxable = max(0, self.business_profit - deductions)
        return taxable * rate * 1.04

    def saving(self) -> float:
        return self.tax_without_planning() - self.tax_with_planning()

    def report(self):
        print("=== TechSolve Pvt. Ltd. — Strategic Tax Planning (Week 2) ===\n")
        print("Deductions Available:")
        for name, amount in self.total_deductions().items():
            print(f"  {name:<35} ₹{amount:>12,.0f}")
        print(f"  {'Total Deductions':<35} ₹{sum(self.total_deductions().values()):>12,.0f}")
        print()
        print(f"Tax without planning:  ₹{self.tax_without_planning():>12,.0f}")
        print(f"Tax with planning:     ₹{self.tax_with_planning():>12,.0f}")
        print(f"Estimated Tax Saving:  ₹{self.saving():>12,.0f}")
        pct = (self.saving() / self.tax_without_planning()) * 100
        print(f"Saving as % of base tax: {pct:.1f}%")

        print("\nRisk Assessment:")
        for strategy, risk in [
            ("80JJAA", "LOW — straight deduction, well-documented"),
            ("10AA SEZ", "LOW — requires SEZ registration certification"),
            ("Depreciation", "LOW — standard provision"),
            ("R&D (Sec 35)", "MEDIUM — requires scientific R&D proof"),
        ]:
            print(f"  {strategy:<20} {risk}")

if __name__ == "__main__":
    scenario = TaxPlanningScenario()
    scenario.report()
