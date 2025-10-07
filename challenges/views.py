from django.shortcuts import render
from django.http import Http404,HttpResponseNotFound,HttpResponseRedirect
from django.urls import reverse

# Create your views here.

monthly_challenges={
    "january":"EAT NO MEAT FOR THE ENTIRE MONTH!",
    "february":"WALK FOR ATLEAST 20 MINUTES EVERYDAY!",
    "march":"LEARN DJANGO ATLEAST 20 MINUTES EVERYDAY !",
    "april":"EAT NO MEAT FOR THE ENTIRE MONTH!",
    "may":"WALK FOR ATLEAST 20 MINUTES EVERYDAY!",
    "june":"LEARN DJANGO ATLEAST 20 MINUTES EVERYDAY !",
    "july":"EAT NO MEAT FOR THE ENTIRE MONTH!",
    "august":"WALK FOR ATLEAST 20 MINUTES EVERYDAY!",
    "september":"LEARN DJANGO ATLEAST 20 MINUTES EVERYDAY !",
    "october":"EAT NO MEAT FOR THE ENTIRE MONTH!",
    "november":"WALK FOR ATLEAST 20 MINUTES EVERYDAY!",
    "december":"LEARN DJANGO ATLEAST 20 MINUTES EVERYDAY !",
}

def index (request):
   
    months = list(monthly_challenges.keys())
    
    return render (request, "challenges/index.html",{
        "months":months
    })
    
    


def monthly_challenge_by_number(request, month):
    months = list(monthly_challenges.keys())
    
    if month > len(months):
        return HttpResponseNotFound("INVALID MONTH")
    
    redirect_month = months[month - 1]
    redirect_path = reverse("month-challenge", args=[redirect_month])
    return HttpResponseRedirect(redirect_path)    
    

def monthly_challenge(request, month):
    challenge_text = monthly_challenges.get(month.lower())
    if challenge_text is not None :
       return render(request, "challenges/challenge.html",{
            "text":challenge_text,
            "month_name": month
            })
    else:
        raise Http404()
 