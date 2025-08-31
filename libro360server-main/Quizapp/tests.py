import threading
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth import get_user_model
from compiler.models import Batch
from trainer.models import Organization  # Adjust import for Organization model

class ConcurrentSignupTest(APITestCase):
    def setUp(self):
        # Setup test data
        self.organization = Organization.objects.create(name='Test Organization')
        self.batch = Batch.objects.create(name='Batch 1')
        self.signup_url = reverse('signup')

        # Prepare data for signups
        self.signup_data = {
            'username': 'testuser_{0}',
            'email': 'testuser{0}@example.com',
            'password': 'testpassword',
            'role': 'member',
            'location': 'Location X',
            'institute': 'Institute A',
            'profileStatus': 'not completed',
            'planStatus': 'silver',
            'otp': '123456',
            'batch': self.batch.id,
            'organization': self.organization.id,
        }

    def sign_up_user(self, user_id):
        # Modify data for each user
        data = self.signup_data.copy()
        data['username'] = data['username'].format(user_id)
        data['email'] = data['email'].format(user_id)
        
        # Send signup request
        response = self.client.post(self.signup_url, data, format='json')

        # Check response
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['detail'], 'User created successfully')

        # Check if user was created in the database
        user = get_user_model().objects.get(username=data['username'])
        self.assertIsNotNone(user)
        self.assertEqual(user.email, data['email'])

    def test_concurrent_signup(self):
        # Number of concurrent signups to test
        num_concurrent_signups = 10
        threads = []

        # Create multiple threads to simulate concurrent signups
        for i in range(num_concurrent_signups):
            thread = threading.Thread(target=self.sign_up_user, args=(i,))
            threads.append(thread)
            thread.start()

        # Wait for all threads to finish
        for thread in threads:
            thread.join()

        # Verify that all users were created
        for i in range(num_concurrent_signups):
            user = get_user_model().objects.filter(username=f'testuser_{i}').first()
            self.assertIsNotNone(user)
            self.assertEqual(user.username, f'testuser_{i}')
