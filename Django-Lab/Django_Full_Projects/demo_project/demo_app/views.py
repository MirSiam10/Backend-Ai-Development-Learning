from django.shortcuts import render  # type: ignore[import-untyped]
from django.http import HttpResponse  # type: ignore[import-untyped]
# Create your views here.
def index(request):
    my_dict = {'insert_me':'Hello, I am view.py'}
    return render(request, "demo_app/index.html", context=my_dict)

def help(request):
    help_dict = {'help_insert': 'This my Dict'}
    return render(request, "demo_app/help.html", context=help_dict)