
import requests
from django.shortcuts import render,redirect
from .forms import BingeForm


OMDB_API_KEY = '5832c79e' 

def home(request):
    return render(request, 'movies/home.html')
def about(request):
    return render(request, 'movies/about.html')

# def predict_movies(request):
#     form = BingeForm(request.GET or None)
#     movies = []

#     if form.is_valid():
#         genre = form.cleaned_data.get('genre')
#         release_year_from = form.cleaned_data.get('release_year_from')
#         release_year_to = form.cleaned_data.get('release_year_to')

#         # Just pick one year to query (OMDb only lets you search by one year per request)
#         search_year = release_year_from or release_year_to or 2020  

#         search_query = genre or 'action'  # fallback if genre not selected

#         url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&type=movie&y={search_year}&s={search_query}"

#         response = requests.get(url)
#         data = response.json()

#         if data.get("Response") == "True":
#             for item in data.get("Search", []):
#                 movies.append({
#                     'title': item.get("Title"),
#                     'year': item.get("Year"),
#                     'poster': item.get("Poster"),
#                     'runtime': 'N/A',  # OMDb search doesn't give runtime in Search endpoint
#                     'language': 'N/A',
#                     'rating': 'N/A',
#                 })
#         else:
#             movies = []

#     return render(request, 'movies/predict_form.html', {'form': form, 'movies': movies})
# import requests
# from django.shortcuts import render
# from .forms import BingeForm

OMDB_API_KEY = '5832c79e'  # Replace with your real key

def predict_movies(request):
    form = BingeForm(request.GET or None)
    movies = []

    if form.is_valid():
        genre = form.cleaned_data.get('genre')
        release_year_from = form.cleaned_data.get('release_year_from')
        release_year_to = form.cleaned_data.get('release_year_to')

        search_year = release_year_from or release_year_to or 2020  
        search_query = genre or 'action'  

        # 1️⃣ Search for movies based on genre & year
        search_url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&type=movie&y={search_year}&s={search_query}"
        response = requests.get(search_url)
        data = response.json()

        if data.get("Response") == "True":
            for item in data.get("Search", []):
                imdb_id = item.get("imdbID")

                # 2️⃣ Fetch full details for each movie using imdbID
                details_url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&i={imdb_id}"
                details_response = requests.get(details_url)
                details_data = details_response.json()

                # 3️⃣ Add movie with full info
                movies.append({
                    'title': details_data.get("Title"),
                    'year': details_data.get("Year"),
                    'runtime': details_data.get("Runtime"),
                    'language': details_data.get("Language"),
                    'rating': details_data.get("imdbRating"),
                    'plot': details_data.get("Plot"),
                    'poster': details_data.get("Poster") if details_data.get("Poster") != 'N/A' else 'https://via.placeholder.com/150x220?text=No+Image'
                })
            def convert_rating(movie):
                    try:
                        return float(movie.get('rating', '0'))
                    except ValueError:
                        return 0.0

            movies.sort(key=convert_rating, reverse=True)

        else:
            movies = []

    return render(request, 'movies/predict_form.html', {'form': form, 'movies': movies})
