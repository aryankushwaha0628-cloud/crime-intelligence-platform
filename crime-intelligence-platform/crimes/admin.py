from django.contrib import admin
from .models import Crime, Officer, Suspect, Evidence, TimelineEvent


@admin.register(Crime)
class CrimeAdmin(admin.ModelAdmin):
    list_display = (
        "fir_number",
        "title",
        "crime_type",
        "area",
        "district",
        "status",
        "severity",
        "assigned_officer",
    )
    readonly_fields = ("crime_id", "fir_number")
    list_editable = ("status", "severity")
    search_fields = ("crime_id", "fir_number", "title", "area", "district")


@admin.register(Officer)
class OfficerAdmin(admin.ModelAdmin):
    list_display = (
        "officer_id",
        "badge_number",
        "name",
        "rank",
        "station",
        "district",
        "role",
    )
    readonly_fields = ("officer_id",)
    search_fields = ("officer_id", "badge_number", "name", "station")


@admin.register(Suspect)
class SuspectAdmin(admin.ModelAdmin):
    list_display = (
        "suspect_id",
        "name",
        "aliases",
        "age",
        "status",
        "risk_level",
        "assigned_officer",
    )
    readonly_fields = ("suspect_id",)
    list_editable = ("status", "risk_level")
    search_fields = ("suspect_id", "name", "aliases", "district")


@admin.register(Evidence)
class EvidenceAdmin(admin.ModelAdmin):
    list_display = (
        "evidence_id",
        "title",
        "evidence_type",
        "crime",
        "criminal",
        "uploaded_by",
        "verification_status",
    )
    readonly_fields = ("evidence_id", "upload_date")
    list_editable = ("verification_status",)
    search_fields = ("evidence_id", "title", "description")


@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
    list_display = (
        "event_id",
        "event_type",
        "title",
        "event_date",
        "crime",
        "criminal",
    )
    readonly_fields = ("event_id", "created_at")
    search_fields = ("event_id", "title", "event_type")