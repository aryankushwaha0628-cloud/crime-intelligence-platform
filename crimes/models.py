from django.db import models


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

    officer_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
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

    def save(self, *args, **kwargs):
        if not self.officer_id:
            self.officer_id = _generate_next_id(Officer, "OF")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Suspect(models.Model):

    suspect_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
    )

    name = models.CharField(
        max_length=100
    )

    age = models.IntegerField()

    address = models.TextField()

    phone = models.CharField(
        max_length=15
    )

    def save(self, *args, **kwargs):
        if not self.suspect_id:
            self.suspect_id = _generate_next_id(Suspect, "SD")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Crime(models.Model):

    crime_id = models.CharField(
        max_length=50,
        primary_key=True,
        editable=False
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
        blank=True
    )

    suspects = models.ManyToManyField(
        Suspect,
        blank=True
    )

    def save(self, *args, **kwargs):
        if not self.crime_id:
            self.crime_id = _generate_next_id(Crime, "CR")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    