import os

def clear_terminal():
    """Clears the terminal screen for a fresh UI."""
    os.system('cls' if os.name == 'nt' else 'clear')