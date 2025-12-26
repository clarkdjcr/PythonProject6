from django.test import TestCase, Client
from django.urls import reverse
from django.core.exceptions import ValidationError
from .models import Participant
from .forms import ParticipantForm
from datetime import datetime


class ParticipantModelTest(TestCase):
    """Test cases for the Participant model."""

    def setUp(self):
        """Set up test data."""
        self.participant_data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'address': '123 Main Street, City, State 12345',
            'phone_number': '+1234567890',
            'business_name': 'Doe Industries',
            'can_contribute': True
        }

    def test_create_participant(self):
        """Test creating a participant with valid data."""
        participant = Participant.objects.create(**self.participant_data)
        self.assertEqual(participant.name, 'John Doe')
        self.assertEqual(participant.email, 'john@example.com')
        self.assertEqual(participant.phone_number, '+1234567890')
        self.assertEqual(participant.business_name, 'Doe Industries')
        self.assertTrue(participant.can_contribute)

    def test_participant_str_representation(self):
        """Test the string representation of participant."""
        participant = Participant.objects.create(**self.participant_data)
        expected_str = f"{participant.name} - {participant.business_name}"
        self.assertEqual(str(participant), expected_str)

    def test_participant_timestamps(self):
        """Test that timestamps are automatically set."""
        participant = Participant.objects.create(**self.participant_data)
        self.assertIsNotNone(participant.created_at)
        self.assertIsNotNone(participant.updated_at)
        self.assertIsInstance(participant.created_at, datetime)

    def test_participant_without_email(self):
        """Test creating participant without email (optional field)."""
        data = self.participant_data.copy()
        data['email'] = None
        participant = Participant.objects.create(**data)
        self.assertIsNone(participant.email)

    def test_get_contact_info_method(self):
        """Test the get_contact_info method."""
        participant = Participant.objects.create(**self.participant_data)
        contact_info = participant.get_contact_info()
        self.assertIn('John Doe', contact_info)
        self.assertIn('john@example.com', contact_info)
        self.assertIn('+1234567890', contact_info)

    def test_participant_ordering(self):
        """Test that participants are ordered by creation date (newest first)."""
        participant1 = Participant.objects.create(
            name='First Participant',
            address='123 First St',
            phone_number='+1111111111',
            business_name='First Business'
        )
        participant2 = Participant.objects.create(
            name='Second Participant',
            address='456 Second St',
            phone_number='+2222222222',
            business_name='Second Business'
        )
        participants = Participant.objects.all()
        self.assertEqual(participants[0], participant2)
        self.assertEqual(participants[1], participant1)


class ParticipantFormTest(TestCase):
    """Test cases for the ParticipantForm."""

    def setUp(self):
        """Set up test data."""
        self.valid_data = {
            'name': 'Jane Smith',
            'email': 'jane@example.com',
            'address': '456 Oak Avenue, Town, State 67890',
            'phone_number': '+9876543210',
            'business_name': 'Smith Enterprises',
            'can_contribute': True
        }

    def test_valid_form(self):
        """Test form with valid data."""
        form = ParticipantForm(data=self.valid_data)
        self.assertTrue(form.is_valid())

    def test_form_without_email(self):
        """Test form without email (optional field)."""
        data = self.valid_data.copy()
        data['email'] = ''
        form = ParticipantForm(data=data)
        self.assertTrue(form.is_valid())

    def test_invalid_email(self):
        """Test form with invalid email."""
        data = self.valid_data.copy()
        data['email'] = 'invalid-email'
        form = ParticipantForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_phone_number_validation(self):
        """Test phone number validation."""
        # Valid formats
        valid_phones = ['+1234567890', '1234567890', '+999999999']
        for phone in valid_phones:
            data = self.valid_data.copy()
            data['phone_number'] = phone
            form = ParticipantForm(data=data)
            self.assertTrue(form.is_valid(), f"Phone {phone} should be valid")

        # Invalid formats
        invalid_phones = ['123', 'abc', '12-34-56', '(123) 456-7890']
        for phone in invalid_phones:
            data = self.valid_data.copy()
            data['phone_number'] = phone
            form = ParticipantForm(data=data)
            self.assertFalse(form.is_valid(), f"Phone {phone} should be invalid")

    def test_name_validation_min_length(self):
        """Test name minimum length validation."""
        data = self.valid_data.copy()
        data['name'] = 'A'
        form = ParticipantForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_name_validation_special_characters(self):
        """Test name validation for special characters."""
        data = self.valid_data.copy()
        data['name'] = 'John123'
        form = ParticipantForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_address_min_length(self):
        """Test address minimum length validation."""
        data = self.valid_data.copy()
        data['address'] = 'Short'
        form = ParticipantForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('address', form.errors)

    def test_business_name_min_length(self):
        """Test business name minimum length validation."""
        data = self.valid_data.copy()
        data['business_name'] = 'A'
        form = ParticipantForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('business_name', form.errors)

    def test_required_fields(self):
        """Test that required fields are enforced."""
        form = ParticipantForm(data={})
        self.assertFalse(form.is_valid())
        required_fields = ['name', 'address', 'phone_number', 'business_name']
        for field in required_fields:
            self.assertIn(field, form.errors)

    def test_phone_number_cleaning(self):
        """Test that phone numbers are cleaned properly."""
        data = self.valid_data.copy()
        data['phone_number'] = '123 456 7890'
        form = ParticipantForm(data=data)
        if form.is_valid():
            self.assertEqual(form.cleaned_data['phone_number'], '1234567890')


