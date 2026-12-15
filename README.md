# OIBSIP
Python Programming Internship projects completed for Oasis Infobyte (OIBSIP) — featuring a Voice Assistant, BMI Calculator, Random Password Generator, Weather App, and Multi-Room Chat Application.
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# TASK-1
# **AI Voice Assistant**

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
<img width="1007" height="287" alt="t1 Voice Assistant Running" src="https://github.com/user-attachments/assets/a2ef0810-4c0f-4afd-8c2f-2983463f607e" />


- Weather Information
<img width="915" height="305" alt="t1 Weather Information" src="https://github.com/user-attachments/assets/40dec5b1-a11c-4abd-b495-e2d409bd5bae" />


- Reminder Functionality
<img width="997" height="450" alt="t1 Reminder Functionality" src="https://github.com/user-attachments/assets/695ef04a-08e6-40a6-9d6f-1b3202bdfac9" />


- Custom Commands
<img width="548" height="150" alt="t1 Custom Commands" src="https://github.com/user-attachments/assets/26467e36-8634-4d91-9e47-c62afb903796" />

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


--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# TASK-2
# **VitalTrack - BMI Calculator & Health Analytics**

1. Project Overview
- VitalTrack is an advanced BMI Calculator and Health Analytics application developed using Python and Tkinter as part of the Oasis Infobyte Python Programming Internship.
- Unlike a traditional BMI calculator, VitalTrack provides long-term health tracking through database storage, multi-user support, trend visualization, CSV export functionality, and personalized health insights.
- The application enables users to calculate BMI, maintain health records, monitor progress over time, and analyze trends through an interactive dashboard.
--------------------------------------------------------------------------------------------------------------------------------
2. Features
- BMI Calculation
  - Supports:
    - Metric Units (kg, cm)
    - Imperial Units (lbs, ft/in)
  - Formula Used:
    - BMI = Weight (kg) / Height² (m)
--------------------------------------------------------------------------------------------------------------------------------
3. Multi-User Health Profiles
- Users can:
  - Create multiple profiles
  - Track BMI separately
  - Filter records by user
  - View individual history
--------------------------------------------------------------------------------------------------------------------------------
4. BMI Classification
- Automatically categorizes BMI into:
  - Category	Range
  - Underweight	Below 18.5
  - Normal Weight	18.5 - 24.9
  - Overweight	25.0 - 29.9
  - Obese	30.0+
--------------------------------------------------------------------------------------------------------------------------------
5. Personalized Health Advice
- Based on BMI category, the system provides:
  - Weight management suggestions
  - Lifestyle recommendations
  - Health improvement guidance
--------------------------------------------------------------------------------------------------------------------------------
6. Healthy Weight Range Calculator
- Calculates:
  - Minimum Healthy Weight
  - Maximum Healthy Weight
  - Based on user height.
--------------------------------------------------------------------------------------------------------------------------------
7. BMI Trend Analytics
- Visual BMI tracking dashboard:
  - Historical BMI progression
  - Interactive trend graph
  - Category reference lines
  - Health progress monitoring
--------------------------------------------------------------------------------------------------------------------------------
8. Database Management
- Uses SQLite database:
  - bmi_records.db
- Stores:
  - User Name
  - Weight
  - Height
  - BMI
  - Category
  - Date & Time
--------------------------------------------------------------------------------------------------------------------------------
9. BMI History Management
- Features:
  - View all saved records
  - Filter by user
  - Delete records
  - Sort historical data
--------------------------------------------------------------------------------------------------------------------------------
10. CSV Export
- Export records to:
  - bmi_history.csv
- Useful for:
  - Personal health reports
  - Excel analysis
  - Medical documentation
--------------------------------------------------------------------------------------------------------------------------------
11. Modern Dashboard Design
- Includes:
  - Dark Theme Interface
  - BMI Status Badges
  - Interactive BMI Indicator
  - Responsive Layout
  - User-Friendly Navigation
--------------------------------------------------------------------------------------------------------------------------------
12. Data Validation
- Protects against:
  - Empty values
  - Invalid numbers
  - Unrealistic heights
  - Unrealistic weight values
- Accepted Range:
  - Weight: 15 – 400 kg
  - Height: 50 – 260 cm
--------------------------------------------------------------------------------------------------------------------------------
13. Technologies Used
- Programming Language
  - Python
