from django.contrib import admin

from .models import (
    Teacher,
    Course,
    Room,
    TimeSlot,
    Schedule,
    LeaveRequest,
    Substitution
)


admin.site.register(Teacher)
admin.site.register(Course)
admin.site.register(Room)
admin.site.register(TimeSlot)
admin.site.register(Schedule)
admin.site.register(LeaveRequest)
admin.site.register(Substitution)