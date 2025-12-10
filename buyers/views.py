from django.shortcuts import render, get_object_or_404
from waste.models import WasteListing
from django.db.models import Q

def explore_waste(request):
    listings = WasteListing.objects.all().order_by('-created_at')

    # Filters
    waste_type = request.GET.get('type')
    location = request.GET.get('location')
    min_qty = request.GET.get('min')
    max_qty = request.GET.get('max')
    search = request.GET.get('search')

    if waste_type and waste_type != "":
        listings = listings.filter(waste_type=waste_type)

    if location and location != "":
        listings = listings.filter(location__icontains=location)

    if min_qty:
        listings = listings.filter(quantity__gte=min_qty)

    if max_qty:
        listings = listings.filter(quantity__lte=max_qty)

    if search:
        listings = listings.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    context = {
        'listings': listings,
    }
    return render(request, 'buyers/explore.html', context)


def waste_detail(request, id):
    listing = get_object_or_404(WasteListing, id=id)
    return render(request, 'buyers/waste_detail.html', {'listing': listing})
