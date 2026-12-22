# # Not used: API views don't render templates (see below).
# from django.shortcuts import render
# from watchlist_app.models import Movie
# from django.http import JsonResponse


# # Function based view
# def movie_list(request):
#     # % We are going to convert query set to a python dictionary with values(), then converting it to JSON with JsonResponse
#     # Extract query set
#     movies = Movie.objects.all()

#     # JSON is a dictionary (JS Object)
#     # values() returns a dictionary when used as an iterable
#     # Therefore we convert it to list. Check the Django docs for values()
#     data = {
#         'movies': list(movies.values())
#     }

#     # Helps return data in JSON
#     # > Ways to identify JSON vs Dictionary (Python)
#     # * 1) Python dicts use True, json uses true
#     # * 2) Python uses '', but json uses "" (See data ={"movies:..."}, that's python)
#     return JsonResponse(data)


# def movie_details(request, pk):
#     # pk is primary key, generally the id that's auto-created by Django
#     movie = Movie.objects.get(pk=pk)

#     data = {
#         'name': movie.name,
#         'description': movie.description,
#         'active': movie.active
#     }
#     return JsonResponse(data)
