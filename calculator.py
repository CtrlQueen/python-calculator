# ============================================================
#   Python Calculator — CLI
#   Author : ctrlqueen
#   Version: 1.0.0
# ============================================================

def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """Return the quotient of a and b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a / b

def modulus(a, b):
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a % b

def power(a, b):
    """Return a raised to the power of b."""
    return a ** b

# ── Helpers ────────────────────────────────────────────────

OPERATIONS = {
    "1": ("+",  "Addition",       add),
    "2": ("-",  "Subtraction",    subtract),
    "3": ("*",  "Multiplication", multiply),
    "4": ("/",  "Division",       divide),
    "5": ("%",  "Modulus",        modulus),
    "6": ("**", "Power",          power),
}

def print_banner():
    print("\n" + "=" * 40)
    print("        🧮  Python Calculator")
    print("=" * 40)

def print_menu():
    print("\nSelect an operation:")
    for key, (symbol, name, _) in OPERATIONS.items():
        print(f"  {key}. {name:15s} ({symbol})")
    print("  7. Exit")
    print("-" * 40)

def get_number(prompt):
    """Prompt the user until a valid float is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Invalid input — please enter a number.")

def calculate(choice):
    symbol, name, func = OPERATIONS[choice]
    print(f"\n  [{name}]")
    a = get_number("  Enter first number  : ")
    b = get_number("  Enter second number : ")
    try:
        result = func(a, b)
        # Format: remove unnecessary decimals for whole-number results
        formatted = int(result) if result == int(result) else result
        print(f"\n  ✅  {a} {symbol} {b} = {formatted}")
    except ValueError as e:
        print(f"\n  ❌  {e}")

# ── Main loop ───────────────────────────────────────────────

def main():
    print_banner()
    while True:
        print_menu()
        choice = input("  Your choice: ").strip()
        if choice in OPERATIONS:
            calculate(choice)
        elif choice == "7":
            print("\n  👋  Thanks for using Python Calculator. Goodbye!\n")
            break
        else:
            print("  ⚠  Invalid choice — please enter a number between 1 and 7.")

if __name__ == "__main__":
    main()
