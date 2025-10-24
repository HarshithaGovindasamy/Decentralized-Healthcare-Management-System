🏥 Decentralized Healthcare Management System (D-HMS)

Project Title: A Blockchain-Enabled Decentralized Electronic Health Record (D-EHR) System: Addressing Data Security and Interoperability Challenges

🎯 Project Overview

This project is a proof-of-concept for a secure, transparent, and patient-centric healthcare data management system. It leverages Distributed Ledger Technology (DLT) (simulated via Python's Blockchain class with Proof-of-Work) to replace traditional centralized electronic health records (EHRs).

The core goal is to demonstrate how decentralization can enhance data integrity, security, and institutional trust in healthcare.

Aligned Sustainable Development Goals (SDGs)

This project directly contributes to the following UN Sustainable Development Goals:

SDG 3: Good Health and Well-being: By ensuring patient records are immutable and reliable, promoting better diagnostic quality and continuity of care.

SDG 16: Peace, Justice, and Strong Institutions: By establishing a transparent and verifiable ledger, fostering public trust in health institutions, and eliminating single points of failure for data manipulation.

✨ Key Features

Blockchain-Based Integrity: Every patient registration and medical record is sealed into the blockchain via a custom Proof-of-Work (PoW) algorithm, making the data immutable.

Role-Based Access Control: Distinct portals for Patients and Doctors with separate functionalities.

Patient Data Privacy: Patients only see their own filtered transaction history on the ledger.

Doctor Transparency (SDG 16): The Doctor Portal allows viewing the entire shared ledger and includes a mechanism to run a Chain Integrity Check to verify that the entire chain is valid and untampered.

Secure Record Sealing: Doctors can add new patient diagnoses and treatments, which are immediately mined into a new block, generating an audit trail.

🛠️ Technology Stack

Component

Technology

Role

Backend Framework

Python (Flask)

Handles web routes, user sessions, and business logic.

DLT Core

Python Custom Class (blockchain.py)

Implements the Blockchain data structure, Hashing, and Proof-of-Work.

Database

JSON (data.json)

Simple file-based storage for user credentials (Patients & Doctors).

Frontend/UI

HTML5 / Jinja2 / CSS3

Provides a modern, responsive user interface for all portals.

⚙️ Setup and Installation

Prerequisites

Python 3.x installed on your system.

Git installed (if cloning the repository).

Installation Steps

Clone the Repository (If you haven't already):

git clone [https://github.com/HarshithaGovindasamy/Decentralized-Healthcare-Management-System.git](https://github.com/HarshithaGovindasamy/Decentralized-Healthcare-Management-System.git)
cd Decentralized-Healthcare-Management-System


Install Dependencies:
Use the included requirements.txt file to install Flask.

pip install -r requirements.txt


Run the Application:
Start the Flask server.

python app.py


Access the Project:
Open your web browser and navigate to: http://127.0.0.1:5000/

📝 Usage Guide (Demo Credentials)

The system is pre-loaded with demonstration data in data.json.

1. Patient Portal (Login)

URL: /login

Sample Name: Jane Doe

Sample Password: pass

Test: After logging in, you will only see the records tied to your name.

2. Doctor Portal (Login & Record Creation)

URL: /doctor

Sample Name: Dr. Aisha

Sample Password: doc

Test:

Check the Blockchain Integrity Status at the top.

Use the "Add New Medical Record" form to seal a diagnosis for a patient (e.g., John Smith).

Observe that a new block is created and the chain length increases.

3. Verification

After creating a new record, log back in as John Smith to see the new record displayed in their private history, while the Doctor Portal still shows the full, transparent ledger.

📂 File Structure

The project follows a standard Flask directory structure:

Decentralized-Healthcare-Management-System/
├── app.py             # Main Flask application and routing.
├── blockchain.py      # Blockchain class, PoW, hashing, and validation logic.
├── data.json          # Simple user data store (Patients & Doctors).
├── requirements.txt   # Project dependencies (Flask).
└── templates/         # HTML template files for all web pages.
    ├── index.html
    ├── register.html
    ├── login.html
    ├── patient_dashboard.html
    └── doctor_dashboard.html
└── static/            # Static assets (CSS).
    └── style.css
