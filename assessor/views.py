from django.shortcuts import render , redirect
from .forms import RiskCategoryForm
from .forms import RiskForm
from .models import RiskAssessment
from django.urls import reverse

def risk_list(request):
    risks = Risk.objects.all()  # Assuming you have a Risk model
    return render(request, 'assessor/risk_list.html', {'risks': risks})

def add_risk(request):
    if request.method == 'POST':
        form = RiskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('risk-list')
    else:
        form = RiskForm()
    return render(request, 'assessor/add_risk.html', {'form': form})

def add_category ( request ) :
    if request.method == 'POST' :
        form = RiskCategoryForm ( request.POST )
        if form.is_valid ( ) :
            form.save ( )
            return redirect ( 'add-risk' )
    else :
        form = RiskCategoryForm ( )  # This ensures form is always defined

    # This return statement is outside the if/else blocks
    return render ( request , 'assessor/add_risk.html' , {
        'form' : form ,
        'title' : 'Add New Category'
    } )

def my_view(request):
    back_url = reverse('risk-list')  # This is fine

