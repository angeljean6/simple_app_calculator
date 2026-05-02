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

def execute_calculation(operation_choice, first_value, second_value):
    try:
        if operation_choice == '1':
            return first_value + second_value
        elif operation_choice == '2':
            return first_value - second_value
        elif operation_choice == '3':
            return first_value * second_value
        elif operation_choice == '4':
            if second_value == 0:
                raise ZeroDivisionError
            return first_value / second_value
        return None
    except ZeroDivisionError:
        print("\n [!] MATH ERROR: Division by zero is underfined.")
        return None

def start_calculator():
    while True:
        clear_terminal()
        show_interface_header()
        show_operation_menu()

        user_selection = input("  ▸ SELECT MODE (1-4): ")
        if user_selection not in ['1', '2', '3', '4']:
            print("\n  [!] ERROR: Unauthorized mode selection.")
            input("  Press ENTER to recalibrate...")
            continue

        first_number, second_number = fetch_numeric_inputs()
        if first_number is None:
            input("  Press ENTER to try again...")
            continue

        final_calculation_result = execute_calculation(user_selection, first_number, second_number)

        if final_calculation_result is not None:
            print("\n  " + "━" * 46)
            print(f"  ▸ SYSTEM RESULT: {final_calculation_result:g}")
            print("  " + "━" * 46)

        continue_session = input("\n  ▸ INITIALIZE NEW SESSION? (y/n): ").lower()
        if continue_session not in ['y', 'yes']:
            print("\n  Grabe lopet. Thank you napaka angas mo. hihihi")
            break

if __name__ == "__main__":
     start_calculator()
