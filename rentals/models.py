from django.db import models


class Landlord(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20, blank=True, default='')
    email = models.EmailField(max_length=255, blank=True, default='')

    def __str__(self):
        return self.name


class Building(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)
    landlord = models.ForeignKey(
        Landlord, on_delete=models.CASCADE, related_name='buildings'
    )

    def __str__(self):
        return self.name


class House(models.Model):
    house_number = models.CharField(max_length=20)
    building = models.ForeignKey(
        Building, on_delete=models.CASCADE, related_name='houses'
    )

    class Meta:
        unique_together = ('building', 'house_number')

    def __str__(self):
        return f"{self.building.name} - {self.house_number}"


class Tenant(models.Model):
    full_name = models.CharField(max_length=150)
    id_number = models.CharField(max_length=20)
    phone = models.CharField(max_length=15, blank=True, default='')
    email = models.EmailField(max_length=254, blank=True, default='')
    emergency_contact_name = models.CharField(max_length=150, blank=True, default='')
    emergency_contact_phone = models.CharField(max_length=15, blank=True, default='')
    house = models.ForeignKey(
        House, on_delete=models.SET_NULL, null=True, blank=True, related_name='tenants'
    )

    def __str__(self):
        return self.full_name


class RentRecord(models.Model):
    house = models.ForeignKey(
        House, on_delete=models.CASCADE, related_name='rent_records'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.house} - {self.amount} from {self.start_date}"


class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('bank_transfer', 'Bank Transfer'),
        ('mobile_money', 'Mobile Money'),
    ]

    tenant = models.ForeignKey(
        Tenant, on_delete=models.CASCADE, related_name='payments'
    )
    house = models.ForeignKey(
        House, on_delete=models.CASCADE, related_name='payments'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"{self.tenant} - {self.amount} on {self.payment_date}"
