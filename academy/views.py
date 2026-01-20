from django.shortcuts import render
from .models import Course, Trainer, Student
from django.shortcuts import render, redirect, get_object_or_404
from .forms import CourseForm
from .models import Course
from django.core.paginator import Paginator
from .forms import TrainerForm
from .forms import StudentForm
from django.db.models import Q

# Create your views here.
def home(request):
    context = {
        'total_courses': Course.objects.all().count(),
        'total_trainers': Trainer.objects.all().count(),
        'total_students': Student.objects.all().count(),
    }
    return render(request, 'academy/home.html', context)

def course_list(request):
    search = request.GET.get('search')
    courses = Course.objects.all()

    if search:
        courses = courses.filter(course_name__icontains=search)

    paginator = Paginator(courses, 5)  # 5 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'academy/course_list.html', {'page_obj': page_obj})

# def course_list(request):
#     courses = Course.objects.all()
#     return render(request, 'academy/course_list.html', {'courses': courses})
    
    
def course_create(request):
    form = CourseForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'academy/form.html', {'form': form, 'title': 'Add Course'})

def course_update(request, id):
    course = get_object_or_404(Course, id=id)
    form = CourseForm(request.POST or None, request.FILES or None, instance=course)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'academy/form.html', {'form': form, 'title': 'Edit Course'})


def course_delete(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == 'POST':
        course.delete()
        return redirect('course_list')
    return render(request, 'academy/confirm_delete.html', {'object': course})


# def trainer_list(request):
#     trainers = Trainer.objects.all()
#     return render(request, 'academy/trainer_list.html', {'trainers': trainers})

# Trainer List with Search & Pagination
def trainer_list(request):
    search = request.GET.get('search', '')
    trainers = Trainer.objects.all()

    if search:
        trainers = trainers.filter(
            first_name__icontains=search
        ) | trainers.filter(
            last_name__icontains=search
        ) | trainers.filter(
            expertise__icontains=search
        )

    paginator = Paginator(trainers, 5)  # 5 trainers per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'academy/trainer_list.html', {'page_obj': page_obj, 'search': search})

def trainer_create(request):
    form = TrainerForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('trainer_list')
    return render(request, 'academy/form.html', {'form': form, 'title': 'Add Trainer'})

def trainer_update(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    form = TrainerForm(request.POST or None, request.FILES or None, instance=trainer)
    if form.is_valid():
        form.save()
        return redirect('trainer_list')
    return render(request, 'academy/form.html', {'form': form, 'title': 'Edit Trainer'})

def trainer_delete(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    if request.method == 'POST':
        trainer.delete()
        return redirect('trainer_list')
    return render(request, 'academy/confirm_delete.html', {'object': trainer})

def student_list(request):
    search = request.GET.get('search', '')

    students = Student.objects.select_related(
        'enrolled_course', 'trainer'
    )

    if search:
        students = students.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search) |
            Q(enrolled_course__course_name__icontains=search) |
            Q(trainer__first_name__icontains=search) |
            Q(trainer__last_name__icontains=search)
        )

    paginator = Paginator(students, 5)  # 5 students per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'academy/student_list.html', {
        'page_obj': page_obj,
        'search': search
    })

def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'academy/form.html', {'form': form, 'title': 'Add Student'})

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'academy/form.html', {'form': form, 'title': 'Edit Student'})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'academy/confirm_delete.html', {'object': student})

