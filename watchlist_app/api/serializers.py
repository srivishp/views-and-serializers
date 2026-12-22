from rest_framework import serializers
from watchlist_app.models import Movie

# Starting with serializers

# This serializer will map all the values


class MovieSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    description = serializers.CharField()
    active = serializers.BooleanField()

    # * Calling serializer.save() [in the views.py] runs this function
    def create(self, validated_data):
        # #validated_data: A Python dictionary containing only the data that passed all of the serializer's validation checks (name, director, rating, active etc..)
        # %The ** is an unpacking operator which converts the dictionary keys and values into keyword arguments (turning {'name': 'Inception'} into name='Inception').
        return Movie.objects.create(**validated_data)
