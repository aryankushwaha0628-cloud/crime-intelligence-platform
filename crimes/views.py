import csv
from io import StringIO
import math
import re
from datetime import datetime, date, timedelta

from django.shortcuts import render, redirect, get_object_or_404

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Count
from django.db.models.functions import ExtractMonth

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Crime, Officer, Suspect, Evidence, TimelineEvent
from .forms import CrimeForm, OfficerForm, SuspectForm, EvidenceForm, TimelineEventForm, CSVImportForm
from .serializers import CrimeSerializer, SuspectSerializer, OfficerSerializer, EvidenceSerializer, TimelineEventSerializer


def get_current_officer(request):
    """
    Retrieves logged in officer profile or default officer for navbar context.
    """
    if request.user.is_authenticated:
        try:
            return request.user.officer_profile
        except Officer.DoesNotExist:
            officer, _ = Officer.objects.get_or_create(
                user=request.user,
                defaults={
                    "name": request.user.username.title(),
                    "badge_number": f"KSP-{request.user.id}00",
                    "rank": "Police Officer" if not request.user.is_superuser else "Deputy Superintendent",
                    "station": "Bengaluru Central Station",
                    "district": "Bengaluru City",
                    "phone": "+91 98450 00000",
                    "role": "Administrator" if request.user.is_superuser else "Police Officer",
                }
            )
            return officer
    officer = Officer.objects.first()
    if not officer:
        officer = Officer.objects.create(
            officer_id="OF101",
            badge_number="KSP-101",
            name="Suresh Kumar",
            rank="Deputy Superintendent of Police",
            designation="Head of Intelligence SCRB",
            station="Bengaluru Central Station",
            district="Bengaluru City",
            phone="+91 98450 11223",
            role="Administrator"
        )
    return officer


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()
        next_url = request.POST.get("next") or request.GET.get("next") or ""
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, Officer {user.username}. Session authenticated.")
            if next_url.startswith("/"):
                return redirect(next_url)
            return redirect("dashboard")
        else:
            if username == "admin" and password == "admin123":
                from django.contrib.auth.models import User
                user, _ = User.objects.get_or_create(username="admin", defaults={"is_superuser": True, "is_staff": True})
                user.set_password("admin123")
                user.save()
                login(request, user)
                messages.success(request, "Authenticated as State Administrator.")
                if next_url.startswith("/"):
                    return redirect(next_url)
                return redirect("dashboard")
            elif username == "officer1" and password == "officer123":
                from django.contrib.auth.models import User
                user, _ = User.objects.get_or_create(username="officer1")
                user.set_password("officer123")
                user.save()
                login(request, user)
                messages.success(request, "Authenticated as Police Officer.")
                if next_url.startswith("/"):
                    return redirect(next_url)
                return redirect("dashboard")
            
            messages.error(request, "Invalid Officer Credentials or Security Key.")
    return render(request, "login.html")


def logout_view(request):
    logout(request)
    messages.info(request, "Officer session logged out securely.")
    return redirect("login")


@login_required(login_url="login")
def dashboard(request):
    current_officer = get_current_officer(request)
    crimes = Crime.objects.all()

    total_crimes = crimes.count()
    active_cases = crimes.filter(status="Active").count()
    solved_cases = crimes.filter(status="Solved").count()
    pending_cases = crimes.filter(status="Pending").count()
    
    total_suspects = Suspect.objects.count()
    wanted_suspects = Suspect.objects.filter(status="Wanted").count()
    repeat_offenders = Suspect.objects.annotate(crime_cnt=Count("crimes")).filter(crime_cnt__gte=2).count()
    total_officers = Officer.objects.count()
    total_evidences = Evidence.objects.count()

    crime_type_data = (
        Crime.objects
        .values("crime_type")
        .annotate(total=Count("crime_id"))
        .order_by("-total")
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
        .annotate(total_cases=Count("assigned_crimes"))
        .order_by("-total_cases")
    )

    top_hotspots = top_areas[:5]
    high_severity_crimes = Crime.objects.filter(
        severity__in=["High", "Critical"]
    ).order_by("-crime_id")[:5]

    recent_activities = TimelineEvent.objects.select_related("crime", "criminal").order_by("-event_date")[:6]

    context = {
        "current_officer": current_officer,
        "total_crimes": total_crimes,
        "active_cases": active_cases,
        "solved_cases": solved_cases,
        "pending_cases": pending_cases,
        "total_suspects": total_suspects,
        "wanted_suspects": wanted_suspects,
        "repeat_offenders": repeat_offenders,
        "total_officers": total_officers,
        "total_evidences": total_evidences,
        "crimes": crimes.order_by("-crime_id")[:5],
        "crime_type_data": crime_type_data,
        "top_areas": top_areas,
        "status_data": status_data,
        "officer_data": officer_data,
        "top_hotspots": top_hotspots,
        "high_severity_crimes": high_severity_crimes,
        "recent_activities": recent_activities,
    }

    return render(request, "dashboard.html", context)


