# admin.py
from django.contrib import admin

from payment.models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'guardian_name',
        'guardian_email',
        'student_name',
        'course_name',
        'total_fees',
        'pending_fees',
        'status',
        'created_at',
        'updated_at',
    )
    list_filter = ('status', 'course_name', 'created_at')
    search_fields = ('guardian_name', 'guardian_email', 'student_name', 'course_name')
    readonly_fields = ('razorpay_payment_id', 'razorpay_order_id', 'created_at', 'updated_at')

    fieldsets = (
        ('Guardian Information', {
            'fields': ('guardian_name', 'guardian_email'),
        }),
        ('Student and Course Information', {
            'fields': ('student_name', 'course_name'),
        }),
        ('Payment Details', {
            'fields': ('total_fees', 'pending_fees', 'status', 'razorpay_payment_id', 'razorpay_order_id', 'receipt_url'),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
        }),
    )

