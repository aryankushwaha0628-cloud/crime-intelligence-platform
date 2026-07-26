import sys
import os
import json

base_dir = os.getcwd()
sys.path.insert(0, base_dir)

from types import SimpleNamespace

import requests

from crime_ai_agent.agents.commander_agent import CommanderAgent
from crime_ai_agent.agents.search_agent import SearchAgent
from crime_ai_agent.agents.analytics_agent import AnalyticsAgent
from crime_ai_agent.agents.prediction_agent import PredictionAgent
from crime_ai_agent.agents.report_agent import ReportAgent
from crime_ai_agent.agents.recommendation_agent import RecommendationAgent


def make_response(obj, status=200):
    r = SimpleNamespace()
    r.status_code = status
    r._obj = obj

    def json_func():
        return r._obj

    r.json = json_func
    def raise_for_status():
        if not (200 <= r.status_code < 300):
            raise requests.HTTPError(f"status {r.status_code}")
    r.raise_for_status = raise_for_status
    return r


def mock_get(url, params=None, timeout=None):
    if url.endswith('/api/crimes/'):
        area = (params or {}).get('area','').lower()
        crimes = [
            {"crime_id":"CR004","title":"Cyber Fraud","crime_type":"Cyber Crime","area":"Kanpur","status":"Active","severity":"Critical","date":"2026-07-13"}
        ] if 'kanpur' in area else []
        return make_response(crimes)

    if url.endswith('/api/analytics/'):
        data = {
            'total_crimes': 10,
            'active_cases': 4,
            'solved_cases': 0,
            'high_severity': 3,
            'critical_severity': 2,
            'top_crime_types': [['Theft',3],['Cyber Crime',2]],
            'top_areas': [['Kanpur',1],['Delhi',1]]
        }
        return make_response(data)

    if url.endswith('/api/hotspots/'):
        hotspots = [
            {"area":"Kanpur","crime_count":5,"risk":"Very High"},
            {"area":"Delhi","crime_count":3,"risk":"High"}
        ]
        return make_response(hotspots)

    return make_response({}, status=404)


def mock_post(url, json=None, timeout=None):
    if url.endswith('/api/predict/'):
        return make_response({"predicted_crime":"Theft","confidence":80,"recommendation":"Increase patrols"})

    # OLLAMA fallback not used in mock
    return make_response({"response":"Mocked response"})


def sanitize(s):
    enc = sys.stdout.encoding or 'utf-8'
    return s.encode(enc, errors='replace').decode(enc, errors='replace')


def run_tests():
    # patch requests
    requests_get_orig = requests.get
    requests_post_orig = requests.post
    requests.get = mock_get
    requests.post = mock_post

    try:
        cases = [
            ('commander', CommanderAgent(), 'show records of kanpur'),
            ('search', SearchAgent(), 'show records of kanpur'),
            ('analytics', AnalyticsAgent(), 'show analytics for bengaluru'),
            ('analytics_hotspot', AnalyticsAgent(), 'show hotspots in kanpur'),
            ('prediction', PredictionAgent(), 'predict crimes in delhi'),
            ('report', ReportAgent(), 'generate report for delhi'),
            ('recommendation', RecommendationAgent(), 'recommend deployment in kanpur'),
        ]

        for name, agent, q in cases:
            try:
                res = agent.run(q)
                print('---', name, '(', q, ') ---')
                if isinstance(res, str):
                    out = sanitize(res.strip())
                    if len(out) > 800:
                        out = out[:800] + '...'
                    print(out)
                else:
                    print(repr(res))
                print()
            except Exception as e:
                print('ERROR in', name, e)

    finally:
        requests.get = requests_get_orig
        requests.post = requests_post_orig


if __name__ == '__main__':
    run_tests()
