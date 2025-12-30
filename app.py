import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variables
API_KEY = os.getenv('GUARDIAN_API_KEY')

if not API_KEY:
    raise ValueError(
        "GUARDIAN_API_KEY not found in environment variables. "
        "Please create a .env file with your API key.  "
        "See . env.example for reference."
    )

current_datetime = datetime.now()
folder_name = current_datetime.strftime('%H_%M_%d_%m_%Y')  # Format the current date and time for directory name

# Define the main directory to save articles
main_directory = "saved_articles"

# Create the main directory if it doesn't exist
if not os.path.exists(main_directory):
    os.makedirs(main_directory, exist_ok=True)

# Create a subdirectory with the current date and time format inside the main directory
subdirectory_path = os.path.join(main_directory, folder_name)
if not os.path.exists(subdirectory_path):
    os.makedirs(subdirectory_path, exist_ok=True)

# Define the URL to fetch data using the API key from environment variables
url = f"https://content.guardianapis.com/technology/artificialintelligenceai? &api-key={API_KEY}&type=article&page=1"

response = requests.get(url)  # Fetch data from the URL
x = response.json()  # Convert the response to JSON format

web_urls = [item['webUrl'] for item in x['response']['results']]

def save_content_to_file(url, folder, filename):
    """
    Fetch article content from a URL and save it to a text file.
    
    Args:
        url (str): The URL of the article to scrape
        folder (str): The folder path where the file should be saved
        filename (str): The name of the file to save
    """
    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')

            with open(os.path.join(folder, filename), 'w', encoding='utf-8') as file:
                for header in soup.find_all(['h1']):
                    file.write("Title: " + header.text + '\n' * 5)
                for paragraph in soup. find_all('p'):
                    file.write(paragraph.text + '\n')
        else:
            print("Failed to retrieve the page:", url)
    except Exception as e: 
        print("An error occurred:", e)

for index, url in enumerate(web_urls):
    filename = f'article_{index}. txt'  # Create a unique filename for each article
    save_content_to_file(url, subdirectory_path, filename)  # Save the content to a file in the subdirectory

print(f"Successfully saved {len(web_urls)} articles to {subdirectory_path}")