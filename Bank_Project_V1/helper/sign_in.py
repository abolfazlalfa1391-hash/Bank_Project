import json
import os

from .api import *
from .functions import *


def sign_in():

    now_year = get_year(api_key=API_KEY)

    first_name = input("Enter your first name >>> ")

    last_name = input("Enter your last name >>> ")

    code = input("Enter your code >>> ")

    while first_name == last_name:
        print("Your first_name and last name is equal")
        first_name = input("Enter again first name >>> ")

    year_of_birth = input("Enter your year of birth >>> ")

    age = now_year - int(year_of_birth)

    form = {"first_name" : first_name,
            "last_name" : last_name,
            "age" : age,
            "code" : code}

    while age < 18:
        print("Your age is less than 18 !")
        year_of_birth = input("Enter again >>> ")


    file_path = rf"Bank_Project\data\{first_name}.json"

    if os.path.exists(file_path):
        with open (file_path, "r") as file:
            data = json.load(file)

            if (data["first_name"] == first_name and
                data["last_name"] == last_name and
                data["age"] == age and
                data["code"] == code) :

                print("Your sign in is complete !")


                print("-" * 20)

                return first_name ,last_name, age, code
            
            else:
                print("Your datas is incorrect !")
                
            
    else:
        print("Your aren't sign up in app !")
        return False


if __name__ == "__main__":
    sign_in()