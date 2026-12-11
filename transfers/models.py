from django.db import models


class Customer(models.Model):
    """Represents a customer who sends money."""

    full_name = models.CharField(max_length=100)

    account_number = models.CharField(
        max_length=60,
        unique=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.account_number})"


class Recipient(models.Model):
    """A saved recipient belonging to a customer."""

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="recipients"
    )

    full_name = models.CharField(max_length=100)

    account_number = models.CharField(max_length=60)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.account_number})"

class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"
        FAILED = "FAILED", "Failed"
        CANCELLED = "CANCELLED", "Cancelled"
class Transfer(models.Model):
    """Records a customer's money transfer."""

    

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="transfers"
    )

    recipient = models.ForeignKey(
        Recipient,
        on_delete=models.PROTECT,
        related_name="transfers"
    )

    amount = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    fee = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    total = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(amount__gte=10,amount__lte=1000),name="transfer_amount_range"),
            models.CheckConstraint(condition=models.Q(fee__gte=2),
                                   name="minimum_transfer_fee"),
            models.CheckConstraint(condition=models.Q(total=models.F("amount") + models.F("fee")),
                                   name="transfer_total_correct"),
            models.CheckConstraint(condition=models.Q(status__in=["PENDING", "PAID",   "FAILED",  "CANCELLED" ]),
                                   name="transfer_valid_status"), ]
    def __str__(self):
        return f"Transfer #{self.id} - {self.status}"
