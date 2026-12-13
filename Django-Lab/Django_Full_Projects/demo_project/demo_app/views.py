from django.shortcuts import render  # type: ignore[import-untyped]
from django.http import HttpResponse  # type: ignore[import-untyped]
# Create your views here.
def index(request):
    my_dict = {'insert_me':'Hello, I am view.py'}
    return render(request, "index.html", context=my_dict)