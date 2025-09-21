from django.db import models

class Book(models.Model):
    title=models.CharField(max_length=200,null=True)
    author=models.CharField(max_length=200,null=True)
    year=models.IntegerField(default=0)
    pages=models.IntegerField(default=0)


    def __str__(self):
        return self.title
