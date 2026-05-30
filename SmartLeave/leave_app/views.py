from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import LeaveRequest, Notification
from .forms import LeaveRequestForm, SignUpForm
from django.db.models import Count
from django.contrib.auth import login
from django.utils import timezone

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            role = form.cleaned_data.get('role')
            emp_id = form.cleaned_data.get('employee_id')
            if role == 'manager':
                user.is_staff = True
            user.save()
            
            # Update Profile
            profile = user.profile
            profile.employee_id = emp_id
            profile.save()

            login(request, user)
            messages.success(request, f"Welcome to SmartLeave, {user.username}! Your account has been created as a {role}.")
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

@login_required
def dashboard(request):
    if request.user.is_staff:
        # Manager Dashboard
        today = timezone.now().date()
        pending_requests = LeaveRequest.objects.filter(status='Pending').order_by('-applied_on')
        
        # Approved requests split into active and upcoming
        approved_all = LeaveRequest.objects.filter(status='Approved').order_by('start_date')
        currently_on_leave = [r for r in approved_all if r.is_active]
        upcoming_leaves = [r for r in approved_all if r.start_date > today]
        past_leaves = [r for r in approved_all if r.end_date < today]

        stats = LeaveRequest.objects.values('status').annotate(count=Count('status'))
        context = {
            'pending_requests': pending_requests,
            'currently_on_leave': currently_on_leave,
            'upcoming_leaves': upcoming_leaves,
            'past_leaves': past_leaves,
            'stats': stats,
        }
        return render(request, 'dashboard.html', context)
    else:
        # Employee Dashboard
        my_requests = LeaveRequest.objects.filter(employee=request.user).order_by('-applied_on')[:5]
        notifications = Notification.objects.filter(user=request.user, is_read=False).order_by('-created_at')
        context = {
            'my_requests': my_requests,
            'notifications': notifications,
        }
        return render(request, 'dashboard.html', context)

@login_required
def apply_leave(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave_request = form.save(commit=False)
            leave_request.employee = request.user
            leave_request.save()
            messages.success(request, "Leave application submitted successfully!")
            return redirect('leave_history')
    else:
        form = LeaveRequestForm()
    return render(request, 'apply_leave.html', {'form': form})

@login_required
def leave_history(request):
    requests = LeaveRequest.objects.filter(employee=request.user).order_by('-applied_on')
    return render(request, 'leave_history.html', {'requests': requests})

@login_required
def approve_leave(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    
    leave_request = get_object_or_404(LeaveRequest, pk=pk)
    leave_request.status = 'Approved'
    leave_request.save()
    
    Notification.objects.create(
        user=leave_request.employee,
        message=f"Your leave request for {leave_request.leave_type} has been Approved."
    )
    messages.success(request, f"Leave request for {leave_request.employee.username} approved.")
    return redirect('dashboard')

@login_required
def reject_leave(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    
    leave_request = get_object_or_404(LeaveRequest, pk=pk)
    leave_request.status = 'Rejected'
    leave_request.save()
    
    Notification.objects.create(
        user=leave_request.employee,
        message=f"Your leave request for {leave_request.leave_type} has been Rejected."
    )
    messages.warning(request, f"Leave request for {leave_request.employee.username} rejected.")
    return redirect('dashboard')
