from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type')

        user = CustomUser(
            email=email,
            username=username,
            user_type=user_type
        )
        user.set_password(password)
        user.save()
        return redirect('login')
    
    return render(request, 'accounts/register.html')


def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)
        if user:
            login(request, user)
            if user.user_type == 'client':
                return redirect('create_ticket')  # يذهب إلى صفحة إرسال التذكرة
            elif user.user_type == 'admin':
                return redirect('admin_dashboard')  # يذهب إلى لوحة المشرف
            elif user.user_type == 'support':
                return redirect('support_dashboard')  # يذهب إلى لوحة الموظف
        else:
            return render(request, 'accounts/login.html', {'error': 'بيانات الدخول غير صحيحة'})
    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')


@login_required
def admin_dashboard(request):
    return render(request, 'accounts/admin_dashboard.html')

@login_required
def staff_dashboard(request):
    return render(request, 'accounts/staff_dashboard.html')

@login_required
def support_dashboard(request):
    return render(request, 'accounts/support_dashboard.html')
