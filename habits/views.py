from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.utils import timezone
from django.http import JsonResponse

from .models import Habit, HabitLog


@login_required
def index(request):

    habits = Habit.objects.filter(
        user=request.user
    ).order_by("-created_at")

    today = timezone.now().date()

    for habit in habits:
        habit.completed_today = HabitLog.objects.filter(
            habit=habit,
            date=today,
            completed=True
        ).exists()

    return render(request, "habits/index.html", {
        "habits": habits
    })


def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("index")

        return render(request, "habits/login.html", {
            "message": "Invalid username or password."
        })

    return render(request, "habits/login.html")


def logout_view(request):

    logout(request)

    return redirect("login")


def register(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]

        if password != confirmation:
            return render(request, "habits/register.html", {
                "message": "Passwords must match."
            })

        if User.objects.filter(username=username).exists():
            return render(request, "habits/register.html", {
                "message": "Username already taken."
            })

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)

        return redirect("index")

    return render(request, "habits/register.html")


@login_required
def create_habit(request):

    if request.method == "POST":

        name = request.POST.get("name")
        description = request.POST.get("description")

        if name:
            Habit.objects.create(
                user=request.user,
                name=name,
                description=description
            )

        return redirect("index")

    return render(request, "habits/create_habit.html")


@login_required
def complete_habit(request, habit_id):

    if request.method != "POST":
        return JsonResponse({
            "error": "POST request required."
        }, status=400)

    try:
        habit = Habit.objects.get(
            id=habit_id,
            user=request.user
        )
    except Habit.DoesNotExist:
        return JsonResponse({
            "error": "Habit not found."
        }, status=404)

    today = timezone.now().date()

    log, created = HabitLog.objects.get_or_create(
        habit=habit,
        date=today
    )

    log.completed = not log.completed
    log.save()

    return JsonResponse({
        "completed": log.completed
    })


@login_required
def edit_habit(request, habit_id):

    try:
        habit = Habit.objects.get(
            id=habit_id,
            user=request.user
        )
    except Habit.DoesNotExist:
        return JsonResponse({
            "error": "Habit not found."
        }, status=404)

    if request.method == "POST":

        name = request.POST.get("name")
        description = request.POST.get("description")

        if name:
            habit.name = name
            habit.description = description
            habit.save()

            return redirect("index")

    return render(request, "habits/edit_habit.html", {
        "habit": habit
    })