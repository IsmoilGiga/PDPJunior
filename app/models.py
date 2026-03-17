from django.db import models


class Contact(models.Model):
    name = models.CharField()
    course = models.CharField(null=True, blank=True)
    phone_number = models.CharField()


class Mentor(models.Model):
    ism = models.CharField(max_length=100)
    role = models.CharField(max_length=150)
    rasm = models.ImageField()

    def __str__(self):
        return self.ism


class Portfolio(models.Model):
    image = models.ImageField()
    title = models.CharField()
    user_image = models.ImageField(null=True, blank=True)
    fullname = models.CharField()

    def __str__(self):
        return self.title