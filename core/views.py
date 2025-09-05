from django.shortcuts import render
from .models import Restaurant, Rating, Sale
from django.db.models import Prefetch, Sum
from django.utils import timezone
from datetime import timedelta

# Create your views here.
def index(request):
    # get all 5-star ratings, and fetch all the sales for the restaurant with 5-star ratings.
    month_ago = timezone.now() - timedelta(days=30)
    monthly_sales = Prefetch('sales', queryset=Sale.objects.filter(sale_date__gte=month_ago))
    restaurants = Restaurant.objects.filter(ratings__rating=5).prefetch_related('ratings',monthly_sales)
    restaurants = restaurants.annotate(total=Sum('sales__income'))
    return render(request, 'index.html', {'restaurants': restaurants})