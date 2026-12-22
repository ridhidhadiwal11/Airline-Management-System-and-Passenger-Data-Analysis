from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
from bson.objectid import ObjectId
from twilio.rest import Client

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Add a secret key for flash messages

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['airline_database']
collection = db['airline_data']

# Twilio configuration
TWILIO_SID = 'ACf6474e4b5262d54f3f4317e63ea65cf0'
TWILIO_AUTH_TOKEN = '61bd21136b1ef9dfe9b560dba6440412'
TWILIO_VIRTUAL_NUMBER = '+18777804236'
TWILIO_VERIFIED_NUMBER = '+91703887062'

# Twilio Client setup
twilio_client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

# Function to convert ObjectId to string
def convert_to_serializable(data):
    """Convert MongoDB documents to a serializable format."""
    for document in data:
        document['_id'] = str(document['_id'])  # Convert ObjectId to string
    return data

# Define routes
@app.route('/', methods=['GET', 'POST'])
def index():
    search_column = request.args.get('column')
    search_value = request.args.get('search')
    page = request.args.get('page', 1, type=int)
    per_page = 10

    query = {}
    if search_column and search_value:
        query[search_column] = {"$regex": search_value, "$options": "i"}

    data = list(collection.find(query).skip((page - 1) * per_page).limit(per_page))
    total_records = collection.count_documents(query)

    return render_template('index.html', data=data, page=page, total_records=total_records, per_page=per_page, 
                           search_column=search_column, search_value=search_value)

# Visualization route
@app.route('/visualize', methods=['GET'])
def visualize():
    search_column = request.args.get('column')
    search_value = request.args.get('search')

    # Query similar to the search
    query = {}
    if search_column and search_value:
        query[search_column] = {"$regex": search_value, "$options": "i"}
    
    # Fetch the filtered records (limit to 10)
    data = list(collection.find(query).limit(10))

    # Convert ObjectId to string
    data = convert_to_serializable(data)  # Convert before passing to template

    return render_template('visualization.html', data=data)

# Route for sending notifications
@app.route('/send_notification', methods=['POST'])
def send_notification():
    # Extract passenger details from the form
    passenger_id = request.form['passenger_id']
    first_name = request.form['first_name']
    last_name = request.form['last_name']
    gender = request.form['gender']
    age = request.form['age']
    nationality = request.form['nationality']
    airport_name = request.form['airport_name']

    # Construct the message body
    message_body = (f"Passenger Info:\nID: {passenger_id}\n"
                    f"Name: {first_name} {last_name}\n"
                    f"Gender: {gender}\nAge: {age}\n"
                    f"Nationality: {nationality}\nAirport: {airport_name}")

    # Send SMS via Twilio
    try:
        message = twilio_client.messages.create(
            body=message_body,
            from_=TWILIO_VIRTUAL_NUMBER,
            to=TWILIO_VERIFIED_NUMBER
        )
        flash("Notification sent successfully!", "success")  # Flash success message
    except Exception as e:
        flash(f"Failed to send notification: {e}", "danger")  # Flash error message

    return redirect(url_for('index'))

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
