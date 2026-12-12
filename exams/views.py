
from django.db.models import Q
from django.shortcuts import render
from .models import Exam


def home(request):

    all_exams = Exam.objects.filter(is_published=True)

    total_count = all_exams.count()

    open_count = sum(
        1 for exam in all_exams
        if exam.application_status == "Open"
    )

    query = request.GET.get("q", "").strip()
    exams = all_exams

    if query:
        exams = exams.filter(
            Q(title__icontains=query) |
            Q(organization__icontains=query)
        )

    selected_category = request.GET.get("category", "")

    if selected_category:
        exams = exams.filter(category=selected_category)

    selected_status = request.GET.get("status", "")

    if selected_status:
        exams = [
            exam for exam in exams
            if exam.application_status == selected_status
        ]

    context = {
        "exams": exams,
        "query": query,
        "selected_category": selected_category,
        "selected_status": selected_status,
        "categories": Exam.CATEGORY_CHOICES,
        "total_count": total_count,
        "open_count": open_count,
    }

    return render(request, "home.html", context)

