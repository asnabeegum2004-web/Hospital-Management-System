from django.db import models


class Doctor(models.Model):

    name=models.CharField(max_length=100)

    qualification=models.CharField(max_length=100)

    specialization=models.CharField(max_length=100)

    experience=models.IntegerField()

    phone=models.CharField(max_length=15)

    email=models.EmailField()

    available_days=models.CharField(max_length=100)

    available_time=models.CharField(max_length=100)

    room_number=models.CharField(max_length=20)

    def __str__(self):

        return self.name



class Patient(models.Model):


    name=models.CharField(max_length=100)

    age=models.IntegerField()

    gender=models.CharField(max_length=20)

    phone=models.CharField(max_length=15)

    email=models.EmailField()

    address=models.TextField()

    disease=models.CharField(max_length=200)

    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE)

    appointment_date=models.DateField()

    appointment_time=models.TimeField()

    remarks=models.TextField(blank=True)

    def __str__(self):

        return self.name



class Contact(models.Model):

    name=models.CharField(max_length=100)

    email=models.EmailField()

    phone=models.CharField(max_length=15)

    subject=models.CharField(max_length=200)

    message=models.TextField()

    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.name