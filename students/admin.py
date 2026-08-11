from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "student_id",
        "semester",
        "name",
        "cgpa",
    )

    search_fields = (
        "student_id",
        "name",
    )

    list_filter = (
        "semester",
    )