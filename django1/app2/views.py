from django.shortcuts import render
from app2.forms import inputform

def home(request):
    f1=open("meghavega_request.csv","a")
    if request.method=="POST":
        form1=inputform(request.POST)
        if form1.is_valid():
            data1=form1.cleaned_data
            usn1=data1.get("input1")
            date1=str(data1.get("input2"))
            result=usn1 + ","+date1
            f1.write(result)
            f1.write("\n")
            return render(request, "app2/index.html",{"param1":"Success"})
    else:
        form1=inputform()
    return render(request, "app2/index.html",{"form":form1})

# Create your views here.
