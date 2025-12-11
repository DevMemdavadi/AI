from django.db import models

class Userinfo(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50, unique=True)
    contact = models.CharField(max_length=10, unique=True)
    address = models.CharField(max_length=100)
    password = models.CharField(max_length=128)
    status = models.CharField(max_length=10, choices=[('Active', 'Active'), ('Deactive', 'Deactive')], default='Active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email

class Category(models.Model):
    cname = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.cname

class Contactus(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    phone = models.CharField(max_length=10)
    message = models.CharField(max_length=200)
    status = models.CharField(max_length=10, choices=[('Pending','Pending'),('Completed','Completed')], default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class ComplaintRegister(models.Model):
    user = models.ForeignKey(Userinfo, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    message = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=[('Pending','Pending'),('In Progress','In Progress'),('Resolved','Resolved')], default='Pending')
    admin_note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email} - {self.category.cname} - {self.status}"
