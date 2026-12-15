# **PulseChat - Multi-Room Messenger**

1. Project Overview
- PulseChat is a real-time multi-room chat application developed using Python as part of the Oasis Infobyte Python Programming Internship.
- The application allows users to register securely, log in to their accounts, join chat rooms, communicate with multiple users in real time, and access persistent message history stored in a SQLite database.
- PulseChat demonstrates socket programming, multi-threading, authentication systems, database management, and modern GUI development in a single integrated project.
----------------------------------------------------------------------------------------------------------------------------
2. Features
- User Authentication System
  - Secure account management including:
    - User Registration
    - User Login
    - Password Verification
    - Duplicate Username Protection
- Passwords are securely hashed using:
  - hashlib.sha256()
  - before storage.
----------------------------------------------------------------------------------------------------------------------------
3. Secure Password Storage
- User credentials are never stored as plain text.
  - Features:
    - SHA-256 Password Hashing
    - Authentication Validation
    - Protected User Accounts
----------------------------------------------------------------------------------------------------------------------------
4. Real-Time Messaging
- Supports instant communication between connected clients.
  - Features:
    - Live Message Delivery
    - Room-Based Broadcasting
    - Multi-Client Communication
----------------------------------------------------------------------------------------------------------------------------
5. Multi-Room Chat System
- Default Rooms:
  - General
  - Python-Help
  - Project-Talk
- Users can also:
  - Create Custom Rooms
  - Join Existing Rooms
  - Switch Rooms Dynamically
----------------------------------------------------------------------------------------------------------------------------
6. Persistent Chat History
- Messages are stored permanently in SQLite.
  - Features:
    - Historical Conversations
    - Recent Message Loading
    - Room-Specific History
    - Automatic Recovery After Restart
----------------------------------------------------------------------------------------------------------------------------
7. Emoji Support
- Supports emoji shortcuts:
  - :smile:
  - :thumbsup:
  - :heart:
  - :rocket:
  - :party:
  - :laugh:
- Automatically converted into emoji characters during messaging.
----------------------------------------------------------------------------------------------------------------------------
8. Quick Emoji Toolbar
- Built-in emoji buttons:
  - 😊
  - 👍
  - ❤️
  - 🚀
  - 🎉
  - 😂
- for faster messaging.
----------------------------------------------------------------------------------------------------------------------------
9. Notification System
- Provides message alerts when:
  - New messages arrive
  - Application window is not focused
- Uses:
  - root.bell()
  - for desktop notifications.
----------------------------------------------------------------------------------------------------------------------------
10. Built-In TCP Server
- Includes a lightweight local chat server.
  - Features:
    - Multi-Client Support
    - Room Broadcasting
    - Client Tracking
    - Automatic Connection Management
  - Server Configuration:
    - HOST : 127.0.0.1
    - PORT : 5577
----------------------------------------------------------------------------------------------------------------------------
11. Multi-Threaded Architecture
- Threads are used for:
  - Server Operations
  - Client Communication
  - Packet Processing
  - Background Listening
  - This ensures smooth UI performance during messaging.
----------------------------------------------------------------------------------------------------------------------------
12. Modern User Interface
- Includes:
  - Dark Theme Design
  - Authentication Dashboard
  - Room Sidebar
  - Chat Feed Area
  - Emoji Toolbar
  - Message Composer
- Built with:
  - Tkinter
----------------------------------------------------------------------------------------------------------------------------
13. Presence Tracking
- Displays:
  - Online: Username
- and system notifications such as:
  - User joined room
  - User left room
  - User switched rooms
----------------------------------------------------------------------------------------------------------------------------
14. Technologies Used
- Programming Language
  - Python
- GUI Framework
  - Tkinter
- Networking
  - Socket Programming
- Database
  - SQLite3
- Security
  - hashlib (SHA-256)
- Concurrency
  - threading
- Data Exchange
  - JSON
- Utility Libraries
  - datetime
  - os
----------------------------------------------------------------------------------------------------------------------------
15. Project Structure
- PulseChat/
- │
- ├── chat_application.py
- ├── local_chat.db
- └── README.md
----------------------------------------------------------------------------------------------------------------------------
16. Installation
- Clone Repository
  - git clone https://github.com/Shivakumar-9/OIBSIP.git
