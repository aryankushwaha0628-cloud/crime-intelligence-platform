


from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q, Count

from .models import Crime, Officer, Suspect
from .forms import CrimeForm
from django.db.models.functions import ExtractMonth

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import CrimeSerializer

import csv
from io import StringIO
import pandas as pd
import math

from .forms import CSVImportForm


def dashboard(request):

    crimes = Crime.objects.all()

    total_crimes = crimes.count()

    active_cases = crimes.filter(status="Active").count()

    pending_cases = crimes.filter(status="Pending").count()

    crime_areas = crimes.values("area").distinct().count()
    
    crime_type_data = (
    Crime.objects
    .values("crime_type")
    .annotate(total=Count("crime_id"))
    )
    
    top_areas = (
    Crime.objects
    .values("area")
    .annotate(total=Count("crime_id"))
    .order_by("-total")
    )
    
    for area in top_areas:

       if area["total"] >= 8:
        area["risk"] = "High"
        area["density"] = "High Density"

       elif area["total"] >= 4:
        area["risk"] = "Medium"
        area["density"] = "Medium Density"

       else:
        area["risk"] = "Low"
        area["density"] = "Low Density"
    
    status_data = (
    Crime.objects
    .values("status")
    .annotate(total=Count("crime_id"))
  )
    
    officer_data = (
    Officer.objects
    .annotate(total_cases=Count("crime"))
   )
    
    total_officers = Officer.objects.count()

    total_suspects = Suspect.objects.count()
    
    top_hotspots = (
    Crime.objects
    .values("area")
    .annotate(total=Count("crime_id"))
    .order_by("-total")
    )
    
    high_severity_crimes = Crime.objects.filter(
    severity__in=["High", "Critical"]
    ).order_by("-crime_id")[:5]

    context = {
        "total_crimes": total_crimes,
        "active_cases": active_cases,
        "pending_cases": pending_cases,
        "crime_areas": crime_areas,
        "crimes": crimes.order_by("-crime_id")[:5],
        "crime_type_data": crime_type_data,
        "top_areas": top_areas,
        "status_data": status_data,
        "officer_data": officer_data,
        "total_officers": total_officers,
        "total_suspects": total_suspects,
        "top_hotspots": top_hotspots,
        "high_severity_crimes": high_severity_crimes,
        
        
    }

    return render(request, "dashboard.html", context)


def add_crime(request):

    if request.method == "POST":
        form = CrimeForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Crime record saved successfully!"
            )

            return redirect("crime_list")

        else:
            print(form.errors)

    else:
        form = CrimeForm()

    return render(
        request,
        "add_crime.html",
        {"form": form}
    )
    
from django.db.models import Q
    
def crime_detail(request, crime_id):

    crime = Crime.objects.get(crime_id=crime_id)

    return render(
        request,
        "crime_detail.html",
        {"crime": crime}
    )
    
def edit_crime(request, crime_id):

    crime = Crime.objects.get(crime_id=crime_id)

    if request.method == "POST":

        form = CrimeForm(
            request.POST,
            instance=crime
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Crime updated successfully!"
            )

            return redirect(
                "crime_detail",
                crime_id=crime.crime_id
            )

    else:

        form = CrimeForm(instance=crime)

    return render(
        request,
        "edit_crime.html",
        {
            "form": form,
            "crime": crime,
        }
    )
    
def delete_crime(request, crime_id):

    crime = Crime.objects.get(crime_id=crime_id)

    if request.method == "POST":

        crime.delete()

        messages.success(
            request,
            "Crime record deleted successfully!"
        )

        return redirect("crime_list")

    return render(
        request,
        "delete_crime.html",
        {"crime": crime}
    )
    
