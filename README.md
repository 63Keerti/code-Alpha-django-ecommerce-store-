# 🛒 Django E-Commerce Store

A full-stack E-Commerce Web Application developed using **Python, Django, HTML, CSS, JavaScript, and MySQL**. This project provides an online shopping platform where users can browse products, manage shopping carts, and place orders.

## 🚀 Features

- **User Authentication:** User registration, login, and logout.
- **Product Management:** Browse products and view product details.
- **Shopping Cart:** Add products, update quantities, and remove items.
- **Checkout:** Place orders with stock validation.
- **Order History:** View previously placed orders.
- **Database Integration:** MySQL database using Django ORM.
- **Admin Panel:** Manage application data through Django Admin.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django 4.2 | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| MySQL / MariaDB | Database |
| Bootstrap | Responsive UI components, if included |

## 📂 Project Structure

```text
Task_1_Ecommerce_Store/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── store/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/django-ecommerce-store.git
cd django-ecommerce-store
```

### 2. Create a Virtual Environment

```bash
py -m venv venv
```

### 3. Activate Virtual Environment

**Windows CMD:**

```cmd
venv\Scripts\activate.bat
```

### 4. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure the Database

Create a MySQL database named:

```sql
CREATE DATABASE task_suite;
```

Create a `.env` file in the project root and configure:

```env
DB_ENGINE=mysql
DB_NAME=task_suite
DB_USER=root
DB_PASSWORD=
DB_HOST=127.0.0.1
DB_PORT=3306
DJANGO_SECRET_KEY=your-secret-key
DEBUG=True
```

Update the database credentials according to your local MySQL configuration.

### 6. Apply Migrations

```bash
py manage.py migrate
```

### 7. Create an Admin Account

```bash
py manage.py createsuperuser
```

### 8. Run the Development Server

```bash
py manage.py runserver
```

Open your browser:

- Website: http://127.0.0.1:8000/
- Admin Panel: http://127.0.0.1:8000/admin/

## 🔐 Security

- Django authentication system.
- Password hashing through Django.
- Environment variables for sensitive configuration.
- Database-backed application data.

## 📌 Project Purpose

This project was developed to demonstrate full-stack web development skills, database integration, user authentication, and e-commerce application functionality.

## 👩‍💻 Developer

**Keerti S N Nalatwad**

- GitHub: https://github.com/63Keerti

## 📄 License

This project is created for educational and portfolio purposes.
