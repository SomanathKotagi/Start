from django.shortcuts import render, redirect
from .forms import UserRegistrationForm

def index(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            print(form)
            form.save()
            return redirect('index')
    else:
        form = UserRegistrationForm()

    return render(request, 'registration/sign_up.html', {'form': form})
