from django.shortcuts import render, redirect


from.models import Student

# Create your views here.
def student_home(request):

    search = request.GET.get('search')

    if search:
        student_data = Student.objects.filter(name__icontains=search)
    else:
        student_data = Student.objects.all()

    context = {
        "student_data": student_data
    }

    return render(request, "student/student_home.html", context)
#data is discnary 



def add_student(request):
   #yha hoga data base me student save
 if request.method =="POST":
   student_name = request.POST.get("name")
   student_email = request.POST.get("email")
   student_phone_number = request.POST.get("phone_number")
   student_photo = request.FILES.get("photo")
   
  


   Student.objects.create(
     name=student_name,
     email=student_email,
     phone_number=student_phone_number,
     photo =student_photo
     
   )
  
   return redirect("student_home")


   return render(request, "student/add-student.html")
 else: 
   return render(request, "student/add-student.html")
 
def delete_student(request, id):


  my_student= delete_student

  my_student = Student.objects.get(id = id)
  my_student.delete()
  return redirect('student_home')

def edit_student(request, id):
  student = Student.objects.get(id=id)
  if request.method =="POST":
     student.name = request.POST.get("name")
     student.email = request.POST.get("email")
     student.phone_number = request.POST.get("phone_number")
     student.address = request.POST.get("address")
     student_photo = request.FILES.get("photo")
     if student_photo:student.photo = student_photo
     
     student.save()
     return redirect("student_home")
  
  context = {
  "student":student
}
  return render(request,"student/edit_student.html",context)


  