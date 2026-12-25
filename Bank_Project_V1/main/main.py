import json

from helper import sign_in, sign_up


class Person:
    def __init__(self, first_name, last_name, code, age, inventory):
        self.first_name = first_name
        self.last_name = last_name
        self.code = code
        self.age = age
        self.inventory = inventory


print("-----------------")
print("Welcome to Bank !")
print("Do you want to sign up or sign in ")

ask = input(">>> ")

check = ask == "sign_up"

if check is True:
    sign_up.sign_up()
else:
    first_name, last_name, code, age = sign_in.sign_in()


Path = fr"C:\Users\abolfazl\Desktop\Python Project\Bank_Project\data\{first_name}.json"

with open(file=Path, mode="r") as file:
    Data = json.load(file)
    

Datas = Person(first_name=first_name,
                last_name=last_name,
                age=age,
                code=code,
                inventory = Data["Inventory"])


while True:
    print(20 * "-")
    print("Welcome to Bank !")

    print(f"Your first_name : {Datas.first_name}")
    print(f"Your last_name : {Datas.last_name}")
    print(f"Your age : {Datas.age}")
    print(f"Your Inventory : {Datas.inventory}")
    ask = input(">>> ")

    if ask == "Trasnfer":
        how = int(input("How many ? >>> "))
        
        while how > Datas.inventory:
            print("You don't have enough mony !")
            how = int(input("Enter again >>> "))

        with open(Path, "r") as file:
            Data = json.load(file)

        Data["Inventory"] = Data["Inventory"] - how

        with open(Path, "w", encoding="utf-8") as file:
            json.dump(Data, file, indent=4, ensure_ascii=False)

        Datas = Person(first_name=first_name,
                last_name=last_name,
                age=age,
                code=code,
                inventory = Data["Inventory"])

        print(f"New inventory : {Datas.inventory}")
        