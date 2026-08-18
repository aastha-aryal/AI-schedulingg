from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    TeacherViewSet,
    CourseViewSet,
    RoomViewSet,
    TimeSlotViewSet,
    ScheduleViewSet,
    LeaveRequestViewSet,
    SubstitutionViewSet
)


router = DefaultRouter()

router.register('teachers', TeacherViewSet)
router.register('courses', CourseViewSet)
router.register('rooms', RoomViewSet)
router.register('timeslots', TimeSlotViewSet)
router.register('schedules', ScheduleViewSet)
router.register('leave-requests', LeaveRequestViewSet)
router.register('substitutions', SubstitutionViewSet)


urlpatterns = [
    path('', include(router.urls)),
]