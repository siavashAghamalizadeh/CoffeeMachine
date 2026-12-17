MENU = {
    "Espresso": {
        "ingredients": {
            "coffee": 18,
            "water": 30
        },
        "price": 2.00
    },

    "Cappuccino": {
        "ingredients": {
            "coffee": 18,
            "water": 30,
            "milk": 120,
            "milk_foam": 30
        },
        "price": 3.50
    },

    "Latte": {
        "ingredients": {
            "coffee": 18,
            "water": 30,
            "milk": 180,
            "milk_foam": 20
        },
        "price": 3.80
    },

    "Americano": {
        "ingredients": {
            "coffee": 18,
            "water": 150
        },
        "price": 2.80
    },

    "Mocha": {
        "ingredients": {
            "coffee": 18,
            "water": 30,
            "milk": 150,
            "milk_foam": 20
        },
        "price": 4.20
    }
}
profit = 0
resource = { "water":500 ,
             "coffee":500 ,
             "milk": 500 ,
             "milk_foam": 500,
             }
def resource_sufficient(order_ingredients):
    for item in order_ingredients :
        if order_ingredients[item] > resource[item] :
            print(f"sorry there is not enough { item }  ")
            return False
    return True
def process_coin():
    print(" please insert your coin : ")
    total = int(input(" how many you have one dollar? ")) * 1.0
    total += int(input(" how many you have quarters ? ")) * 0.25
    total += int(input(" hoe many you have dimes ? ")) * 0.1
    total += int(input(" how many you have nickels ? ")) * 0.05
    total += int(input(" hoe many you have pennies ? ")) * 0.01
    return  total

def is_transaction_successful(money_received , drink_cost):
    if money_received >= drink_cost :
        change = round( money_received - drink_cost , 2)
        print(f" Here is $ { change} in change")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded")
        return False

def make_coffee(drink_name , order_ingredients):
    for item in order_ingredients :
        resource[item] -= order_ingredients[item]
    print(f"Here is your {drink_name}☕ .enjoy that.")

is_on = True

while is_on:
    choice = input(" please choose your coffee : Espresso , Latte , Coppuccino , "
                   "Mocha , Americano : " )
    if choice == "off":
        is_on = False
    elif choice == "report":
        print(f" water: {resource['water']} ml")
        print(f" milk: {resource['milk']} ml")
        print(f" milkـfoam: {resource['milk_foam']} mg")
        print(f" coffee: {resource['coffee']} mg")
        print(f"profit: {profit} $")
    else:
        drink = MENU[choice.title()]
        if resource_sufficient(drink["ingredients"]):
            payment = process_coin()
            if is_transaction_successful(payment , drink["price"]):
                make_coffee(choice , drink["ingredients"])
