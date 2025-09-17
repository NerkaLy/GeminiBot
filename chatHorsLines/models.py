from django.db import models

class AnalyzedMessage(models.Model):
    conversation_id = models.IntegerField()
    identification = models.CharField(max_length=255)
    role = models.CharField(max_length=20)
    content = models.TextField()
    created_at = models.DateTimeField()
    exported_at = models.DateTimeField(auto_now_add=True)
