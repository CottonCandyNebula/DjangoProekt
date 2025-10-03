from urllib import request
# from django import forms
# from .forms import UserForm, InputForm
from .forms import UserForm
from django.shortcuts import render
from django.http import HttpResponse
import pandas as pd


def index(request):
    return render(request, "index.html")


def dataset(request):
    return HttpResponse("dataset")


# def mydata(request):

def about(request):
    #return HttpResponse("<p style='color: red; font-size: 20px;'>Первое Приложение Django</p>\
    #                    <p>Дисциплина: Геоинформационные системы и технологии</p>\
    #                    <p>Группа: ФИ101</p>\
    #                    <p>Год поступления: 2021</p>\
    #                    <p>ФИО студентки: Курбатова Екатерина Дмитриевна</p>\
    #                    <p>Номер варианта: -</p>\
    #                    <p>Проверила: Павлова А.И.</p>\"

    return render(request, "about.html")




# class UserForm(forms.Form):
#    name = forms.CharField()
#    age = forms.IntegerField()


def firstform(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        age = request.POST.get("age")
        email = request.POST.get('email')
        message = request.POST.get('message')
        return HttpResponse(f"<h2>Привет, {first_name}, твой возраст: {age}</h2><br><h2> Твое сообщение: {message}</h2>")
    else:
        userform = UserForm()
        return render(request, "form1.html", {"form": userform})


def form_astable(request):
    # добавленное
    userform = UserForm()
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        age = request.POST.get("age")
        password = request.POST.get("password")
        email = request.POST.get("email")
        message = request.POST.get("message")

        return HttpResponse(f"<h2>Передача данных на страницу: "
                            f" <h3> Имя: {first_name} </h3> "
                            f"<h3>Фамилия: {last_name} </h3> "
                            f"<h3> Возраст: {age} </h3> "
                            f"<h3> Пароль: {password} </h3> "
                            f"<h3> Ваше сообщение: {message} </h3> ")
    # добавленное
    return render(request, "form2.html", {"form": userform})
    # else:
    # вариант 1
    # userform = UserForm()
    # return render(request, "form2.html", {"form": userform})
    # вариант 2
    #    context = {}
    #    context['form'] = InputForm()
    #    return render(request, "form2.html", context)

    #
    # form = ExampleForm()
    # return render(request, "main/contact.html", {'form': form})


def contacts(request):
    return render(request, "contacts.html")


def footer(request):
    return render(request, "footer.html")

def header(request):
    return render(request, "header.html")

def map(request):
    return render(request, "map.html")


