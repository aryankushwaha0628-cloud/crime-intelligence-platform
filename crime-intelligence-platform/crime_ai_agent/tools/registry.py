from tools.crime_search import search_crimes
from tools.prediction import predict_crime
from tools.network import criminal_network
from tools.deployment import deployment
from tools.hotspot import hotspot
from tools.analytics import analytics
from tools.report_generator import generate_crime_report
from tools.briefing_tool import crime_briefing
from .investigation_tool import investigate_cases
from tools.recommendation_tool import recommend_action
from tools.trend_analysis_tool import explain_crime_trend

TOOLS = [
    search_crimes,
    predict_crime,
    criminal_network,
    deployment,
    hotspot,
    analytics,
    generate_crime_report,    
    crime_briefing,
    investigate_cases,
    recommend_action,
    explain_crime_trend,
]