- Open Project Folder
  - cd OIBSIP
- Run Application
  - python chat_application.py
  - No additional packages are required.
----------------------------------------------------------------------------------------------------------------------------
17. Database Schema
- users Table
  - Stores registered users.
- Column	Description
- username	Unique username
- password_hash	SHA-256 password hash
- created_at	Registration timestamp
----------------------------------------------------------------------------------------------------------------------------
- messages Table
  - Stores chat conversations.
- Column	Description
- id	Message ID
- room	Chat room
- sender	Message sender
- content	Message content
- timestamp	Time sent
----------------------------------------------------------------------------------------------------------------------------
18. Networking Architecture
- Local TCP Server
  - 127.0.0.1:5577
    - Responsible for:
      - Client Connections
      - Room Management
      - Message Broadcasting
      - History Distribution
- Client Application
  - Responsible for:
    - Authentication
    - Messaging
    - User Interface
    - Room Switching
----------------------------------------------------------------------------------------------------------------------------
19. Application Workflow
- Registration
  - User creates account.
  - Password is hashed.
  - User information is stored in SQLite.
- Login
  - User enters credentials.
  - Credentials are verified.
  - User enters chat application.
- Messaging
  - User joins a room.
  - Previous room history loads.
  - Messages are sent through TCP server.
  - Server broadcasts messages.
  - Messages are stored in SQLite.
----------------------------------------------------------------------------------------------------------------------------
20. Screenshots
- Authentication Screen
<img width="1022" height="735" alt="t5 Login Form" src="https://github.com/user-attachments/assets/7e7fdd99-c8f6-4c04-bcdd-51391607f256" />


- Login Form
<img width="1022" height="735" alt="t5 Login Form" src="https://github.com/user-attachments/assets/c747d164-eb52-446f-8087-d1d65e677cd3" />


- Chat Dashboard
<img width="1016" height="737" alt="t5 Chat Dashboard" src="https://github.com/user-attachments/assets/845384cc-2f1c-49d7-ab70-454f387bedac" />


- Room Management
<img width="1027" height="733" alt="t5 Room Management" src="https://github.com/user-attachments/assets/b4861f1b-34f0-43a2-b21a-1588276b3c5e" />


- Real-Time Messaging
<img width="1811" height="741" alt="t5 Real-Time Messaging" src="https://github.com/user-attachments/assets/07e6b6e7-cdf9-4ac4-8ae8-440b1c0cfdb0" />


- Emoji Toolbar
<img width="687" height="573" alt="t5 Emoji Toolbar" src="https://github.com/user-attachments/assets/4d440d14-bb1b-4ca0-807f-9cd02b7a0924" />

----------------------------------------------------------------------------------------------------------------------------
21. Advanced Features Implemented
- User Authentication
- Password Hashing
- SQLite Database Storage
- Local TCP Server
- Multi-Threading
- Real-Time Messaging
- Multi-Room Support
- Persistent Message History
- Custom Room Creation
- Emoji Parsing
- Notification System
- Modern Dark UI
- JSON Packet Communication
- Online Presence System
----------------------------------------------------------------------------------------------------------------------------
22. Learning Outcomes
- Through this project, I gained experience in:
  - Socket Programming
  - Client-Server Architecture
  - Multi-Threading
  - Database Design
  - Authentication Systems
  - Password Security
  - Real-Time Communication
  - JSON Data Exchange
  - GUI Development using Tkinter
  - Network Application Development
----------------------------------------------------------------------------------------------------------------------------
23. Future Enhancements
  - File Sharing
  - Image Sharing
  - Voice Messages
  - End-to-End Encryption
  - User Profiles
  - Group Administration
  - Typing Indicators
  - Online User Lists
  - Cloud Database Integration
  - Cross-Network Communication
----------------------------------------------------------------------------------------------------------------------------
24. Author
- Bonkanpally Shiva Kumar
- Python Programming Intern
- Oasis Infobyte
- GitHub: https://github.com/Shivakumar-9
----------------------------------------------------------------------------------------------------------------------------
25. Acknowledgement
- This project was developed as part of the Oasis Infobyte Python Programming Internship.
- PulseChat demonstrates advanced concepts including networking, authentication, multi-threading, database persistence, and real-time communication using Python.
