from django.shortcuts import render, redirect
from django.http import JsonResponse
import random

from .models import *



def dashboard(request):
    categories = Category.objects.all()
    if request.GET.get('category'):
        return redirect(f'/quiz/?category={request.GET.get("category")}')
    context = {
        'categories': categories
    }

    return render(request, 'quiz/dashboard.html', context)

def quiz(request):
    return render(request, 'quiz/quiz.html')



def get_quiz(request):
    try:
        question_objs = Question.objects.all()
        if request.GET.get('category'):
            question_objs = question_objs.filter(category__category_name__icontains="request.GET.get('category')")
        question_obj = list(question_objs)

        
        data = []
        random.shuffle(question_objs)

        for question_obj in question_objs:
            data.append({
                "category": question_obj.category.category_name,
                "question": question_obj.question,
                "marks": question_obj.marks,
                "answers": question_obj.get_answers,
            })

        payload = {
            'status': True,
            'data': data
        }
        return JsonResponse(payload)


    except Exception as e:
        print(e)
    return JsonResponse("Something went wrong")