# User Profile Card Generator

A small Flask web app where users enter their name, bio and an image URL. The backend handles the POST request, validates the data, and returns a formatted profile card.

This project focuses on **handling POST requests** and **passing data between the backend and the UI**.

## Features

- Form with name, bio and image URL fields
- Server-side validation with clear error messages (input is kept when there are errors)
- Profile card rendered from data passed by the backend
- Initials avatar shown when no image is given or the image link is broken
- Safe output: Jinja2 auto-escapes all user input
- Responsive layout with light and dark mode support

## Tech Stack

- Python 3
- Flask
- Jinja2 templates
- HTML and CSS

## Project Structure

```
profile_card_app/
├── app.py                 # Flask app: routes, validation
├── requirements.txt
├── static/
│   └── style.css          # Styling
└── templates/
    ├── base.html          # Shared layout
    ├── index.html         # Input form
    └── profile.html       # Profile card
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. (Optional) Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## How It Works

1. `GET /` shows the empty form (`index.html`).
2. The form sends a `POST` request to `/` with `name`, `bio` and `image_url`.
3. `app.py` reads the values from `request.form` and validates them:

   | Field | Rule |
   |-------|------|
   | Name | Required, up to 60 characters |
   | Bio | Optional, up to 300 characters |
   | Image URL | Optional, must start with `http://` or `https://` |

4. If validation fails, the form is shown again with error messages.
5. If it passes, a `profile` dictionary is passed to `profile.html`, which renders the card.

```python
profile = {
    "name": name,
    "bio": bio or "No bio added yet.",
    "image_url": image_url,
    "initials": "AL",
}
return render_template("profile.html", profile=profile)
```

## Usage Example

| Field | Value |
|-------|-------|
| Name | Ada Lovelace |
| Bio | Mathematician and the first computer programmer. |
| Image URL | https://example.com/photo.jpg |

Clicking **Create card** displays a card with the photo (or initials), name and bio.

## Possible Improvements

- Save profiles to a database (SQLite) and give each a shareable URL
- Add file upload instead of an image URL
- Add a JSON endpoint (`/api/profile`) for a React or other JavaScript frontend
- Add CSRF protection with Flask-WTF

## License

MIT
