from django.shortcuts import render
from django.http import JsonResponse

def product_service(request):
    return JsonResponse({"service": "Product Service", "status": "running"})
# Create your views here.
