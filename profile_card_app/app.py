from flask import Flask, render_template, request
from urllib.parse import urlparse

app = Flask(__name__)


def is_valid_image_url(url):
    """Accept only http/https URLs that have a host."""
    parsed = urlparse(url)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # 1. Read the form data sent by the browser
        name = request.form.get("name", "").strip()
        bio = request.form.get("bio", "").strip()
        image_url = request.form.get("image_url", "").strip()

        # 2. Validate it
        errors = {}
        if not name:
            errors["name"] = "Enter your name."
        elif len(name) > 60:
            errors["name"] = "Keep your name under 60 characters."
        if len(bio) > 300:
            errors["bio"] = "Keep your bio under 300 characters."
        if image_url and not is_valid_image_url(image_url):
            errors["image_url"] = "Enter a full link starting with http:// or https://"

        # 3a. Problems: show the form again with messages and the user's input
        if errors:
            return render_template(
                "index.html",
                errors=errors,
                form={"name": name, "bio": bio, "image_url": image_url},
            )

        # 3b. All good: pass the cleaned data to the profile template
        profile = {
            "name": name,
            "bio": bio or "No bio added yet.",
            "image_url": image_url,
            "initials": "".join(w[0] for w in name.split()[:2]).upper(),
        }
        return render_template("profile.html", profile=profile)

    # GET: show an empty form
    return render_template("index.html", errors={}, form={})


if __name__ == "__main__":
    app.run(debug=True)
