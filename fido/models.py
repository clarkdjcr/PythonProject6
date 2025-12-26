from django.db import models
from django.core.validators import EmailValidator, RegexValidator


class Participant(models.Model):
    """Model to store participant information for the food waste reduction initiative."""

    # Contact Information
    name = models.CharField(
        max_length=200,
        help_text="Participant's full name",
        db_index=True  # Index for faster name searches
    )
    email = models.EmailField(
        max_length=254,
        help_text="Contact email address",
        validators=[EmailValidator()],
        blank=True,
        null=True
    )
    address = models.TextField(help_text="Participant's address")

    # Phone number with basic format validation
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
    )
    phone_number = models.CharField(
        max_length=20,
        validators=[phone_regex],
        help_text="Contact phone number (e.g., +1234567890)"
    )

    # Business Information
    business_name = models.CharField(
        max_length=200,
        help_text="Associated business name",
        db_index=True  # Index for faster business searches
    )

    # Contribution Status
    can_contribute = models.BooleanField(
        default=False,
        help_text="Whether the participant can contribute to the food waste reduction initiative",
        db_index=True  # Index for filtering contributors
    )

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Participant'
        verbose_name_plural = 'Participants'
        indexes = [
            models.Index(fields=['-created_at'], name='created_at_idx'),
            models.Index(fields=['business_name', 'can_contribute'], name='business_contrib_idx'),
        ]

    def __str__(self):
        return f"{self.name} - {self.business_name}"

    def get_contact_info(self):
        """Return formatted contact information."""
        contact = f"Name: {self.name}\n"
        if self.email:
            contact += f"Email: {self.email}\n"
        contact += f"Phone: {self.phone_number}\n"
        contact += f"Address: {self.address}"
        return contact
