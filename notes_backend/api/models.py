from django.db import models


class TimeStampedModel(models.Model):
    """Abstract model that adds created_at and updated_at timestamps."""
    created_at = models.DateTimeField(auto_now_add=True, help_text="When the record was created")
    updated_at = models.DateTimeField(auto_now=True, help_text="When the record was last updated")

    class Meta:
        abstract = True


# PUBLIC_INTERFACE
class Note(TimeStampedModel):
    """
    Note model representing a personal note.

    Fields:
    - title: Short title for the note (required)
    - content: Full text content for the note (optional)
    - created_at: When the note was created (auto)
    - updated_at: When the note was last updated (auto)
    """
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True, default="")

    def __str__(self) -> str:
        return f"{self.title}"
