# Focusguard-pro
A productivity and website-blocking application with an online dashboard.


FocusGuard Pro

Take control of your attention. Build better focus habits.

FocusGuard Pro is a productivity and website-blocking application built with Python and Flask. It combines a local Windows-based website blocker with a web dashboard foundation.

Features

- Website Blocking: Block distracting websites using the Windows hosts file.
- Focus Sessions: Run structured focus sessions.
- Session Tracking: Record completed focus sessions.
- Web Dashboard: Access the Flask-powered web interface.
- Status API: Check whether the web server is running.

Technology Stack

Technology| Purpose
Python| Core application
Flask| Web framework
HTML| Web structure
CSS| Interface styling
JavaScript| Frontend interactions
Git & GitHub| Version control

Project Structure

FocusGuard/
├── core/
│   ├── blocker.py
│   └── tracker.py
├── web/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   └── static/
├── backups/
├── logs/
├── focus.py
├── settings.ini
├── requirements.txt
├── startFocusGuard.bat
└── README.md

Installation

1. Clone the repository

git clone https://github.com/tejasyadavoffical/Focusguard-pro.git
cd Focusguard-pro

2. Create a virtual environment

python -m venv .venv

3. Activate it (Windows)

.venv\Scripts\activate

4. Install dependencies

pip install -r requirements.txt

Run the Web Dashboard

From the project root:

python web/app.py

Open your browser:

http://127.0.0.1:5000

Run the Original Windows Application

python focus.py

Note: Website blocking uses Windows system-level functionality and may require administrator privileges. The cloud-hosted dashboard cannot directly modify the hosts file on your personal computer.

Roadmap

- [x] Original Python application
- [x] Flask web server foundation
- [x] Basic web dashboard
- [ ] User authentication
- [ ] Online focus-session synchronization
- [ ] Local agent and online dashboard integration
- [ ] Cloud deployment
- [ ] Analytics dashboard

Project Status

FocusGuard Pro is under active development. Some planned features are not yet implemented.

License

No open-source license has been selected yet. All rights reserved by default.
