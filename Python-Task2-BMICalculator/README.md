**VitalTrack - BMI Calculator & Health Analytics**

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
