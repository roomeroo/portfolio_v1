from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

def index(request):
  return render(request, "index.html")

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']
            
            full_message = f"""
New contact message from your portfolio:

Name: {name}
Email: {email}
Subject: {subject}

Message:
{message}
            """
            
            try:
                send_mail(
                    subject=f'[Portfolio] {subject}',
                    message=full_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_EMAIL],
                    fail_silently=False,
                )
                messages.success(request, 'Message sent successfully! I will respond soon.')
                return redirect('contact')
            except Exception as e:
                messages.error(request, 'Error sending message. Please try again.')
    else:
        form = ContactForm()
    
    return render(request, "contact.html", {'form': form})

def about_me(request):
    return render(request, "about.html")

def projects(request):
    return render(request, "projects.html")
