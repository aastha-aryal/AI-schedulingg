from django.db import models
from accounts.models import UserProfile


# ==========================================
# 1. TEACHER
# ==========================================

class Teacher(models.Model):

    user = models.OneToOneField(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='teacher'
    )

    employee_id = models.CharField(
        max_length=50,
        unique=True
    )

    specialization = models.CharField(
        max_length=100,
        blank=True
    )

    is_available = models.BooleanField(
        default=True
    )

    def __str__(self):
        return f"{self.user.user.username} - {self.employee_id}"


# ==========================================
# 2. COURSE
# ==========================================

class Course(models.Model):

    code = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(
        max_length=150
    )

    semester = models.PositiveIntegerField()

    section = models.CharField(
        max_length=20
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses'
    )

    credits = models.PositiveIntegerField(
        default=3
    )

    requires_lab = models.BooleanField(
        default=False
    )

    def __str__(self):
        return f"{self.code} - {self.name}"


# ==========================================
# 3. ROOM
# ==========================================

class Room(models.Model):

    ROOM_TYPES = [
        ('CLASSROOM', 'Classroom'),
        ('LAB', 'Laboratory'),
    ]

    name = models.CharField(
        max_length=50,
        unique=True
    )

    room_type = models.CharField(
        max_length=20,
        choices=ROOM_TYPES,
        default='CLASSROOM'
    )

    capacity = models.PositiveIntegerField()

    is_available = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.name


# ==========================================
# 4. TIME SLOT
# ==========================================

class TimeSlot(models.Model):

    DAYS = [
        ('SUNDAY', 'Sunday'),
        ('MONDAY', 'Monday'),
        ('TUESDAY', 'Tuesday'),
        ('WEDNESDAY', 'Wednesday'),
        ('THURSDAY', 'Thursday'),
        ('FRIDAY', 'Friday'),
    ]

    day = models.CharField(
        max_length=15,
        choices=DAYS
    )

    start_time = models.TimeField()

    end_time = models.TimeField()

    def __str__(self):
        return f"{self.day} {self.start_time}-{self.end_time}"


# ==========================================
# 5. SCHEDULE
# ==========================================

class Schedule(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='schedules'
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='schedules'
    )

    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name='schedules'
    )

    time_slot = models.ForeignKey(
        TimeSlot,
        on_delete=models.CASCADE,
        related_name='schedules'
    )

    semester = models.PositiveIntegerField()

    section = models.CharField(
        max_length=20
    )

    academic_year = models.CharField(
        max_length=20
    )

    is_generated_by_ai = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.course.code} - "
            f"{self.teacher.user.user.username} - "
            f"{self.room.name}"
        )


# ==========================================
# 6. LEAVE REQUEST
# ==========================================

class LeaveRequest(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='leave_requests'
    )

    start_date = models.DateField()

    end_date = models.DateField()

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.teacher.user.user.username} - "
            f"{self.start_date} to {self.end_date}"
        )


# ==========================================
# 7. SUBSTITUTION
# ==========================================

class Substitution(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ASSIGNED', 'Assigned'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    schedule = models.ForeignKey(
        Schedule,
        on_delete=models.CASCADE,
        related_name='substitutions'
    )

    absent_teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='absent_substitutions'
    )

    substitute_teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='substitute_assignments'
    )

    date = models.DateField()

    reason = models.TextField(
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.schedule.course.code} - "
            f"{self.absent_teacher.user.user.username}"
        )