- GUI Development
  - Tkinter
  - ttk
- Database
  - SQLite3
- Data Processing
  - CSV
  - Datetime
- Visualization
  - Tkinter Canvas Graphs
--------------------------------------------------------------------------------------------------------------------------------
14. Project Structure
- VitalTrack/
- │
- ├── bmi_calculator.py
- ├── bmi_records.db
- ├── bmi_history.csv
- └── README.md
--------------------------------------------------------------------------------------------------------------------------------
15. Installation
- Clone Repository
  - git clone https://github.com/Shivakumar-9/OIBSIP.git
- Move into Project Folder
  - cd OIBSIP
- Run Application
  - python bmi_calculator.py
  - No additional packages are required.
--------------------------------------------------------------------------------------------------------------------------------
16. Database Schema
- bmi_logs
  - Column	Type
  - id	INTEGER
  - user_name	TEXT
  - weight_kg	REAL
  - height_cm	REAL
  - bmi	REAL
  - category	TEXT
  - recorded_at	TEXT
--------------------------------------------------------------------------------------------------------------------------------
17. User Interface Modules
- Measurement Panel
  - User Name
  - Unit Selection
  - Weight Input
  - Height Input
- Result Dashboard
  - BMI Score
  - BMI Category
  - Healthy Weight Range
  - Personalized Advice
  - BMI Visualization Bar
- History Manager
  - User Filter
  - Saved Records
  - Delete Records
  - Export CSV
- Analytics Dashboard
  - BMI Trend Chart
  - Historical Progress Tracking
--------------------------------------------------------------------------------------------------------------------------------
18. Workflow
- Enter user name.
- Select measurement units.
- Input weight and height.
- Click Calculate & Save BMI.
- BMI is calculated.
- Health category is assigned.
- Record is stored in SQLite.
- Data appears in History Table.
- Export data or view trend graph.
--------------------------------------------------------------------------------------------------------------------------------
19. Screenshots
- Dashboard
<img width="1191" height="813" alt="t2 Dashboard" src="https://github.com/user-attachments/assets/a08f9cd9-7550-4f79-b6f0-76743ee08bec" />


- BMI Calculation
<img width="1197" height="812" alt="t2 BMI Calculation" src="https://github.com/user-attachments/assets/8c1f7777-349e-4988-86e9-5071d069ca4a" />


- History Records
<img width="1191" height="812" alt="t2 History Records" src="https://github.com/user-attachments/assets/da579e34-eb24-470a-8a44-153e85d2e46f" />


- Trend Analytics Chart
<img width="1200" height="812" alt="t2 Trend Analytics Chart" src="https://github.com/user-attachments/assets/d42e4c3b-c78c-4533-a91e-92dc6ca2dd91" />


- CSV Export
<img width="672" height="256" alt="t2 CSV Export" src="https://github.com/user-attachments/assets/1483a112-3ad7-4c88-9e00-0e2185d80b92" />

--------------------------------------------------------------------------------------------------------------------------------
20. Advanced Features Implemented
- SQLite Database Storage
- Multi-User Support
- Metric and Imperial Units
- CSV Export
- BMI Trend Graph
- Interactive Dashboard
- Health Recommendations
- BMI Visualization Bar
- Record Deletion
- User Filtering
- Data Validation
- Dark Theme UI
--------------------------------------------------------------------------------------------------------------------------------
21. Learning Outcomes
- Through this project, I gained practical experience in:
  - GUI Development using Tkinter
  - SQLite Database Integration
  - Health Data Management
  - Data Visualization
  - User Experience Design
  - CSV File Handling
  - Form Validation
  - Application Architecture
  - Object-Oriented Programming
--------------------------------------------------------------------------------------------------------------------------------
22. Future Enhancements
- PDF Health Reports
- User Authentication
- Cloud Database Integration
- Health Goal Tracking
- Nutrition Recommendations
- Exercise Suggestions
- BMI Statistics Dashboard
- Mobile Application Version
--------------------------------------------------------------------------------------------------------------------------------
23. Author
- Bonkanpally Shiva Kumar
- Python Programming Intern
- Oasis Infobyte
- GitHub: https://github.com/Shivakumar-9
--------------------------------------------------------------------------------------------------------------------------------
24. Acknowledgement
- This project was developed as part of the Python Programming Internship at Oasis Infobyte.


