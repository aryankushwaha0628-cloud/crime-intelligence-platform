from rest_framework import serializers
from .models import Crime, Suspect, Officer, Evidence, TimelineEvent


class OfficerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Officer
        fields = "__all__"
        read_only_fields = ["officer_id"]


class CrimeSerializer(serializers.ModelSerializer):
    assigned_officer_detail = OfficerSerializer(source="assigned_officer", read_only=True)

    class Meta:
        model = Crime
        fields = "__all__"
        read_only_fields = ["crime_id"]


class SuspectSerializer(serializers.ModelSerializer):
    assigned_officer_detail = OfficerSerializer(source="assigned_officer", read_only=True)

    class Meta:
        model = Suspect
        fields = "__all__"
        read_only_fields = ["suspect_id"]


class EvidenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evidence
        fields = "__all__"
        read_only_fields = ["evidence_id"]


class TimelineEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimelineEvent
        fields = "__all__"
        read_only_fields = ["event_id"]
