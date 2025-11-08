from django.db import models

class Wigni(models.Model):
    title = models.CharField(max_length=100)
    pages = models.IntegerField()
    published = models.BooleanField(default=True)

    def __str__(self):
        return self.title  

class Teacher(models.Model):
    name = models.CharField()
    birth_date = models.DateField()
    kargia = models.BooleanField(default=False)

    def __str__(self):
        return str(self.name)  

class Ragaca(models.Model):
    ragaca_name = models.CharField(max_length=120)
    description = models.TextField()
    ragaca_date = models.DateField()

    def __str__(self):
        return self.ragaca_name  