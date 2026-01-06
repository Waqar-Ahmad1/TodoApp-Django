from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from TodoApp import models
from TodoApp.models import Todo 
from django.contrib.auth import authenticate, login, logout
def signup(request):
    if request.method == "POST":
        fnm = request.POST.get('fnm')
        emailid = request.POST.get('emailid')
        pwd = request.POST.get('pwd')
        my_user = User.objects.create_user(fnm, emailid, pwd)
        my_user.save()
        return redirect('/login')
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        pwd = request.POST.get('pwd')
        userr = authenticate(request, username=fnm, password=pwd)
        if userr is not None:
            login(request, userr)
            return redirect('/todo')
        else:
            return redirect('/login')
    return render(request, 'login.html')

def todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        obj = models.Todo(title=title, user=request.user)
        obj.save()
        res = models.Todo.objects.filter(user=request.user).order_by('date')
        return redirect('/todo', {'res':res})
    res = models.Todo.objects.filter(user=request.user).order_by('date')
    return render(request, 'todo.html', {'res':res})

def signout_view(request):
    
    logout(request)
    return redirect('login') 