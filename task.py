import requests
from bs4 import BeautifulSoup
import csv
import time 

def scrape_books_data(url):
    """Fetches HTML content and extracts book data from one page."""
    print(f"--Sending request to: {url}")
    
    try:
        # Objective 1: use the requests library to retrieve the web page content
        response = requests.get(url, timeout=10)
        response.raise_for_status() 
    except requests.exceptions.RequestException as e: 
        print(f"Error retrieving the page: {e}")
        return []

    # Objective 2: Parse the HTML using Beautifulsoup 
    soup = BeautifulSoup(response.text, 'html.parser')

    # Objective 3: list to store the extracted data
    scraped_data = []
        
    # Find all the 'article' elements/tags with class 'product_pod'
    books = soup.find_all('article', class_='product_pod')
    
    if not books:
        print("Unable to find any book articles on the page. Check the website structure.")
        return []

    print(f"--Found {len(books)} books. Extracting data...") 
    
    for book in books:
        # Extract Title
        title_tag = book.find('h3').find('a')
        title = title_tag['title'].strip() if title_tag and 'title' in title_tag.attrs else 'N/A'
        
        # Extract Price
        price_tag = book.find('p', class_='price_color' )
        price = price_tag.text.strip() if price_tag else 'N/A'
        
        # Extract Availability (using the correct class for this website)
        availability_tag = book.find('p', class_='instock availability')
        availability = availability_tag.text.strip() if availability_tag else 'N/A'
        
        scraped_data.append({'Title': title, 'Price': price, 'Availability': availability})
        
    print("----Data extraction complete")
    return scraped_data


def save_to_csv(data, filename='Scraped_books_data.csv'):
    if not data:
        print("No data to save.")
        return

    fieldnames = ['Title','Price','Availability']
    
    print(f"\n-> Saving data to {filename}...")
    try:
        with open(filename,'w',newline='',encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames) 
            writer.writeheader()
            writer.writerows(data)
            print(f"Data saved to {filename} successfully.")
    except IOError as e:
        print(f"Error saving the file: {e}")
        
# --- Main execution  ---
if __name__ == "__main__": 
    target_url = 'http://books.toscrape.com/'
    
    data = scrape_books_data(target_url)
    save_to_csv(data)