# KitabFlow - Library Management System

**KitabFlow** is a comprehensive, modern Library Management System built with the **Django** framework. It is designed to help library owners and book sellers manage their inventory, track sales and rentals, and categorize books efficiently, all within a stunning, user-friendly interface.

## ✨ Key Features & Implementation Details

This project has been meticulously crafted to provide a premium experience. Below are the detailed features and architectural highlights:

### 1. Modern Glassmorphism UI 🎨
- **Visual Excellence**: The interface utilizes a cutting-edge **Glassmorphism** design pattern, featuring translucent layers, background blurs, and vibrant gradients.
- **Fully Responsive**: Optimized for all screen sizes, from large desktop monitors to tablets and mobile phones.
- **Interactive Elements**: Subtle micro-animations and hover effects (using CSS transitions and transforms) provide immediate feedback and a "living" feel to the application.
- **Sidebar Navigation**: A dynamic sidebar that provides quick access to categories and main pages.

### 2. Intelligent Dashboard & Real-time Analytics 📊
- **Dynamic Statistics**: The dashboard provides an instant overview of library health:
    - **Total Books**: Total count of all items in the inventory.
    - **Books for Sale/Sold**: Tracking books designated for purchase.
    - **Rental Tracking**: Monitoring books currently available for or out on rent.
- **Financial Analytics**: Automated calculation of **Total Profit**, summing up revenue from both sold books and rental fees.
- **Live Counters**: Status badges that update dynamically based on the current database state.

### 3. Comprehensive Book Management (CRUD) 📚
- **Inventory Control**: Full Create, Read, Update, and Delete (CRUD) operations for books.
- **Rich Metadata**: Store detailed information for every book:
    - Title and Author.
    - Cover Images and Author Photos.
    - Page Count.
    - Pricing (Sale price vs. Rental price).
    - Rental Duration (in days).
    - Availability Status (Available, Rental, Sold).
- **Detail View**: A dedicated, beautifully styled page for viewing the full details of any individual book.

### 4. Advanced Categorization System 🏷️
- **Dynamic Categories**: Users can create, rename, and delete book categories on the fly.
- **Book Counting**: The system automatically calculates and displays the number of books belonging to each category in the sidebar and management pages.
- **Database Integrity**: Uses Django's `PROTECT` on-delete behavior to ensure categories with active books cannot be accidentally deleted.

### 5. Smart Search & Filtering 🔍
- **Live Search**: Integrated search bar on the index and books pages allowing users to filter the entire collection by **Book Title** or **Author Name** instantly.
- **Category Filtering**: Seamlessly filter the library view to show books only from a specific category.

### 6. Robust Backend Architecture ⚙️
- **Django Powered**: Built on Python's most secure and scalable web framework.
- **Clean Model Design**: Optimized database schema using relational models (`Book` linked to `Category`).
- **Form Validation**: Uses Django Forms for secure and validated data entry for both books and categories.
- **Optimized Queries**: Uses `select_related` and `annotate` to ensure the application remains fast even with large datasets.

---

## 🚀 Technology Stack

- **Core Framework:** Python 3.x & Django.
- **Database:** SQLite3 (Scalable to PostgreSQL/MySQL).
- **Frontend Logic:** JavaScript (ES6+).
- **Styling:** Custom Vanilla CSS3 (Glassmorphism & Flexbox/Grid).
- **Media Handling**: Django File Storage for book covers and author images.

---

## 🛠️ Installation & Setup

Follow these steps to get KitabFlow running on your local machine:

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   ```

2. **Create a Virtual Environment (Optional but Recommended)**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Django**:
   ```bash
   pip install django
   pip install pillow  # Required for image handling
   ```

4. **Apply Database Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a Superuser (For Admin Access)**:
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the Development Server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the App**:
   Navigate to `http://127.0.0.1:8000/` in your web browser.

---

## 📁 Project Structure

- `lms/`: Project configuration and settings.
- `lms_app/`: Core application logic (Models, Views, Forms, URLs).
- `static/`: Custom CSS, JavaScript, and static assets.
- `media/`: Uploaded book covers and author photos.
- `templates/`: HTML5 templates organized by component and page.

---
*Developed with a focus on combining aesthetic beauty with functional power for modern library management.*