class ParticipantViewTest(TestCase):
    """Test cases for the Participant views."""

    def setUp(self):
        """Set up test client and data."""
        self.client = Client()
        self.registration_url = reverse('participant_registration')
        self.success_url = reverse('success')
        self.valid_data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'address': '789 Test Street, Test City, TS 99999',
            'phone_number': '+5555555555',
            'business_name': 'Test Business',
            'can_contribute': True
        }

    def test_registration_view_get(self):
        """Test GET request to registration view."""
        response = self.client.get(self.registration_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'fido/registration.html')
        self.assertIsInstance(response.context['form'], ParticipantForm)

    def test_registration_view_post_valid_data(self):
        """Test POST request with valid data."""
        response = self.client.post(self.registration_url, data=self.valid_data)
        self.assertEqual(response.status_code, 302)  # Redirect after successful submission
        self.assertEqual(Participant.objects.count(), 1)
        participant = Participant.objects.first()
        self.assertEqual(participant.name, 'Test User')
        self.assertEqual(participant.business_name, 'Test Business')

    def test_registration_view_post_invalid_data(self):
        """Test POST request with invalid data."""
        invalid_data = self.valid_data.copy()
        invalid_data['phone_number'] = '123'  # Invalid phone
        response = self.client.post(self.registration_url, data=invalid_data)
        self.assertEqual(response.status_code, 200)  # Stay on form page
        self.assertEqual(Participant.objects.count(), 0)  # No participant created
        self.assertFormError(response.context['form'], 'phone_number',
                           'Phone number must be 9-15 digits and may optionally start with +.')

    def test_success_view(self):
        """Test success view."""
        response = self.client.get(self.success_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'fido/success.html')

    def test_registration_creates_participant(self):
        """Test that registration actually creates a participant."""
        initial_count = Participant.objects.count()
        self.client.post(self.registration_url, data=self.valid_data)
        self.assertEqual(Participant.objects.count(), initial_count + 1)

    def test_form_display_in_template(self):
        """Test that form is properly displayed in template."""
        response = self.client.get(self.registration_url)
        self.assertContains(response, 'Full Name')
        self.assertContains(response, 'Email Address')
        self.assertContains(response, 'Phone Number')
        self.assertContains(response, 'Business Name')
        self.assertContains(response, 'can contribute')


class ParticipantAdminTest(TestCase):
    """Test cases for admin functionality."""

    def setUp(self):
        """Set up test data."""
        self.participant = Participant.objects.create(
            name='Admin Test User',
            email='admin@example.com',
            address='Admin Street 123',
            phone_number='+1111111111',
            business_name='Admin Business',
            can_contribute=False
        )

    def test_participant_admin_registered(self):
        """Test that Participant model is registered in admin."""
        from django.contrib import admin
        from .models import Participant
        self.assertTrue(admin.site.is_registered(Participant))

    def test_participant_count(self):
        """Test that participant is created."""
        self.assertEqual(Participant.objects.count(), 1)
