# User Profile Card Generator (Flask)

## Run it
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000

## How it works
1. `GET /` shows the form (`templates/index.html`).
2. The form sends a `POST` to `/` with `name`, `bio`, `image_url`.
3. `app.py` reads `request.form`, validates it, and either
   - re-renders the form with error messages, or
   - passes a `profile` dict to `templates/profile.html`, which renders the card.
