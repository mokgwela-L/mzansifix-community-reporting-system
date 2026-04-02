from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from .models import Issue
from .forms import IssueForm


# ── Auth Views ──────────────────────────────────────────────────────────────

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')
        if not username or not password:
            messages.error(request, 'Username and password are required.')
        elif password != password2:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'That username is already taken.')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            messages.success(request, f'Welcome, {username}! Your account has been created.')
            return redirect('home')
    return render(request, 'reports/signup.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect(request.GET.get('next', 'dashboard'))
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'reports/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


# ── Main Views ───────────────────────────────────────────────────────────────

def home(request):
    total = Issue.objects.count()
    resolved = Issue.objects.filter(status='resolved').count()
    in_progress = Issue.objects.filter(status='in_progress').count()
    open_count = Issue.objects.filter(status='open').count()
    recent = Issue.objects.all()[:5]
    return render(request, 'reports/home.html', {
        'total': total,
        'resolved': resolved,
        'in_progress': in_progress,
        'open_count': open_count,
        'recent': recent,
    })


def report_issue(request):
    if request.method == 'POST':
        form = IssueForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save(commit=False)
            if request.user.is_authenticated:
                issue.user = request.user
            issue.latitude = request.POST.get('latitude') or None
            issue.longitude = request.POST.get('longitude') or None
            issue.save()
            messages.success(request, f'Issue #{issue.id} reported successfully!')
            return redirect('track_issue', pk=issue.id)
    else:
        form = IssueForm()
    return render(request, 'reports/report_issue.html', {'form': form})


def track_issues(request):
    query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    issues = Issue.objects.all()
    if query:
        issues = issues.filter(Q(title__icontains=query) | Q(location__icontains=query))
    if status_filter:
        issues = issues.filter(status=status_filter)
    return render(request, 'reports/track_issues.html', {
        'issues': issues, 'query': query, 'status_filter': status_filter
    })


def track_issue(request, pk):
    issue = get_object_or_404(Issue, pk=pk)
    return render(request, 'reports/track_issue.html', {'issue': issue})

 
def about(request):
    return render(request, 'reports/about.html')

def contact(request):
    return render(request, 'reports/contact.html')


def dashboard(request):
    return render(request, 'reports/dashboard.html')