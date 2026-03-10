from .storage import loanding_inline, clear

def num_validator(prompt, value_type=int, allow_zero=False):
    while True:
        value = input(prompt)
        try:
            value = value_type(value)
            if not allow_zero and value <= 0:
                value = print("Please enter a number greider than zero.\n")
                continue
            return value
        except ValueError:
           print("Please enter a number.\n")

def yes_or_not(prompt):
    while True:
        opc = input(prompt).lower().strip()
        if opc in ('y', 'n'):
            return opc
        opc = print("Please enter 'y' or 'n'.\n")

def return_to(manager):
    opc = yes_or_not(f"\n→ Return to main menu? y/n: ")
    if opc == 'n':
        manager.saved_ornot()
        clear()
        loanding_inline("Closing the program")
        exit()
    return
                
    





