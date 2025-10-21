# Smart Rural Ambulance System

A web-based IoT solution for monitoring patient vitals and managing ambulance responses in rural areas. This system enables role-based access for patients, ambulance staff, and hospitals, featuring SOS alerts, route optimization, and real-time vital tracking.

## Features

- **Role-based interfaces**: Separate screens for Patient, Ambulance, and Hospital staff
- **Real-time monitoring**: Live patient vitals via Firebase Realtime Database
- **SOS alerting**: Immediate emergency notification to ambulance
- **Route optimization**: Direct ambulance navigation using Google Maps API
- **Live dashboard**: Hospital view of patient vitals when in ambulance

## Architecture

The system uses:
- **Backend**: Flask with WebSocket (SocketIO) for real-time communication
- **Database**: Firebase Realtime Database for patient data storage
- **Maps**: Google Maps API for route optimization
- **Frontend**: Vanilla JavaScript with SocketIO client

## Setup Instructions

### Prerequisites
- Python 3.7+
- Firebase project with Realtime Database
- Google Cloud Platform API key (Maps API enabled)

### Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd smart-rural-ambulance
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure Firebase:
   - Create a Firebase project at https://console.firebase.google.com
   - Enable Realtime Database
   - Download your service account key (firebase-credentials.json) and place it in the project root

4. Configure Google Maps API:
   - Enable the Google Maps APIs at https://console.cloud.google.com/
   - Get an API key and set it in:
     - `app.py` (gmaps = googlemaps.Client(key='YOUR_API_KEY'))
     - `ambulance.html` (replace 'YOUR_API_KEY' in the script tag)

5. Update Firebase URL in `app.py`:
   - Replace 'https://your-project.firebaseio.com' with your actual Firebase Realtime Database URL

### Running the Application

Run the Flask server:
```bash
python app.py
```

Access the application at `http://localhost:5000`

### Usage

1. Open the application and select your role (Patient, Ambulance, or Hospital)
2. As a Patient: Send SOS by clicking the button
3. As Ambulance: Acknowledge alerts, get route directions, and monitor vitals
4. As Hospital: View live vitals when the patient is in the ambulance

## Project Structure

```
/vercel/sandbox/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   ├── role_selection.html # User role selection page
│   ├── patient.html       # Patient interface
│   ├── ambulance.html     # Ambulance dashboard
│   └── hospital.html      # Hospital dashboard
└── README.md              # This file
```

## Demo Data Structure

The Firebase database structure for a patient is:

```json
{
  "patient1": {
    "temperature": 36.7,
    "heartrate": 78,
    "oxygen": 98,
    "lat": 13.0827,
    "lng": 80.2707,
    "alert": false,
    "status": "patient|ambulance|hospital",
    "lastUpdate": "2025-10-21T10:00:00Z"
  }
}
```

## Note on ESP32 Integration

This is a web-based prototype. The ESP32 hardware would typically send sensor data directly to Firebase, allowing multiple devices to update in real-time.

## Future Enhancements

- Wearable sensor integration
- Multi-patient dashboard
- Predictive analytics for health conditions
- Automated ambulance dispatch algorithms

## License

This project is open-source and available under the MIT License.
