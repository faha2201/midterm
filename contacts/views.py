from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Contact
from .forms import ContactForm

def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'contacts/contact_list.html', {'contacts': contacts})

class ContactDetailView(View):
    def get(self, request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        return render(request, 'contacts/contact_detail.html', {'contact': contact})

def contact_create(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contacts/contact_form.html', {'form': form})
