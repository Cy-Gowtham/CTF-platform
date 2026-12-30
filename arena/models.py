from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError

class Challenge(models.Model):
    title = models.CharField(max_length=90, unique=True)
    category = models.CharField(max_length=40)
    difficulty = models.CharField(max_length=20, default='Medium')
    description = models.TextField()
    points = models.PositiveIntegerField(default=250)
    archive = models.FileField(validators=[FileExtensionValidator(['zip'])])
    flag = models.CharField(max_length=200, help_text='Organizer only. Exact case-sensitive answer.')
    hints = models.JSONField(default=list, blank=True, help_text='Ordered list, e.g. [[10, "Check the time"]]')
    def clean(self):
        if not isinstance(self.hints,list) or not all(isinstance(x,list) and len(x)==2 and type(x[0]) is int and x[0]>=0 and isinstance(x[1],str) for x in self.hints):
            raise ValidationError('Use a list of [cost, text] pairs.')
    def __str__(self):
        return self.title

class Progress(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    challenge = models.ForeignKey(Challenge,on_delete=models.CASCADE)
    opened = models.PositiveIntegerField(default=0)
    attempts = models.PositiveIntegerField(default=0)
    solved = models.DateTimeField(null=True)
    score = models.PositiveIntegerField(default=0)
    class Meta:
        unique_together = [('user','challenge')]
