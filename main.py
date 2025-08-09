import pandas as pd
import requests
from bs4 import BeautifulSoup

product_name = []
product_price = []
product_rating = []

for i in range(2, 10):

    url = 'https://www.flipkart.com/search?q=iphone&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page=' + str(i)

    response = requests.get(url)

    soup = BeautifulSoup(response.text, 'html.parser')

    box = soup.find('div', class_='DOjaWF gdgoEp')

    names = box.find_all('div', class_='KzDlHZ')

    for name in names:
     product_name.append(name.text)

    prices = box.find_all('div', class_='Nx9bqj _4b5DiR')

    for price in prices:
        product_price.append(price.text)

    ratings = box.find_all('div', class_='XQDdHH')

    for rating in ratings:
        product_rating.append(rating.text)

df = pd.DataFrame({'Product Name': product_name, 'Price': product_price, 'Rating': product_rating})
print(df)

df.to_csv('iphone_scraper.csv')