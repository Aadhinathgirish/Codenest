from django.shortcuts import render,redirect
from .forms import SignUpForm
from django.contrib.auth.decorators import login_required

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form' : form})

@login_required
def profile(request):
    completed = request.user.user_progress.count()
    return render(request, 'accounts/profile.html', {'completed' : completed})