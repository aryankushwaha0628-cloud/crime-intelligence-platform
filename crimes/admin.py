from django.contrib import admin
from .models import Crime, Officer, Suspect


@admin.register(Crime)
class CrimeAdmin(admin.ModelAdmin):

    list_display = (
        "crime_id",
        "title",
        "crime_type",
        "area",
        "status",
        "assigned_officer",
    )

    search_fields = (
        "crime_id",
        "title",
        "area",
    )


@admin.register(Officer)
class OfficerAdmin(admin.ModelAdmin):

    list_display = (
        "officer_id",
        "name",
        "rank",
        "station",
    )


@admin.register(Suspect)
class SuspectAdmin(admin.ModelAdmin):

    list_display = (
        "suspect_id",
        "name",
        "age",
        "phone",
    )
    