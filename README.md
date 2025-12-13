This is a secure, online tool built using Python and Streamlit to help analysts understand complex business information, primarily focused on Cybersecurity Incidents. 
The platform takes raw data, keeps user logins safe using a strong security process (cryptographic hashing), and displays key insights on a clean, interactive dashboard. 
The code is organized into separate layers (Presentation, Logic, and Data) for clean maintenance and better security.

Home.py: The main start screen. This file handles user login.

0_Register.py: The screen where new users sign up.

1_Dashboard.py: The main page that shows all the charts and data.

2_AI_Assistant.py: The page for the security AI chatbot.

requirements.txt: A list of all the tools needed to run this project (e.g., Streamlit, pandas).

db.py: Controls the connection to the database.

schema.py: Defines the structure of the database tables (e.g., what columns are in the Users table).

incidents.py: Contains the code to save and retrieve all the Cybersecurity Incident data.

tickets.py: Contains the code to save and retrieve data for the IT Operations side.

user_service.py: Holds all the security rules for logging in and signing up (including password hashing).

ai_services.py: Holds the logic for the AI chatbot (how it generates answers).

it_operations_services.py: Holds the business calculations for the IT Operations domain.
