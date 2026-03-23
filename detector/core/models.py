from django.db import models

# Create your models here.
class JobCheck(models.Model):
    job_text = models.TextField()
    result = models.CharField(max_length=10)
    confidence_score = models.IntegerField()
    reasons = models.TextField()
    checked_at = models.DateTimeField(auto_now_add=True)
