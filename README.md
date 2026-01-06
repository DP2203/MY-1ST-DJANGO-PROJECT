# Full Stack Django Twitter Clone

A full-stack web application built with Django, featuring user authentication, tweet creation, editing, and deletion. This project demonstrates a Twitter-like social media platform with Bootstrap for styling.

## Features

- User registration and authentication
- Create, read, update, and delete tweets
- Image upload for tweets
- Responsive design with Bootstrap
- Admin panel for content management
- User-specific tweet management (users can only edit/delete their own tweets)

## Technologies Used

- **Backend**: Django 6.0
- **Database**: SQLite
- **Frontend**: HTML, CSS, Bootstrap 5
- **Image Handling**: Pillow
- **Authentication**: Django's built-in auth system

## Project Structure

```
FULL STACK WITH DJANGO/
├── backend/                 # Main Django project
│   ├── backend/            # Project settings
│   ├── tweet/              # Tweet app
│   │   ├── models.py       # Tweet model
│   │   ├── views.py        # App views
│   │   ├── forms.py        # Forms
│   │   ├── urls.py         # URL patterns
│   │   └── templates/      # HTML templates
│   ├── templates/          # Global templates
│   ├── static/             # Static files (if any)
│   ├── db.sqlite3          # Database
│   ├── manage.py           # Django management script
│   ├── requirements.txt    # Python dependencies
│   └── requirments.txt     # (deprecated, use requirements.txt)
└── chaiheadq/              # Additional Django project (incomplete)
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/full-stack-django-twitter-clone.git
   cd full-stack-django-twitter-clone
   ```

2. **Navigate to the backend project:**
   ```bash
   cd backend
   ```

3. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser and go to:** `http://127.0.0.1:8000/`

## Usage

- **Home Page**: View all tweets
- **Register**: Create a new account
- **Login**: Sign in to your account
- **Create Tweet**: Add a new tweet (requires login)
- **Edit/Delete Tweet**: Modify or remove your own tweets
- **Admin Panel**: Access at `/admin/` (requires superuser credentials)

## API Endpoints

- `/` - Tweet list (home page)
- `/create/` - Create new tweet
- `/edit/<tweet_id>/edit/` - Edit tweet
- `/delete/<tweet_id>/delete/` - Delete tweet
- `/register/` - User registration
- `/accounts/login/` - User login
- `/accounts/logout/` - User logout
- `/admin/` - Django admin panel

## Models

### Tweet
- `user`: ForeignKey to User
- `text`: TextField (max 280 characters)
- `photo`: ImageField (optional)
- `created_at`: DateTimeField (auto_now_add)
- `updated_at`: DateTimeField (auto_now)

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -am 'Add some feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Django documentation
- Bootstrap for UI components
- Python community for excellent libraries