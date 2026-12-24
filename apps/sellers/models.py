from autoslug import AutoSlugField
from django.db import models

from ..accounts.models import User
from ..common.models import BaseModel


class Seller(BaseModel):
    # Link tio the User model
    user = models.OneToOneField(User, related_name='seller', on_delete=models.CASCADE)

    # Business Information
    business_name = models.CharField(max_length=255)
    slug = AutoSlugField(populate_from='business_name', always_update=True, unique=True, null=True)
    inn_identification_number = models.CharField(max_length=50)
    website_url = models.URLField(null=True)
    phone_number = models.CharField(max_length=20)
    business_description = models.TextField()

    # Address Information
    business_address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)

    # Bank Information
    bank_name = models.CharField(max_length=255)
    bank_bic_number = models.CharField(max_length=9)
    bank_account_number = models.CharField(max_length=50)
    bank_routing_number = models.CharField(max_length=50)

    # Status Field
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"Seller fot {self.business_name}"
