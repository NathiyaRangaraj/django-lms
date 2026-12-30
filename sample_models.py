"""Anonymized sample: LMS data model sketch (Django).
Employer code is confidential; this shows the model design only.
"""
# from django.db import models
# from django.contrib.auth.models import User
#
# class Course(models.Model):
#     title = models.CharField(max_length=200)
#     description = models.TextField(blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#
# class Lesson(models.Model):
#     course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
#     title = models.CharField(max_length=200)
#     order = models.PositiveIntegerField(default=0)
#
# class Enrollment(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     course = models.ForeignKey(Course, on_delete=models.CASCADE)
#     enrolled_at = models.DateTimeField(auto_now_add=True)
#     class Meta:
#         unique_together = ("user", "course")