def crime_list(request):

    search = request.GET.get("search")
    status = request.GET.get("status")
    
    # Latitude and longitude search
    latitude = request.GET.get("latitude")
    longitude = request.GET.get("longitude")
    radius = request.GET.get("radius", "5")

    crimes = Crime.objects.all().order_by("-crime_id")

    if search:
        crimes = crimes.filter(
            Q(crime_id__icontains=search) |
            Q(title__icontains=search) |
            Q(area__icontains=search) |
            Q(status__icontains=search)
        )

    if status:
        crimes = crimes.filter(status=status)
    
    # If latitude and longitude provided, filter by distance
    if latitude and longitude:
        try:
            lat = float(latitude)
            lon = float(longitude)
            rad = float(radius)
            
            # Get crimes with valid coordinates
            crimes = crimes.exclude(
                latitude__isnull=True
            ).exclude(
                longitude__isnull=True
            )
            
            # Filter by distance using haversine formula
            crimes_in_radius = []
            for crime in crimes:
                distance = haversine_distance(lat, lon, crime.latitude, crime.longitude)
                if distance <= rad:
                    crime.distance_km = round(distance, 2)
                    crimes_in_radius.append(crime)
            
            crimes = crimes_in_radius
        except ValueError:
            pass

    return render(
        request,
        "crime_list.html",
        {
            "crimes": crimes,
            "latitude": latitude,
            "longitude": longitude,
            "radius": radius
        }
    )
    
def officer_list(request):

    officers = Officer.objects.all()

    return render(
        request,
        "officer_list.html",
        {"officers": officers}
    )
    
def suspect_list(request):

    suspects = Suspect.objects.all()

    return render(
        request,
        "suspect_list.html",
        {"suspects": suspects}
    )
    
def suspect_detail(request, suspect_id):

    suspect = Suspect.objects.get(suspect_id=suspect_id)

    linked_crimes = Crime.objects.filter(
        suspects=suspect
    )

    return render(
        request,
        "suspect_detail.html",
        {
            "suspect": suspect,
            "linked_crimes": linked_crimes
        }
    )
    
def crime_map(request):

    crimes = Crime.objects.exclude(
        latitude__isnull=True
    ).exclude(
        longitude__isnull=True
    )

    # Restrict to India bounds by default (latitude/longitude roughly covering mainland India)
    INDIA_MIN_LAT = 6.55
    INDIA_MAX_LAT = 37.1
    INDIA_MIN_LNG = 68.0
    INDIA_MAX_LNG = 97.4

    crimes = crimes.filter(
        latitude__gte=INDIA_MIN_LAT,
        latitude__lte=INDIA_MAX_LAT,
        longitude__gte=INDIA_MIN_LNG,
        longitude__lte=INDIA_MAX_LNG
    )

    # Accept filters from query params so the map can show filtered results
    area = request.GET.get("area")
    crime_type = request.GET.get("crime_type")
    status = request.GET.get("status")
    severity = request.GET.get("severity")
    date = request.GET.get("date")
    search = request.GET.get("search")

    # Bounding box filter (min_lat, min_lng, max_lat, max_lng)
    min_lat = request.GET.get("min_lat")
    min_lng = request.GET.get("min_lng")
    max_lat = request.GET.get("max_lat")
    max_lng = request.GET.get("max_lng")

    if min_lat and min_lng and max_lat and max_lng:
        try:
            min_lat_f = float(min_lat)
            min_lng_f = float(min_lng)
            max_lat_f = float(max_lat)
            max_lng_f = float(max_lng)

            crimes = crimes.filter(
                latitude__gte=min_lat_f,
                latitude__lte=max_lat_f,
                longitude__gte=min_lng_f,
                longitude__lte=max_lng_f
            )
        except ValueError:
            # Ignore invalid bbox params
            pass

    if date:
        crimes = crimes.filter(date=date)

    if area:
        crimes = crimes.filter(area__icontains=area)

    if crime_type:
        crimes = crimes.filter(crime_type__icontains=crime_type)

    if status:
        crimes = crimes.filter(status__icontains=status)

    if severity:
        crimes = crimes.filter(severity__icontains=severity)

    if search:
        crimes = crimes.filter(
            Q(crime_id__icontains=search) |
            Q(title__icontains=search) |
            Q(area__icontains=search) |
            Q(status__icontains=search)
        )

    return render(
        request,
        "crime_map.html",
        {
            "crimes": crimes
        }
    )
    
