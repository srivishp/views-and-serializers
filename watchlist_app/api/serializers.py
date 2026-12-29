# > # Serializers: convert Movie objects to JSON-ready data and back,
# > validate incoming data, and create/update movies
from rest_framework import serializers
from watchlist_app.models import WatchList, StreamPlatform

# Starting with serializers. A serializer will map all the values of the API.

"""
ModelSerializer is a shortcut built on top of Serializer that automatically generates fields,
validators, and default .create() / .update() logic from a Django model.
A plain Serializer gives you manual, low-level control over every field and persistence step,
making it better suited for non-model inputs or heavily customized payloads.
"""

# > MODEL SERIALIZER


class StreamPlatformSerializer(serializers.ModelSerializer):
    class Meta:
        model = StreamPlatform
        fields = "__all__"


class WatchListSerializer(serializers.ModelSerializer):

    # # Here we are going to add another field in the data without adding it to the model
    # SerializerMethodField is a read-only field in Django REST Framework (DRF)
    # that computes its serialized value by calling a method on the serializer
    # It's handy when you want computed, formatted, or context-dependent data in an API response
    # without adding a new column to your database.
    len_name = serializers.SerializerMethodField()

    class Meta:
        model = WatchList
        # Defining all fields (id (created automatically), name,description,active)
        fields = "__all__"
        # fields = ["id", "name", "description"]
        # Or you can do exclude=["active"]

    # object has access to all the data
    def get_len_name(self, object):
        length = len(object.title)
        return length


"""
If you prefer to keep your validation logic inside the serializer class,
rename your method to validate_name and remove the validators=[...] argument from the field.
DRF will automatically detect and run it
"""
# # Creating a function for validation on an individual field (with validator)
# def name_length(value):
#     if len(value) > 50:
#         raise serializers.ValidationError("Error: Name is too long!")

# > SERIALIZER
# class MovieSerializer(serializers.Serializer):

#     id = serializers.IntegerField(read_only=True)
#     # * Individual fields on a serializer can include validators
#     name = serializers.CharField(validators=[name_length])
#     description = serializers.CharField()
#     active = serializers.BooleanField()

#     # > CREATE
#     # * Calling serializer.save() [in the views.py] runs this function
#     def create(self, validated_data):
#         # #validated_data: A Python dictionary containing only the data that passed all of the serializer's validation checks (name, director, rating, active etc..)
#         # %The ** is an unpacking operator which converts the dictionary keys and values into keyword arguments (turning {'name': 'Inception'} into name='Inception').
#         return Movie.objects.create(**validated_data)

#     # > UPDATE
#     # Here instance carries the old values, validated_data carries new values
#     def update(self, instance, validated_data):
#         instance.name = validated_data.get("name", instance.name)
#         instance.description = validated_data.get(
#             "description", instance.description)
#         instance.active = validated_data.get("active", instance.active)
#         instance.save()
#         return instance

#     # > Field level validation
#     def validate_name(self, value):
#         if len(value) < 1:
#             raise serializers.ValidationError("Error: Name is required!")
#         else:
#             return value

#     # > Object level validation
#     def validate(self, data):
#         if data['name'] == data['description']:
#             raise serializers.ValidationError(
#                 "Title and Description cannot be the same!")
#         else:
#             return data
