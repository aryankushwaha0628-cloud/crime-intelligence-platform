from rest_framework import serializers
from .models import Crime, Suspect


class CrimeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Crime
        fields = "__all__"
        read_only_fields = ["crime_id"]


class SuspectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Suspect
        fields = "__all__"
        read_only_fields = ["suspect_id"]