def alerts(request):

    alert_crimes = Crime.objects.filter(
        severity__in=["High", "Critical"]
    ).order_by("-crime_id")

    return render(
        request,
        "alerts.html",
        {
            "alert_crimes": alert_crimes
        }
    )


def crime_trends(request):

    trend_data = (
        Crime.objects
        .values("crime_type")
        .annotate(total=Count("crime_id"))
        .order_by("-total")
    )

    return render(
        request,
        "crime_trends.html",
        {
            "trend_data": trend_data
        }
    )


def monthly_stats(request):

    monthly_data = (
        Crime.objects
        .annotate(month=ExtractMonth("date"))
        .values("month")
        .annotate(total=Count("crime_id"))
        .order_by("month")
    )

    return render(
        request,
        "monthly_stats.html",
        {
            "monthly_data": monthly_data
        }
    )


def risk_analysis(request):

    risk_data = (
        Crime.objects
        .values("area")
        .annotate(total=Count("crime_id"))
        .order_by("-total")
    )

    for area in risk_data:

        if area["total"] >= 8:
            area["risk"] = "High"

        elif area["total"] >= 4:
            area["risk"] = "Medium"

        else:
            area["risk"] = "Low"

    return render(
        request,
        "risk_analysis.html",
        {
            "risk_data": risk_data
        }
    )

def intelligence_reports(request):

    total_crimes = Crime.objects.count()

    active_cases = Crime.objects.filter(
        status="Active"
    ).count()

    high_severity = Crime.objects.filter(
        severity__in=["High", "Critical"]
    ).count()

    top_area = (
        Crime.objects
        .values("area")
        .annotate(total=Count("crime_id"))
        .order_by("-total")
        .first()
    )

    top_crime_type = (
        Crime.objects
        .values("crime_type")
        .annotate(total=Count("crime_id"))
        .order_by("-total")
        .first()
    )

    context = {

        "total_crimes": total_crimes,

        "active_cases": active_cases,

        "high_severity": high_severity,

        "top_area": top_area,

        "top_crime_type": top_crime_type,

    }

    return render(
        request,
        "intelligence_reports.html",
        context
    )


def predictions(request):

    prediction_data = (
        Crime.objects
        .values("area")
        .annotate(total=Count("crime_id"))
        .order_by("-total")
    )

    for area in prediction_data:

        if area["total"] >= 8:

            area["prediction"] = (
                "High chance of crime increase"
            )

        elif area["total"] >= 4:

            area["prediction"] = (
                "Moderate crime growth expected"
            )

        else:

            area["prediction"] = (
                "Crime level expected to remain stable"
            )

    return render(
        request,
        "predictions.html",
        {
            "prediction_data": prediction_data
        }
    )
    
def import_csv(request):

    form = CSVImportForm()

    if request.method == "POST":

        form = CSVImportForm(request.POST, request.FILES)

        if form.is_valid():

            csv_file = request.FILES["csv_file"]
            raw_data = csv_file.read().decode("utf-8", errors="replace")
            reader = csv.DictReader(StringIO(raw_data))

            created = 0
            skipped = 0
            for row in reader:
                row = {k.strip(): (v.strip() if isinstance(v, str) else v) for k, v in row.items()}
                title = row.get("title")
                crime_type = row.get("crime_type")
                area = row.get("area")
                status = row.get("status", "Pending")
                severity = row.get("severity", "Medium")
                date_value = row.get("date")
                latitude = row.get("latitude")
                longitude = row.get("longitude")
                description = row.get("description", "")

                if not title or not crime_type or not area or not date_value:
                    skipped += 1
                    continue

                try:
                    latitude = float(latitude) if latitude not in [None, "", "N/A"] else None
                except (TypeError, ValueError):
                    latitude = None

                try:
                    longitude = float(longitude) if longitude not in [None, "", "N/A"] else None
                except (TypeError, ValueError):
                    longitude = None

                try:
                    date = pd.to_datetime(date_value, errors="coerce").date()
                except Exception:
                    date = None

                if not date:
                    skipped += 1
                    continue

                Crime.objects.create(
                    title=title,
                    crime_type=crime_type,
                    area=area,
                    status=status,
                    date=date,
                    latitude=latitude,
                    longitude=longitude,
                    severity=severity,
                    description=description,
                )
                created += 1

            messages.success(
                request,
                f"CSV import completed: {created} created, {skipped} skipped."
            )

            return redirect("crime_list")

    return render(
        request,
        "import_csv.html",
        {"form": form}
    )

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Crime
from .serializers import CrimeSerializer


