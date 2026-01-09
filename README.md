# IGNOU Notes Hub

A modern, clean study platform for IGNOU students featuring comprehensive notes, progress tracking, and practice questions.

🌐 **Live Demo**: [https://ignouaiexplains.pythonanywhere.com/](https://ignouaiexplains.pythonanywhere.com/)

## Features

- **📚 Comprehensive Study Materials**: Access organized notes and previous year question papers
- **📊 Progress Tracking**: Visual progress tracking with completion percentages and study time
- **🔐 Secure Authentication**: Google OAuth login for quick and safe access
- **📱 Responsive Design**: Clean, modern UI that works on all devices
- **⚡ Fast Performance**: Optimized for speed with minimal loading times
- **🎯 User-Friendly**: Intuitive navigation and clean interface

## Tech Stack

- **Backend**: Django 6.0, Python 3.12
- **Frontend**: Tailwind CSS, Plus Jakarta Sans font
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Authentication**: Django Allauth with Google OAuth
- **Deployment**: PythonAnywhere

## Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd mysite
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

## Project Structure

```
mysite/
├── accounts/          # User authentication & dashboard
├── core/             # Homepage & core functionality  
├── notes/            # Study materials & content
├── static/           # CSS, JS, images
├── templates/        # HTML templates
├── notes_content/    # Markdown study materials
└── manage.py
```

## Key Models

- **Subject**: Study subjects with icons and metadata
- **ContentBlock**: Individual notes and question papers
- **UserProgress**: Track user completion and study time
- **ReadingSession**: Daily study session tracking

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Contact

For questions or support, please open an issue on GitHub.