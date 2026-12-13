from django.shortcuts import render,redirect
from django import forms
from django.contrib import messages

class ContactForm(forms.Form):
    fname = forms.CharField(max_length=50, label="First Name *")
    lname = forms.CharField(max_length=50, label="Last Name *") 
    email = forms.EmailField(label="Your Email *")
    message = forms.CharField(widget=forms.Textarea, max_length=100,label="Message *" )


# Create your views here.
def home(request):
    return render(request, 'Core/home.html')

def about(request):
    return render(request, 'Core/about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST) 

        if form.is_valid(): #check if the form is valid and store all the inputs of the user
            fname = form.cleaned_data['fname']
            lname = form.cleaned_data['lname']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            messages.success(request,'Your message has been sent successfully!') #display a message when the user submit the form

            return redirect("Core:contact")
    else:
        form = ContactForm()
    
    return render(request, 'Core/contact.html', {'form': form})
