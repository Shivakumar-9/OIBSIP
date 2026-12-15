**AI Voice Assistant**

1. Project Overview
- AI Voice Assistant is an Advanced Python-based virtual assistant developed as part of the Oasis Infobyte Python Programming Internship.
- The assistant interacts with users using voice commands and text input. It can perform various tasks such as providing weather updates, setting reminders, answering questions, sending emails, performing Google searches, and executing custom commands.
- This project demonstrates practical implementation of speech recognition, text-to-speech conversion, API integration, multithreading, and automation using Python.
------------------------------------------------------------------------------------------------------------------------
2. Features
- Voice Recognition
  - Accepts voice commands using Speech Recognition.
  - Automatically converts spoken words into text.
  - Supports text mode if a microphone is unavailable.
- Text-to-Speech
  - Responds to commands using voice feedback.
  - Uses pyttsx3 for offline speech synthesis.
- Weather Information
  - Retrieves real-time weather information.
  - Displays:
    - Temperature
    - Humidity
    - Weather Conditions
- Reminder System
  - Set reminders using voice or text commands.
  - Background timer execution using Python Threads.
- Email Automation
  - Send emails directly from the assistant.
  - SMTP-based email handling.
- Web Search
  - Perform Google searches using voice commands.
  - Opens results automatically in the browser.
- Knowledge Assistance
  - Answers general knowledge questions.
  - Uses predefined knowledge base.
  - Retrieves information from Wikipedia when needed.
- Custom Commands
  - Add and store custom commands.
  - Command shortcuts saved in a JSON file.
  - Easily extensible without modifying source code.
- Error Handling
  - Handles speech recognition failures.
  - Handles API/network failures.
  - Handles invalid user inputs gracefully.
------------------------------------------------------------------------------------------------------------------------
3. Technologies Used
- Programming Language
  - Python
- Libraries
  - SpeechRecognition
  - pyttsx3
  - requests
  - smtplib
  - threading
  - datetime
  - json
  - webbrowser
  - re
- APIs
  - OpenWeatherMap API
  - Wikipedia REST API
------------------------------------------------------------------------------------------------------------------------
4. Project Structure
- VoiceAssistant/
- │
- ├── voice_assistant.py
- ├── commands.json
- ├── README.md
------------------------------------------------------------------------------------------------------------------------
5. Installation
- Clone Repository
  - git clone https://github.com/Shivakumar-9/OIBSIP.git
- Navigate to Project Folder
  - cd OIBSIP
- Install Required Packages
  - pip install SpeechRecognition
  - pip install pyttsx3
  - pip install requests
  - pip install pyaudio
------------------------------------------------------------------------------------------------------------------------
6. Environment Variables
- Create environment variables for weather and email functionality.
- OPENWEATHER_API_KEY=YOUR_API_KEY
- TEST_EMAIL_USER=YOUR_EMAIL
- TEST_EMAIL_PASS=YOUR_APP_PASSWORD
- SMTP_HOST=smtp.gmail.com
- SMTP_PORT=587
------------------------------------------------------------------------------------------------------------------------
7. Available Commands
- Greeting
  - Hello
  - Hi
  - Hey
- Date and Time
  - What is the time?
  - What is today's date?
- Search
  - Search Python Programming
  - Google Machine Learning
- Weather
  - Weather in Hyderabad
  - Weather for Chennai
- Reminder
  - Remind me in 10 seconds to drink water
  - Remind me in 2 minutes to study
- Email
  - Send an email
- Knowledge Questions
  - Who is Elon Musk?
  - What is Python?
  - Tell me about API
- Custom Commands
  - Add command
  - Open GitHub
  - Open LinkedIn
------------------------------------------------------------------------------------------------------------------------
8. Screenshots
- Voice Assistant Running
<img width="1007" height="287" alt="Voice Assistant Running" src="https://github.com/user-attachments/assets/94e12b32-f3e5-42e5-96f9-105cc454dd33" />


- Weather Information
<img width="915" height="305" alt="Weather Information" src="https://github.com/user-attachments/assets/ff1b4b19-a2c8-4fb7-bf86-76c462462182" />


- Reminder Functionality
<img width="997" height="450" alt="Reminder Functionality" src="https://github.com/user-attachments/assets/f57f8c8a-ba59-434d-8205-b061ddcba756" />


- Custom Commands
<img width="548" height="150" alt="Custom Commands" src="https://github.com/user-attachments/assets/e17ed0a8-3bf0-414f-a414-afd9f3944609" />

------------------------------------------------------------------------------------------------------------------------
9. Workflow
- User gives voice or text command.
- Assistant processes input.
- Command intent is identified.
- Appropriate functionality executes.
- Assistant provides voice response.
- Results are displayed to the user.
------------------------------------------------------------------------------------------------------------------------
10. Learning Outcomes
- Through this project, I gained experience in:
  - Speech Recognition
  - Voice-Based Applications
  - Text-to-Speech Systems
  - REST API Integration
  - Email Automation
  - Python Multithreading
  - JSON File Handling
  - Automation using Python
  - NLP Fundamentals
  - Error Handling Techniques
------------------------------------------------------------------------------------------------------------------------
11. Future Enhancements
- GUI Interface
- ChatGPT Integration
- Smart Home Automation
- WhatsApp Message Automation
- AI-Based Intent Detection
- Multi-Language Support
- Voice Authentication
- Calendar Integration
------------------------------------------------------------------------------------------------------------------------
12. Author
- Bonkanpally Shiva Kumar
- Python Programming Intern
- Oasis Infobyte
- GitHub: https://github.com/Shivakumar-9
------------------------------------------------------------------------------------------------------------------------
13. Acknowledgement
- This project was developed as part of the Python Programming Internship at Oasis Infobyte.