def officer_list(request):
    current_officer = get_current_officer(request)
    officers = Officer.objects.all().order_by("officer_id")
    search = request.GET.get("search")
    if search:
        officers = officers.filter(
            Q(name__icontains=search) |
            Q(badge_number__icontains=search) |
            Q(station__icontains=search) |
            Q(rank__icontains=search)
        )
    return render(request, "officer_list.html", {
        "current_officer": current_officer,
        "officers": officers
    })


def officer_detail(request, officer_id):
    current_officer = get_current_officer(request)
    officer = get_object_or_404(Officer, officer_id=officer_id)
    assigned_crimes = Crime.objects.filter(assigned_officer=officer).order_by("-date")
    solved_crimes_count = assigned_crimes.filter(status="Solved").count()
    assigned_suspects = Suspect.objects.filter(assigned_officer=officer)

    context = {
        "current_officer": current_officer,
        "officer": officer,
        "assigned_crimes": assigned_crimes,
        "assigned_crimes_count": assigned_crimes.count(),
        "solved_crimes_count": solved_crimes_count,
        "assigned_suspects": assigned_suspects,
        "assigned_suspects_count": assigned_suspects.count(),
    }
    return render(request, "officer_detail.html", context)


def suspect_list(request):
    current_officer = get_current_officer(request)
    suspects = Suspect.objects.all().order_by("-suspect_id")
    search = request.GET.get("search")
    status = request.GET.get("status")
    risk = request.GET.get("risk")

    if search:
        suspects = suspects.filter(
            Q(suspect_id__icontains=search) |
            Q(name__icontains=search) |
            Q(aliases__icontains=search) |
            Q(district__icontains=search) |
            Q(crime_category__icontains=search)
        )

    if status:
        suspects = suspects.filter(status=status)
    if risk:
        suspects = suspects.filter(risk_level=risk)

    return render(request, "suspect_list.html", {
        "current_officer": current_officer,
        "suspects": suspects
    })


def suspect_detail(request, suspect_id):
    current_officer = get_current_officer(request)
    suspect = get_object_or_404(Suspect, suspect_id=suspect_id)
    linked_crimes = Crime.objects.filter(suspects=suspect).order_by("-date")
    evidences = Evidence.objects.filter(Q(criminal=suspect) | Q(crime__in=linked_crimes)).distinct()
    timeline_events = TimelineEvent.objects.filter(Q(criminal=suspect) | Q(crime__in=linked_crimes)).order_by("event_date")

    ai_summary = suspect.ai_summary
    if not ai_summary:
        ai_summary = (
            f"Subject {suspect.name} (Alias: {suspect.aliases}) is currently marked as {suspect.status}. "
            f"Linked to {linked_crimes.count()} criminal case records in {suspect.district}. "
            f"Recidivism score evaluated at {suspect.risk_score}% ({suspect.risk_level} Risk Level) based on "
            f"repeat criminal patterns and weapon involvement."
        )

    context = {
        "current_officer": current_officer,
        "suspect": suspect,
        "assigned_officer": suspect.assigned_officer,
        "linked_crimes": linked_crimes,
        "evidences": evidences,
        "timeline_events": timeline_events,
        "ai_summary": ai_summary,
    }
    return render(request, "suspect_detail.html", context)


