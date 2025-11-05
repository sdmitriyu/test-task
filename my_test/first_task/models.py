from django.db import models
import time
import secrets
def generate_task_id():
    timestemp = int(time.time) * 1000
    random_suffix = secrets.token_hex(4)
    return f"Task {timestemp} {random_suffix}"

class Tasksmod(models.Model):
    id = models.AutoField(primary_key=True, unique=True, default=generate_task_id, max_length=40)
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=1000)
    user_id = models.BigIntegerField
    category = models.ForeignKey("Category", on_delete=models.SET_NULL, null=True)
    ude_date = models.DateTimeField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Category(models.Model):
    title = models.CharField(max_length=50)