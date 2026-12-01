from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, LoginForm, UserProfileForm, UserForm, TaskForm
from .models import UserProfile, Task

# --- Authentication Views ---
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            return redirect('todo_home')
    else:
        form = RegisterForm()
    return render(request, 'crud/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect('todo_home')
            else:
                form.add_error(None, "Invalid credentials")
    else:
        form = LoginForm()
    return render(request, 'crud/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

# --- Profile View ---
@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        u_form = UserForm(request.POST, instance=request.user)
        p_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('profile')
    else:
        u_form = UserForm(instance=request.user)
        p_form = UserProfileForm(instance=profile)
    
    return render(request, 'crud/profile.html', {
        'u_form': u_form,
        'p_form': p_form,
        'profile': profile
    })

# --- To-Do & History Views ---
@login_required
def todo_home(request):
    if request.method == 'POST':
        raw_text = request.POST.get('title', '')
        # Split textarea input by lines and save each non-empty line as an individual task
        lines = raw_text.split('\n')
        import re
        for line in lines:
            # Clean up leading numbers like "1. ", "2) ", etc.
            cleaned_line = re.sub(r'^\d+[\.\)]\s*', '', line).strip()
            if cleaned_line:
                Task.objects.create(user=request.user, title=cleaned_line)
        return redirect('todo_home')
    
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    profile = getattr(request.user, 'userprofile', None)
    return render(request, 'crud/todo_home.html', {'tasks': tasks, 'profile': profile})

@login_required
def history_view(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    profile = getattr(request.user, 'userprofile', None)
    return render(request, 'crud/history.html', {'tasks': tasks, 'profile': profile})

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    return redirect('history')

@login_required
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('history')