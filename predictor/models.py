from django.db import models

class NewsPrediction(models.Model):
    news = models.TextField()
    prediction = models.CharField(max_length=10)
    confidence = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.prediction
