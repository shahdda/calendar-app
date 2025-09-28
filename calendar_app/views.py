from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from datetime import datetime, timedelta
from .models import Event
from .forms import EventForm


def calendar_home(request):
    """الصفحة الرئيسية للتقويم"""
    today = timezone.now()
    
    # الأحداث القادمة (الأسبوع القادم)
    upcoming_events = Event.objects.filter(
        start_datetime__gte=today,
        start_datetime__lte=today + timedelta(days=7)
    ).order_by('start_datetime')[:5]
    
    # أحداث اليوم
    today_events = Event.objects.filter(
        start_datetime__date=today.date()
    ).order_by('start_datetime')
    
    # إحصائيات
    total_events = Event.objects.count()
    upcoming_count = Event.objects.filter(start_datetime__gte=today).count()
    
    context = {
        'upcoming_events': upcoming_events,
        'today_events': today_events,
        'total_events': total_events,
        'upcoming_count': upcoming_count,
        'current_time': today,
    }
    
    return render(request, 'calendar_app/home.html', context)


def event_list(request):
    """عرض جميع الأحداث"""
    events = Event.objects.all().order_by('-start_datetime')
    
    # فلترة بناء على البحث
    search_query = request.GET.get('search')
    if search_query:
        events = events.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(location__icontains=search_query)
        )
    
    # فلترة بناء على التاريخ
    date_filter = request.GET.get('date')
    if date_filter:
        try:
            filter_date = datetime.strptime(date_filter, '%Y-%m-%d').date()
            events = events.filter(start_datetime__date=filter_date)
        except ValueError:
            pass
    
    # فلترة بناء على الأولوية
    priority_filter = request.GET.get('priority')
    if priority_filter:
        events = events.filter(priority=priority_filter)
    
    context = {
        'events': events,
        'search_query': search_query,
        'date_filter': date_filter,
        'priority_filter': priority_filter,
    }
    
    return render(request, 'calendar_app/event_list.html', context)


def add_event(request):
    """إضافة حدث جديد"""
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save()
            messages.success(request, f'تم إضافة الحدث "{event.title}" بنجاح!')
            return redirect('calendar_home')
    else:
        form = EventForm()
    
    return render(request, 'calendar_app/add_event.html', {'form': form})


def event_detail(request, event_id):
    """تفاصيل الحدث"""
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'calendar_app/event_detail.html', {'event': event})


def edit_event(request, event_id):
    """تعديل الحدث"""
    event = get_object_or_404(Event, id=event_id)
    
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, f'تم تحديث الحدث "{event.title}" بنجاح!')
            return redirect('event_detail', event_id=event.id)
    else:
        form = EventForm(instance=event)
    
    return render(request, 'calendar_app/edit_event.html', {'form': form, 'event': event})


def delete_event(request, event_id):
    """حذف الحدث"""
    event = get_object_or_404(Event, id=event_id)
    
    if request.method == 'POST':
        event_title = event.title
        event.delete()
        messages.success(request, f'تم حذف الحدث "{event_title}" بنجاح!')
        return redirect('calendar_home')
    
    return render(request, 'calendar_app/delete_event.html', {'event': event})


def upcoming_events(request):
    """عرض الأحداث القادمة فقط"""
    today = timezone.now()
    events = Event.objects.filter(start_datetime__gte=today).order_by('start_datetime')
    
    return render(request, 'calendar_app/upcoming_events.html', {'events': events})
