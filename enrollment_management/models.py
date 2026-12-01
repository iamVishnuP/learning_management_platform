from django.db import models

from django.db import models
from django.conf import settings

from course_management.models import Course

class Enrollment(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    enrolled_at = models.DateTimeField(
        auto_now_add=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

  
    class Meta:
        ordering = ["-enrolled_at"]  # to list enrollment of course based on latest or last enrolled date
        constraints = [  # a student can only enroll for a course once
            models.UniqueConstraint(
                fields=["student", "course"],  # student s1 --> Course1 (only one enrollement)
                name="unique_student_course"
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.course}"
