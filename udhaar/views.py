from django.shortcuts import render, redirect, get_object_or_404
from .forms import UdhaarForm
from .models import Udhaar
from datetime import date
import re
from .models import Udhaar
from django.db.models import Sum, Count


def add_udhaar(request):
    if request.method == 'POST':
        form = UdhaarForm(request.POST) #Browser se aaya raw data Form ke andar daala
        if form.is_valid():
            udhaar = form.save(commit=False) #djnago auto save kr deta isliye ye line likhi kyuki abhi data add krna baki h 
            udhaar.user_id = 1   # temporary user
            udhaar.save()
            return redirect('udhaar_list')
    else:
        form = UdhaarForm()
    return render(request, 'add_udhaar.html', {'form': form})

def udhaar_list(request):
    # Sab udhaar direct lao — koi grouping nahi
    udhaars = Udhaar.objects.filter(user_id=1)

    return render(request, 'udhaar_list.html', {
        'udhaars': udhaars
    })


    


def clear_udhaar(request, id):
    udhaar = get_object_or_404(Udhaar, id=id, user_id=1)
    udhaar.status = 'cleared'
    udhaar.save()
    return redirect('udhaar_list')

def edit_udhaar(request, id):
    udhaar = get_object_or_404(Udhaar, id=id, user_id=1)

    if request=='POST':
        
        form = UdhaarForm(request.POST, instance=udhaar)
        form.save()
        return redirect('udhaar_list')
    
    else:
         form = UdhaarForm(instance=udhaar)

    return render(request,'edit_udhaar.html', {'form': form} )

def delete_udhaar(request, id):
     udhaar = get_object_or_404(Udhaar, id=id, user_id=1)#udhaar table me jana
     if request.method == 'POST':
          udhaar.delete()
          return redirect('udhaar_list')
    
          
    


  