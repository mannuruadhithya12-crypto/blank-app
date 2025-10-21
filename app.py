from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO
import firebase_admin
from firebase_admin import credentials, db
import googlemaps
from datetime import datetime
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'
socketio = SocketIO(app, async_mode='eventlet')

# Firebase setup
cred = credentials.Certificate('/vercel/sandbox/firebase-credentials.json')  # You'll need to add your Firebase credentials file
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://your-project.firebaseio.com'  # Replace with your Firebase URL
})

# Google Maps API setup
gmaps = googlemaps.Client(key='your_google_maps_api_key')  # Replace with your API key

# Firebase reference
ref = db.reference('/patients')

# Patient IDs for demo
patient_id = 'patient1'

@app.route('/')
def index():
    return render_template('role_selection.html')

@app.route('/patient')
def patient():
    return render_template('patient.html')

@app.route('/ambulance')
def ambulance():
    return render_template('ambulance.html')

@app.route('/hospital')
def hospital():
    return render_template('hospital.html')

@socketio.on('connect')
def handle_connect():
    print('Client connected')

@socketio.on('join')
def handle_join(data):
    role = data['role']
    socketio.join_room(room=role, namespace='/')
    print(f'User joined {role}')

@socketio.on('send_sos')
def handle_send_sos():
    ref.child(patient_id).update({
        'alert': True,
        'lastUpdate': datetime.utcnow().isoformat() + 'Z'
    })
    socketio.emit('sos_alert', room='ambulance', namespace='/')

@socketio.on('get_vitals')
def handle_get_vitals():
    vitals = ref.child(patient_id).get() or {}
    socketio.emit('update_vitals', vitals)

@socketio.on('acknowledge_alert')
def handle_acknowledge_alert(data):
    ambulance_lat = data['lat']
    ambulance_lng = data['lng']
    patient_data = ref.child(patient_id).get() or {}
    patient_lat = patient_data.get('lat', 0)
    patient_lng = patient_data.get('lng', 0)
    
    # Get route
    directions = gmaps.directions(
        (ambulance_lat, ambulance_lng),
        (patient_lat, patient_lng),
        mode='driving'
    )
    
    socketio.emit('route_data', {
        'route': directions[0]['overview_polyline']['points'] if directions else None
    })

@socketio.on('patient_in_ambulance')
def handle_patient_in_ambulance():
    ref.child(patient_id).update({'status': 'ambulance'})

@socketio.on('patient_arrived_hospital')
def handle_patient_arrived_hospital():
    ref.child(patient_id).update({
        'status': 'hospital',
        'alert': False
    })

if __name__ == '__main__':
    socketio.run(app, debug=True)
