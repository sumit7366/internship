"""
Week 3 - Individual Income Tax Computation Simulator
Sumit Kumar | YuvaIntern | Virtual Income Tax Analysis Intern
Task: Simulate tax computation for Mr. Arjun Mehta (AY 2025-26)
"""

def compute_hra_exemption(basic: float, hra_received: float,
                           rent_paid: float, metro: bool = False) -> float:
    """
    HRA exemption = minimum of:
    1. Actual HRA received
    2. 50% (metro) or 40% (non-metro) of basic salary
    3. Rent paid minus 10% of basic salary
    """
    city_pct = 0.50 if metro else 0.40
    exemption = min(
        hra_received,
        basic * city_pct,
        max(0, rent_paid - basic * 0.10)
    )
    return exemption

def compute_ltcg_equity_tax(gain: float, exemption_limit: float = 100000) -> float:
    """LTCG on equity MF/shares taxed at 10% above ₹1 lakh."""
    taxable_gain = max(0, gain - exemption_limit)
    return taxable_gain * 0.10

def compute_old_regime_tax(taxable_income: float) -> float:
    """Individual tax slabs (Old Regime, FY 2024-25, age < 60)."""
    brackets = [
        (250000, 0.00),
        (250000, 0.05),   # 2.5L to 5L
        (500000, 0.20),   # 5L to 10L
        (float("inf"), 0.30),
    ]
    thresholds = [0, 250000, 500000, 1000000]
    tax = 0.0
    for i, (thresh, rate) in enumerate(brackets):
        if i == 0:
            continue
        lower = thresholds[i - 1]
        upper = thresholds[i] if i < len(thresholds) else float("inf")
        if taxable_income <= lower:
            break
        slab_income = min(taxable_income, upper) - lower
        tax += slab_income * rate
    return tax

class TaxpayerMehta:
    def __init__(self):
        # Income sources
        self.basic = 960000
        self.hra_received = 240000
        self.special_allowance = 120000
        self.savings_interest = 18500
        self.fd_interest = 45000
        self.ltcg_equity = 110000
        self.rent_paid_annual = 216000  # ₹18,000/month, Pune (non-metro)

        # Deductions
        self.sec_80c = 150000    # ELSS + PPF + LIC
        self.sec_80d = 25000     # Health insurance premium
        self.tds_deducted = 168000

    def compute(self):
        # Gross salary components
        hra_exemption = compute_hra_exemption(
            self.basic, self.hra_received, self.rent_paid_annual, metro=False)
        taxable_hra = self.hra_received - hra_exemption

        gross_salary = (self.basic + taxable_hra + self.special_allowance)
        std_deduction = 50000
        net_salary = gross_salary - std_deduction

        # Other income
        savings_interest_taxable = max(0, self.savings_interest - 10000)  # 80TTA cap
        other_income = savings_interest_taxable + self.fd_interest

        gross_total = net_salary + other_income  # LTCG treated separately
        deductions = self.sec_80c + self.sec_80d + min(self.savings_interest, 10000)
        net_taxable = gross_total - deductions

        # Tax computation
        normal_tax = compute_old_regime_tax(net_taxable)
        ltcg_tax = compute_ltcg_equity_tax(self.ltcg_equity)
        total_tax_before_cess = normal_tax + ltcg_tax
        cess = total_tax_before_cess * 0.04
        total_tax = total_tax_before_cess + cess
        net_payable = total_tax - self.tds_deducted

        print("=== Mr. Arjun Mehta — Tax Computation (AY 2025-26) ===\n")
        print(f"Basic Salary:              ₹{self.basic:>10,.0f}")
        print(f"HRA Exemption:             ₹{hra_exemption:>10,.0f} (exempt)")
        print(f"Special Allowance:         ₹{self.special_allowance:>10,.0f}")
        print(f"Less: Standard Deduction:  ₹{std_deduction:>10,.0f}")
        print(f"FD Interest:               ₹{self.fd_interest:>10,.0f}")
        print(f"Savings Interest (taxable):₹{savings_interest_taxable:>10,.0f}")
        print(f"{'─'*45}")
        print(f"Gross Total Income:        ₹{gross_total:>10,.0f}")
        print(f"Less: Deductions (80C+80D+80TTA): ₹{deductions:>6,.0f}")
        print(f"Net Taxable Income:        ₹{net_taxable:>10,.0f}")
        print(f"\nNormal Tax:                ₹{normal_tax:>10,.0f}")
        print(f"LTCG Tax (10%):            ₹{ltcg_tax:>10,.0f}")
        print(f"Health & Ed Cess (4%):     ₹{cess:>10,.0f}")
        print(f"TOTAL TAX LIABILITY:       ₹{total_tax:>10,.0f}")
        print(f"Less: TDS:                 ₹{self.tds_deducted:>10,.0f}")
        print(f"NET TAX PAYABLE:           ₹{net_payable:>10,.0f}")

        return {
            "net_taxable": net_taxable,
            "total_tax": round(total_tax, 0),
            "net_payable": round(net_payable, 0)
        }

if __name__ == "__main__":
    t = TaxpayerMehta()
    t.compute()
