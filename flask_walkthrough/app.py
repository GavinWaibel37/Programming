# app.py - Medina Dog Grooming
# # NEW: also get request from Flask
from flask import Flask, render_template, request
app = Flask(__name__)

# The services the shop sells. Each service is a dictionary
# with a name and a price.
# The variable is in ALL CAPS to show it's set once and shared by every route.
SERVICES = [
    {"name": "Bath", "price": 40},
    {"name": "Haircut", "price": 65},
    {"name": "Nail trim", "price": 15},
]

@app.route("/")
def home():
    # NEW: request.args holds the query string from the address bar.
    # If the address ends in ?pet=Biscuit, this gets "Biscuit".
    # If there's no pet in the address, use "friend" instead.
    pet = request.args.get("pet", "friend")
    # NEW: pet=pet sends the value to the template.
    # Left side: the placeholder name in the template, {{ pet }}
    # Right side: the Python variable that holds the value
    return render_template("home.html", pet=pet)

@app.route("/about")
def about():
    return render_template("about.html")

# GET shows the form. POST checks the form and shows the result.
@app.route("/checkin", methods=["GET", "POST"])
def checkin():
    # POST means the customer clicked Check In
    if request.method == "POST":
        # Get what was typed. The "" means "use an empty string if it's missing."
        # .strip() removes spaces from the start and end,
        # so a name that's only spaces counts as empty.
        owner = request.form.get("owner", "").strip()
        pet = request.form.get("pet", "").strip()
        service = request.form.get("service", "")
        # Check 1: was a name typed in?
        if owner == "":
            return render_template("error.html", message="Please enter your name.")
        # Check 2: was a pet's name typed in?
        if pet == "":
            return render_template("error.html", message="Please enter your pet's name.")
        # Check 3: is the service one the shop really sells?
        # Go through the SERVICES list and look for a matching name.
        valid_service = False
        for s in SERVICES:
            if s["name"] == service:
                valid_service = True        
        if not valid_service:
            return render_template("error.html", message="Please pick a service from the list.")
        # Everything checked out. Show the thank-you page.
        return render_template("thanks.html", owner=owner, pet=pet, service=service)
    # GET means someone just opened the page. Show the form.
    return render_template("checkin.html", services=SERVICES)

# NEW: the form is sent here when the customer clicks Check In
@app.route("/thanks", methods=["POST"])
def thanks():
    # Each key matches a name="..." in checkin.html
    owner = request.form.get("owner")
    pet = request.form.get("pet")
    service = request.form.get("service")
    return render_template("thanks.html", owner=owner, pet=pet, service=service)

@app.route("/services")
def services():
    # Send the whole list to the template
    return render_template("services.html", services=SERVICES)

def main():
    app.run(debug=True)

if __name__ == "__main__":
    main()