import os

def clear_terminal():
    """Clears the terminal screen for a fresh UI."""
    os.system('cls' if os.name == 'nt' else 'clear')

def show_interface_header():
    print("┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    print("┃                 CALCULATOR v2.0                  ┃")
    print("┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛")
