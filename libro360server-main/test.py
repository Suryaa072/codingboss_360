from locust import HttpUser, task, between
import random
import string

# Function to generate a random email
def generate_random_email():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + "@example.com"

# Function to generate a random OTP
def generate_random_otp():
    return ''.join(random.choices(string.digits, k=6))

class ApiUser(HttpUser):
    # Define the wait time between tasks (1 to 3 seconds)
    wait_time = between(1, 3)

    # Task to perform the signup API POST request
    @task
    def signup(self):
        # Generate random values for each request
        email = generate_random_email()  # Random email
        otp = generate_random_otp()  # Random OTP
        username = "user_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))  # Random username
        password = "password123"  # Replace with a valid password
        name = "Test User"  # Optional name field
        organization = 1  # Assuming organization ID 1 exists
        location = "New York"
        role = "member"
        planStatus = "gold"

        # Prepare the data to send with the POST request
        data = {
            "email": email,
            "otp": otp,
            "username": username,
            "name": name,
            "password": password,
            "organization": organization,
            "location": location,
            "role": role,
            "planStatus": planStatus
        }

        # Perform the POST request to the signup endpoint
        response = self.client.post("http://127.0.0.1:8000/quiz/create-user/", json=data)
        
        # Assert that the response status code is 201 (created)
        assert response.status_code == 201, f"Signup failed with status code {response.status_code}"

        # Optionally, print response for debugging (you can remove it in production)
        print(response.json())
