# from django.contrib import admin
# from .models import Course, Trainer, Student

# # Register your models here.
# admin.site.register(Course)
# admin.site.register(Trainer)
# admin.site.register(Student)

from django.contrib import admin
from .models import Course, Trainer, Student

# ------------------ Course Admin ------------------
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'duration')
    list_filter = ('duration',)
    search_fields = ('course_name', 'description')
    ordering = ('course_name',)
    readonly_fields = ()
    list_per_page = 10

# ------------------ Trainer Admin ------------------
@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'expertise')
    list_filter = ('expertise',)
    search_fields = ('first_name', 'last_name', 'email', 'expertise')
    ordering = ('first_name',)
    list_per_page = 10

# ------------------ Student Admin ------------------
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'email',
        'is_active',
        'enrolled_course',
        'trainer'
    )
    list_filter = ('is_active', 'enrolled_course', 'trainer')
    search_fields = ('first_name', 'last_name', 'email')
    ordering = ('first_name',)
    list_editable = ('is_active',)
    autocomplete_fields = ('enrolled_course', 'trainer')
    list_per_page = 10
