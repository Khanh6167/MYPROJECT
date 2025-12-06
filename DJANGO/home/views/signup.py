from django.shortcuts import render, redirect
from ..forms.forms import CustomerRegistrationForm

def signup_view(request):
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('signin')
    else:
        form = CustomerRegistrationForm()

    return render(request, 'signup.html', {'form': form})