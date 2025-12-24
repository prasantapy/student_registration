from django.shortcuts import render
from app1.models import Student_registration

def student_data(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        mobile=request.POST.get('mobile')
        gender=request.POST.get('gender')
        course=request.POST.get('course')
        address=request.POST.get('address')
        Student_registration.objects.create(
            Name=name,
            Email=email,
            Mobile=mobile,
            Gender=gender,
            Course=course,
            Address=address
        )
    all_stu=Student_registration.objects.all()
    return render(request,'app1/form23.html',{'new_stu':all_stu})