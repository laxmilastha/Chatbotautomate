import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import urllib3

# Suppress SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Function to check if a URL is working (handle redirects and SSL issues)
def check_url(url):
    try:
        response = requests.get(url, timeout=10, verify=False, allow_redirects=True)
        # Check if the response is a success or a redirect (200-399)
        if 200 <= response.status_code < 400:
            return True
        else:
            return False
    except requests.exceptions.RequestException:
        return False

# Function to extract hyperlinks and image links from a webpage
def get_links_and_images(url):
    try:
        response = requests.get(url, verify=False)
        soup = BeautifulSoup(response.text, 'html.parser')

        links = set()
        images = set()

        # Extract all hyperlinks
        for link in soup.find_all('a', href=True):
            href = link['href']
            if href.startswith('/'):
                # Convert relative URL to absolute URL
                href = urljoin(url, href)
            if href.startswith('http'):
                links.add(href)

        # Extract all image sources
        for img in soup.find_all('img', src=True):
            img_src = img['src']
            if img_src.startswith('/'):
                # Convert relative image URL to absolute URL
                img_src = urljoin(url, img_src)
            if img_src.startswith('http'):
                images.add(img_src)

        return links, images

    except requests.exceptions.RequestException:
        return set(), set()

# Function to extract domain from a URL
def extract_domain(url):
    parsed_url = urlparse(url)
    return parsed_url.netloc

# Function to crawl a domain, group links, and save the results
def crawl_website(base_url):
    domain = extract_domain(base_url)  # Extract domain from base URL
    visited_links = set()  # To keep track of already visited URLs
    to_visit_links = [base_url]  # List of URLs to visit

    hyperlinks_map = {}  # Grouping hyperlinks by URL
    images_map = {}  # Grouping image links by page

    with open('website_content_status.txt', 'w') as file:
        while to_visit_links:
            current_url = to_visit_links.pop(0)
            if current_url in visited_links:
                continue

            visited_links.add(current_url)
            print(f'Checking: {current_url}')

            # Extract hyperlinks and images
            hyperlinks, images = get_links_and_images(current_url)

            # Group hyperlinks
            hyperlinks_map[current_url] = hyperlinks

            # Group images
            images_map[current_url] = images

            # Write header for the current URL
            file.write(f"\nPage URL: {current_url}\n")
            file.write("Hyperlinks:\n")

            # Write hyperlinks and their status
            for link in hyperlinks:
                is_working = check_url(link)
                file.write(f"{link} - {'True' if is_working else 'False'}\n")

                # If link belongs to the same domain, add it to the visit queue
                if domain in extract_domain(link) and link not in visited_links:
                    to_visit_links.append(link)

            # Write image section
            file.write("Images:\n")
            for image in images:
                is_working = check_url(image)
                file.write(f"{image} - {'True' if is_working else 'False'}\n")

    print("\nCrawling complete. Results saved to 'website_content_status.txt'.")

if __name__ == '__main__':
    base_url = 'https://boldhimalaya.com/'  # Replace the URL with your base URL
    crawl_website(base_url)
