from django.shortcuts import render, redirect
from .forms import UserRegistrationForm
from .models import Person
def index(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        print("Register")
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            ##print(form)
            form.save()
            return redirect('index')
    else:
        form = UserRegistrationForm()

    return render(request, 'registration/sign_up.html', {'form': form})

from django.shortcuts import render, redirect
from .forms import PersonForm

def person(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()  # saves to DB
            print("Person got registered")  # check terminal for this
            return render(request, 'person_success.html', {'person': form.instance})
    else:
        form = PersonForm()
    return render(request, 'person_form.html', {'form': form})