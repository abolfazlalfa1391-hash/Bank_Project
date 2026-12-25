import json
import os
import re
import string
import time

from .api import get_year
from .functions import (
    condition,
    counting,
    create_code,
    osc,
    wait,
)

line = "=" * 10
numbers = string.digits
special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>/?"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def is_valid_name(name: str) -> bool:
    """بررسی نام فقط شامل حروف و حداقل 3 حرف"""
    return bool(re.fullmatch(r"[A-Za-z]{3,}", name))


def sign_up():
    print("----------")
    print(f"{line} Sign_up_form {line}")

    # first_name
    while True:
        first_name = input("Enter your first_name >>> ").strip()
        if not first_name:
            print("Input cannot be empty!")
            continue
        if not is_valid_name(first_name):
            print("Name must be at least 3 letters long and contain only alphabets!")
            continue
        first_name = condition(first_name)
        break

    # last_name
    while True:
        last_name = input("Enter your last name >>> ").strip()
        if not last_name:
            print("Input cannot be empty!")
            wait()
            continue
        if not is_valid_name(last_name):
            print("Name must be at least 3 letters long and contain only alphabets!")
            wait()
            continue
        last_name = condition(last_name)
        break

    # سال تولد
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise RuntimeError("API_KEY environment variable is not set!")

    shamsi = get_year(api_key=api_key)

    while True:
        year_of_birth = input("Enter your Year of birth >>> ").strip()
        if not year_of_birth.isdigit():
            print("You can't use letters or special characters!")
            wait()
            continue
        year_of_birth_int = int(year_of_birth)
        if year_of_birth_int > shamsi:
            print(f"Your birth year cannot be greater than {shamsi}!")
            wait()
            continue
        if year_of_birth_int < 1350:
            print("This Year of birth is incorrect!")
            wait()
            continue
        age = shamsi - year_of_birth_int
        if age < 18:
            print("Your age must be at least 18 years old!")
            wait()
            continue
        year_of_birth = condition(year_of_birth_int)
        break

    # ساخت کد امنیتی
    code = create_code()

    input("Press enter >>> ")
    counting()

    # نمایش پیغام‌های انتهایی
    for msg in [
        "We're creating a security code!",
        "It's so important!",
        "Save it!",
        f"Your code : {code}",
    ]:
        print(msg)
        osc()
        time.sleep(0.5)  # تاخیر برای خوانایی بهتر

    clear_screen()

    form = {"first_name": first_name, "last_name": last_name, "age": age, "code": code, "Inventory" : 50_000}

    # نمایش اطلاعات نهایی
    print(f"{line} ALL_INFO {line}")
    print(f"first_name : {first_name}")
    print(f"last_name : {last_name}")
    print(f"age : {age}")
    print(f"your code : {code}")
    print(f"Inventory : {form['Inventory']}")
    print(line)

    # اطمینان از وجود مسیر داده
    data_dir = rf"Bank_Project\data"  # noqa: F541
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # نام فایل قابل استفاده روی اکثر فایل سیستم‌ها
    filename = f"{first_name.lower()}.json"
    file_path = os.path.join(data_dir, filename)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(form, file, ensure_ascii=False, indent=4)

    return first_name, last_name, code, age


if __name__ == "__main__":
    sign_up()
