from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import WasteListing
from .forms import WasteListingForm

@login_required
def dashboard(request):
    listings = WasteListing.objects.filter(producer=request.user)
    return render(request, 'waste/dashboard.html', {'listings': listings})


@login_required
def create_listing(request):
    if request.method == 'POST':
        form = WasteListingForm(request.POST)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.producer = request.user
            listing.save()
            return redirect('dashboard')
    else:
        form = WasteListingForm()

    return render(request, 'waste/create_listing.html', {'form': form})


@login_required
def edit_listing(request, listing_id):
    listing = get_object_or_404(WasteListing, id=listing_id, producer=request.user)
    if request.method == 'POST':
        form = WasteListingForm(request.POST, instance=listing)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = WasteListingForm(instance=listing)

    return render(request, 'waste/edit_listing.html', {'form': form})


@login_required
def delete_listing(request, listing_id):
    listing = get_object_or_404(WasteListing, id=listing_id, producer=request.user)
    if request.method == 'POST':
        listing.delete()
        return redirect('dashboard')

    return render(request, 'waste/delete_confirm.html', {"listing": listing})

@login_required
def waste_explorer(request):
    return render(request, 'waste/explorer.html')

@login_required
def my_listings(request):
    listings = WasteListing.objects.filter(producer=request.user)
    return render(request, 'waste/my_listings.html', {'listings': listings})
