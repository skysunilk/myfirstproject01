from django.shortcuts import render,redirect
from django.core.files.storage import FileSystemStorage
from django.conf.urls.static import static 
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Room, Booking

def rooms(request):
    rooms = Room.objects.all()
    return render(request, 'rooms.html', {'rooms': rooms})


def book_room(request, id):
    room = get_object_or_404(Room, id=id)

    if request.method == 'POST':
        name = request.POST['name']
        phone = request.POST['phone']
        check_in = request.POST['check_in']
        check_out = request.POST['check_out']

        Booking.objects.create(
            room=room,
            name=name,
            phone=phone,
            check_in=check_in,
            check_out=check_out
        )

        return redirect('rooms')

    return render(request, 'book_room.html', {'room': room})

# Create your views here.
def homepageview(request):
    return render(request,'home.html')
def aboutpageview(request):
     return render(request,'about.html')
def contactpageview(request):
     return render(request,'contact.html')
def formpageview(request):
     return render(request,'form.html')
def formpageprocess(request):
     a = int(request.POST["txt"])
     b = int(request.POST["txt2"])
     c = a + b
     return render(request,"ans.html",{'mya' :a, 'mya' :b, 'sum' :c})
def formpageprocess(request): #Get Textbox Value 
    a = request.POST["txt1"] #Get File Value
    myfile = request.FILES['file123'] 
    fs = FileSystemStorage() 
    myfileupload= fs.save(myfile.name, myfile) 
    uploaded_file_url = fs.url(myfileupload)
    print("URL: " + uploaded_file_url) 
    return redirect(formpageview)

from django.shortcuts import render, get_object_or_404, redirect
from .models import Room, Testimonial
from .forms import BookingForm
from django.urls import reverse
from django.contrib import messages

def home(request):
    rooms = Room.objects.all()[:3]
    reviews = Testimonial.objects.order_by('-created_at')[:5]
    return render(request, 'home.html', {'rooms': rooms, 'reviews': reviews})

def rooms_list(request):
    rooms = Room.objects.all()
    return render(request, 'rooms.html', {'rooms': rooms})

def room_detail(request, slug):
    room = get_object_or_404(Room, slug=slug)
    form = BookingForm(initial={'room': room})
    return render(request, 'room_detail.html', {'room': room, 'form': form})

def book_room(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Booking received! We'll contact you soon.")
            return redirect(reverse('home'))
    return redirect(reverse('rooms'))

def gallery(request):
    return render(request, 'gallery.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
