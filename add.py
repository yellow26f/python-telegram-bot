import requests
from bs4 import BeautifulSoup

url = 'https://yandex.ru/pogoda/moscow'
r = requests.get(url)
soup = BeautifulSoup(r.text, 'html.parser')
weather = soup.find('span', class_='temp__value').text
print(f"Температура в Москве: {weather}°C")
