
from django.db import models
from django.utils import timezone


class Exam(models.Model):

    CATEGORY_CHOICES = [
        ("Central", "Central Government"),
        ("Tamil Nadu", "Tamil Nadu Government"),
        ("Banking", "Banking"),
        ("Railway", "Railway"),
        ("Other", "Other"),
    ]

    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="Other"
    )

    vacancies = models.CharField(max_length=100, blank=True)
    application_start = models.DateField(null=True, blank=True)
    application_end = models.DateField(null=True, blank=True)
    exam_date = models.DateField(null=True, blank=True)

    official_notification_url = models.URLField(blank=True)
    application_url = models.URLField(blank=True)
    description = models.TextField(blank=True)

    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["application_end", "title"]

    def __str__(self):
        return f"{self.title} - {self.organization}"

    @property
    def application_status(self):
        today = timezone.localdate()

        if self.application_start and today < self.application_start:
            return "Upcoming"

        if self.application_end and today > self.application_end:
            return "Closed"

        if self.application_start or self.application_end:
            return "Open"

        return "Check official site"

