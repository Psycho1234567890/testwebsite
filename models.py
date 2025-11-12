from django.db import models
class Dex(models.Model):
    Name = models.CharField(max_length=10)
    Email = models.EmailField(max_length=50, unique=True)
    phone = models.IntegerField()
    password = models.CharField(max_length=8)
    GENDER_CHOICE = (('MALE', 'male'), ('FEMALE', 'female'))
    gender = models.CharField(max_length=7, choices=GENDER_CHOICE)
    device_name = models.CharField(max_length=10)
    image = models.ImageField(upload_to='uploads/', null=True, blank=True)  # <-- Add this

class vivo(models.Model):
    Name=models.CharField(max_length=10)
    Email=models.EmailField(max_length=50,unique=True)
    phone=models.IntegerField()
    password=models.CharField(max_length=8)
    model_number = models.CharField(max_length=100)
    serial_number=models.IntegerField()
    IMEI_number=models.IntegerField()
    image = models.ImageField(upload_to='uploads/', null=True, blank=True) 


# Create your models here.
from django.db import models

class Complaint(models.Model):
    user = models.ForeignKey(Dex, on_delete=models.CASCADE)  # Link to user model
    complaint_text = models.TextField()  # Complaint description
    date = models.DateTimeField(auto_now_add=True)  # Date of complaint
    image = models.ImageField(upload_to='complaints/', null=True, blank=True)  # Image field

    def __str__(self):
        return f"Complaint by {self.user.Name} on {self.date.strftime('%Y-%m-%d')}"





