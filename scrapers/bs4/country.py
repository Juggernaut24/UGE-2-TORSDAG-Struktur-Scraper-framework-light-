import requests
from bs4 import BeautifulSoup
from scrapers.common import execution_wrapper

def get_safe_text(parent, selector, class_name):
    """
    Helper function to safely extract text from an element.
    Returns "N/A" if the element is not found.
    """
    element = parent.find(selector, class_=class_name)
    if element:
        return element.get_text(strip=True)
    return "N/A"

def _scrape_logic(query: str | None) -> list:
    base_url = "https://www.scrapethissite.com/pages/simple/"

    # request the page
    response = requests.get(base_url, timeout=10)
    # Automatically raises an error if the fetch fails (non-200 status)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')
    results = []

    # Find all country containers
    country_elements = soup.find_all('div', class_='country')

    for count in country_elements:
        # Extract data using the helper function
        name = get_safe_text(count, "h3", "country-name")
        capital = get_safe_text(count, "span", "country-capital")
        population = get_safe_text(count, "span", "country-population")
        area = get_safe_text(count, "span", "country-area")

        # Logic for filtering: checks if the query exists in ANY of the fields
        if query:
            q = query.lower()
            # We create a boolean 'match' to see if the query appears anywhere
            match = (q in name.lower() or 
                     q in capital.lower() or 
                     q in population.lower() or 
                     q in area.lower())
            
            # If the query is not found in any field, skip this country
            if not match:
                continue

        results.append({
            "name": name,
            "capital": capital,
            "population": population,
            "area": area
        })

    return results

def run(query: str | None = None) -> dict:
    # Uses the wrapper to execute the logic and assign the ID "country_simple_bs4"
    return execution_wrapper(_scrape_logic, "country_simple_bs4", query=query)