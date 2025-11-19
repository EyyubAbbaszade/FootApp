from django.db import models
from django_countries.fields import CountryField

class League(models.Model):
    name = models.CharField(max_length=200, unique=True)
    teams_number = models.PositiveIntegerField(default=0)
    country = CountryField()
    abbreviation = models.CharField(max_length=10, unique=True, blank=True, null=True)
    current_season_start_year = models.IntegerField(null=True, blank=True)
    # official_website = models.URLField(max_length=255, blank=True, null=True)

    class Meta:
        verbose_name_plural = "Leagues"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.country.name})"