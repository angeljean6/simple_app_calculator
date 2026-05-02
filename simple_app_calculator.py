import os

def clear_terminal():
    """Clears the terminal screen for a fresh UI."""
    os.system('cls' if os.name == 'nt' else 'clear')

def show_interface_header():
    print("┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    print("┃                 CALCULATOR v2.0                  ┃")
    print("┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛")

def show_operation_menu():
    print("\n  [ SELECT SYSTEM MODE ]")
    print("  ◈  1. ADDITION")
    print("  ◈  2. SUBTRACTION")
    print("  ◈  3. MULTIPLICATION")
    print("  ◈  4. DIVISION")
    print("  " + "━" * 46)

def fetch_numeric_inputs():
    try:
        first_operand = float(input("  ▸ INPUT FIRST VALUE  : "))
        second_operand = float(input("  ▸ INPUT SECOND VALUE : "))
        return first_operand, second_operand
    except ValueError:
        print("\n  [!] ERROR: Invalid signal. Numeric values only.")
        return None, None