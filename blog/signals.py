from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, created, **kwargs):
    if created:
        # Create profile if user is newly created
        Profile.objects.create(user=instance)
    else:
        # Make sure profile exists before saving
        profile, _ = Profile.objects.get_or_create(user=instance)
        profile.save()
