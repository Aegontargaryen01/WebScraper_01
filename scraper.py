import requests 
import csv
from bs4 import BeautifulSoup

url='https://books.toscrape.com/'

print(f"connecting to {url}")
response=requests.get(url)

if response.status_code==200:
    print("success")

    soup=BeautifulSoup(response.text, 'html.parser')

    page_title=soup.title.text.strip()
    print(f"title of the page is {page_title}")

    books=[]
    articles=soup.find_all('article',class_='product_pod')
    for article in articles:
        title=article.h3.a['title']
        price_text=article.find('p',class_='price_color').text

        book_info={
            'Title': title,
            'Price': price_text
        }
        books.append(book_info)

    print(f"successfully scraped {len(books)} books")
    user_choice = input(f"Which book number would you like to see? (1 to {len(books)}): ")

    try:
        book_index = int(user_choice) - 1
        if 0 <= book_index < len(books):
            print("\nHere is the book you requested:")
            print(books[book_index])
        else:
            print(f"\nOops! Please pick a valid number between 1 and {len(books)}.")
    except ValueError:
        print("\nThat wasn't a number. Please type digits only.")
else:
    print("Failed scraping")

filename="scraped_books.csv"
with open(filename, mode='w', newline='',encoding='utf-8') as csv_file:

    fieldnames=['Title','Price']
    writer=csv.DictWriter(csv_file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(books)

print(f"\nAll data has been saved to '{filename}'")