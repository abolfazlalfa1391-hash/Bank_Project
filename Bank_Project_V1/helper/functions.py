import os
import random
import string
import time


def delete():
    return os.system("cls")

def proccecing():
    """"حالت نمایشی دارد !"""
    print("Proccecing.")
    delete()
    print("Proccecing..")
    delete()
    print("Proccecing...")
    delete()
    wait()

def osc():
    """osc = one second"""
    # =========> osc = one second
    time.sleep(1)


def create_code():
    all_of = string.ascii_letters + string.digits
    create = "".join(random.choices(all_of, k=9))

    return create

def counting():
    for i in range(1, 4):
        print(i)
        wait()

    os.system("cls")

def condition(varible):
    all = ["yes", "y", "n", "no"]
    answers = ["yes", "y"]

    ask = input("Is it correcrt ? >>> ").lower()

    while ask not in all:
        print("Your input is incorrect !")
        ask = input("Enter again >>> ")

    if ask in answers:
        print("Ok !")
        counting()

        return varible

    elif ask == "no" or "n":  # noqa: SIM222
        varible = input("Entet again >>> ")
        print("Ok !")
        counting()

        return varible

def wait():
    time.sleep(0.5)