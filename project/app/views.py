from django.shortcuts import render
from django.http import HttpResponse
from .models import Student

# from .models import Student as s 
# from .models import *

# Create your views here.
# data create----->

def home(req):
    data = Student.objects.create(name="Mahak",email="Mahak@gmail.com",city="indore")
    return HttpResponse(data)

# Data Read from database

# def home(req):
#     data = Student.objects.all() 
#     return HttpResponse(data)   

# def home(req):
#     data = Student.objects.filter(name="mahak") 
#     return HttpResponse(data) 

# def home(req):
#     data = Student.objects.all()
#     return render(req,'home.html',{'x':data}) 

# def home(req):
#     data = Student.objects.all()
#     return render(req,'home1.html',{'x':data})

# def home(req):
    # x =Student.objects.all()[0:5]
    # return render(req,'home.html',{'x':x})

    # x =Student.objects.all()[::-1][0]
    # return render(req,'home.html',{'x':x})

    # x =Student.objects.all()[0::2]
    # return render(req,'home.html',{'x':x})
    


#  queries that return single object
# ---DATABASE Se DATA nikalne ki query hai

# get nd filter me difference --> get empty return nhi krta aur filter empty return krta h get error deta h
# ky first aur earlist same query h 
# ---> nhi dono alg query h

# def index(req):
#     x = Student.objects.get(name ="komal")
#     print(x)
#     return HttpResponse(x)
    

# def index(req):
#        x = Student.objects.first()
#        print(x)
#        return HttpResponse(x)

# def index(req):
#        x = Student.objects.last()
#        print(x)
#        return HttpResponse(x)  
   
# def index(req):
#        x = Student.objects.latest('id')
#        print(x)
#        return HttpResponse(x) 
   
# def index(req):
#        x = Student.objects.latest('name')
#        print(x)
#        return HttpResponse(x)  

# def index(req):
#        x = Student.objects.earliest('id')
#        print(x)
#        return HttpResponse(x)  

# def index(req):
#        x = Student.objects.earliest('name')
#        print(x)
#        return HttpResponse(x) 




#  ------------------------------------------------------------------------------------------------
# -->>>Insert data in database


def home(req):
    data = Student.objects.create(name='komal',city='Rewa',email='komal@gmail.com')
    return HttpResponse(data)


# def home(req):
#     data = Student.objects.filter(name='Mahak').update(name='kanak')
#     return HttpResponse(data)

# def home(req):
#     data = Student.objects.filter(city='indore').delete(city='Pune')
#     return HttpResponse(data)

# def home(req):
    # data = Student.objects.filter(name='kanak').delete()
    # return HttpResponse(data)
    
# def home(req):
#     create= Student.objects.get_or_create(name='komal',city='bhopal')
#     print(create)
#     return HttpResponse(create)

# def home(req):
#     data,create= Student.objects.update_or_create( id =9,default = { 'name':'RAM','city':'bhopal'})
#     print(create)
#     return HttpResponse(data)

# def home(req):
#     data = Student.objects.bulk_create(
#         [Student(name='Ayush',email='Ayush@gmail.com',city='Mumbai'),
#          Student(name='Ayushiii',email='Ayushiii@gmail.com',city='Indore'),
#          Student(name='Pawwani',email='Pawani@gmail.com',city='bhoopaaal')]

#     )
#     return HttpResponse(data)