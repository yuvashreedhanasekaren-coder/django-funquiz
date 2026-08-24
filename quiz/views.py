from django.shortcuts import render, redirect
from .models import Category, Question


def home(request):
    return render(request, "quiz/home.html")


def categories(request):
    categories = Category.objects.all()

    return render(request, "quiz/categories.html", {
        "categories": categories
    })


def quiz_page(request, category_id):
    category = Category.objects.get(id=category_id)

    questions = list(
        Question.objects.filter(category=category).order_by("id")
    )

    if not questions:
        return render(request, "quiz/no_questions.html")

    if "score" not in request.session:
        request.session["score"] = 0

    if "count" not in request.session:
        request.session["count"] = 0

    total_questions = len(questions)

    if request.session["count"] >= total_questions:
        score = request.session["score"]

        request.session["score"] = 0
        request.session["count"] = 0

        return render(request, "quiz/game_over.html", {
            "score": score,
            "total": total_questions
        })

    question_index = request.session["count"]
    question = questions[question_index]

    if request.method == "POST":
        selected = request.POST.get("answer")

        if selected and selected == question.correct_answer:
            request.session["score"] += 1

        request.session["count"] += 1
        request.session.modified = True

        return redirect("quiz_page", category_id=category_id)

    return render(request, "quiz/quiz_page.html", {
        "question": question,
        "category": category,
        "score": request.session["score"],
        "count": request.session["count"] + 1,
        "total": total_questions
    })