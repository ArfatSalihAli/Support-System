from django.db import models
from django.conf import settings

class Ticket(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    DEPARTMENT_CHOICES = [

        ('HR', "Human Resources"),
        ('sales', 'Sales '),
        ('OPS', 'Operations '),
        ('IT', 'Technical Support')

    ]

    title       =       models.CharField(max_length=200, verbose_name='Ticket Title')
    description =       models.TextField(verbose_name='Issue Description')
    status      =       models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name='Status')
    priority    =       models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium', verbose_name='Priority')
     
    created_by  =       models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tickets_created', verbose_name='Created by')
    assigned_to =       models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_assigned', verbose_name='assigned_to')
    
    created_at  =       models.DateTimeField(auto_now_add=True, verbose_name='Date_establishment')
    updated_at  =       models.DateTimeField(auto_now=True, verbose_name='تاريخ التحديث')

    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES, null=True, blank=True)

    
    def __str__(self):
        return f"{self.title} - {self.department}"
