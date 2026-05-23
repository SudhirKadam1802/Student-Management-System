from django.db import models
from classroom.models import ClassRoom
from teachers.models import Teacher


class Subject(models.Model):

    name=models.CharField(
        max_length=100
    )

    classroom=models.ForeignKey(
        ClassRoom,
        on_delete=models.CASCADE
    )

    teacher=models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name