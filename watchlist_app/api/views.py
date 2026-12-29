# > IF THE APP ONLY DOES BACKEND WORK, WE ONLY NEED URLS AND VIEWS FILES IN THE API FOLDER
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from watchlist_app.models import WatchList, StreamPlatform
from watchlist_app.api.serializers import WatchListSerializer, StreamPlatformSerializer

# > # Views: handle each request (GET, POST, PUT, DELETE),
# > use the serializer when data is involved, and return a Response

# # CLASS BASED VIEW
# AV = API View
# We don't need to use decorators with class based views


class StreamPlatformAV(APIView):
    def get(self, request):
        platform = StreamPlatform.objects.all()
        serializer = StreamPlatformSerializer(platform, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StreamPlatformSerializer(data=request.data)
        if serializer.is_valid():
            # The line below runs the create() function in serializers.py
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)


class WatchListAV(APIView):
    # Instead of doing if condition like in function based view, we can directly define methods
    def get(self, request):
        items = WatchList.objects.all()
        serializer = WatchListSerializer(items, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = WatchListSerializer(data=request.data)
        if serializer.is_valid():
            # The line below runs the create() function in serializers.py
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)


class WatchListDetailAV(APIView):
    def get(self, request, pk):
        try:
            item = WatchList.objects.get(pk=pk)
        # The DoesNotExist class is automatically built in by Django
        except WatchList.DoesNotExist:
            return Response({"Error": "Item not found!"}, status=status.HTTP_404_NOT_FOUND)
        serializer = WatchListSerializer(item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        item = WatchList.objects.get(pk=pk)
        # Passing the existing movie as well as the new data makes save() call update() instead of create()
        serializer = WatchListSerializer(item, data=request.data)
        if serializer.is_valid():
            # The line below runs the update() function in serializers.py
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        item = WatchList.objects.get(pk=pk)  # We get the movie by id first
        item.delete()  # Then we delete it
        return Response(status=status.HTTP_204_NO_CONTENT)


# ----------------------------------------------------------------------------------------------------------------------------------
# This is a decorator that takes a list of HTTP methods that the view should respond to.
# The methods present in the decorator will show/hide those respective UI elements on the browser

# # FUNCTION BASED VIEW
# @api_view(['GET', 'POST'])
# def movie_list(request):

#     if request.method == "GET":
#         movies = Movie.objects.all()
#         # This variable can be named anything, we're using serializer
#         # % many=True tells the serializer to expect a list of objects (like a QuerySet) instead of a single model instance,
#         # % allowing it to loop through and serialize every item into a JSON array.
#         serializer = MovieSerializer(movies, many=True)
#         return Response(serializer.data)

#     if request.method == "POST":
#         serializer = MovieSerializer(data=request.data)
#         if serializer.is_valid():
#             # The line below runs the create() function in serializers.py
#             serializer.save()
#             return Response(serializer.data)
#         else:
#             return Response(serializer.errors)


# @api_view(['GET', 'PUT', 'DELETE'])
# def movie_details(request, pk):
#     if request.method == "GET":
#         try:
#             movie = Movie.objects.get(pk=pk)
#         # The DoesNotExist class is automatically built in by Django
#         except Movie.DoesNotExist:
#             # Sending a JSON response
#             return Response({"Error": "Movie not found!"}, status=status.HTTP_404_NOT_FOUND)
#         serializer = MovieSerializer(movie)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     # PUT updates all fields, PATCH can update just one or two
#     if request.method == "PUT":
#         # ? We need to mention which element we are updating so below line is required
#         movie = Movie.objects.get(pk=pk)
#         # Passing the existing movie as well as the new data makes save() call update() instead of create()
#         serializer = MovieSerializer(movie, data=request.data)
#         if serializer.is_valid():
#             # The line below runs the update() function in serializers.py
#             serializer.save()
#             return Response(serializer.data)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     # Deletion is permanent, so we must be careful
#     if request.method == "DELETE":
#         movie = Movie.objects.get(pk=pk)  # We get the movie by id first
#         movie.delete()  # Then we delete it
#         return Response(status=status.HTTP_204_NO_CONTENT)
