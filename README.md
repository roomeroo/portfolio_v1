# Portfolio - Django

Personal portfolio website built with Django showcasing my projects and skills.

## Features

- **Home Page**: Introduction with social media links and technology stack
- **About Me**: Detailed profile with education, experience, and technical skills
- **Projects**: Showcase of personal projects with links to live demos and code
- **Contact**: Contact form with email integration

## Technologies

- **Backend**: Django 5.2.7
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite3
- **Email**: Django Email Backend (Console for development)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd portfolio_django
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Open your browser and navigate to `http://localhost:8000`

## Configuration

### Email Settings

The contact form sends emails to the address configured in `portfolio/settings.py`:

```python
CONTACT_EMAIL = 'your_email@example.com'
```

By default, emails are displayed in the console during development. For production, configure SMTP settings.

## Screenshots

### Home Page

![Home Page](static/caps/index.png)

### About Me

![About Me](static/caps/about-me.png)

### Projects

![Projects](static/caps/projects.png)

### Contact

![Contact](static/caps/contact.png)

## Project Structure

```
portfolio_django/
├── portfolio/
│   ├── forms.py          # Contact form
│   ├── settings.py       # Django settings
│   ├── urls.py           # URL configuration
│   └── views.py          # View functions
├── static/
│   ├── caps/             # Screenshots
│   ├── css/              # Stylesheets
│   └── adrian.jpg        # Profile image
├── templates/
│   ├── about.html        # About me page
│   ├── base.html         # Base template
│   ├── contact.html      # Contact page
│   ├── index.html        # Home page
│   ├── projects.html     # Projects page
│   └── includes/
│       └── header.html   # Navigation header
├── requirements.txt      # Python dependencies
└── manage.py            # Django management script
```

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Superuser
```bash
python manage.py createsuperuser
```

## License

This project is open source and available under the MIT License.

## Author

**Adrián Romero Maldonado**

- GitHub: [@roomeroo](https://github.com/roomeroo)
- LinkedIn: [Adrián Romero Maldonado](https://www.linkedin.com/in/adrian-romero-maldonado-677b35372/)

---

