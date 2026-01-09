from bs4 import BeautifulSoup

def get_urls(html: str) -> list[str]:
    soup = BeautifulSoup(html, 'html.parser')
    raw_links = soup.find_all('a', href=True)
    urls = []
    for link in raw_links:
        href = link['href']
        if str(href).startswith('http://') or str(href).startswith('https://'):
            urls.append(href)
    return list(set(urls))