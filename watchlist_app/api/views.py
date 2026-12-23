# > IF THE APP ONLY DOES BACKEND WORK, WE ONLY NEED URLS AND VIEWS FILES IN THE API FOLDER
from rest_framework.response import Response
from rest_framework.decorators import api_view
from watchlist_app.models import Movie
from watchlist_app.api.serializers import MovieSerializer


# This is a decorator that takes a list of HTTP methods that the view should respond to.
# The methods present in the decorator will show/hide those respective UI elements on the browser
@api_view(['GET', 'POST'])
def movie_list(request):

    if request.method == "GET":
        movies = Movie.objects.all()
        # This variable can be named anything, we're using serializer
        # % many=True tells the serializer to expect a list of objects (like a QuerySet) instead of a single model instance,
        # % allowing it to loop through and serialize every item into a JSON array.
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)

    if request.method == "POST":
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            # The line below runs the create() function in serializers.py
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)


@api_view(['GET', 'PUT', 'DELETE'])
def movie_details(request, pk):
    if request.method == "GET":
        movie = Movie.objects.get(pk=pk)
        serializer = MovieSerializer(movie)
        return Response(serializer.data)

    # PUT updates all fields, PATCH can update just one or two
    if request.method == "PUT":
        # ? We need to mention which element we are updating so below line is required
        movie = Movie.objects.get(pk=pk)
        # Passing the existing movie as well as the new data makes save() call update() instead of create()
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            # The line below runs the update() function in serializers.py
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)

    # Deletion is permanent, so we must be careful
    if request.method == "DELETE":
        movie = Movie.objects.get(pk=pk)  # We get the movie by id first
        movie.delete()  # Then we delete it
        return Response()
