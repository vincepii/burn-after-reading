from flask import Flask, render_template, request, url_for, redirect
import database
import uuid

# Initialize the Flask app
app = Flask(__name__)

# Initialize the database (creates the file and table if they don't exist)
database.init_db()

@app.route('/')
def home():
    """Renders the main page with the form to create a new secret."""
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit_secret():
    """Handles the form submission, saves the secret, and shows the result link."""
    # Get the secret text from the form's <textarea>
    secret_text = request.form.get('secret_text')

    if not secret_text:
        # If the form is empty, just redirect back to the home page
        return redirect(url_for('home'))

    # Generate a new, random, unique ID for this secret
    secret_id = uuid.uuid4().hex

    # Save the ID and the secret text to the database
    database.save_secret(secret_id, secret_text)

    # Generate the full, shareable link for the secret
    secret_link = url_for('show_secret', secret_id=secret_id, _external=True)

    # Render the result page and pass the link to it
    return render_template('result.html', link=secret_link)

@app.route('/secret/<secret_id>')
def show_secret(secret_id):
    """
    Displays a secret for a given ID, then "burns" it from the database.
    """
    # Attempt to retrieve and delete the secret from the database
    secret_text = database.get_and_delete_secret(secret_id)

    if secret_text:
        # If a secret was found, show it to the user
        return render_template('view_secret.html', secret=secret_text)
    else:
        # If no secret was found (it was already burned or never existed),
        # show the "not found" page.
        return render_template('not_found.html')

if __name__ == '__main__':
    # host='0.0.0.0' makes the server accessible on your local network
    # debug=True allows for auto-reloading when you save code changes
    app.run(host='0.0.0.0', port=5001, debug=True)
