from django.db import models


SEVERITY_CHOICES = [
    ("Low", "Low"),
    ("Medium", "Medium"),
    ("High", "High"),
    ("Critical", "Critical"),
]


class Officer(models.Model):

    officer_id = models.CharField(
        max_length=50,
        unique=True
    )

    name = models.CharField(
        max_length=100
    )

    rank = models.CharField(
        max_length=100
    )

    station = models.CharField(
        max_length=100
    )

    contact = models.CharField(
        max_length=15
    )

    def __str__(self):
        return self.name


class Suspect(models.Model):

    suspect_id = models.CharField(
        max_length=50,
        unique=True
    )

    name = models.CharField(
        max_length=100
    )

    age = models.IntegerField()

    address = models.TextField()

    phone = models.CharField(
        max_length=15
    )

    def __str__(self):
        return self.name


class Crime(models.Model):

    crime_id = models.CharField(
        max_length=50,
        unique=True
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

    date = models.DateField()

    status = models.CharField(
        max_length=50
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
        blank=True
    )

    suspects = models.ManyToManyField(
        Suspect,
        blank=True
    )

    def __str__(self):
        return self.title
    