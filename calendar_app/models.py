from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Event(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'منخفض'),
        ('medium', 'متوسط'),
        ('high', 'عالي'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='عنوان الحدث')
    description = models.TextField(blank=True, verbose_name='الوصف')
    start_datetime = models.DateTimeField(verbose_name='تاريخ ووقت البداية')
    end_datetime = models.DateTimeField(verbose_name='تاريخ ووقت النهاية')
    location = models.CharField(max_length=200, blank=True, verbose_name='المكان')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium', verbose_name='الأولوية')
    is_all_day = models.BooleanField(default=False, verbose_name='طوال اليوم')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'حدث'
        verbose_name_plural = 'الأحداث'
        ordering = ['start_datetime']
    
    def __str__(self):
        return self.title
    
    @property
    def is_upcoming(self):
        """تحقق من كون الحدث قادم"""
        return self.start_datetime > timezone.now()
    
    @property
    def is_today(self):
        """تحقق من كون الحدث اليوم"""
        today = timezone.now().date()
        return self.start_datetime.date() == today
    
    @property
    def duration(self):
        """حساب مدة الحدث"""
        return self.end_datetime - self.start_datetime
