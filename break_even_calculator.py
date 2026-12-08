"""Break-Even Calculator — find how many units a startup must sell to cover costs."""
import sys


def break_even(fixed_costs, price, variable_cost):
    contribution = price - variable_cost
    if contribution <= 0:
        return None, contribution
    units = fixed_costs / contribution
    return units, contribution


def demo():
    fixed, price, var = 50000.0, 499.0, 199.0
    units, contrib = break_even(fixed, price, var)
    print("=== Break-Even Calculator (demo) ===")
    print(f"Fixed costs:      Rs {fixed:,.0f}")
    print(f"Price per unit:   Rs {price:,.0f}")
    print(f"Variable cost:    Rs {var:,.0f}")
    print(f"Contribution/unit: Rs {contrib:,.0f}")
    print(f"Break-even units: {units:,.1f}")
    print(f"Break-even revenue: Rs {units * price:,.0f}")
    for sold in (100, 200, 300):
        profit = sold * contrib - fixed
        print(f"Profit at {sold} units: Rs {profit:,.0f}")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== Break-Even Calculator ===")
    fixed = float(input("Monthly fixed costs (Rs): "))
    price = float(input("Selling price per unit (Rs): "))
    var = float(input("Variable cost per unit (Rs): "))
    units, contrib = break_even(fixed, price, var)
    if units is None:
        print("Price must be higher than variable cost to ever break even.")
        return
    print(f"\nContribution per unit: Rs {contrib:,.2f}")
    print(f"You must sell {units:,.1f} units to break even.")
    print(f"Break-even revenue: Rs {units * price:,.2f}")
    sold = float(input("\nUnits you expect to sell: "))
    print(f"Expected profit: Rs {sold * contrib - fixed:,.2f}")


if __name__ == "__main__":
    main()
