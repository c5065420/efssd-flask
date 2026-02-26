# This code imports the Flask library and some functions from it.
from flask import Flask, render_template,request, redirect, url_for, flash

# Create a Flask application instance
app = Flask(__name__)

# Global variable for site name: Used in templates to display the site name
siteName = "SHU EFSSD Module"
# Set the site name in the app context
@app.context_processor
def inject_site_name():
    return dict(siteName=siteName)

# Routes
#===================
# These define which template is loaded, or action is taken, depending on the URL requested
#===================
# Home Page
@app.route('/')
def index():
    # This defines a variable 'studentName' that will be passed to the output HTML
    studentName = "Oladapo Onayemi"
    # Render HTML with the name in a H1 tag
   # return f"<h1>Hello, {studentName}!</h1>"
    return render_template('index.html', title="Welcome", username=studentName)

@app.route('/about')
def about():
    # Render HTML with the name in a H1 tag
    #return f"<h1>About Flask!</h1><p>It is easy to create new routes</p>"
    return render_template('about.html', title="About EFSSD")

@app.route('/about/<myname>')
def aboutName(myname):
    # Render HTML with the name in H1 tag
    return f"<h1>About {myname}!<h1/> <p>It is easy to create a new route, thanks to Jacky!<p/> <p> WHAT IS MY NAME? {myname}<p/>"

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # 1. Capture the data from the form
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # 2. Process the data (For now, we'll just print it to your terminal)
        print(f"New Message from {name} ({email}): {message}")

        # 3. Add a success message (optional, requires {% with messages... %} in base.html)
        # flash("Thanks! Your message has been sent.")

        # 4. Redirect back to the contact page or a 'thank you' page
        return redirect(url_for('contact'))

    # If it's a GET request, just show the page
    return render_template('contact.html', title="Contact Us")

# Run application
#=========================================================
# This code executes when the script is run directly.
if __name__ == '__main__':
    print("Starting Flask application...")
    print("Open Your Application in Your Browser: http://localhost:81")
    # The app will run on port 81, accessible from any local IP address
    app.run(host='0.0.0.0', port=81, debug=True)
