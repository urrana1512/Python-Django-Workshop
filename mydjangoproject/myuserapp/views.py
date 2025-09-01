from django.shortcuts import render
from django.http import HttpResponse

def navbar(reqest):
    return render(reqest, 'navbar.html')
def homepage(request):
    return render(request, 'home.html')

def aboutpage(request):
    return render(request, 'about.html')


def contactpage(request):
    return render(request, 'contact.html')


def servicespage(request):
    return render(request, 'services.html')


def loginpage(request):
    return render(request, "login.html")


def signuppage(request):
    return render(request, "signup.html")

def calculator(request):
    a = request.POST['txt1']
    b = request.POST['txt2']
    c = int(a) + int(b)
    ans = "sum is" + str(c)
    return HttpResponse(ans)