"""Loan payment and amortization schedule. No dependencies."""
import sys


def payment(principal, annual_rate_pct, years):
    n = int(round(years * 12))
    r = annual_rate_pct / 100 / 12
    if r == 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def schedule(principal, annual_rate_pct, years):
    pay = payment(principal, annual_rate_pct, years)
    r = annual_rate_pct / 100 / 12
    bal = principal
    for m in range(1, int(round(years * 12)) + 1):
        interest = bal * r
        princ = pay - interest
        bal = max(bal - princ, 0)
        yield m, pay, princ, interest, bal


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: loan.py PRINCIPAL ANNUAL_RATE_PERCENT YEARS")
    p, rate, yrs = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    print(f"Monthly payment: {payment(p, rate, yrs):,.2f}")
    rows = list(schedule(p, rate, yrs))
    print(f"Total interest:  {sum(x[3] for x in rows):,.2f}")
    print("\nmonth  payment  principal  interest  balance")
    for m, pay, pr, i, b in rows:
        print(f"{m:5d} {pay:8.2f} {pr:10.2f} {i:9.2f} {b:9.2f}")
