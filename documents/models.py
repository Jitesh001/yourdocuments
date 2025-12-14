import os

from django.db import models

from core.mixins import AbstractTrack
from core.models import User


class Document(AbstractTrack):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="documents")
    file = models.FileField(upload_to="documents/", max_length=255)
    category = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} - {self.category}"

    def get_filename(self):
        """Return just the filename without the path"""
        return os.path.basename(self.file.name) if self.file else ""