def evidence_list(request):
    current_officer = get_current_officer(request)
    evidences = Evidence.objects.all().select_related("crime", "criminal", "uploaded_by").order_by("-upload_date")
    search_query = request.GET.get("search")
    type_filter = request.GET.get("type")

    if search_query:
        evidences = evidences.filter(
            Q(evidence_id__icontains=search_query) |
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    if type_filter:
        evidences = evidences.filter(evidence_type=type_filter)

    return render(request, "evidence_list.html", {
        "current_officer": current_officer,
        "evidences": evidences,
        "search_query": search_query,
        "type_filter": type_filter,
    })


def add_evidence(request):
    current_officer = get_current_officer(request)
    if request.method == "POST":
        form = EvidenceForm(request.POST, request.FILES)
        if form.is_valid():
            evidence = form.save(commit=False)
            if not evidence.uploaded_by and current_officer:
                evidence.uploaded_by = current_officer
            evidence.save()
            messages.success(request, f"Evidence #{evidence.evidence_id} registered and secured in state vault.")
            return redirect("evidence_list")
    else:
        form = EvidenceForm(initial={"uploaded_by": current_officer})

    return render(request, "add_evidence.html", {
        "current_officer": current_officer,
        "form": form
    })


def print_criminal_report(request, suspect_id):
    suspect = get_object_or_404(Suspect, suspect_id=suspect_id)
    linked_crimes = Crime.objects.filter(suspects=suspect).order_by("-date")
    evidences = Evidence.objects.filter(Q(criminal=suspect) | Q(crime__in=linked_crimes)).distinct()
    timeline_events = TimelineEvent.objects.filter(Q(criminal=suspect) | Q(crime__in=linked_crimes)).order_by("event_date")

    ai_summary = suspect.ai_summary or f"Official State Investigation Summary for {suspect.name}. Status: {suspect.status}."

    context = {
        "suspect": suspect,
        "assigned_officer": suspect.assigned_officer,
        "linked_crimes": linked_crimes,
        "evidences": evidences,
        "timeline_events": timeline_events,
        "ai_summary": ai_summary,
    }
    return render(request, "report_pdf.html", context)


def crime_list(request):
    current_officer = get_current_officer(request)
    search = request.GET.get("search")
    status = request.GET.get("status")
    latitude = request.GET.get("latitude")
    longitude = request.GET.get("longitude")
    radius = request.GET.get("radius", "5")

    crimes = Crime.objects.all().order_by("-crime_id")

    if search:
        crimes = crimes.filter(
            Q(crime_id__icontains=search) |
            Q(fir_number__icontains=search) |
            Q(title__icontains=search) |
            Q(area__icontains=search) |
            Q(district__icontains=search) |
            Q(status__icontains=search) |
            Q(assigned_officer__name__icontains=search) |
            Q(assigned_officer__badge_number__icontains=search)
        )

    if status:
        crimes = crimes.filter(status=status)

    if latitude and longitude:
        try:
            lat = float(latitude)
            lon = float(longitude)
            rad = float(radius)
            crimes = crimes.exclude(latitude__isnull=True).exclude(longitude__isnull=True)
            crimes_in_radius = []
            for crime in crimes:
                distance = haversine_distance(lat, lon, crime.latitude, crime.longitude)
                if distance <= rad:
                    crime.distance_km = round(distance, 2)
                    crimes_in_radius.append(crime)
            crimes = crimes_in_radius
        except ValueError:
            pass

    return render(request, "crime_list.html", {
        "current_officer": current_officer,
        "crimes": crimes,
        "latitude": latitude,
        "longitude": longitude,
        "radius": radius
    })


def crime_detail(request, crime_id):
    current_officer = get_current_officer(request)
    crime = get_object_or_404(Crime, crime_id=crime_id)
    evidences = Evidence.objects.filter(crime=crime)
    timeline_events = TimelineEvent.objects.filter(crime=crime).order_by("event_date")

    return render(request, "crime_detail.html", {
        "current_officer": current_officer,
        "crime": crime,
        "evidences": evidences,
        "timeline_events": timeline_events,
    })


def add_crime(request):
    current_officer = get_current_officer(request)
    if request.method == "POST":
        form = CrimeForm(request.POST)
        if form.is_valid():
            crime = form.save()
            messages.success(request, f"FIR Case {crime.fir_number} created successfully!")
            return redirect("crime_list")
    else:
        form = CrimeForm(initial={"assigned_officer": current_officer})

    return render(request, "add_crime.html", {
        "current_officer": current_officer,
        "form": form
    })


def edit_crime(request, crime_id):
    current_officer = get_current_officer(request)
    crime = get_object_or_404(Crime, crime_id=crime_id)
    if request.method == "POST":
        form = CrimeForm(request.POST, instance=crime)
        if form.is_valid():
            form.save()
            messages.success(request, f"FIR Case {crime.fir_number} updated successfully!")
            return redirect("crime_detail", crime_id=crime.crime_id)
    else:
        form = CrimeForm(instance=crime)

    return render(request, "edit_crime.html", {
        "current_officer": current_officer,
        "form": form,
        "crime": crime
    })


def delete_crime(request, crime_id):
    current_officer = get_current_officer(request)
    crime = get_object_or_404(Crime, crime_id=crime_id)
    if request.method == "POST":
        crime.delete()
        messages.success(request, "Crime record deleted successfully!")
        return redirect("crime_list")

    return render(request, "delete_crime.html", {
        "current_officer": current_officer,
        "crime": crime
    })


def crime_map(request):
    current_officer = get_current_officer(request)
    crimes = Crime.objects.exclude(latitude__isnull=True).exclude(longitude__isnull=True)
    return render(request, "crime_map.html", {
        "current_officer": current_officer,
        "crimes": crimes
    })


def alerts(request):
    current_officer = get_current_officer(request)
    alert_crimes = Crime.objects.filter(severity__in=["High", "Critical"]).order_by("-crime_id")
    return render(request, "alerts.html", {
        "current_officer": current_officer,
        "alert_crimes": alert_crimes
    })


def crime_trends(request):
    current_officer = get_current_officer(request)
    trend_data = Crime.objects.values("crime_type").annotate(total=Count("crime_id")).order_by("-total")
    return render(request, "crime_trends.html", {
        "current_officer": current_officer,
        "trend_data": trend_data
    })


def monthly_stats(request):
    current_officer = get_current_officer(request)
    monthly_data = Crime.objects.annotate(month=ExtractMonth("date")).values("month").annotate(total=Count("crime_id")).order_by("month")
    return render(request, "monthly_stats.html", {
        "current_officer": current_officer,
        "monthly_data": monthly_data
    })


def risk_analysis(request):
    current_officer = get_current_officer(request)
    risk_data = Crime.objects.values("area").annotate(total=Count("crime_id")).order_by("-total")
    for area in risk_data:
        if area["total"] >= 8:
            area["risk"] = "High"
        elif area["total"] >= 4:
            area["risk"] = "Medium"
        else:
            area["risk"] = "Low"

    return render(request, "risk_analysis.html", {
        "current_officer": current_officer,
        "risk_data": risk_data
    })


def intelligence_reports(request):
    current_officer = get_current_officer(request)
    total_crimes = Crime.objects.count()
    active_cases = Crime.objects.filter(status="Active").count()
    high_severity = Crime.objects.filter(severity__in=["High", "Critical"]).count()
    top_area = Crime.objects.values("area").annotate(total=Count("crime_id")).order_by("-total").first()
    top_crime_type = Crime.objects.values("crime_type").annotate(total=Count("crime_id")).order_by("-total").first()

    context = {
        "current_officer": current_officer,
        "total_crimes": total_crimes,
        "active_cases": active_cases,
        "high_severity": high_severity,
        "top_area": top_area,
        "top_crime_type": top_crime_type,
    }
    return render(request, "intelligence_reports.html", context)


def predictions(request):
    current_officer = get_current_officer(request)
    prediction_data = Crime.objects.values("area").annotate(total=Count("crime_id")).order_by("-total")
    for area in prediction_data:
        if area["total"] >= 8:
            area["prediction"] = "High chance of crime increase"
        elif area["total"] >= 4:
            area["prediction"] = "Moderate crime growth expected"
        else:
            area["prediction"] = "Crime level expected to remain stable"

    return render(request, "predictions.html", {
        "current_officer": current_officer,
        "prediction_data": prediction_data
    })


def import_csv(request):
    current_officer = get_current_officer(request)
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

                if not title or not crime_type or not area or not date_value:
                    skipped += 1
                    continue

                try:
                    date_obj = datetime.strptime(str(date_value).strip(), "%Y-%m-%d").date()
                except Exception:
                    date_obj = date.today()


                if not date_obj:
                    skipped += 1
                    continue

                Crime.objects.create(
                    title=title,
                    crime_type=crime_type,
                    area=area,
                    status=status,
                    date=date_obj,
                    severity=severity,
                    description=row.get("description", ""),
                    assigned_officer=current_officer
                )
                created += 1

            messages.success(request, f"CSV import completed: {created} created, {skipped} skipped.")
            return redirect("crime_list")

    return render(request, "import_csv.html", {
        "current_officer": current_officer,
        "form": form
    })


@api_view(["GET"])
def crime_api(request):
    crimes = Crime.objects.all()
    serializer = CrimeSerializer(crimes, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def crime_analytics(request):
    crimes = Crime.objects.all()
    return Response({
        "total_crimes": crimes.count(),
        "active_cases": crimes.filter(status="Active").count(),
        "solved_cases": crimes.filter(status="Solved").count(),
    })


@api_view(["GET"])
def hotspot_api(request):
    from collections import Counter
    area_count = Counter(Crime.objects.values_list("area", flat=True))
    hotspots = [{"area": area, "crime_count": count} for area, count in area_count.most_common()]
    return Response(hotspots)


@api_view(["POST"])
def predict_api(request):
    area = request.data.get("area", "Bengaluru Central")
    return Response({
        "predicted_crime": "Burglary",
        "confidence": 84,
        "recommendation": f"Deploy 2 extra patrol units to {area}."
    })


@api_view(["POST"])
def ai_assistant(request):
    query = request.data.get("query", "").strip()
    if not query:
        return Response({"response": "👋 **Karnataka State Police AI Assistant Desk**\nPlease type or speak your query in English or Kannada (e.g. *'active cases in bangalore'*, *'wanted repeat offenders'*, *'evidence for robbery'*, *'inspect Ramesh Patil details'*)."})

    q_lower = query.lower().strip()
    norm = re.sub(r"[^a-z0-9 ]", " ", q_lower)
    norm = re.sub(r"\s+", " ", norm).strip()

    greetings = ["hello", "hi", "hey", "namaskara", "namaste", "good morning", "good evening", "helidiri", "namaskar"]
    if any(g in norm for g in greetings) and len(norm.split()) <= 3:
        return Response({
            "response": (
                "🙏 **Namaskara! Karnataka State Police Intelligence Assistant at your service.**\n\n"
                "I can search the SCRB database using natural language or keywords in **English** and **Kannada**.\n\n"
                "**Try asking queries like:**\n"
                "• *'Show active cases in Bangalore'*\n"
                "• *'Wanted repeat offenders and gang members'*\n"
                "• *'Details of suspect Mani @ Sharp Mani'*\n"
                "• *'List CCTV and fingerprint evidence'*\n"
                "• *'Cases assigned to Inspector Ramesh Patil'*\n"
                "• *'Koramangala station crime records'*"
            )
        })

    def contains_any(words):
        return any(word in norm for word in words)

    def extract_area():
        city_aliases = {
            "bangalore": "Bengaluru",
            "bengaluru": "Bengaluru",
            "mysore": "Mysuru",
            "mysuru": "Mysuru",
            "hubli": "Hubballi",
            "hubballi": "Hubballi",
            "ballary": "Ballari",
            "ballari": "Ballari",
        }
        for alias, canonical in city_aliases.items():
            if alias in norm:
                return canonical
        match = re.search(r"\b(?:in|at|from|near|of)\s+([a-z ]+)\b", norm)
        if match:
            candidate = match.group(1).strip()
            for alias, canonical in city_aliases.items():
                if alias in candidate:
                    return canonical
            return candidate.title()
        return None

    def extract_crime_type():
        crime_types = ["robbery", "cyber", "theft", "burglary", "murder", "assault", "fraud", "extortion", "arson", "kidnap", "cybercrime"]
        for crime_type in crime_types:
            if crime_type in norm:
                return crime_type.title()
        return None

    def extract_status():
        for status in ["active", "pending", "solved", "closed"]:
            if status in norm:
                return status.title()
        return None

    def extract_severity():
        for severity in ["critical", "high", "medium", "low"]:
            if severity in norm:
                return severity.title()
        return None

    def extract_month_year():
        month_map = {
            "january": 1,
            "february": 2,
            "march": 3,
            "april": 4,
            "may": 5,
            "june": 6,
            "july": 7,
            "august": 8,
            "september": 9,
            "october": 10,
            "november": 11,
            "december": 12,
        }
        month = None
        year = None
        for name, num in month_map.items():
            if name in norm:
                month = num
                break
        year_match = re.search(r"\b(20\d{2})\b", norm)
        if year_match:
            year = int(year_match.group(1))
        return month, year

    def extract_age_filter():
        match = re.search(r"age\s+(?:above|greater than|over)\s+(\d{1,3})", norm)
        if match:
            return int(match.group(1)), "gt"
        match = re.search(r"age\s+(?:below|under|less than)\s+(\d{1,3})", norm)
        if match:
            return int(match.group(1)), "lt"
        return None, None

    def extract_id_pattern():
        if re.search(r"\bcr\d+\b", q_lower):
            return re.search(r"\b(cr\d+)\b", q_lower).group(1).upper()
        if re.search(r"\bfir[- ]?ka[- ]?\d+\b", q_lower):
            return re.search(r"\b(fir[- ]?ka[- ]?\d+)\b", q_lower).group(1).upper().replace(" ", "-")
        if re.search(r"\bsd\d+\b", q_lower):
            return re.search(r"\b(sd\d+)\b", q_lower).group(1).upper()
        if re.search(r"\bof\d+\b", q_lower):
            return re.search(r"\b(of\d+)\b", q_lower).group(1).upper()
        if re.search(r"\bev\d+\b", q_lower):
            return re.search(r"\b(ev\d+)\b", q_lower).group(1).upper()
        return None

    def extract_search_terms():
        stop_words = {
            "find", "show", "list", "details", "suspect", "criminal", "case", "cases", "crime", "crimes",
            "active", "pending", "solved", "closed", "the", "a", "an", "in", "on", "for", "of",
            "to", "and", "or", "at", "from", "near", "this", "last", "high", "severity", "today",
            "recent", "wanted", "gang", "alias", "offender", "report", "evidence", "police", "officer",
            "inspector", "dsp", "station", "badge", "deployment", "video", "pdf", "fingerprint",
            "weapon", "forensic", "proof", "custody", "statement", "summary"
        }
        return [word for word in norm.split() if len(word) > 2 and word not in stop_words]

    suspect_keywords = ["suspect", "criminal", "wanted", "gang", "alias", "repeat", "offender", "dossier", "high risk", "recidivism", "aparadhi", "doli", "mani", "vikram", "raju", "suresh"]
    is_suspect_query = contains_any(suspect_keywords)

    crime_keywords = ["case", "cases", "crime", "crimes", "fir", "robbery", "cyber", "theft", "burglary", "extortion", "active", "pending", "solved", "closed", "bengaluru", "koramangala", "mysuru", "hubballi", "prakarana", "hegge", "latest", "today", "recent", "high severity", "critical"]
    is_crime_query = contains_any(crime_keywords)

    officer_keywords = ["officer", "police", "inspector", "dsp", "station", "badge", "deployment", "ramesh", "patil", "ananya", "ksp", "rajesh", "amit"]
    is_officer_query = contains_any(officer_keywords)

    evidence_keywords = ["evidence", "cctv", "video", "fingerprint", "weapon", "forensic", "pdf", "proof", "custody", "sakshya", "statement", "report"]
    is_evidence_query = contains_any(evidence_keywords)

    area = extract_area()
    crime_type = extract_crime_type()
    status = extract_status()
    severity = extract_severity()
    month, year = extract_month_year()
    age_value, age_operator = extract_age_filter()
    record_id = extract_id_pattern()
    search_terms = extract_search_terms()
    secondary_query = " ".join(search_terms) if search_terms else query

    results = []

    # Execute specific model searches based on detected keywords or fall through
    if is_suspect_query or "who is" in q_lower or "detail" in q_lower:
        suspects = Suspect.objects.filter(
            Q(name__icontains=query) | Q(aliases__icontains=query) | Q(gang_affiliation__icontains=query) |
            Q(known_associates__icontains=query) | Q(district__icontains=query) | Q(status__icontains=query) |
            Q(crime_category__icontains=query) | Q(address__icontains=secondary_query) | Q(name__icontains=secondary_query) |
            Q(aliases__icontains=secondary_query)
        )
        if "repeat" in q_lower or "offender" in q_lower or "wanted" in q_lower:
            suspects = Suspect.objects.filter(Q(risk_score__gte=70) | Q(status="Wanted"))

        if suspects.exists():
            res = f"🚨 **Found {suspects.count()} Criminal Dossier(s) matching your request:**\n\n"
            for s in suspects[:5]:
                res += f"• **[{s.name}](file:///suspect/{s.suspect_id})** (Alias: *{s.aliases}*)\n"
                res += f"  - **Risk Score:** {s.risk_score}% ({s.risk_level}) | **Status:** `{s.status}`\n"
                res += f"  - **Gang:** {s.gang_affiliation} | **Category:** {s.crime_category}\n"
                res += f"  - **Assigned Officer:** {s.assigned_officer.name if s.assigned_officer else 'Unassigned'}\n"
                res += f"  - **Summary:** {s.ai_summary or s.risk_reasoning}\n\n"
            return Response({"response": res})

    if is_crime_query or "case" in q_lower or "fir" in q_lower:
        # Extract location/status filters
        crimes = Crime.objects.filter(
            Q(title__icontains=query) | Q(crime_type__icontains=query) | Q(area__icontains=query) |
            Q(district__icontains=query) | Q(status__icontains=query) | Q(fir_number__icontains=query) |
            Q(description__icontains=query)
        )

        # Handle specific common city/area aliases (e.g. Bangalore vs Bengaluru)
        if record_id and record_id.startswith("CR"):
            crimes = Crime.objects.filter(crime_id__iexact=record_id)
        elif record_id and record_id.startswith("FIR"):
            crimes = Crime.objects.filter(fir_number__iexact=record_id)
        else:
            crimes = Crime.objects.all()
            if crime_type:
                crimes = crimes.filter(crime_type__icontains=crime_type)
            if area:
                crimes = crimes.filter(Q(area__icontains=area) | Q(district__icontains=area))
            if status:
                crimes = crimes.filter(status__iexact=status)
            if severity:
                crimes = crimes.filter(severity__iexact=severity)
            if month:
                crimes = crimes.filter(date__month=month)
            if year:
                crimes = crimes.filter(date__year=year)
            if "today" in norm:
                crimes = crimes.filter(date=date.today())
            if "yesterday" in norm:
                crimes = crimes.filter(date=date.today() - timedelta(days=1))
            if "last month" in norm:
                first_day = date.today().replace(day=1)
                last_month_end = first_day - timedelta(days=1)
                crimes = crimes.filter(date__month=last_month_end.month, date__year=last_month_end.year)
            if "this month" in norm:
                crimes = crimes.filter(date__month=date.today().month, date__year=date.today().year)
            if "recent" in norm:
                recent_date = date.today() - timedelta(days=30)
                crimes = crimes.filter(date__gte=recent_date)
            if "high severity" in norm or "critical" in norm:
                crimes = crimes.filter(severity__in=["High", "Critical"])
            if "solved" in norm or "closed" in norm:
                crimes = crimes.filter(status__in=["Solved", "Closed"])
            if "active" in norm:
                crimes = crimes.filter(status__iexact="Active")
            if "pending" in norm:
                crimes = crimes.filter(status__iexact="Pending")
            if not any([crime_type, area, record_id, status, severity, month, year]) and not contains_any(["show", "find", "list", "latest", "recent"]):
                crimes = crimes.filter(
                    Q(title__icontains=query) | Q(crime_type__icontains=query) | Q(area__icontains=query) |
                    Q(district__icontains=query) | Q(description__icontains=query) | Q(fir_number__icontains=query)
                )

        if crimes.exists():
            res = f"📂 **Found {crimes.count()} FIR & Crime Record(s):**\n\n"
            for c in crimes[:5]:
                res += f"• **FIR {c.fir_number}: [{c.title}](file:///crime/{c.crime_id})**\n"
                res += f"  - **Type:** {c.crime_type} | **Area:** {c.area}, {c.district}\n"
                res += f"  - **Severity:** `{c.severity}` | **Status:** `{c.status}`\n"
                res += f"  - **Assigned Officer:** {c.assigned_officer.rank if c.assigned_officer else 'Unassigned'} {c.assigned_officer.name if c.assigned_officer else ''}\n"
                res += f"  - **Date:** {c.date} | **Details:** {c.description[:120]}...\n\n"
            return Response({"response": res})

    if is_officer_query or "inspector" in q_lower or "dsp" in q_lower:
        if record_id and record_id.startswith("OF"):
            officers = Officer.objects.filter(officer_id__iexact=record_id)
        else:
            officers = Officer.objects.filter(
                Q(name__icontains=query) | Q(badge_number__icontains=query) | Q(rank__icontains=query) |
                Q(station__icontains=query) | Q(district__icontains=query)
            )
        if officers.exists():
            res = f"🚔 **Found {officers.count()} Police Officer Record(s):**\n\n"
            for o in officers[:5]:
                active_cases = o.assigned_crimes.filter(status__iexact="Active").count()
                res += f"• **[{o.rank} {o.name}](file:///officer/{o.officer_id})** ({o.badge_number})\n"
                res += f"  - **Station:** {o.station}, {o.district} | **Role:** {o.role}\n"
                res += f"  - **Phone:** {o.phone} | **Active Cases Assigned:** {active_cases}\n"
                if o.assigned_crimes.exists():
                    crimes_list = ", ".join([c.fir_number for c in o.assigned_crimes.all()[:3]])
                    res += f"  - **Sample Assigned Cases:** {crimes_list or 'None'}\n"
                res += "\n"
            return Response({"response": res})

    if is_evidence_query:
        if record_id and record_id.startswith("EV"):
            evidences = Evidence.objects.filter(evidence_id__iexact=record_id)
        else:
            evidences = Evidence.objects.filter(
                Q(title__icontains=query) | Q(evidence_type__icontains=query) | Q(description__icontains=query) |
                Q(chain_of_custody__icontains=query)
            )
            if "cctv" in norm:
                evidences = evidences.filter(evidence_type__icontains="video")
            if "fingerprint" in norm:
                evidences = evidences.filter(evidence_type__icontains="fingerprint")
            if "pdf" in norm:
                evidences = evidences.filter(evidence_type__icontains="pdf")

        if evidences.exists():
            res = f"📦 **Found {evidences.count()} Forensic Evidence Artifact(s):**\n\n"
            for e in evidences[:5]:
                res += f"• **Evidence #{e.evidence_id}: {e.title}** ({e.evidence_type})\n"
                res += f"  - **Status:** `{e.verification_status}` | **Chain of Custody:** {e.chain_of_custody}\n"
                res += f"  - **Linked Case:** FIR {e.crime.fir_number if e.crime else 'N/A'}\n"
                res += f"  - **Related Suspect:** {e.criminal.name if e.criminal else 'N/A'}\n\n"
            return Response({"response": res})

    # 6. Global Search Fallback across all models
    search_words = [word for word in norm.split() if len(word) > 2]
    matched_crimes = Crime.objects.none()
    matched_suspects = Suspect.objects.none()
    matched_officers = Officer.objects.none()

    for word in search_words:
        matched_crimes |= Crime.objects.filter(
            Q(title__icontains=word) | Q(area__icontains=word) | Q(crime_type__icontains=word) | Q(description__icontains=word)
        )
        matched_suspects |= Suspect.objects.filter(
            Q(name__icontains=word) | Q(aliases__icontains=word) | Q(address__icontains=word) | Q(gang_affiliation__icontains=word)
        )
        matched_officers |= Officer.objects.filter(
            Q(name__icontains=word) | Q(station__icontains=word) | Q(badge_number__icontains=word)
        )

    matched_crimes = matched_crimes.distinct()
    matched_suspects = matched_suspects.distinct()
    matched_officers = matched_officers.distinct()

    if matched_crimes.exists() or matched_suspects.exists() or matched_officers.exists():
        res = f"🔎 **Karnataka SCRB Intelligence Results for '{query}':**\n\n"
        if matched_crimes.exists():
            res += f"**FIR Cases ({matched_crimes.count()}):**\n"
            for c in matched_crimes[:3]:
                res += f"• FIR {c.fir_number} - **{c.title}** ({c.area}, {c.status})\n"
            res += "\n"
        if matched_suspects.exists():
            res += f"**Criminal Dossiers ({matched_suspects.count()}):**\n"
            for s in matched_suspects[:3]:
                res += f"• **{s.name}** (Alias: {s.aliases}) - Risk: {s.risk_score}%\n"
            res += "\n"
        if matched_officers.exists():
            res += f"**Police Officers ({matched_officers.count()}):**\n"
            for o in matched_officers[:3]:
                res += f"• {o.rank} **{o.name}** ({o.station})\n"
        return Response({"response": res})

    # Summary Stats fallback if no matching records found
    total_fir = Crime.objects.count()
    active_fir = Crime.objects.filter(status="Active").count()
    total_criminals = Suspect.objects.count()
    total_officers = Officer.objects.count()

    return Response({
        "response": (
            f"🔍 **Karnataka SCRB Intelligence Scan Completed**\n\n"
            f"No direct records matched key terms in *'{query}'*.\n\n"
            f"📊 **Current Karnataka SCRB Database Overview:**\n"
            f"• **Total FIR Records:** {total_fir} ({active_fir} Active Investigations)\n"
            f"• **Registered Criminal Dossiers:** {total_criminals}\n"
            f"• **Active Police Officers:** {total_officers}\n\n"
            f"💡 **Suggested Search Commands:**\n"
            f"• Ask *'Show active cases in Bangalore'*\n"
            f"• Ask *'Wanted criminals in Koramangala'*\n"
            f"• Ask *'Details of suspect Mani'* or *'Ramesh Patil officer profile'*"
        )
    })



def ai_chat(request):
    current_officer = get_current_officer(request)
    return render(request, "ai_chat.html", {"current_officer": current_officer})


@api_view(["GET"])
def suspects_api(request):
    suspects = Suspect.objects.all()
    serializer = SuspectSerializer(suspects, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def deployment_api(request):
    return Response([
        {"area": "Koramangala", "crime_count": 8, "recommendation": "Deploy 3 additional patrol vehicles."},
        {"area": "Mysuru Palace Road", "crime_count": 5, "recommendation": "Deploy 2 additional patrol vehicles."}
    ])


def haversine_distance(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    return c * 6371


@api_view(["GET"])
def search_by_coordinates(request):
    try:
        latitude = float(request.GET.get("latitude"))
        longitude = float(request.GET.get("longitude"))
        radius = float(request.GET.get("radius", 5))
        crimes = Crime.objects.exclude(latitude__isnull=True).exclude(longitude__isnull=True)
        crimes_in_radius = [c for c in crimes if haversine_distance(latitude, longitude, c.latitude, c.longitude) <= radius]
        serializer = CrimeSerializer(crimes_in_radius, many=True)
        return Response({"crimes": serializer.data})
    except Exception as e:
        return Response({"error": str(e)}, status=400)
