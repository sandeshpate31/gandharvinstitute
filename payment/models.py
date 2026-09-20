from django.db import models
# models.py
# from django.db import models

# class Payment(models.Model):
#     guardian_name = models.CharField(max_length=100)
#     guardian_email = models.EmailField()
#     student_name = models.CharField(max_length=100)
#     course_name = models.CharField(max_length=100)
#     total_fees = models.DecimalField(max_digits=10, decimal_places=2)
#     pending_fees = models.DecimalField(max_digits=10, decimal_places=2, default=0)
#     status = models.CharField(max_length=20, choices=[('Incomplete', 'Incomplete'), ('Complete', 'Complete')], default='Incomplete')
#     razorpay_payment_id = models.CharField(max_length=100, blank=True, null=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.student_name} - {self.course_name}"

from django.db import models

class Payment(models.Model):
    INCOMPLETE = 'Incomplete'
    COMPLETE = 'Complete'
    STATUS_CHOICES = [
        (INCOMPLETE, 'Incomplete'),
        (COMPLETE, 'Complete'),
    ]

    guardian_name = models.CharField(max_length=100)
    guardian_email = models.EmailField()
    student_name = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)
    total_fees = models.DecimalField(max_digits=10, decimal_places=2)
    pending_fees = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=INCOMPLETE)
    razorpay_payment_id = models.CharField(max_length=100, blank=True, null=True)
    razorpay_order_id = models.CharField(max_length=100, blank=True, null=True)
    receipt_url = models.URLField(max_length=500, blank=True, null=True)  # For storing the receipt URL if required
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student_name} - {self.course_name}"

    def is_fully_paid(self):
        """Check if the payment is fully completed."""
        return self.status == self.COMPLETE and self.pending_fees == 0


# Create your models here.
