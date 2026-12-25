import os
import re

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_shamsi_year() -> int:
    """
    دریافت سال شمسی فعلی از طریق Web Scraping
    خروجی: عدد صحیح مانند 1405
    """

    url = "https://shamsidate.com/fa/today/"

    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # استخراج متن صفحه
    text = soup.get_text(separator=" ", strip=True)

    # تبدیل اعداد فارسی و عربی به انگلیسی
    digits = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")

    text = text.translate(digits)

    # استخراج سال از تاریخ شمسی
    match = re.search(r"شمسی\s*(\d{4})\s*/", text)

    if not match:
        raise ValueError("سال شمسی در صفحه پیدا نشد.")

    year = int(match.group(1))

    if not 1200 <= year <= 1600:
        raise ValueError("سال استخراج‌شده معتبر نیست.")

    return year


def get_year(api_key):
    if api_key != API_KEY:
        return

    return get_shamsi_year()
