**KeyForge - Secure Password Generator**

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
