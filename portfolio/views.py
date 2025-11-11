from django.shortcuts import render
from .models import Profile, VideoProject, ImageProject, DocumentProject, Contact

def home(request):
    profile = Profile.objects.first()
    videos = VideoProject.objects.all()
    images = ImageProject.objects.all()
    documents = DocumentProject.objects.all()
    contact = Contact.objects.first()

    context = {
        'profile': profile,
        'videos': videos,
        'images': images,
        'documents': documents,
        'contact': contact
    }
    return render(request, 'portfolio/index.html', context)
