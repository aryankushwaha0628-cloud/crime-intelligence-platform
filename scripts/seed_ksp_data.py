import os
import sys
import django
from datetime import date, datetime

# Setup Django Environment
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "crime_intelligence.settings")
django.setup()

from django.contrib.auth.models import User
from crimes.models import Officer, Suspect, Crime, Evidence, TimelineEvent

def seed_database():
    print("Seeding Karnataka Police Data...")

    # 1. Users
    admin_user, _ = User.objects.get_or_create(username="admin", defaults={"email": "admin.scrb@karnataka.gov.in", "is_staff": True, "is_superuser": True})
    admin_user.set_password("admin123")
    admin_user.save()

    officer_user, _ = User.objects.get_or_create(username="officer1", defaults={"email": "ramesh.patil@karnataka.gov.in", "is_staff": False})
    officer_user.set_password("officer123")
    officer_user.save()

    # 2. Officers
    off1, _ = Officer.objects.get_or_create(
        officer_id="OF101",
        defaults={
            "user": admin_user,
            "badge_number": "KSP-DSP-8841",
            "name": "Suresh Kumar",
            "rank": "Deputy Superintendent of Police",
            "designation": "Head of Intelligence SCRB",
            "station": "Bengaluru Central Station",
            "district": "Bengaluru City",
            "email": "suresh.kumar@karnataka.gov.in",
            "phone": "+91 98450 11223",
            "joining_date": date(2012, 6, 15),
            "role": "Administrator",
            "photo_url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300"
        }
    )

    off2, _ = Officer.objects.get_or_create(
        officer_id="OF102",
        defaults={
            "user": officer_user,
            "badge_number": "KSP-INS-4412",
            "name": "Ramesh Patil",
            "rank": "Police Inspector",
            "designation": "Investigating Officer (Crime Branch)",
            "station": "Koramangala Police Station",
            "district": "Bengaluru City",
            "email": "ramesh.patil@karnataka.gov.in",
            "phone": "+91 97411 55667",
            "joining_date": date(2016, 8, 20),
            "role": "Police Officer",
            "photo_url": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=300"
        }
    )

    off3, _ = Officer.objects.get_or_create(
        officer_id="OF103",
        defaults={
            "badge_number": "KSP-PSI-7721",
            "name": "Ananya Hegde",
            "rank": "Sub-Inspector",
            "designation": "Cyber Crime & Forensics Lead",
            "station": "Mysuru Central Station",
            "district": "Mysuru",
            "email": "ananya.hegde@karnataka.gov.in",
            "phone": "+91 94808 33445",
            "joining_date": date(2019, 3, 10),
            "role": "Police Officer",
            "photo_url": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=300"
        }
    )

    # 3. Suspects / Criminal Dossiers
    s1, _ = Suspect.objects.get_or_create(
        suspect_id="SD101",
        defaults={
            "name": "Mani @ Sharp Mani",
            "aliases": "Sharp Mani, Blade Mani",
            "age": 34,
            "gender": "Male",
            "address": "#42, 3rd Cross, Rajajinagar, Bengaluru",
            "district": "Bengaluru City",
            "state": "Karnataka",
            "phone": "+91 99001 22334",
            "identification_marks": "Deep knife scar on left cheek, dragon tattoo on right forearm",
            "known_associates": "Vikram @ Snake, Chotta Murugan",
            "gang_affiliation": "South City Syndicate",
            "status": "Wanted",
            "crime_category": "Armed Robbery & Extortion",
            "risk_level": "Critical",
            "risk_score": 88,
            "risk_reasoning": "Repeat violent offenses involving deadly weapons, history of absconding from bail, and leadership in organized gang syndicate.",
            "ai_summary": "High-risk repeat offender with 6 linked cases of armed robbery and extortion across Bengaluru. Known to operate with knife gang around commercial hubs.",
            "assigned_officer": off2,
            "court_status": "Non-Bailable Warrant Issued",
            "photo_url": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=300"
        }
    )

    s2, _ = Suspect.objects.get_or_create(
        suspect_id="SD102",
        defaults={
            "name": "Vikram @ Snake Vikram",
            "aliases": "Havu Vikram, Nagara",
            "age": 29,
            "gender": "Male",
            "address": "#108, Devaraja Mohalla, Mysuru",
            "district": "Mysuru",
            "state": "Karnataka",
            "phone": "+91 98442 88900",
            "identification_marks": "Cobra tattoo on neck, missing right index finger tip",
            "known_associates": "Mani @ Sharp Mani",
            "gang_affiliation": "South City Syndicate",
            "status": "Arrested",
            "crime_category": "Burglary & Vehicle Theft",
            "risk_level": "High",
            "risk_score": 72,
            "risk_reasoning": "Multiple break-in convictions, illegal firearm possession, and non-cooperation during interrogation.",
            "ai_summary": "Specializes in night burglaries and high-value vehicle snatching. Currently in judicial custody following Koramangala jewel store break-in.",
            "assigned_officer": off2,
            "court_status": "Charge Sheet Filed - Pending Trial",
            "photo_url": "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=300"
        }
    )

    s3, _ = Suspect.objects.get_or_create(
        suspect_id="SD103",
        defaults={
            "name": "Raju @ Cyber Raju",
            "aliases": "Hacker Raju, Tech Raju",
            "age": 31,
            "gender": "Male",
            "address": "#12, Electronic City Phase 1, Bengaluru",
            "district": "Bengaluru City",
            "state": "Karnataka",
            "phone": "+91 91080 77112",
            "identification_marks": "Spectacles, birthmark on left wrist",
            "known_associates": "DarkNet Operatives",
            "gang_affiliation": "Independent Cyber Syndicate",
            "status": "Under Investigation",
            "crime_category": "Financial Fraud & Phishing",
            "risk_level": "Medium",
            "risk_score": 48,
            "risk_reasoning": "Non-violent offender focused on digital banking fraud, identity theft, and SIM swap operations.",
            "ai_summary": "Operates sophisticated phishing gateways targeting senior citizens in Bengaluru and Hubballi. Technical forensic analysis underway.",
            "assigned_officer": off3,
            "court_status": "Interim Bail Granted",
            "photo_url": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=300"
        }
    )

    # 4. Crimes / FIR Records
    c1, _ = Crime.objects.get_or_create(
        crime_id="CR101",
        defaults={
            "fir_number": "FIR-KA-2026-089",
            "title": "Armed Jewellery Store Robbery at Koramangala",
            "crime_type": "Armed Robbery",
            "area": "Koramangala 5th Block",
            "district": "Bengaluru City",
            "date": date(2026, 6, 12),
            "status": "Active",
            "severity": "Critical",
            "description": "Three armed assailants entered Gold Palace Jewellery store at 08:30 PM, threatened staff with sharp weapons, and looted 1.5kg gold ornaments.",
            "assigned_officer": off2,
            "latitude": 12.9352,
            "longitude": 77.6245,
            "court_status": "Investigation Underway"
        }
    )
    c1.suspects.set([s1, s2])

    c2, _ = Crime.objects.get_or_create(
        crime_id="CR102",
        defaults={
            "fir_number": "FIR-KA-2026-114",
            "title": "OTP Banking Fraud & SIM Swap Scam",
            "crime_type": "Cyber Fraud",
            "area": "Mysuru Palace Road",
            "district": "Mysuru",
            "date": date(2026, 7, 2),
            "status": "Pending",
            "severity": "High",
            "description": "Victim's mobile number was illegally swapped and ₹14.5 Lakhs transferred to multiple mule bank accounts across Karnataka.",
            "assigned_officer": off3,
            "latitude": 12.3051,
            "longitude": 76.6551,
            "court_status": "Charge Sheet Drafted"
        }
    )
    c2.suspects.set([s3])

    # 5. Evidence Records
    Evidence.objects.get_or_create(
        evidence_id="EV101",
        defaults={
            "crime": c1,
            "criminal": s1,
            "title": "CCTV Footage of Robbery Entrance",
            "evidence_type": "Video",
            "uploaded_by": off2,
            "description": "High-definition CCTV footage from store entrance matching suspect Mani's facial profile and left cheek scar.",
            "verification_status": "Verified",
            "chain_of_custody": "Extracted from store NVR, sealed in anti-static bag, logged in Koramangala Evidence Locker."
        }
    )

    Evidence.objects.get_or_create(
        evidence_id="EV102",
        defaults={
            "crime": c1,
            "criminal": s2,
            "title": "Latent Fingerprints on Glass Counter",
            "evidence_type": "Fingerprint",
            "uploaded_by": off2,
            "description": "Latent partial fingerprint recovered from display counter matching right thumb of Vikram @ Snake Vikram.",
            "verification_status": "Verified",
            "chain_of_custody": "Analyzed by Fingerprint Bureau SCRB Bengaluru, match confirmed 99.4%."
        }
    )

    # 6. Timeline Events
    TimelineEvent.objects.get_or_create(
        event_id="TE101",
        defaults={
            "crime": c1,
            "criminal": s1,
            "event_type": "FIR Registered",
            "title": "FIR Registered at Koramangala Police Station",
            "description": "FIR-KA-2026-089 lodged under IPC 392/397 (Armed Robbery).",
            "event_date": datetime(2026, 6, 12, 21, 30)
        }
    )

    TimelineEvent.objects.get_or_create(
        event_id="TE102",
        defaults={
            "crime": c1,
            "criminal": s2,
            "event_type": "Arrest",
            "title": "Suspect Vikram Arrested near Hosur Border",
            "description": "Joint raid by Koramangala Crime Branch team led to apprehension of Vikram with stolen gold ornaments.",
            "event_date": datetime(2026, 6, 15, 4, 15)

        }
    )

    TimelineEvent.objects.get_or_create(
        event_id="TE103",
        defaults={
            "crime": c1,
            "criminal": s2,
            "event_type": "Charge Sheet",
            "title": "Preliminary Charge Sheet Submitted to ACMM Court",
            "description": "Charge sheet filed against Vikram; non-bailable warrant issued for Mani @ Sharp Mani.",
            "event_date": datetime(2026, 6, 28, 11, 0)
        }
    )

    print("Karnataka Police Data Seeding Completed Successfully!")

if __name__ == "__main__":
    seed_database()
