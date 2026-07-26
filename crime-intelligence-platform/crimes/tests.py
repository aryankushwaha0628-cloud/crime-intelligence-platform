from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from datetime import date, datetime
from crimes.models import Officer, Suspect, Crime, Evidence, TimelineEvent


class KSPCIIMSTestCase(TestCase):

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="testofficer", password="password123")
        
        self.officer = Officer.objects.create(
            user=self.user,
            badge_number="KSP-101",
            name="Test Officer",
            rank="Inspector",
            station="Koramangala",
            phone="+91 98450 00000"
        )
        
        self.suspect = Suspect.objects.create(
            name="Test Criminal",
            aliases="Test Alias",
            age=30,
            address="Bengaluru",
            phone="+91 99000 00000",
            assigned_officer=self.officer,
            risk_score=80,
            risk_level="High"
        )
        
        self.crime = Crime.objects.create(
            title="Test Case",
            crime_type="Robbery",
            area="Koramangala",
            date=date.today(),
            assigned_officer=self.officer
        )
        self.crime.suspects.add(self.suspect)

        self.evidence = Evidence.objects.create(
            crime=self.crime,
            criminal=self.suspect,
            title="CCTV Video",
            evidence_type="Video",
            uploaded_by=self.officer
        )

        self.timeline = TimelineEvent.objects.create(
            crime=self.crime,
            criminal=self.suspect,
            event_type="FIR Registered",
            title="FIR Filed",
            event_date=datetime.now()
        )

    def test_models_auto_id_generation(self):
        self.assertTrue(self.officer.officer_id.startswith("OF"))
        self.assertTrue(self.suspect.suspect_id.startswith("SD"))
        self.assertTrue(self.crime.crime_id.startswith("CR"))
        self.assertTrue(self.crime.fir_number.startswith("FIR-KA-"))
        self.assertTrue(self.evidence.evidence_id.startswith("EV"))
        self.assertTrue(self.timeline.event_id.startswith("TE"))

    def test_dashboard_view(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "KSP-CIIMS")

    def test_officer_detail_view(self):
        response = self.client.get(reverse("officer_detail", kwargs={"officer_id": self.officer.officer_id}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Officer")

    def test_suspect_detail_dossier_view(self):
        response = self.client.get(reverse("suspect_detail", kwargs={"suspect_id": self.suspect.suspect_id}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Criminal")
        self.assertContains(response, "AI Recidivism Risk")

    def test_evidence_list_view(self):
        response = self.client.get(reverse("evidence_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CCTV Video")

    def test_ai_assistant_api(self):
        response = self.client.post(reverse("ai_assistant"), data={"query": "Show repeat offenders"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertIn("response", response.json())

    def test_ai_assistant_suspect_query(self):
        response = self.client.post(reverse("ai_assistant"), data={"query": "Find suspect Test Criminal"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Found", response.json()["response"])
        self.assertIn("Test Criminal", response.json()["response"])

    def test_ai_assistant_crime_query(self):
        response = self.client.post(reverse("ai_assistant"), data={"query": "Show robbery cases in Koramangala"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Found", response.json()["response"])
        self.assertIn("Robbery", response.json()["response"])

