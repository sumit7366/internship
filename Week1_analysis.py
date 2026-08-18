"""
Week 1 - Income Tax Framework Analysis
Sumit Kumar | YuvaIntern | Virtual Income Tax Analysis Intern
Task: Compare income tax frameworks across India, USA, UK
"""

# Tax bracket data for three jurisdictions (FY 2024-25)
TAX_BRACKETS = {
    "India_Old": [
        (0, 250000, 0.00),
        (250001, 500000, 0.05),
        (500001, 1000000, 0.20),
        (1000001, float("inf"), 0.30),
    ],
    "India_New": [
        (0, 300000, 0.00),
        (300001, 600000, 0.05),
        (600001, 900000, 0.10),
        (900001, 1200000, 0.15),
        (1200001, 1500000, 0.20),
        (1500001, float("inf"), 0.30),
    ],
    "USA_Federal": [
        (0, 11600, 0.10),
        (11601, 47150, 0.12),
        (47151, 100525, 0.22),
        (100526, 191950, 0.24),
        (191951, 243725, 0.32),
        (243726, 609350, 0.35),
        (609351, float("inf"), 0.37),
    ],
    "UK": [
        (0, 12570, 0.00),
        (12571, 50270, 0.20),
        (50271, 125140, 0.40),
        (125141, float("inf"), 0.45),
    ],
}

def compute_tax(income: float, regime: str) -> float:
    """Compute tax for given income under specified regime."""
    brackets = TAX_BRACKETS[regime]
    tax = 0.0
    for low, high, rate in brackets:
        if income <= low:
            break
        taxable = min(income, high) - low
        tax += taxable * rate
    return round(tax, 2)

def effective_tax_rate(income: float, regime: str) -> float:
    """Return effective tax rate as percentage."""
    tax = compute_tax(income, regime)
    return round((tax / income) * 100, 2) if income > 0 else 0.0

def compare_all_regimes(income: float) -> dict:
    """Compare tax across all regimes for a given income (converted to INR)."""
    results = {}
    for regime in TAX_BRACKETS:
        tax = compute_tax(income, regime)
        etr = effective_tax_rate(income, regime)
        results[regime] = {"tax": tax, "effective_rate_pct": etr}
    return results

def print_comparison_table(income: float):
    print(f"\nIncome: {income:,.0f}")
    print(f"{'Regime':<20} {'Tax':>15} {'Eff. Rate %':>12}")
    print("-" * 50)
    results = compare_all_regimes(income)
    for regime, data in results.items():
        print(f"{regime:<20} {data['tax']:>15,.2f} {data['effective_rate_pct']:>11.2f}%")

if __name__ == "__main__":
    print("=== Income Tax Framework Comparison (Week 1) ===")
    for income in [500000, 1000000, 1500000, 2000000]:
        print_comparison_table(income)
    print("\nNote: USD/GBP amounts compared in INR terms for illustration only.")
    print("Actual cross-currency comparison requires PPP conversion.")