@api_view(["GET"])
def crime_api(request):

    crimes = Crime.objects.all()

    # Get filters from URL
    area = request.GET.get("area")
    crime_type = request.GET.get("crime_type")
    status = request.GET.get("status")
    severity = request.GET.get("severity")
    date = request.GET.get("date")

    # Apply filters
    if date:
        crimes = crimes.filter(date=date)
    if area:
        crimes = crimes.filter(area__icontains=area)

    if crime_type:
        crimes = crimes.filter(crime_type__icontains=crime_type)

    if status:
        crimes = crimes.filter(status__icontains=status)

    if severity:
        crimes = crimes.filter(severity__icontains=severity)

    # Search across multiple fields (crime_id, title, area, status)
    search = request.GET.get('search')
    if search:
        crimes = crimes.filter(
            Q(crime_id__icontains=search) |
            Q(title__icontains=search) |
            Q(area__icontains=search) |
            Q(status__icontains=search)
        )

    # Bounding box filter for map-based queries
    min_lat = request.GET.get("min_lat")
    min_lng = request.GET.get("min_lng")
    max_lat = request.GET.get("max_lat")
    max_lng = request.GET.get("max_lng")

    if min_lat and min_lng and max_lat and max_lng:
        try:
            min_lat_f = float(min_lat)
            min_lng_f = float(min_lng)
            max_lat_f = float(max_lat)
            max_lng_f = float(max_lng)

            crimes = crimes.filter(
                latitude__gte=min_lat_f,
                latitude__lte=max_lat_f,
                longitude__gte=min_lng_f,
                longitude__lte=max_lng_f
            )
        except ValueError:
            pass

    serializer = CrimeSerializer(crimes, many=True)

    return Response(serializer.data)

from collections import Counter
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Crime

@api_view(["GET"])
def crime_analytics(request):

    crimes = Crime.objects.all()

    total_crimes = crimes.count()

    active_cases = crimes.filter(status="Active").count()

    solved_cases = crimes.filter(status="Solved").count()

    high_severity = crimes.filter(severity="High").count()

    critical_severity = crimes.filter(severity="Critical").count()

    # Most common crime type
    crime_types = Counter(
        crimes.values_list("crime_type", flat=True)
    )

    # Most affected area
    areas = Counter(
        crimes.values_list("area", flat=True)
    )

    return Response({
        "total_crimes": total_crimes,
        "active_cases": active_cases,
        "solved_cases": solved_cases,
        "high_severity": high_severity,
        "critical_severity": critical_severity,
        "top_crime_types": crime_types.most_common(5),
        "top_areas": areas.most_common(5),
    })
    
@api_view(["GET"])
def hotspot_api(request):
    """
    Return crime hotspot information.
    """

    crimes = Crime.objects.all()

    area_count = Counter(
        crimes.values_list("area", flat=True)
    )

    hotspot_list = []

    for area, count in area_count.most_common():

        if count >= 10:
            risk = "Very High"

        elif count >= 5:
            risk = "High"

        elif count >= 3:
            risk = "Medium"

        else:
            risk = "Low"

        hotspot_list.append({
            "area": area,
            "crime_count": count,
            "risk": risk
        })

    return Response(hotspot_list)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .api.prediction_service import predict_crime

