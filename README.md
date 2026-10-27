# PyCommerce - Full-Stack E-Commerce Application

PyCommerce is a full-stack web application built with Python and Django for the WGU Software Engineering Capstone (D424). It features a complete user authentication system, a dynamic product catalog, a shopping cart, and a robust order management backend.

## Tech Stack
- **Backend:** Python, Django
- **Database:** SQLite (Relational)
- **Frontend:** HTML5, Bootstrap 5 (via CDN), Django Template Engine
- **Version Control:** Git & GitHub

## Core Features

**1. Object-Oriented Programming (OOP)**
- **Inheritance:** PhysicalProduct and DigitalProduct inherit from the base Product model.
- **Polymorphism:** The get_final_price() method is overridden in subclasses to apply shipping costs for physical goods and a 10% discount for digital goods. 
- **Encapsulation:** Business logic (like calculating order totals) is encapsulated within the model classes.

**2. Secure CRUD Operations**
- Administrators can Create, Read, Update, and Delete products and view all orders via the built-in Django Admin Panel.
- Role-based access control ensures only staff can access the Admin Panel and global Sales Report.

**3. Search & Filtering**
- Users can search products by name or description.
- A dynamic filter allows users to toggle between All Products, Physical Products, and Digital Products.

**4. Reporting & Data Grouping**
- A parent-child database relationship (CustomerOrder and OrderItem) groups multiple purchased items under a single timestamped receipt.
- Users can view their own specific receipts, while admins can view a global sales report.

**5. Security & Validation**
- Built-in user authentication (Registration, Login, Logout).
- CSRF protection on all forms.
- Django form validation ensures data integrity.

## Setup Instructions

To run this project locally:

1. Clone the repository:
   git clone https://github.com/BemRiveraDev/pycommerce.git
   cd pycommerce

2. Create and activate a virtual environment:
   python -m venv .venv
   source .venv/bin/activate  (On Windows use: .venv\Scripts\activate)

3. Install dependencies:
   pip install -r requirements.txt

4. Run database migrations:
   python manage.py migrate

5. (Optional) Seed the database with 50 fake products:
   python manage.py seed_products

6. Create a superuser (Admin) account:
   python manage.py createsuperuser

7. Start the development server:
   python manage.py runserver

8. Navigate to http://127.0.0.1:8000/ in your browser.