**SkyPulse - Live Weather & 5-Day Forecast**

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
