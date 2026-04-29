from django.contrib.auth.models import User
from django.db import models



class AffiliateProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_approved = models.BooleanField(default=False)
    kyc_document = models.FileField(upload_to='kyc/', null=True, blank=True)

    def __str__(self):
        return self.user.username


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.FloatField()

    def __str__(self):
        return self.name


class ReferralClick(models.Model):
    affiliate = models.ForeignKey(AffiliateProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

from django.db import models

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    affiliate = models.ForeignKey(AffiliateProfile, on_delete=models.SET_NULL, null=True, blank=True)
    total_amount = models.FloatField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # ✅ Set total automatically
        if self.product:
            self.total_amount = self.product.price

        super().save(*args, **kwargs)

        # 🔥 AUTO CREATE COMMISSION
        if self.affiliate:
            Commission.objects.get_or_create(
                affiliate=self.affiliate,
                order=self,
                defaults={
                    "amount": self.total_amount * 0.1
                }
            )

    def __str__(self):
        return f"{self.product.name} - {self.total_amount}"
            
class Commission(models.Model):
    affiliate = models.ForeignKey(AffiliateProfile, on_delete=models.CASCADE)
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    amount = models.FloatField()
       # 🔥 ADD THIS
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('paid', 'Paid')],
        default='pending'
    )

    import uuid

class Coupon(models.Model):
    code = models.CharField(max_length=20, unique=True)
    discount_percent = models.IntegerField(default=10)
    affiliate = models.ForeignKey('AffiliateProfile', on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = str(uuid.uuid4())[:8].upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} - {self.discount_percent}%"