--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# TASK-3
# **KeyForge - Secure Password Generator**

1. Project Overview
- KeyForge is an advanced password generation application developed using Python and Tkinter as part of the Oasis Infobyte Python Programming Internship.
- The application generates cryptographically secure passwords based on customizable rules and provides real-time password strength analysis using entropy calculations.
- Unlike traditional password generators, KeyForge offers password masking, configurable character sets, security-focused exclusions, clipboard integration, entropy measurement, and password history management within a modern dark-themed interface.
-----------------------------------------------------------------------------------------------------------------------------------------------
2. Features
- Secure Password Generation
  - Passwords are generated using Python's:
    - secrets
    - module, which is designed for cryptographic security.
  - This provides stronger randomness than:
    - random
    - and is recommended for password creation.
-----------------------------------------------------------------------------------------------------------------------------------------------
3. Adjustable Password Length
- Generate passwords ranging from:
  - 8 - 64 Characters
  - using an interactive slider.
-----------------------------------------------------------------------------------------------------------------------------------------------
4. Character Set Controls
- Users can include:
  - Uppercase Letters (A-Z)
  - Lowercase Letters (a-z)
  - Numbers (0-9)
  - Special Symbols
-----------------------------------------------------------------------------------------------------------------------------------------------
5. Similar Character Removal
- Option to automatically exclude confusing characters:
  - 0 O 1 l I |
  - This improves readability and prevents typing mistakes.
-----------------------------------------------------------------------------------------------------------------------------------------------
6. Custom Character Exclusion
Users can manually specify characters that should never appear in generated passwords.
Example:
abcXYZ123
These characters will be removed from the generation pool.
-----------------------------------------------------------------------------------------------------------------------------------------------
7. Password Strength Analysis
- Real-time password evaluation based on:
  - Password Length
  - Character Pool Size
  - Entropy Calculation
- Strength Levels:
  - Rating	Description
  - Weak	Low Security
  - Fair	Moderate Security
  - Strong	High Security
  - Very Strong	Maximum Security
-----------------------------------------------------------------------------------------------------------------------------------------------
8. Entropy Calculation
- Calculates password entropy using:
  - Entropy = Length × log₂(Character Pool Size)
- Displays:
  - Entropy: 95 bits
  - Higher entropy indicates stronger protection against brute-force attacks.
-----------------------------------------------------------------------------------------------------------------------------------------------
9. Visual Strength Meter
- Includes:
  - Dynamic Progress Bar
  - Color-Based Security Indicators
  - Instant Strength Updates
- Colors:
  - 🔴 Weak
  - 🟠 Fair
  - 🔵 Strong
  - 🟢 Very Strong
-----------------------------------------------------------------------------------------------------------------------------------------------
10. Password Visibility Control
- Supports:
  - Show Password
  - Hide Password
- using the Mask Password option.
-----------------------------------------------------------------------------------------------------------------------------------------------
11.Clipboard Integration
- Generated passwords can be:
  - Automatically copied
  - Manually copied
  - Re-copied from history
- Supports:
  - pyperclip
  - with Tkinter clipboard fallback.
-----------------------------------------------------------------------------------------------------------------------------------------------
12. Session Password History
- Stores the:
  - Last 8 Generated Passwords
- Features:
  - View history
  - Double-click to reuse
  - Instant clipboard copy
-----------------------------------------------------------------------------------------------------------------------------------------------
13. History Management
- Users can:
  - Clear all saved passwords
  - Reset session history
- without affecting generation settings.
-----------------------------------------------------------------------------------------------------------------------------------------------
14. Technologies Used
- Programming Language
  - Python
- GUI Framework
  - Tkinter
- Security Libraries
  - secrets
  - string
  - math
- Clipboard Support
  - pyperclip
-----------------------------------------------------------------------------------------------------------------------------------------------
15. Project Structure
- KeyForge/
- │
- ├── password_generator.py
- └── README.md
-----------------------------------------------------------------------------------------------------------------------------------------------
16. Installation
- Clone Repository
  - git clone https://github.com/Shivakumar-9/OIBSIP.git
- Move into Project Folder
  - cd OIBSIP
- Install Optional Dependency
  - pip install pyperclip
- Run Application
  - python password_generator.py
-----------------------------------------------------------------------------------------------------------------------------------------------
17. User Interface Modules
- Password Generator Dashboard
  - Generated Password Display
  - Password Visibility Toggle
  - Copy Button
  - Generate Button
