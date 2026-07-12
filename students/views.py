from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Student
from .forms import StudentForm


@login_required
def home(request):
    if request.method == 'POST':
        # тільки адмін може додавати учнів
        if not request.user.is_staff:
            return redirect('/admin/')

        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()

    students = Student.objects.all()
    return render(request, 'students/home.html', {'students': students, 'form': form})


@login_required
def add_student(request):

    # тільки адмін
    if not request.user.is_staff:
        return redirect('/admin/')

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()

    return render(request, 'students/add_student.html', {'form': form})


@login_required
def rating(request):
    """
    Рейтинг учнів: чим менше поганих оцінок і зауважень,
    тим вищий рейтинг (і вища позиція у списку).
    """
    students = list(Student.objects.all())
    students.sort(key=lambda s: (s.penalty_points, s.name.lower()))

    ranked_students = []
    for position, student in enumerate(students, start=1):
        ranked_students.append({
            'position': position,
            'student': student,
        })

    return render(request, 'students/rating.html', {'ranked_students': ranked_students})