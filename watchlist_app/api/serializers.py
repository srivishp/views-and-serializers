# > # Serializers: convert Movie objects to JSON-ready data and back,
# > validate incoming data, and create/update movies
from rest_framework import serializers
from watchlist_app.models import Movie

# Starting with serializers. A serializer will map all the values of the API.


"""
If you prefer to keep your validation logic inside the serializer class,
rename your method to validate_name and remove the validators=[...] argument from the field.
DRF will automatically detect and run it
"""


# Creating a function for validation on an individual field (with validator)
def name_length(value):
    if len(value) > 50:
        raise serializers.ValidationError("Error: Name is too long!")


class MovieSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    # * Individual fields on a serializer can include validators
    name = serializers.CharField(validators=[name_length])
    description = serializers.CharField()
    active = serializers.BooleanField()

    # > CREATE
    # * Calling serializer.save() [in the views.py] runs this function
    def create(self, validated_data):
        # #validated_data: A Python dictionary containing only the data that passed all of the serializer's validation checks (name, director, rating, active etc..)
        # %The ** is an unpacking operator which converts the dictionary keys and values into keyword arguments (turning {'name': 'Inception'} into name='Inception').
        return Movie.objects.create(**validated_data)

    # > UPDATE
    # Here instance carries the old values, validated_data carries new values
    def update(self, instance, validated_data):
        instance.name = validated_data.get("name", instance.name)
        instance.description = validated_data.get(
            "description", instance.description)
        instance.active = validated_data.get("active", instance.active)
        instance.save()
        return instance

    # > Field level validation
    def validate_name(self, value):
        if len(value) < 1:
            raise serializers.ValidationError("Error: Name is required!")
        else:
            return value

    # > Object level validation
    def validate(self, data):
        if data['name'] == data['description']:
            raise serializers.ValidationError(
                "Title and Description cannot be the same!")
        else:
            return data
