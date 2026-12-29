# > IF THE APP ONLY DOES BACKEND WORK, WE ONLY NEED URLS AND VIEWS FILES IN THE API FOLDER
from django.urls import path, include
# ? We need to import the class based views to use  them, just like we did for function based views
# from watchlist_app.api.views import movie_list, movie_details
from watchlist_app.api.views import WatchListAV, WatchListDetailAV, StreamPlatformAV
# > # URLs: map each API endpoint (movie/list/ and movie/<pk>) to the view that handles it

# In API-speak, each URL here is an *endpoint*: an address a client can send
# requests to. Add the 'movie/' prefix from watchmate/urls.py and you get:
#   /movie/list/  -> all movies   (a "list" or "collection" endpoint)
#   /movie/<pk>   -> one movie    (a "detail" or "instance" endpoint)
# ? movie is now changed to item
# This list + detail pair is the standard REST layout, and you'll see it in
# pretty much every DRF project.
#
# DRF preview: even with DRF these stay plain Django path() entries. Later on
# you can swap them for a DRF *Router*, which generates both the list and
# detail URLs from a single ViewSet class.
#
# Fun fact: the names 'watch-list' and 'item-detail' already follow the
# pattern DRF routers use ('<basename>-list', '<basename>-detail'), so they'll
# fit right in when you get there.
urlpatterns = [
    # > We need to write .as_view() for class based view
    path('list/', WatchListAV.as_view(), name='watch-list'),
    path('<int:pk>', WatchListDetailAV.as_view(), name='item-detail'),
    path('stream/', StreamPlatformAV.as_view(), name='stream')
]
