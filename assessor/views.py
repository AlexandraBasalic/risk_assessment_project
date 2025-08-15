from django.shortcuts import render, redirect
from .models import RiskAssessment
from .forms import RiskCategoryForm, RiskAssessmentForm

def add_risk(requets):
    if requets.method == "POST":
        form = RiskAssessmentForm(requets.POST)
        if form.is_valid():
            form.save()
            return redirect('risk-list')
        else:
            form = RiskAssessmentForm()

        return render(request, assessor/risk_form.html, {'form': form, 'title': 'Add Risk')}

def add_category(request):
    if request.method == "POST":
        form = RiskCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add-risk')
        else:
            form = RiskCategoryForm()
        return render(request, assessor/risk_form.html, {'form': form, 'title': 'Add Category'})



# Create your views here.
