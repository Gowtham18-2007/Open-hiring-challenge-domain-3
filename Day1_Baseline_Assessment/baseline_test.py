# Day 1 - Baseline Programming & Logic Assessment Check
# Simple diagnostic exercises covering variables, operators, conditions, and loops.


def run_baseline_checks():
    print("=== Day 1: Programming & Logic Baseline Check ===")

    # 1. Arithmetic & Type Check
    a = 12
    b = 5
    print(f"Numbers: a = {a}, b = {b}")
    print(f"Sum = {a + b}, Integer Division = {a // b}, Remainder = {a % b}")

    # 2. Condition Check (Voting / Threshold Logic)
    score = int(input("Enter a sample practice score (0-100): "))
    if score >= 50:
        print("Result: Passed baseline threshold check")
    else:
        print("Result: Needs further practice")

    # 3. Simple Loop Accumulation (Sum of 1 to N)
    n = int(input("Enter N to compute sum from 1 to N: "))
    total = 0
    for i in range(1, n + 1):
        total += i
    print(f"Sum from 1 to {n} = {total}")


if __name__ == "__main__":
    run_baseline_checks()
