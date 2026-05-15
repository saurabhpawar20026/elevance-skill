import re
from django.shortcuts import render, get_object_or_404
from .models import Movie


def is_valid_youtube_id(video_id):
    pattern = r'^[a-zA-Z0-9_-]{11}$'
    return re.match(pattern, video_id)


def movie_list(request):

    movies = Movie.objects.all()

    for movie in movies:

        if movie.video_id and is_valid_youtube_id(movie.video_id):
            movie.safe_video_id = movie.video_id
        else:
            movie.safe_video_id = None

    return render(request, 'movie_list.html', {
        'movies': movies
    })


def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    return render(request, 'booking/movie_detail.html', {'movie': movie})