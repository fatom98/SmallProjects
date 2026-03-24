#Symbols and characters in program's memory
money = {"$": {"€": 0.9, "£": 0.77, "₺": 5.94, "﷼": 3.75}, "£": {"€": 1.17, "$": 1.30, "₺": 7.72, "﷼": 4.88},"€": {"$": 1.11, "£": 0.85, "₺": 6.58, "﷼": 4.16}, "₺": {"€": 0.15, "£": 0.13, "$": 0.17, "﷼": 0.63},"﷼": {"€": 0.24, "£": 0.2, "₺": 1.58, "$": 0.27}}
symbol = {"dolar": "$", "euro": "€", "pound": "£", "tl": "₺", "riyal" : "﷼"}
def currency():
    while True:
        fromType = input("Which currency you want to convert from?: ")
        print("")
    #symbol is interpreted from program's memory
        try: 
            fromType = symbol[fromType]
    #in case of error
        except KeyError: 
            print("Invalid currency. Please enter again\n")
    #program ends
        else: 
            break
    while True:
        toType = input("Which currency you want to covert to?: ")
        print("")
        #symbol is interpreted from program's memory
        try: 
            toType = symbol[toType]
        #in case of error
        except KeyError: 
            print("Invalid currency. Please enter again\n")
        #program ends
        else: 
            break
    while True:
        try: 
            number = float(input("How much you want to covert: "))
        #invalid input
        except ValueError as hata1: 
            print("\nYou need to enter a number. Please try again\n")
        else: 
            break
    converted = number * money[fromType][toType]
    converted = float("{:.2f}".format(converted))
    print(f"\n{converted}\n")
    while True:
        ans = input("Do you want to make another operation? (y or n): ").upper() #program interprets input as uppercased
        if ans == "Y": 
            currency()
        elif ans == "N": 
            exit()
        else: 
            print("Your answer should be y or n. Please enter again\n")
currency()
