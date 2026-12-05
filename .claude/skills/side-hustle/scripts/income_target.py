#!/usr/bin/env python3
"""Gross revenue needed for a sole trader to net a target income (AUD).

Planning estimate only. Resident rates, ignores deductions, offsets, super and HELP.
Rates default to FY2026-27. Override with --brackets if the law changes.
"""
import argparse

# (upper bound of bracket, marginal rate)
BRACKETS_FY27 = [(18200, 0.0), (45000, 0.15), (135000, 0.30), (190000, 0.37), (float("inf"), 0.45)]
MEDICARE = 0.02


def tax(income, brackets):
    t, lower = 0.0, 0.0
    for upper, rate in brackets:
        if income > lower:
            t += (min(income, upper) - lower) * rate
        lower = upper
    return t + income * MEDICARE


def net(income, brackets, expense_ratio):
    profit = income * (1 - expense_ratio)
    return profit - tax(profit, brackets)


def gross_for_net(target_annual, brackets, expense_ratio):
    lo, hi = 0.0, 2_000_000.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if net(mid, brackets, expense_ratio) < target_annual:
            lo = mid
        else:
            hi = mid
    return hi


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--net", type=float, required=True, help="target net income per month (AUD)")
    p.add_argument("--expenses", type=float, default=0.10, help="business expenses as share of revenue (default 0.10)")
    p.add_argument("--price", type=float, help="average monthly revenue per customer, to count customers")
    p.add_argument("--hours", type=float, help="hours per month available, to show required hourly rate")
    p.add_argument("--utilisation", type=float, default=0.6, help="billable share of hours (default 0.6)")
    a = p.parse_args()

    annual_net = a.net * 12
    g = gross_for_net(annual_net, BRACKETS_FY27, a.expenses)
    profit = g * (1 - a.expenses)
    print(f"Target net:            ${a.net:,.0f}/month  (${annual_net:,.0f}/year)")
    print(f"Gross revenue needed:  ${g:,.0f}/year  (${g/12:,.0f}/month, ex GST)")
    print(f"Tax + Medicare:        ${tax(profit, BRACKETS_FY27):,.0f}/year  ({tax(profit, BRACKETS_FY27)/profit:.0%} of profit)")
    print(f"Expenses assumed:      {a.expenses:.0%} of revenue")
    print(f"Gross multiple of net: {g/annual_net:.2f}x")
    if g > 75000:
        print("GST: over the $75k threshold, registration is compulsory. Quote ex GST.")
    if a.price:
        print(f"Customers needed:      {g/12/a.price:.1f} at ${a.price:,.0f}/month each")
    if a.hours:
        billable = a.hours * a.utilisation
        print(f"Required hourly rate:  ${g/12/billable:,.0f}/hr at {a.hours:.0f} hrs/month, {a.utilisation:.0%} billable")
    print("\nEstimate only: resident rates, FY2026-27, no deductions/offsets/super/HELP. Confirm with an accountant.")


if __name__ == "__main__":
    main()
