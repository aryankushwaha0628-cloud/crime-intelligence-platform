from django.db import models
from django.contrib.auth.models import User


SEVERITY_CHOICES = [
    ("Low", "Low"),
    ("Medium", "Medium"),
    ("High", "High"),
    ("Critical", "Critical"),
]

STATUS_CHOICES = [
    ("Active", "Active"),
    ("Pending", "Pending"),
    ("Closed", "Closed"),
    ("Solved", "Solved"),
]

SUSPECT_STATUS_CHOICES = [
    ("Under Investigation", "Under Investigation"),
    ("Wanted", "Wanted"),
    ("Arrested", "Arrested"),
    ("Convicted", "Convicted"),
    ("Released", "Released"),
]

RISK_LEVEL_CHOICES = [
    ("Low", "Low"),
    ("Medium", "Medium"),
    ("High", "High"),
    ("Critical", "Critical"),
]

EVIDENCE_TYPE_CHOICES = [
    ("Image", "Image / Photograph"),
    ("Video", "Video Footage"),
    ("Audio", "Audio Recording"),
    ("PDF", "Document / PDF"),
    ("Weapon Photo", "Weapon Photo"),
    ("Fingerprint", "Fingerprint Record"),
    ("Forensic Report", "Forensic Report"),
    ("Statement", "Witness / Suspect Statement"),
]

EVIDENCE_STATUS_CHOICES = [
    ("Verified", "Verified"),
    ("Pending Verification", "Pending Verification"),
    ("Rejected", "Rejected"),
]

TIMELINE_EVENT_TYPES = [
    ("FIR Registered", "FIR Registered"),
    ("Arrest", "Arrest Made"),
    ("Evidence Uploaded", "Evidence Uploaded"),
    ("Interrogation", "Interrogation Recorded"),
    ("Charge Sheet", "Charge Sheet Filed"),
    ("Court Hearing", "Court Hearing"),
    ("Bail", "Bail Granted/Denied"),
    ("Conviction", "Conviction Sentence"),
    ("Release", "Released"),
]


def _generate_next_id(model, prefix):
    existing_ids = model.objects.filter(
        **{f"{model._meta.pk.name}__startswith": prefix}
    ).values_list(model._meta.pk.name, flat=True)
    max_value = 0
    for value in existing_ids:
        if isinstance(value, str) and value.startswith(prefix):
            try:
                number = int(value[len(prefix):])
                max_value = max(max_value, number)
            except ValueError:
                continue
    return f"{prefix}{max_value + 1}"


class Officer(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="officer_profile"
    )

    officer_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
    )

    badge_number = models.CharField(
        max_length=50,
        default="KSP-101"
    )

    name = models.CharField(
        max_length=100
    )

    rank = models.CharField(
        max_length=100
    )

    designation = models.CharField(
        max_length=100,
        default="Investigating Officer"
    )

    station = models.CharField(
        max_length=100
    )

    district = models.CharField(
        max_length=100,
        default="Bengaluru City"
    )

    email = models.EmailField(
        blank=True,
        default=""
    )

    phone = models.CharField(
        max_length=15,
        default="+91 98450 00000"
    )


    contact = models.CharField(
        max_length=15,
        blank=True,
        default=""
    )

    joining_date = models.DateField(
        null=True,
        blank=True
    )

    photo = models.ImageField(
        upload_to="officers/",
        null=True,
        blank=True
    )

    photo_url = models.CharField(
        max_length=500,
        blank=True,
        default=""
    )

    role = models.CharField(
        max_length=30,
        choices=[("Administrator", "Administrator"), ("Police Officer", "Police Officer")],
        default="Police Officer"
    )

    def save(self, *args, **kwargs):
        if not self.officer_id:
            self.officer_id = _generate_next_id(Officer, "OF")
        if not self.contact and self.phone:
            self.contact = self.phone
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.rank} {self.name} ({self.badge_number})"


