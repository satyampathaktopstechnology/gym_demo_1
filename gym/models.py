from django.contrib.auth.models import User
from django.utils.timezone import now
from django.db import models
from django.utils import timezone



class Membership(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    duration = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class Trainer(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    experience = models.IntegerField()
    image = models.ImageField(upload_to='trainers/', null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    certifications = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return self.name

class ClassSchedule(models.Model):
    title = models.CharField(max_length=100)
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    day = models.CharField(max_length=50)
    time = models.CharField(max_length=50)
    duration = models.CharField(max_length=50, null=True, blank=True)
    level = models.CharField(max_length=50, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='classes/', null=True, blank=True)

    def __str__(self):
        return self.title
    



class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    membership = models.ForeignKey(Membership, on_delete=models.CASCADE)
    join_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.full_name
    

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    




class MemberProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    membership_plan = models.ForeignKey(Membership, on_delete=models.SET_NULL, null=True)
    join_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username



class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    description = models.TextField()

    def __str__(self):
        return self.name
    



class Payment(models.Model):
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=50)

    def __str__(self):
        return str(self.member)