from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Member

def Members(request):
    template=loader.get_template('index.html')
    return HttpResponse(template.render())
def show_members(request):
    template=loader.get_template('index2.html')
    mymembers = Member.objects.all().values()
    context ={
        'mymembers':mymembers
    }
    return HttpResponse(template.render(context,request))
    