class Suspect(models.Model):

    suspect_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
    )

    name = models.CharField(
        max_length=100
    )

    aliases = models.CharField(
        max_length=255,
        blank=True,
        default="None"
    )

    age = models.IntegerField()

    gender = models.CharField(
        max_length=20,
        choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")],
        default="Male"
    )

    address = models.TextField()

    district = models.CharField(
        max_length=100,
        default="Bengaluru City"
    )

    state = models.CharField(
        max_length=100,
        default="Karnataka"
    )

    phone = models.CharField(
        max_length=15
    )

    photo = models.ImageField(
        upload_to="criminals/",
        null=True,
        blank=True
    )

    photo_url = models.CharField(
        max_length=500,
        blank=True,
        default=""
    )

    identification_marks = models.TextField(
        blank=True,
        default="Scar on left cheek, tattoo on right forearm"
    )

    known_associates = models.TextField(
        blank=True,
        default="None"
    )

    gang_affiliation = models.CharField(
        max_length=150,
        blank=True,
        default="Independent"
    )

    status = models.CharField(
        max_length=50,
        choices=SUSPECT_STATUS_CHOICES,
        default="Under Investigation"
    )

    crime_category = models.CharField(
        max_length=100,
        default="Property Offense"
    )

    risk_level = models.CharField(
        max_length=20,
        choices=RISK_LEVEL_CHOICES,
        default="Medium"
    )

    risk_score = models.IntegerField(
        default=55
    )

    risk_reasoning = models.TextField(
        blank=True,
        default="Assessed based on criminal history, offense severity, and weapon involvement."
    )

    ai_summary = models.TextField(
        blank=True,
        default=""
    )

    assigned_officer = models.ForeignKey(
        Officer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_suspects"
    )

    court_status = models.CharField(
        max_length=100,
        default="Pending Trial"
    )

    def save(self, *args, **kwargs):
        if not self.suspect_id:
            self.suspect_id = _generate_next_id(Suspect, "SD")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.suspect_id})"


class Crime(models.Model):

    crime_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
    )

    fir_number = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    title = models.CharField(
        max_length=200
    )

    crime_type = models.CharField(
        max_length=100
    )

    area = models.CharField(
        max_length=100
    )

    district = models.CharField(
        max_length=100,
        default="Bengaluru City"
    )

    date = models.DateField()

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    latitude = models.FloatField(
        null=True,
        blank=True
    )

    longitude = models.FloatField(
        null=True,
        blank=True
    )

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        default="Medium"
    )

    description = models.TextField(
        default=""
    )

    assigned_officer = models.ForeignKey(
        Officer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_crimes"
    )

    suspects = models.ManyToManyField(
        Suspect,
        blank=True,
        related_name="crimes"
    )

    court_status = models.CharField(
        max_length=100,
        default="Under Investigation"
    )

    def save(self, *args, **kwargs):
        if not self.crime_id:
            self.crime_id = _generate_next_id(Crime, "CR")
        if not self.fir_number:
            self.fir_number = f"FIR-KA-{self.crime_id}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.fir_number}: {self.title}"


class Evidence(models.Model):

    evidence_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
    )

    crime = models.ForeignKey(
        Crime,
        on_delete=models.CASCADE,
        related_name="evidences",
        null=True,
        blank=True
    )

    criminal = models.ForeignKey(
        Suspect,
        on_delete=models.CASCADE,
        related_name="evidences",
        null=True,
        blank=True
    )

    title = models.CharField(
        max_length=200
    )

    evidence_type = models.CharField(
        max_length=50,
        choices=EVIDENCE_TYPE_CHOICES,
        default="PDF"
    )

    file = models.FileField(
        upload_to="evidence/",
        null=True,
        blank=True
    )

    file_url = models.CharField(
        max_length=500,
        blank=True,
        default=""
    )

    uploaded_by = models.ForeignKey(
        Officer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    upload_date = models.DateTimeField(
        auto_now_add=True
    )

    description = models.TextField(
        blank=True,
        default=""
    )

    verification_status = models.CharField(
        max_length=30,
        choices=EVIDENCE_STATUS_CHOICES,
        default="Verified"
    )

    chain_of_custody = models.TextField(
        blank=True,
        default="Secured in Karnataka Police Station Evidence Vault."
    )

    def save(self, *args, **kwargs):
        if not self.evidence_id:
            self.evidence_id = _generate_next_id(Evidence, "EV")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.evidence_id}: {self.title}"


class TimelineEvent(models.Model):

    event_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
    )

    crime = models.ForeignKey(
        Crime,
        on_delete=models.CASCADE,
        related_name="timeline_events",
        null=True,
        blank=True
    )

    criminal = models.ForeignKey(
        Suspect,
        on_delete=models.CASCADE,
        related_name="timeline_events",
        null=True,
        blank=True
    )

    event_type = models.CharField(
        max_length=50,
        choices=TIMELINE_EVENT_TYPES,
        default="FIR Registered"
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True,
        default=""
    )

    event_date = models.DateTimeField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):
        if not self.event_id:
            self.event_id = _generate_next_id(TimelineEvent, "TE")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.event_type} - {self.title}"