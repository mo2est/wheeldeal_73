# WHEELDEAL_73

Django-based marketplace for wheels and automotive parts.

## Features

- Product catalog with categories and subcategories
- Advertisement management system
- User authentication and profiles
- Admin panel for content management
- Responsive design with Bootstrap
- Image upload and management
- Price formatting with thousand separators

## Technology Stack

- **Backend**: Django 4.2.7
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **Database**: SQLite
- **Admin**: Django Admin Panel

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/WHEELDEAL_73.git
cd WHEELDEAL_73
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create superuser:
```bash
python manage.py createsuperuser
```

6. Run development server:
```bash
python manage.py runserver
```

## Project Structure

```
WHEELDEAL_73/
├── core/           # Core application
├── products/       # Products and advertisements
├── users/          # User management
├── orders/         # Order management
├── templates/      # HTML templates
├── static/         # Static files (CSS, JS, images)
├── media/          # User uploaded files
└── wheeldeal_73/  # Django settings
```

## Admin Panel

Access the admin panel at `/admin/` after creating a superuser.

## License

This project is private and proprietary.