- Security Rules Panel
  - Password Length Slider
  - Character Set Selection
  - Confusing Character Filter
  - Character Exclusion Input
- Security Analysis Panel
  - Password Strength Rating
  - Entropy Calculation
  - Progress Meter
- History Manager
  - Recent Passwords List
  - Double Click Copy
  - Clear History
-----------------------------------------------------------------------------------------------------------------------------------------------
18. Security Features
- Cryptographically Secure Generation
  - Uses:
    - secrets.choice()
  - instead of:
    - random.choice()
    - to generate unpredictable passwords.
-----------------------------------------------------------------------------------------------------------------------------------------------
- Guaranteed Character Diversity
  - The application ensures:
    - Uppercase inclusion
    - Lowercase inclusion
    - Digits inclusion
    - Symbol inclusion
- when selected by the user.
-----------------------------------------------------------------------------------------------------------------------------------------------
- Entropy-Based Validation
  - Password strength is calculated mathematically rather than relying solely on character counts.
-----------------------------------------------------------------------------------------------------------------------------------------------
- Clipboard Security
  - Supports:
    - Automatic copy
    - Manual copy
    - Secure reuse from history
-----------------------------------------------------------------------------------------------------------------------------------------------
19. Workflow
- Select desired password length.
- Choose character categories.
- Enable or disable similar character removal.
- Enter custom excluded characters (optional).
- Click Generate.
- Password is created securely.
- Entropy is calculated.
- Strength meter is updated.
- Password is copied automatically.
- Password is stored in session history.
-----------------------------------------------------------------------------------------------------------------------------------------------
20. Screenshots
- Main Dashboard
<img width="847" height="757" alt="t3 Main Dashboard" src="https://github.com/user-attachments/assets/0c042cb3-6e6b-43cf-91ff-5954ae1a5895" />


- Password Generation
<img width="846" height="761" alt="t3 Password Generation" src="https://github.com/user-attachments/assets/922ddb21-b805-469e-8475-ad60df2b1db1" />


- Strength Meter
<img width="847" height="757" alt="t3 Strength Meter" src="https://github.com/user-attachments/assets/91b1ebf7-7f66-47a8-8f0a-34d19c93236a" />


- Password History
<img width="848" height="753" alt="t3 Password History" src="https://github.com/user-attachments/assets/4f61129c-8196-41cc-82b6-ad0b8f610960" />


- Custom Rules Configuration
<img width="846" height="757" alt="t3 Custom Rules Configuration" src="https://github.com/user-attachments/assets/2c76b199-0172-4288-842e-97f31c3ad18d" />

-----------------------------------------------------------------------------------------------------------------------------------------------
21. Advanced Features Implemented
- Dark Theme GUI
- Secure Password Generation
- Entropy Analysis
- Password Strength Meter
- Clipboard Integration
- Password Visibility Toggle
- History Management
- Similar Character Filtering
- Custom Character Exclusion
- Session-Based Storage
- Real-Time Security Analysis
-----------------------------------------------------------------------------------------------------------------------------------------------
22. Learning Outcomes
- Through this project, I gained experience in:
  - Cybersecurity Fundamentals
  - Cryptographic Randomization
  - Password Security Practices
  - GUI Development using Tkinter
  - Clipboard Management
  - Entropy Calculation
  - Human-Centered UI Design
  - Event-Driven Programming
  - Python Application Development
-----------------------------------------------------------------------------------------------------------------------------------------------
23. Future Enhancements
- Password Vault Integration
- Password Breach Detection
- QR Code Sharing
- Dark/Light Theme Switching
- Password Expiration Tracking
- Encrypted Password Storage
- Multi-Language Support
- Cloud Synchronization
-----------------------------------------------------------------------------------------------------------------------------------------------
24. Author
- Bonkanpally Shiva Kumar
- Python Programming Intern
- Oasis Infobyte
- GitHub: https://github.com/Shivakumar-9
-----------------------------------------------------------------------------------------------------------------------------------------------
25. Acknowledgement
- This project was developed as part of the Oasis Infobyte Python Programming Internship.
- KeyForge demonstrates secure password generation principles, entropy-based security analysis, and modern GUI application development using Python.


--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# TASK-4
# **SkyPulse - Live Weather & 5-Day Forecast**

