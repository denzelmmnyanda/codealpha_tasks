from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import RegisterForm


def register(request):
    if request.user.is_authenticated:
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f'Welcome, {user.username}! Your account has been created.',
            )
            return redirect('shop:product_list')
        # Surface a top-level message so the user notices errors
        messages.error(
            request,
            'Please fix the errors below and try again.',
        )
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})
