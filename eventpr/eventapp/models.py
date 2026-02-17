from django.db import models

# Create your models here.
class Event(models.Model):
    img=models.ImageField(upload_to="pics")
    name = models.CharField(max_length=50)
    desc = models.TextField(max_length=50)
    date = models.DateField(default='2024-01-01')
    time = models.TimeField(default='00:00')
    location = models.CharField(max_length=100, default='TBA')
    price = models.DecimalField(max_digits=7, decimal_places=2, default=0.00)
    def __str__(self):
        return self.name 
   
class Booking(models.Model):
      Cus_name = models.CharField(max_length=55)
      cus_ph = models.CharField(max_length=12)
      name = models.ForeignKey(Event, on_delete=models.CASCADE)
      booking_date = models.DateField()
      booked_on = models.DateTimeField(auto_now_add=True)
      
    
    