1. Project Overview
- SkyPulse is an advanced weather forecasting application developed using Python and Tkinter as part of the Oasis Infobyte Python Programming Internship.
- The application provides real-time weather information, detailed atmospheric conditions, automatic location detection, interactive weather dashboards, and 5-day weather forecasts using the OpenWeatherMap API.
- SkyPulse combines API integration, GUI development, image processing, geolocation services, and multi-threaded programming into a modern weather analytics platform.
---------------------------------------------------------------------------------------------------------------------------------------------
2. Features
- Real-Time Weather Monitoring
  - Displays:
    - City Name
    - Country
    - Current Temperature
    - Feels Like Temperature
    - Weather Description
---------------------------------------------------------------------------------------------------------------------------------------------
3. Temperature Unit Conversion
- Switch between:
  - °C Celsius
  - °F Fahrenheit
  - with a single click.
---------------------------------------------------------------------------------------------------------------------------------------------
4. Auto Location Detection
- Uses:
  - IPInfo API
  - to automatically detect the user's city and retrieve local weather conditions.
---------------------------------------------------------------------------------------------------------------------------------------------
5. Quick City Access
- Built-in shortcuts for major cities:
  - Hyderabad
  - Delhi
  - Mumbai
  - Bengaluru
  - London
  - New York
---------------------------------------------------------------------------------------------------------------------------------------------
6. Weather Icons
- Dynamic weather icons based on current conditions:
  - Sunny
  - Rainy
  - Cloudy
  - Snowy
  - Foggy
- Icons are fetched directly from OpenWeatherMap.
---------------------------------------------------------------------------------------------------------------------------------------------
7. Atmospheric Information
- Provides detailed weather metrics:
  - Humidity
    - Percentage of moisture in air
  - Wind Speed
    - m/s or mph
  - Pressure
    - hPa
  - Visibility
    - Kilometers
  - Sunrise Time
    - Local sunrise information.
  - Sunset Time
    - Local sunset information.
---------------------------------------------------------------------------------------------------------------------------------------------
8. Short-Term Forecast
- Displays:
  - 3-Hour Weather Forecast
- Includes:
  - Time
  - Temperature
  - Humidity
  - Weather Conditions
---------------------------------------------------------------------------------------------------------------------------------------------
9. 5-Day Weather Outlook
- Provides:
  - Daily Forecasts
  - Temperature Trends
  - Wind Information
  - Weather Conditions
---------------------------------------------------------------------------------------------------------------------------------------------
10. Multi-Threaded Processing
- Uses Python Threads to:
  - Prevent UI freezing
  - Execute API requests in the background
  - Improve user experience
---------------------------------------------------------------------------------------------------------------------------------------------
11. Exception Handling
- Handles:
  - Invalid City Names
  - Invalid ZIP Codes
  - API Errors
  - Network Failures
  - Request Timeouts
  - Missing Weather Data
---------------------------------------------------------------------------------------------------------------------------------------------
12. Technologies Used
- Programming Language
  - Python
- GUI Framework
  - Tkinter
  - ttk
- APIs
- OpenWeatherMap
  - Provides:
    - Current Weather
    - Forecast Data
    - Weather Icons
- IPInfo
  - Provides:
    - Geolocation Detection
    - City Identification
---------------------------------------------------------------------------------------------------------------------------------------------
- Image Processing
  - Pillow (PIL)
- Networking
  - Requests
- Concurrency
  - Threading
- Utility Modules
  - datetime
  - io
  - os
---------------------------------------------------------------------------------------------------------------------------------------------
13. Project Structure
- SkyPulse/
- │
- ├── weather_app.py
- └── README.md
---------------------------------------------------------------------------------------------------------------------------------------------
14. Installation
- Clone Repository
  - git clone https://github.com/Shivakumar-9/OIBSIP.git
- Enter Project Directory
  - cd OIBSIP
- Install Dependencies
  - pip install requests
  - pip install pillow
---------------------------------------------------------------------------------------------------------------------------------------------
15. API Configuration
- Create an environment variable:
  - Windows PowerShell
    - $env:OPENWEATHER_API_KEY="YOUR_API_KEY"
  - Linux / macOS
    - export OPENWEATHER_API_KEY=YOUR_API_KEY
    - You can obtain a free API key from:
    - https://openweathermap.org/api
