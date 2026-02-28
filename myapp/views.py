
from django.shortcuts import render
from.models import Menu
from.models import Booking
from .forms import BookForm
# Create your views here.
def menu(request):
    menu_data=Menu.objects.all()
    main_data={'menu':menu_data}
    return render(request,'menu.html',main_data)
def about(request):
    return render(request,'base.html')
def book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            form = BookForm()

            
    else:
        form = BookForm()

    context = {'form': form}
    
    return render(request, 'book.html', context)
def home(request):
    return render(request,'index.html')
def display_menu_item(request,pk):
    if(pk):
        menu_item=Menu.objects.get(pk=pk)
    else:
        menu_item=""
    return render(request,'menui.html',{'menu_item':menu_item})