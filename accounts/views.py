from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django_tables2 import SingleTableView
from django_tables2.export.views import ExportMixin

from .forms import SignUpForm, LoginForm
from .tables import UserTable


def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            return redirect('blog_index')
    else:
        form = SignUpForm()
    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('blog_index')
        else:
            return render(request, 'accounts/login.html',
                          {'form': form, 'error': 'Falscher Benutzername oder Passwort'})
    else:
        form = LoginForm()
        return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')


class UserListView(ExportMixin, SingleTableView):
    model = User
    table_class = UserTable
    template_name = 'accounts/list_users.html'
    table_data = User.objects.filter(is_active=True)
    export_name = 'users'
