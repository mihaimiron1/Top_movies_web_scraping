import requests
from bs4 import BeautifulSoup
import re

url = "https://www.empireonline.com/movies/features/best-movies-2/"

headers = {
    "User-Agent": "Mozilla/5.0 (compatible; MyScraper/1.0; +https://example.com/bot-info)"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

movie_titles = soup.find_all("h2")
movie_titles = movie_titles[1:]
movie_titles = reversed(movie_titles)

movie_titles = [
    x for x in movie_titles
    if re.match(r"^\d.*\)$", x.get_text())
]

for movie in movie_titles:
    print(movie.get_text())
