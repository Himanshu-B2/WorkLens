from django.db import models

class Work(models.Model):
    STATUS_CHOICES = [
        ('IN_PROGRESS', 'In Progress'),
        ('VERIFICATION_PENDING', 'Verification Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]
    
    TYPE_CHOICES = [
        ('Infrastructure', 'Infrastructure'),
        ('Civil', 'Civil'),
        ('Building', 'Building'),
        ('Irrigation', 'Irrigation'),
    ]

    title = models.CharField(max_length=255)
    type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='Infrastructure')
    department = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    budget = models.CharField(max_length=100)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='IN_PROGRESS')
    progress = models.IntegerField(default=10)
    order_number = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    
    # AI Stats
    ai_confidence = models.FloatField(default=95.5)
    ai_status = models.CharField(max_length=50, default='Likely Real')
    ai_reason = models.TextField(blank=True, null=True)
    
    # Image URLs (Using Unsplash placeholders for demo)
    before_image = models.URLField(default='https://images.unsplash.com/photo-1541625602330-2277a4c4b282?q=80&w=1000&auto=format&fit=crop')
    current_image = models.URLField(default='https://images.unsplash.com/photo-1504307651254-35680f356dfd?q=80&w=1000&auto=format&fit=crop')
    after_image = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.order_number} - {self.title}"
