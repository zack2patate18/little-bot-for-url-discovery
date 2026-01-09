import requests
import crawler
import time

base_url = input("Enter the base URL to start crawling: ")

urls = []
waiting_urls = []
rate_limit = 0.1
max_url = 2500000

def fetch_data(url: str) -> requests.Response:
    response = requests.get(url)
    if response.status_code == 200:
        print(f"Data fetched successfully: {response.status_code} {url}")
    else:
        print(f"Failed to fetch: {response.status_code} {url}")
    return response

temp = True
while len(urls) < max_url:
    if temp:
        waiting_urls.extend(crawler.get_urls(fetch_data(base_url).text))
        temp = False

    if len(waiting_urls) == 0:
        print("No more URLs to process.")
        break

    current_url = waiting_urls.pop(0)
    try:
        response = fetch_data(current_url)
        data = response.text
        new_urls = crawler.get_urls(data)
        for new_url in new_urls:
            if new_url not in urls and new_url not in waiting_urls:
                waiting_urls.append(new_url)
                print(f"Discovered new URL: {new_url}")
        urls.append(current_url)
        time.sleep(rate_limit)
    except Exception as e:
        print(f"Error fetching data from {current_url}: {e}")
    except KeyboardInterrupt:
        print("Crawling interrupted by user.")
        break

print(f"Total URLs collected: {len(urls)}")
save = input("Do you want to save the URLs to a file? (y/n): ")
if save.lower() == 'y':
    with open("collected_urls.txt", "w") as file:
        for url in urls:
            file.write(url + "\n")
    print("URLs saved to collected_urls.txt")