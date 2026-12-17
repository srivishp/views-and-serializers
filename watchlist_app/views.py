from django.shortcuts import render  # Not used: API views don't render templates (see below).
from watchlist_app.models import Movie
from django.http import JsonResponse

# ---------------------------------------------------------------------------
# Big picture: how is this different from the template views you know?
#
# A regular Django view usually ends with render(request, 'page.html', context)
# and sends back a finished HTML page. An API view sends back *raw data* (JSON
# here) and lets the client (a React app, a mobile app, Postman, curl) decide
# how to show it. The server's job ends at "here's the data."
#
# There's no DRF in this file yet. This is plain Django doing the API work by
# hand. Seeing the manual version first makes it much clearer what DRF's
# Serializers and API views are actually saving you from. Look for the
# "DRF preview:" notes below.
# ---------------------------------------------------------------------------


def movie_list(request):
    # Heads up: this view never checks request.method. In a REST API, the HTTP
    # method is the *verb* and the URL is the *noun* (the "resource"):
    #   GET = read, POST = create, PUT/PATCH = update, DELETE = delete
    # (REST = REpresentational State Transfer: an architectural style built on
    # that noun + verb idea.) A proper API view declares which methods it
    # supports and replies "405 Method Not Allowed" to everything else.
    #
    # DRF preview: the @api_view(['GET']) decorator, or an APIView class with
    # get()/post() methods, handles this for you.

    movies = Movie.objects.all()

    # The problem: a QuerySet holds Movie *objects*, and Python's json module
    # has no idea how to turn a Movie object into JSON.
    #
    # The fix: .values() gives each row back as a plain dict, e.g.
    #   {'id': 1, 'name': 'Inception', 'description': '...', 'active': True}
    # and list() evaluates the (lazy) QuerySet into a real Python list, because
    # json can't handle QuerySets either.
    #
    # Turning complex objects (model instances, QuerySets) into native Python
    # types (dicts, lists, strings, numbers) that can be written out as JSON is
    # called *serialization*. That's exactly what this line does, by hand.
    #
    # DRF preview: a Serializer class does this job. You declare the fields to
    # expose once, and it also handles the reverse trip, *deserialization*:
    # incoming JSON -> validated Python data -> saved model instance.
    data = {
        'movies': list(movies.values())
    }

    # JsonResponse is a subclass of HttpResponse. It runs json.dumps() on your
    # data and sets the header "Content-Type: application/json", which tells
    # the client "this is JSON, not HTML."
    #
    # Gotcha: by default JsonResponse only accepts a dict (its safe=True
    # setting). That's why the list is wrapped in {'movies': [...]} instead of
    # being returned on its own.
    #
    # DRF preview: DRF's Response class is smarter. It can return a list
    # directly and picks the output format based on what the client asks for
    # (*content negotiation*). That's how you'll get DRF's clickable
    # "Browsable API" page when you open an endpoint in your browser.
    return JsonResponse(data)


def movie_details(request, pk):
    # pk ("primary key") comes from the <int:pk> part of the URL in urls.py,
    # so a request to /movie/3 calls movie_details(request, pk=3).
    #
    # Heads up: if no movie has this pk, .get() raises Movie.DoesNotExist and
    # the client gets a "500 Internal Server Error". That's the wrong signal
    # for an API. *Status codes* (the 3-digit number on every HTTP response:
    # 200 OK, 404 Not Found, 500 Server Error...) matter a lot here, because
    # there's usually no human reading an error page. The client's code
    # branches on that number. "That movie doesn't exist" should be a 404.
    #
    # DRF preview: you'll catch this and return
    # Response(status=status.HTTP_404_NOT_FOUND), and DRF sends back a proper
    # JSON error instead of an HTML crash page.
    movie = Movie.objects.get(pk=pk)

    # Same serialization job as above, done field by field for one object.
    # Downside: every new field on the model means updating this dict by hand
    # (notice 'id' isn't even included).
    #
    # DRF preview: a ModelSerializer reads the fields straight off your Movie
    # model, so the output stays in sync with the model automatically.
    data = {
        'name': movie.name,
        'description': movie.description,
        'active': movie.active
    }
    return JsonResponse(data)
