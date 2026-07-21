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

    readonly_fields = (
        "crime_id",
    )

    list_editable = (
        "status",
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

    readonly_fields = (
        "officer_id",
    )


@admin.register(Suspect)
class SuspectAdmin(admin.ModelAdmin):

    list_display = (
        "suspect_id",
        "name",
        "age",
        "phone",
    )

    readonly_fields = (
        "suspect_id",
    )

    search_fields = (
        "suspect_id",
        "name",
    )
    