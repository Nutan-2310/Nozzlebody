from django.shortcuts import render, redirect
from .forms import NozzleRejectionForm
from datetime import datetime  # 👈 import datetime

def rejection_form(request):
    if request.method == 'POST':
        form = NozzleRejectionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = NozzleRejectionForm()
    
    # 👇 include 'now' in context
    context = {
        'form': form,
        'now': datetime.now(),  # current date & time
    }
    return render(request, 'rejection_form.html', context)

def success(request):
    # also include 'now' if success.html uses it
    return render(request, 'success.html', {'now': datetime.now()})
