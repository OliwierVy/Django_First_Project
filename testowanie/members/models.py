from django.db import models

class Member(models.Model):
    firstName = models.CharField(max_length=20,null=False,default='No_Name')
    email = models.CharField(max_length=20,null=False,default='No_Name@gmail.com')
    password = models.CharField(max_length=20,null=False,)
