import requests
from bs4 import BeautifulSoup
import pandas as pd

def run_scraper():
    print("🤖 Booting up the Web Scraper...")
    
    # The target website
    url = "https://realpython.github.io/fake-jobs/"
    print(f"🌐 Pinging target URL: {url}")
    
    # 1. Send an HTTP GET request to the website
    response = requests.get(url)
    
    # Check if the website blocked us
    if response.status_code != 200:
        print(f"❌ Failed to retrieve the website. Status code: {response.status_code}")
        return
        
    print("✅ Successfully connected to the website!")
    
    # 2. Parse the raw HTML using BeautifulSoup
    soup = BeautifulSoup(response.content, "html.parser")
    
    # 3. Find the massive HTML container that holds all the job postings
    job_container = soup.find(id="ResultsContainer")
    
    # 4. Find every individual job card inside that container
    job_cards = job_container.find_all("div", class_="card-content")
    
    print(f"🔍 Found {len(job_cards)} job postings. Extracting data...")
    
    # Create empty lists to hold our scraped data
    job_titles = []
    companies = []
    locations = []
    
    # 5. Loop through every job card and extract the specific text we want
    for card in job_cards:
        # Find the specific HTML tags inside the card
        title_element = card.find("h2", class_="title")
        company_element = card.find("h3", class_="company")
        location_element = card.find("p", class_="location")
        
        # .text extracts just the visible words, .strip() removes messy blank spaces
        job_titles.append(title_element.text.strip())
        companies.append(company_element.text.strip())
        locations.append(location_element.text.strip())

    # 6. Transform the lists into a Pandas DataFrame (Table)
    df = pd.DataFrame({
        "Job_Title": job_titles,
        "Company": companies,
        "Location": locations
    })
    
    print("\n📊 First 5 rows of our scraped data:")
    print(df.head())
    print("\n💾 Saving raw data to temporary CSV...")
    
    # Save a temporary copy so we don't have to keep pinging the website
    df.to_csv("raw_scraped_jobs.csv", index=False)
    print("🎉 Done! File saved as 'raw_scraped_jobs.csv'.")

if __name__ == "__main__":
    run_scraper()