@api_view(["POST"])
def predict_api(request):

    try:

        area = request.data.get("area")
        severity = request.data.get("severity") or "Medium"
        day = request.data.get("day") or "Monday"
        month = request.data.get("month") or "July"
        hour = int(request.data.get("hour") or 12)

        crime, confidence = predict_crime(
            area,
            severity,
            day,
            month,
            hour
        )

        return Response({
            "predicted_crime": crime,
            "confidence": confidence,
            "recommendation":
                f"Deploy additional patrols to {area} because "
                f"{crime} is predicted with {confidence}% confidence."
        })

    except Exception as e:

        print("Prediction API Error:", e)

        return Response(
            {
                "error": str(e)
            },
            status=500
        )
    
from rest_framework.decorators import api_view
from rest_framework.response import Response

from crime_ai_agent.graph.crime_graph import crime_graph


@api_view(["POST"])
def ai_assistant(request):

    query = request.data.get("query", "")

    result = crime_graph.invoke({
        "query": query
    })

    return Response({
        "response": result["response"]
    })

from django.shortcuts import render

def ai_chat(request):
    return render(request, "ai_chat.html")


from .serializers import SuspectSerializer
from collections import Counter


@api_view(["GET"])
def suspects_api(request):
    suspects = Suspect.objects.all()
    serializer = SuspectSerializer(suspects, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def deployment_api(request):
    """
    Generate deployment recommendations based on hotspots.
    """
    crimes = Crime.objects.all()
    area_count = Counter(crimes.values_list("area", flat=True))
    deployments = []

    for area, count in area_count.most_common():
        if count >= 10:
            recommendation = "Deploy 3 additional patrol vehicles and activate full CCTV monitoring."
        elif count >= 5:
            recommendation = "Deploy 2 additional patrol vehicles and schedule regular nightly sweeps."
        elif count >= 3:
            recommendation = "Deploy 1 additional patrol vehicle during peak hours."
        else:
            recommendation = "Maintain routine patrols."

        deployments.append({
            "area": area,
            "crime_count": count,
            "recommendation": recommendation
        })

    return Response(deployments)


def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance between two points 
    on the earth (specified in decimal degrees) in kilometers
    """
    # Convert decimal degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    r = 6371  # Radius of earth in kilometers
    
    return c * r


@api_view(["GET"])
def search_by_coordinates(request):
    """
    Search crimes by latitude and longitude with optional radius.
    
    Parameters:
    - latitude: Required. Center latitude
    - longitude: Required. Center longitude
    - radius: Optional. Search radius in kilometers (default: 5)
    - crime_type: Optional. Filter by crime type
    - status: Optional. Filter by status
    - severity: Optional. Filter by severity
    
    Returns: List of crimes within the specified radius
    """
    try:
        latitude = float(request.GET.get("latitude"))
        longitude = float(request.GET.get("longitude"))
        radius = float(request.GET.get("radius", 5))  # Default 5 km
        
        # Get all crimes with valid coordinates
        crimes = Crime.objects.exclude(
            latitude__isnull=True
        ).exclude(
            longitude__isnull=True
        )
        
        # Apply optional filters
        crime_type = request.GET.get("crime_type")
        if crime_type:
            crimes = crimes.filter(crime_type__icontains=crime_type)
        
        status = request.GET.get("status")
        if status:
            crimes = crimes.filter(status__icontains=status)
        
        severity = request.GET.get("severity")
        if severity:
            crimes = crimes.filter(severity__icontains=severity)
        
        # Filter by distance
        crimes_in_radius = []
        for crime in crimes:
            distance = haversine_distance(
                latitude, 
                longitude, 
                crime.latitude, 
                crime.longitude
            )
            if distance <= radius:
                crimes_in_radius.append(crime)
        
        serializer = CrimeSerializer(crimes_in_radius, many=True)
        
        return Response({
            "center": {
                "latitude": latitude,
                "longitude": longitude
            },
            "radius_km": radius,
            "crimes_found": len(crimes_in_radius),
            "crimes": serializer.data
        })
    
    except ValueError:
        return Response({
            "error": "Invalid latitude or longitude format. Must be numeric."
        }, status=400)
    except Exception as e:
        return Response({
            "error": str(e)
        }, status=400)
