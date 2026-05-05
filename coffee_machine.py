import main
def espresso(cost):
    for item, amount in main.MENU["espresso"]["ingredients"].items():
            main.resources[item] -= amount
    main.profit += cost
    print("Enjoy your coffee, Have a nice day!")
def latte(cost):
    for item, amount in main.MENU["latte"]["ingredients"].items():
            main.resources[item] -= amount
    main.profit += cost
    print("Enjoy your coffee, Have a nice day!")
def cappuccino(cost):
    for item, amount in main.MENU["cappuccino"]["ingredients"].items():
            main.resources[item] -= amount
    main.profit += cost
    print("Enjoy your coffee, Have a nice day!")
def not_available(coffee):
    global check
    check = True
    for item, amount in main.MENU[coffee]["ingredients"].items():
        if amount > main.resources[item]:
            print(coffee, "not available, sorry (not enough", item + ")")
            check = False
            break
check = True
while True:
    print("Espresso($10)", "Latte($12)", "Cappuccino($15)")
    coffee_type = input("What would you like:").lower()
    if coffee_type == "report":
        print("Current resources:", main.resources)
        print("Total profit:", main.profit)
        continue
    elif coffee_type == "off":
        exit()
    elif coffee_type not in ("espresso", "latte", "cappuccino"):
        print("Something went wrong")
        continue
    not_available(coffee_type)
    coffee_cost = int(input("Please make the payment:"))
    if check:
        if coffee_type == "espresso" and coffee_cost == 10:
            espresso(coffee_cost)
        elif coffee_type == "latte" and coffee_cost == 12:
            latte(coffee_cost)
        elif coffee_type == "cappuccino" and coffee_cost == 15:
            cappuccino(coffee_cost)
        else:
            print("Something went wrong, please try again")
            continue
    else:
        print("Cannot make coffee due to insufficient ingredients.")
    stop = input("Do you want something else:")
    if stop == "yes":
        continue
    else:
        print("Thank you, Have a nice day!")
        exit()



















