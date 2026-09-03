from django.http import HttpResponse
from django.shortcuts import render

# from sos.ors.service.Service_user import UserService
from .service.Service_user import UserService

# # Create your views here.
def test_ors(request):
    return HttpResponse('<h1>test ors app</h1>')

def display_ors(request):
    return HttpResponse('<h1>abcdef</h1>')

def welcome(request):
    return render(request, 'welcome.html')

# def user_signup(request):
#     print(request.POST.get('firstName'))
#     print(request.POST.get('lastName'))
#     print(request.POST.get('loginId'))
#     print(request.POST.get('password'))
#     print(request.POST.get('dob'))
#     print(request.POST.get('address'))
#     return render(request, 'registration.html')
def user_signup(request):
    if request.method == "POST":
        form = {}
        form['first_name'] = request.POST.get('firstName')
        form['last_name'] = request.POST.get('lastName')
        form['login_id'] = request.POST.get('loginId')
        form['password'] = request.POST.get('password')
        form['dob'] = request.POST.get('dob')
        form['address'] = request.POST.get('address')

        service = UserService()
        service.add(form)

    return render(request, 'registration.html')

def user_signin(request):
    print(request.POST.get('loginId'))
    print(request.POST.get('password'))
    return render(request, 'login.html')
