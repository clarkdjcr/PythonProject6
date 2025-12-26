from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .forms import ParticipantForm
from .models import Participant


def participant_registration(request):
    """View to handle participant registration form."""
    if request.method == 'POST':
        form = ParticipantForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for registering! Your information has been saved.')
            return redirect('participant_registration')
    else:
        form = ParticipantForm()

    return render(request, 'fido/registration.html', {'form': form})


def success(request):
    """View to display success message after registration."""
    return render(request, 'fido/success.html')


@login_required
def participant_list(request):
    """View to display list of all participants (admin only)."""
    participants = Participant.objects.all()

    # Filter by contribution status if requested
    filter_contrib = request.GET.get('can_contribute')
    if filter_contrib == 'true':
        participants = participants.filter(can_contribute=True)
    elif filter_contrib == 'false':
        participants = participants.filter(can_contribute=False)

    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        participants = participants.filter(
            name__icontains=search_query
        ) | participants.filter(
            business_name__icontains=search_query
        ) | participants.filter(
            email__icontains=search_query
        )

    # Pagination
    paginator = Paginator(participants, 25)  # Show 25 participants per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'total_count': Participant.objects.count(),
        'contributors_count': Participant.objects.filter(can_contribute=True).count(),
        'search_query': search_query,
    }

    return render(request, 'fido/participant_list.html', context)
