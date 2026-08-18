"""
Week 4 - New Tax Regime Policy Impact Analyzer
Sumit Kumar | YuvaIntern | Virtual Income Tax Analysis Intern
Task: Analyze impact of India's New Income Tax Regime (Section 115BAC)
"""

OLD_SLABS = [
    (0, 250000, 0.00),
    (250001, 500000, 0.05),
    (500001, 1000000, 0.20),
    (1000001, float("inf"), 0.30),
]

NEW_SLABS = [
    (0, 300000, 0.00),
    (300001, 600000, 0.05),
    (600001, 900000, 0.10),
    (900001, 1200000, 0.15),
    (1200001, 1500000, 0.20),
    (1500001, float("inf"), 0.30),
]

def compute_slab_tax(income: float, slabs: list) -> float:
    tax = 0.0
    for low, high, rate in slabs:
        if income <= low:
            break
        taxable = min(income, high) - low
        tax += taxable * rate
    return round(tax, 2)

def apply_rebate_87a(tax: float, income: float, regime: str) -> float:
    """Rebate u/s 87A: old regime up to ₹5L (rebate ₹12,500), new regime up to ₹7L (rebate ₹25,000)."""
    if regime == "old" and income <= 500000:
        return max(0, tax - 12500)
    if regime == "new" and income <= 700000:
        return max(0, tax - 25000)
    return tax

def net_tax(income: float, regime: str,
            deductions_old: float = 0, std_ded: float = 50000) -> float:
    """Net tax after applicable deductions and rebate."""
    if regime == "old":
        taxable = max(0, income - deductions_old - std_ded)
        t = compute_slab_tax(taxable, OLD_SLABS)
        t = apply_rebate_87a(t, taxable, "old")
    else:
        taxable = max(0, income - std_ded)   # only std deduction in new regime
        t = compute_slab_tax(taxable, NEW_SLABS)
        t = apply_rebate_87a(t, taxable, "new")
    return round(t * 1.04, 2)   # + 4% cess

def better_regime(income: float, deductions_old: float = 150000) -> str:
    old = net_tax(income, "old", deductions_old)
    new = net_tax(income, "new")
    if old < new:
        return "Old Regime"
    elif new < old:
        return "New Regime"
    return "Equal"

def breakeven_deduction(income: float) -> float:
    """Find deduction level at which both regimes give equal tax."""
    for d in range(0, 500000, 1000):
        if net_tax(income, "old", d) <= net_tax(income, "new"):
            return d
    return 500000

def policy_impact_report():
    print("=== New Tax Regime Policy Impact Analysis (Week 4) ===\n")
    print(f"{'Income (₹)':>15} {'Old Regime Tax':>18} {'New Regime Tax':>18} {'Better':>15}")
    print("-" * 70)
    for income in [300000, 500000, 700000, 1000000, 1200000, 1500000, 2000000, 3000000]:
        old = net_tax(income, "old", deductions_old=150000)
        new = net_tax(income, "new")
        better = better_regime(income, 150000)
        print(f"{income:>15,.0f} {old:>18,.0f} {new:>18,.0f} {better:>15}")

    print("\n=== Breakeven Deduction Analysis ===")
    print("(Deduction level at which Old Regime = New Regime)")
    print(f"{'Income (₹)':>15} {'Breakeven Deduction (₹)':>25}")
    print("-" * 45)
    for income in [700000, 1000000, 1200000, 1500000, 2000000]:
        be = breakeven_deduction(income)
        print(f"{income:>15,.0f} {be:>25,.0f}")

    print("\n=== Key Policy Findings ===")
    findings = [
        "Income <= ₹7L: New regime effectively zero tax (87A rebate)",
        "Income ₹7L-15L: New regime better if deductions < breakeven",
        "Income > ₹15L with home loan + 80C: Old regime often wins",
        "Surcharge cap at 25% in new regime benefits ultra-HNI",
        "Simplification benefit: no investment proofs needed",
    ]
    for f in findings:
        print(f"  • {f}")

if __name__ == "__main__":
    policy_impact_report()
