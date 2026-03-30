from django.db import models


class VolleyPlayer(models.Model):
    player_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    family_name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    birthday = models.DateField(null=True, blank=True)
    date_joined = models.DateField()
    position = models.CharField(max_length=50)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    contact_person = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=8, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    


    def __str__(self):
        return self.name