from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Ledger(models.Model):
    ledger_name = models.CharField(max_length=100, blank=True, null=True)
    amount = models.IntegerField(default=0)
    
    def __str__(self):
        return self.ledger_name if self.ledger_name else "Ledger {}".format(self.id)


class LedgerTransfer(models.Model):
    from_ledger = models.ForeignKey(Ledger, related_name='transfers_from', on_delete=models.CASCADE)
    to_ledger = models.ForeignKey(Ledger, related_name='transfers_to', on_delete=models.CASCADE)
    amount = models.IntegerField(default=0)
    description = models.TextField(blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Tracker(models.Model):
    usr = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    amount = models.IntegerField(default=0)
    date = models.DateField(auto_now_add=True)
    remark = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
