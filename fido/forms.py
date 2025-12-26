from django import forms
from django.core.exceptions import ValidationError
from .models import Participant
import re


class ParticipantForm(forms.ModelForm):
    """Form for collecting participant information with comprehensive validation."""

    class Meta:
        model = Participant
        fields = ['name', 'email', 'address', 'phone_number', 'business_name', 'can_contribute']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address (optional)',
                'type': 'email'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your complete address',
                'rows': 3,
                'required': True
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1234567890',
                'pattern': r'^\+?1?\d{9,15}$',
                'title': 'Phone number must be 9-15 digits, optionally starting with +'
            }),
            'business_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your business name',
                'required': True
            }),
            'can_contribute': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'address': 'Address',
            'phone_number': 'Phone Number',
            'business_name': 'Business Name',
            'can_contribute': 'I can contribute to the food waste reduction initiative'
        }
        help_texts = {
            'phone_number': 'Format: +1234567890 (9-15 digits)',
            'email': 'Optional - for future communications',
        }
        error_messages = {
            'name': {
                'required': 'Please enter your full name.',
                'max_length': 'Name is too long. Please use 200 characters or fewer.',
            },
            'email': {
                'invalid': 'Please enter a valid email address.',
            },
            'address': {
                'required': 'Please enter your address.',
            },
            'phone_number': {
                'required': 'Please enter your phone number.',
                'invalid': 'Please enter a valid phone number.',
            },
            'business_name': {
                'required': 'Please enter your business name.',
                'max_length': 'Business name is too long. Please use 200 characters or fewer.',
            },
        }

    def clean_name(self):
        """Validate and clean the name field."""
        name = self.cleaned_data.get('name')
        if name:
            # Remove extra whitespace
            name = ' '.join(name.split())
            # Check if name contains at least 2 characters
            if len(name) < 2:
                raise ValidationError('Name must be at least 2 characters long.')
            # Check if name contains only letters, spaces, hyphens, and apostrophes
            if not re.match(r"^[a-zA-Z\s\-']+$", name):
                raise ValidationError('Name can only contain letters, spaces, hyphens, and apostrophes.')
        return name

    def clean_phone_number(self):
        """Validate and clean the phone number field."""
        phone = self.cleaned_data.get('phone_number')
        if phone:
            # Remove any spaces, dashes, or parentheses
            phone = re.sub(r'[\s\-\(\)]', '', phone)
            # Validate format
            if not re.match(r'^\+?1?\d{9,15}$', phone):
                raise ValidationError(
                    'Phone number must be 9-15 digits and may optionally start with +.'
                )
        return phone

    def clean_business_name(self):
        """Validate and clean the business name field."""
        business_name = self.cleaned_data.get('business_name')
        if business_name:
            # Remove extra whitespace
            business_name = ' '.join(business_name.split())
            # Check minimum length
            if len(business_name) < 2:
                raise ValidationError('Business name must be at least 2 characters long.')
        return business_name

    def clean_address(self):
        """Validate and clean the address field."""
        address = self.cleaned_data.get('address')
        if address:
            # Remove extra whitespace but preserve line breaks
            address = '\n'.join([' '.join(line.split()) for line in address.split('\n')])
            # Check minimum length
            if len(address.strip()) < 10:
                raise ValidationError('Please provide a complete address (at least 10 characters).')
        return address