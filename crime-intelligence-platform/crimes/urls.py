from django.urls import path
from . import views
from .views import ai_assistant

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("api/crimes/", views.crime_api, name="crime_api"),
    path("add-crime/", views.add_crime, name="add_crime"),
    path("crimes/", views.crime_list, name="crime_list"),
    path("api/analytics/", views.crime_analytics, name="crime_analytics"),
    path("ai/", views.ai_assistant, name="ai_assistant"),

    path("ai-chat/", views.ai_chat, name="ai_chat"),
    path("crime/<str:crime_id>/", views.crime_detail, name="crime_detail"),
    path("crime/<str:crime_id>/edit/", views.edit_crime, name="edit_crime"),
    path("crime/<str:crime_id>/delete/", views.delete_crime, name="delete_crime"),
    path("officers/", views.officer_list, name="officer_list"),
    path("officer/<str:officer_id>/", views.officer_detail, name="officer_detail"),
    path("suspects/", views.suspect_list, name="suspect_list"),
    path("suspect/<str:suspect_id>/", views.suspect_detail, name="suspect_detail"),
    path("suspect/<str:suspect_id>/pdf/", views.print_criminal_report, name="print_criminal_report"),
    path("evidence/", views.evidence_list, name="evidence_list"),
    path("evidence/add/", views.add_evidence, name="add_evidence"),
    path("crime-map/", views.crime_map, name="crime_map"),
    path("alerts/", views.alerts, name="alerts"),
    path("crime-trends/", views.crime_trends, name="crime_trends"),
    path("monthly-stats/", views.monthly_stats, name="monthly_stats"),
    path("risk-analysis/", views.risk_analysis, name="risk_analysis"),
    path("intelligence-reports/", views.intelligence_reports, name="intelligence_reports"),
    path("predictions/", views.predictions, name="predictions"),
    path("import-csv/", views.import_csv, name="import_csv"),
    path("api/hotspots/", views.hotspot_api, name="hotspot_api"),
    path("api/predict/", views.predict_api, name="predict_api"),
    path("api/suspects/", views.suspects_api, name="suspects_api"),
    path("api/deployment/", views.deployment_api, name="deployment_api"),
    path("api/search-by-coordinates/", views.search_by_coordinates, name="search_by_coordinates"),
]
