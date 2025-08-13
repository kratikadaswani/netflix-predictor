from django.core.management.base import BaseCommand
from bs4 import BeautifulSoup
import requests
from movies.models import Movie

class Command(BaseCommand):
    help = 'Scrape movies from JustWatch India'

    def handle(self, *args, **kwargs):
        url = 'https://www.justwatch.com/in/movies'
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.5735.199 Safari/537.36'
        }

        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            self.stdout.write(self.style.ERROR(f"Failed to fetch data: Status {response.status_code}"))
            return

        soup = BeautifulSoup(response.text, 'html.parser')

        movies_section = soup.find_all('div', class_='title-list-grid__item')

        for movie_card in movies_section:
            title_tag = movie_card.find('div', class_='title-list-grid__item--title')
            if title_tag:
                title = title_tag.get_text(strip=True)
            else:
                continue

            release_year_tag = movie_card.find('div', class_='title-list-grid__item--year')
            release_year = release_year_tag.get_text(strip=True) if release_year_tag else None

            provider_badges = movie_card.find_all('img', class_='price-comparison__icon')
            providers = ', '.join([badge['alt'] for badge in provider_badges]) if provider_badges else 'Unknown'

            # Save to DB
            Movie.objects.update_or_create(
                title=title,
                defaults={
                    'release_year': release_year,
                    'provider': providers,
                    'language': 'English',  # You can add scraping for language too if it's shown
                    'rating': None,         # Ratings not listed here — would need detail page scraping
                    'runtime': None,        # Same here
                    'genres': 'Unknown'
                }
            )

        self.stdout.write(self.style.SUCCESS("✅ Scraping and storing movies done successfully!"))