---------------------------------------------------------------------------------------------------------------------------------------------
16. Run Application
- python weather_app.py
---------------------------------------------------------------------------------------------------------------------------------------------
17. User Interface Modules
- Search Panel
  - City Search
  - ZIP Search
  - Weather Lookup
  - Unit Conversion
- Location Services
  - Detect My City
  - Quick City Selection
- Current Conditions Dashboard
  - Displays:
    - Current Temperature
    - Weather Summary
    - Weather Icon
    - Feels Like Value
- Atmospheric Metrics
  - Displays:
    - Humidity
    - Wind Speed
    - Pressure
    - Visibility
    - Sunrise
    - Sunset
- Forecast Center
  - Hourly Forecast Table
  - 5-Day Forecast Table
---------------------------------------------------------------------------------------------------------------------------------------------
18. APIs Used
- OpenWeatherMap API
  - Provides:
    - Current Weather Data
    - Forecast Information
    - Weather Icons
- IPInfo API
  - Provides:
    - Automatic City Detection
    - IP-Based Geolocation
---------------------------------------------------------------------------------------------------------------------------------------------
19. Workflow
- Enter city name or ZIP code.
- Click Get Weather.
- Application connects to OpenWeatherMap API.
- Current weather data is retrieved.
- Weather icon is downloaded.
- Atmospheric statistics are displayed.
- Forecast tables are populated.
- User can switch between Celsius and Fahrenheit.
---------------------------------------------------------------------------------------------------------------------------------------------
20. Screenshots
- Main Dashboard
<img width="1168" height="846" alt="t4 Main Dashboard" src="https://github.com/user-attachments/assets/18ddb735-c425-48da-9658-7029c7e85f53" />


- Current Weather Information
<img width="1177" height="457" alt="t4 Current Weather Information" src="https://github.com/user-attachments/assets/ebb759b5-bf7f-442c-91dd-2f1279c72849" />


- Atmospheric Statistics
<img width="1165" height="467" alt="t4 Atmospheric Statistics" src="https://github.com/user-attachments/assets/fe306c65-31f0-456d-9d82-362a480b172b" />


- 3-Hour Forecast
<img width="1160" height="837" alt="t4 3-Hour Forecast" src="https://github.com/user-attachments/assets/eb909b13-76e1-4128-a83f-4dc7d844f178" />


- 5-Day Forecast
<img width="1162" height="850" alt="t4 5-Day Forecast" src="https://github.com/user-attachments/assets/605b6502-98ce-49b3-b5d9-7a1542e69127" />


- Auto Location Detection
<img width="1171" height="846" alt="t4 Auto Location Detection" src="https://github.com/user-attachments/assets/08c8ed88-bece-4ac2-b509-eee1127d4b3c" />

---------------------------------------------------------------------------------------------------------------------------------------------
21. Advanced Features Implemented
- Modern Dark UI
- Live Weather Data
- OpenWeatherMap API Integration
- Weather Icon Support
- Celsius / Fahrenheit Conversion
- Auto Location Detection
- 3-Hour Forecast
- 5-Day Forecast
- Multi-Threading
- Network Error Handling
- Quick City Shortcuts
- Responsive Dashboard
---------------------------------------------------------------------------------------------------------------------------------------------
22. Learning Outcomes
- Through this project, I gained experience in:
  - REST API Integration
  - JSON Data Processing
  - GUI Development with Tkinter
  - Geolocation Services
  - Multi-Threading
  - Image Processing
  - API Authentication
  - Weather Data Analytics
  - Event-Driven Programming
---------------------------------------------------------------------------------------------------------------------------------------------
23. Future Enhancements
- Air Quality Index (AQI)
- Weather Maps Integration
- Severe Weather Alerts
- Historical Weather Data
- Weather Charts & Graphs
- Voice-Based Weather Search
- Multi-Language Support
- Mobile Application Version
---------------------------------------------------------------------------------------------------------------------------------------------
24. Author
- Bonkanpally Shiva Kumar
- Python Programming Intern
- Oasis Infobyte
- GitHub: https://github.com/Shivakumar-9
---------------------------------------------------------------------------------------------------------------------------------------------
25. Acknowledgement
- This project was developed as part of the Oasis Infobyte Python Programming Internship.
- SkyPulse demonstrates real-world weather analytics, API integration, geolocation services, multi-threaded processing, and modern desktop application development using Python.


--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
