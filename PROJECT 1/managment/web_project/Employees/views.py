from django.shortcuts import redirect, render

from .models import*
# Create your views here.
def index(request):  
    allstd=managment.objects.all()  
    return render(request,"index.html",{'Employees':allstd})
def newStd(request):  
    return render(request,"register.html") 
def createStd(request):  
    allstd = managment.objects.all()
    if request.method=="POST":  
        name=request.POST["txtName"] 
        Department=request.POST["txtdepartment"] 
        Salary=request.POST["txtsalary"]  
        std = managment(Name=name, Department=Department, Salary=Salary) 
        std.save()  
        allstd=managment.objects.all()  
    return render(request,"index.html",{'Employees':allstd})
def deleteStd(request, sid):
    std = managment.objects.get(id=sid)
    std.delete()
    return redirect('/')
def edit(request, sid):
    std = managment.objects.get(id=sid)
    context = {'students': std}
    return render(request, 'edit.html',context)
def updateStd(request, sid):  
    students = managment.objects.get(id=sid) 
    students.Name = request.POST['txtname'] 
    students.Department = request.POST['txtdepartment'] 
    students.Salary = request.POST['txtsalary']  
    students.save() 
    return redirect('/')
def searchID(request): 
    if request.method=='POST': 
        if request.POST.get('txtID')!='': 
            id=request.POST['txtID'] 
            allstd=managment.objects.filter(id=id) 
           # allstd=managment.objects.all().order_by('Name’) 
           # allstd=managment.objects.raw("select id,Name,Course,mark from test 
           # app_Employees. where. id=%s and depatment=%s",[id,'python']) 
        return render(request,"index.html",{'Student':allstd}) 
    else: 
        allstd=managment.objects.all() 
    return render(request,"index.html",{'mangment':allstd})