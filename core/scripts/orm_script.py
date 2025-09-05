from core.models import Restaurant, Rating, Sale, Staff
from django.contrib.auth.models import User
from django.utils import timezone
from django.db import connection
from pprint import pprint


def run():
    restaurant = Restaurant.objects.get(pk=27)
    print(restaurant.staff.all())