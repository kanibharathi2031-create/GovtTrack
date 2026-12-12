from django.contrib import admin
from .models import Exam

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "category", "application_end", "is_published")
    list_filter = ("category", "is_published")
    search_fields = ("title", "organization")
    list_editable = ("is_published",)
    date_hierarchy = "created_at"
