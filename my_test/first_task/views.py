from django.shortcuts import render
from models import Tasksmod, Category
from forms import Tasksform

def create_task(request):
    if request == "POST":
        form = Tasksform()
        if request == form:
            title = 