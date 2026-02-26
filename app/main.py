"""FastAPI backend for AI-Driven Disaster Response Auto-Deployment System demo."""

from datetime import datetime
from math import radians, sin, cos, sqrt, atan2
from random import randint
from typing import Dict, List

from fastapi import FastAPI
from pydantic import BaseModel, Field

# Create FastAPI app instance with metadata for API docs.
app = FastAPI(
    title="AI-Driven Disaster Response Auto-Deployment System",
    description="Demo-friendly API for disaster response workflows and DevOps deployment.",
    version="1.0.0",
)

# In-memory storage for demo purposes (no database required).
request_count = 0
disaster_events: List[Dict] = []
sms_logs: List[Dict] = []

# Predefined shelter list that can be returned as API response.
SHELTERS = [
    {"id": 1, "name": "Community Hall Shelter", "pincode": "560001", "lat": 12.9716, "lon": 77.5946},
    {"id": 2, "name": "City School Relief Camp", "pincode": "560034", "lat": 12.9352, "lon": 77.6245},
    {"id": 3, "name": "Metro Stadium Safe Zone", "pincode": "560068", "lat": 12.9100, "lon": 77.6400},
]

# Basic pincode coordinates used to compute nearest shelter.
PINCODE_GEO = {
    "560001": (12.9716, 77.5946),
    "560034": (12.9352, 77.6245),
    "560068": (12.9100, 77.6400),
    "560100": (12.8456, 77.6603),
}


class HelpRequest(BaseModel):
    """Payload for user help requests."""

    name: str = Field(..., min_length=2, description="Person requesting help")
    pincode: str = Field(..., min_length=6, max_length=6, description="6-digit location pincode")


class LoadSpikeRequest(BaseModel):
    """Payload to simulate a sudden traffic spike."""

    amount: int = Field(10, ge=1, le=1000, description="How many synthetic requests to add")


def _inc_request_count() -> None:
    """Increment global request counter for each endpoint hit."""

    global request_count
    request_count += 1


def _distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Return approximate distance in kilometers using Haversine formula."""

    earth_radius_km = 6371
    d_lat = radians(lat2 - lat1)
    d_lon = radians(lon2 - lon1)
    a = sin(d_lat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(d_lon / 2) ** 2
    return 2 * earth_radius_km * atan2(sqrt(a), sqrt(1 - a))


def _nearest_shelter(user_pincode: str) -> Dict:
    """Compute nearest shelter using pincode coordinates."""

    default_coords = (12.9716, 77.5946)
    user_lat, user_lon = PINCODE_GEO.get(user_pincode, default_coords)

    nearest = min(
        SHELTERS,
        key=lambda shelter: _distance_km(user_lat, user_lon, shelter["lat"], shelter["lon"]),
    )
    distance = _distance_km(user_lat, user_lon, nearest["lat"], nearest["lon"])
    return {**nearest, "distance_km": round(distance, 2)}


@app.get("/health")
def health_check() -> Dict:
    """Health endpoint for Kubernetes liveness/readiness checks."""

    _inc_request_count()
    return {"status": "ok", "service": "disaster-response-api"}


@app.post("/trigger-disaster")
def trigger_disaster() -> Dict:
    """Simulate disaster detection and log the event."""

    _inc_request_count()
    event = {
        "event_id": len(disaster_events) + 1,
        "type": "flood-alert",
        "status": "detected",
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    disaster_events.append(event)
    print(f"[DISASTER EVENT] {event}")
    return {"message": "Disaster event simulated successfully", "event": event}


@app.get("/shelters")
def get_shelters() -> Dict:
    """Return static list of available shelters."""

    _inc_request_count()
    return {"shelters": SHELTERS, "count": len(SHELTERS)}


@app.post("/request-help")
def request_help(payload: HelpRequest) -> Dict:
    """Accept help request, find nearest shelter, and simulate SMS response."""

    _inc_request_count()
    nearest = _nearest_shelter(payload.pincode)
    sms = {
        "to": payload.name,
        "pincode": payload.pincode,
        "message": f"Hello {payload.name}, proceed to {nearest['name']} ({nearest['distance_km']} km away).",
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    sms_logs.append(sms)
    print(f"[SMS SIMULATION] {sms}")
    return {"message": "Help request received", "nearest_shelter": nearest, "sms_status": "simulated"}


@app.get("/sms-logs")
def get_sms_logs() -> Dict:
    """Expose simulated SMS messages for demo visibility."""

    _inc_request_count()
    return {"messages": sms_logs, "count": len(sms_logs)}


@app.get("/metrics")
def metrics() -> Dict:
    """Return simulated CPU metric + request/disaster counters."""

    _inc_request_count()
    return {
        "cpu_percent_simulated": randint(25, 95),
        "request_count": request_count,
        "disaster_event_count": len(disaster_events),
        "sms_count": len(sms_logs),
    }


@app.post("/simulate-load")
def simulate_load(payload: LoadSpikeRequest) -> Dict:
    """Increase request counter to emulate sudden traffic spikes."""

    global request_count
    request_count += payload.amount
    return {
        "message": "Load spike simulated",
        "added_requests": payload.amount,
        "new_request_count": request_count,
    }
