from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def greet(request):
    st='<h1>Welcome to our first application</h1>'
    return HttpResponse(st)

import datetime
def tim(request):
    tt=datetime.datetime.now()
    msg='Current server date and time is: '+str(tt)
    hr=tt.strftime('%H')
    print(hr)
    return HttpResponse(msg)

def Greet_time(request):
    t=datetime.datetime.now()
    tm=t.strftime('%H-%M-%S')
    st='<h1>Good'
    hr=int(t.strftime('%H'))
    if hr<12:
        st+='Morning'
    elif hr<16:
        st+='Afternoon'
    elif hr<20:
        st+='Evening'
    else:
        st+='Night'
    st+='</h1><br><hr>Current server Time is '+str(tm)
    return HttpResponse(st)