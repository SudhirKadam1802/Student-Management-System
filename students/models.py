from django.db import models
from django.contrib.auth.models import User
from classroom.models import ClassRoom


class Student(models.Model):

    user=models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    roll_no=models.IntegerField()

    classroom=models.ForeignKey(
        ClassRoom,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.user.username