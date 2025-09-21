from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import TicketForm
from tickets.models import Ticket

@login_required
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            return redirect('ticket_success')
    else:
        form = TicketForm()
    
    return render(request, 'tickets/create_ticket.html', {'form': form})

def ticket_success(request):
    return render(request, 'tickets/success.html')

@login_required
def dashboard(request):
    # الإحصائيات حسب حالة التذكرة
    tickets_created = Ticket.objects.filter(created_by=request.user).count()
    tickets_in_progress = Ticket.objects.filter(created_by=request.user, status='in_progress').count()
    tickets_resolved = Ticket.objects.filter(created_by=request.user, status='resolved').count()
    tickets_closed = Ticket.objects.filter(created_by=request.user, status='closed').count()

    recent_tickets = Ticket.objects.filter(created_by=request.user).order_by('-created_at')[:5]

    context = {
        'tickets_created': tickets_created,
        'tickets_in_progress': tickets_in_progress,
        'tickets_resolved': tickets_resolved,
        'tickets_closed': tickets_closed,
        'recent_tickets': recent_tickets,
    }
    return render(request, 'accounts/dashboard.html', context)
