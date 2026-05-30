import os
import django
from datetime import date

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartleave.settings')
django.setup()

from django.contrib.auth.models import User
from leave_app.models import LeaveRequest, Profile

# Update status to include 'Completed'
updated_data = [
    ("EMP001", "Sick Leave", date(2026, 5, 28), date(2026, 5, 31), "Approved", "Viral Fever"),
    ("EMP002", "Casual Leave", date(2026, 6, 2), date(2026, 6, 3), "Pending", "Family Function"),
    ("EMP003", "Earned Leave", date(2026, 5, 25), date(2026, 6, 5), "Approved", "Summer Vacation"),
    ("EMP004", "Sick Leave", date(2026, 5, 15), date(2026, 5, 17), "Completed", "Health Checkup"),
    ("EMP005", "Casual Leave", date(2026, 5, 30), date(2026, 5, 30), "Approved", "Personal Work"),
    ("EMP006", "Maternity Leave", date(2026, 4, 1), date(2026, 9, 30), "Approved", "Maternity Leave"),
    ("EMP007", "Earned Leave", date(2026, 6, 10), date(2026, 6, 15), "Pending", "Family Trip"),
    ("EMP008", "Casual Leave", date(2026, 5, 22), date(2026, 5, 22), "Completed", "Bank Work"),
    ("EMP009", "Sick Leave", date(2026, 5, 29), date(2026, 6, 2), "Approved", "Viral Infection"),
    ("EMP010", "Earned Leave", date(2026, 6, 5), date(2026, 6, 10), "Pending", "Vacation"),
    ("EMP011", "Casual Leave", date(2026, 5, 18), date(2026, 5, 18), "Completed", "Personal Work"),
    ("EMP012", "Sick Leave", date(2026, 5, 30), date(2026, 6, 1), "Approved", "Food Poisoning"),
    ("EMP013", "Earned Leave", date(2026, 6, 15), date(2026, 6, 20), "Pending", "Travel Plans"),
    ("EMP014", "Casual Leave", date(2026, 5, 29), date(2026, 5, 30), "Approved", "Family Event"),
    ("EMP015", "Sick Leave", date(2026, 5, 10), date(2026, 5, 12), "Completed", "Medical Treatment"),
    ("EMP016", "Earned Leave", date(2026, 6, 1), date(2026, 6, 7), "Approved", "Vacation"),
    ("EMP017", "Casual Leave", date(2026, 5, 30), date(2026, 5, 30), "Approved", "Personal Commitment"),
    ("EMP018", "Sick Leave", date(2026, 6, 1), date(2026, 6, 3), "Pending", "Migraine"),
    ("EMP019", "Earned Leave", date(2026, 5, 20), date(2026, 5, 27), "Completed", "Family Trip"),
    ("EMP020", "Casual Leave", date(2026, 6, 12), date(2026, 6, 12), "Pending", "Personal Work"),
]

LeaveRequest.objects.all().delete()

for emp_id, leave_type, start, end, status, reason in updated_data:
    try:
        profile = Profile.objects.get(employee_id=emp_id)
        user = profile.user
        LeaveRequest.objects.create(
            employee=user,
            leave_type=leave_type,
            start_date=start,
            end_date=end,
            reason=reason,
            status=status
        )
        print(f"Set leave for {user.username} ({emp_id}) -> {status}")
    except Exception as e:
        print(f"Error for {emp_id}: {e}")
