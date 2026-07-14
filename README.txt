Python Book Scraper

A lightweight Python web scraper built to extract book titles and prices from Books to Scrape (https://books.toscrape.com/), a safe sandbox website designed for testing scraping tools.

Features
• Extracts Data: Scrapes the title and price of every book on the homepage.
• Structured Output: Automatically saves the scraped data into a clean, easy-to-read scraped_books.csv file.
• Error Handling: Checks for successful HTTP connections before attempting to parse the HTML.
• Interactive: Prompts the user to preview a specific book's data directly in the terminal before saving.

Technologies Used
• Python 3
• Requests: For sending HTTP GET requests to fetch the webpage content.
• BeautifulSoup4: For parsing the raw HTML and navigating the DOM tree to extract specific elements.
• CSV Module: For writing the extracted Python dictionaries into a spreadsheet format.

How to Run Locally

1. Clone the repository
Open your terminal and run:
git clone https://github.com/YOUR-USERNAME/book-scraper.git
cd book-scraper

2. Install dependencies
It is recommended to use a virtual environment, but you can install the required libraries directly using pip:
pip install requests beautifulsoup4

3. Run the scraper
Execute the Python script from your terminal:
python scraper.py
(Note: If you are using a Mac or Linux, you may need to use python3 scraper.py.)

Project Structure
• scraper.py: The main Python script containing the scraping logic.
• scraped_books.csv: The output file generated after running the script (will appear after your first successful run).
• README.txt: Project documentation.

Disclaimer
This project was built for educational purposes to learn web scraping fundamentals, DOM navigation, and file handling in Python. The target website is a dedicated dummy site meant for scraping practice. Always check a website's robots.txt and Terms of Service before scraping real-world targets.
