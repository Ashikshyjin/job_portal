# Job Portal Web Application (Flask)

This is a role-based Job Portal web application built using **Flask** and **SQLite**.  
It supports three types of users:

- **Admin** – Can post, edit, and delete jobs and delete users
- **Employer** – Can post jobs
- **Job Seeker** – Can view and apply for jobs only

---

## Features

### Authentication
- User Registration
- Secure Login & Logout
- Password hashing using Werkzeug

### Role-Based Access
| Role | Permissions |
|----|----|
| Admin | Post jobs, edit jobs, delete jobs, delete users |
| Employer | Post jobs |
| Job Seeker | View jobs, apply for jobs |

### Job Management
- Post job listings
- View all jobs on home page
- Apply to jobs (Job Seekers only)

### Database
- SQLite database (`jobportal.db`)
- SQLAlchemy ORM

---

## Project Structure



jobportal/  
│  
├── app.py  
├── jobportal.db  
├── requirements.txt  
├── README.md  
│  
├── templates/  
│ ├── base.html  
│ ├── login.html  
│ ├── register.html  
│ ├── jobs.html  
│ ├── post_job.html  
│ ├── admin.html  
│ └── edit_job.html  
│  
└── static/  
└── style.css

## Default Roles

During registration, select one of:

-   `admin`
    
-   `employer`
    
-   `jobseeker`

## Technologies Used

-   Python 3
    
-   Flask
    
-   Flask-SQLAlchemy
    
-   SQLite
    
-   HTML5 / Jinja2
    
-   Bootstrap 5
    
-   CSS

## Notes

-   Only  **Admin & Employer**  can post jobs
    
-   Only  **Job Seekers**  can apply for jobs
    
-   Admin cannot delete their own account

----------

