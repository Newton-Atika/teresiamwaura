from django.db import models
from cloudinary.models import CloudinaryField

class Profile(models.Model):
    name = models.CharField(max_length=100)
    about = models.TextField()
    profile_picture = CloudinaryField('image')

    def __str__(self):
        return self.name


class VideoProject(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    video = CloudinaryField('video')

    def __str__(self):
        return self.title


class ImageProject(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = CloudinaryField('image')

    def __str__(self):
        return self.title


class DocumentProject(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    document = CloudinaryField('file')

    def __str__(self):
        return self.title


class Contact(models.Model):
    phone = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.email
