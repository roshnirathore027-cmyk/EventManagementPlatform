\# Event Management Platform



\## Project Overview



The Event Management Platform is a web-based application developed using Django. It allows organizations to register, manage their profiles, and create and manage events through a user-friendly dashboard.



Each organization can manage its own events securely.



\## Features



\- Organization Registration

\- User Login and Logout

\- Organization Dashboard

\- Organization Profile Management

\- Create New Events

\- View Event Details

\- Edit Existing Events

\- Delete Events

\- Upload Organization Logo

\- Upload Event Banners

\- Form Validation

\- Organization-wise Data Isolation

\- Secure Authentication



\## Technologies Used



\- \*\*Backend:\*\* Python, Django

\- \*\*Frontend:\*\* HTML, CSS

\- \*\*Database:\*\* SQLite (if using Django's default database)

\- \*\*Tools:\*\* Visual Studio Code, PowerShell



\## Project Structure



```text

EventManagementPlatform/

│

├── events/

│   ├── migrations/

│   ├── templates/

│   │   └── events/

│   ├── models.py

│   ├── views.py

│   ├── urls.py

│   └── admin.py

│

├── media/

├── templates/

├── manage.py

└── README.md

```



\## Installation and Setup



\### 1. Clone or Download the Project



Download the project to your local system.



\### 2. Create a Virtual Environment



```bash

python -m venv venv

```



\### 3. Activate Virtual Environment



For Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate

```



\### 4. Install Dependencies



```bash

python -m pip install django pillow

```



\### 5. Apply Migrations



```bash

python manage.py makemigrations

python manage.py migrate

```



\### 6. Run the Development Server



```bash

python manage.py runserver

```



\### 7. Open in Browser



```text

http://127.0.0.1:8000/

```



\## How It Works



1\. Organizations register using their details.

2\. Registered users log in to access their dashboard.

3\. Organizations can create and manage their events.

4\. Event information and uploaded banners are displayed on the dashboard.

5\. Each organization can access and manage only its own events.



\## Project Objective



The main objective of this project is to simplify event management by providing organizations with a centralized platform to create, update, view, and manage their events efficiently.



\## Future Enhancements



\- Event Search and Filtering

\- Event Registration for Participants

\- Email Notifications

\- Event Calendar

\- Advanced Reporting and Analytics



\---



\*\*Project:\*\* Event Management Platform  

\*\*Framework:\*\* Django  

\*\*Language:\*\* Python

## Demo Video

[Watch Project Demo](https://drive.google.com/file/d/1ZzBO46_HU9b6h0_vA6xZ-azpfwYZYsMV/view?usp=sharing)

