
from fastapi import FastAPI
from pydantic import BaseModel
from queue import Queue
from threading import Thread
import time
import uuid

app = FastAPI(title="LibSeat Booking API")

# Store booking records
bookings = {}

# Background processing queue
booking_queue = Queue()


class BookingRequest(BaseModel):
    student_id: int
    seat_id: int
    time_slot: str


def process_confirmation(booking_id, booking_data):
    """Simulate booking confirmation processing."""
    time.sleep(0.3)

    bookings[booking_id]["status"] = "confirmed"


def background_worker():
    """Process queued booking confirmations."""
    while True:
        item = booking_queue.get()

        if item is None:
            booking_queue.task_done()
            break

        booking_id, booking_data = item
        process_confirmation(booking_id, booking_data)
        booking_queue.task_done()


# Start background worker thread
worker = Thread(target=background_worker, daemon=True)
worker.start()


@app.get("/")
def home():
    return {"message": "LibSeat Booking API is running"}


# V1: Synchronous booking confirmation
@app.post("/v1/bookings")
def create_booking_v1(request: BookingRequest):
    booking_id = str(uuid.uuid4())

    bookings[booking_id] = {
        "student_id": request.student_id,
        "seat_id": request.seat_id,
        "time_slot": request.time_slot,
        "status": "processing"
    }

    time.sleep(0.3)

    bookings[booking_id]["status"] = "confirmed"

    return {
        "booking_id": booking_id,
        "status": "confirmed"
    }


# V2: Queue-based booking confirmation
@app.post("/v2/bookings")
def create_booking_v2(request: BookingRequest):
    booking_id = str(uuid.uuid4())

    booking_data = {
        "student_id": request.student_id,
        "seat_id": request.seat_id,
        "time_slot": request.time_slot
    }

    bookings[booking_id] = {
        **booking_data,
        "status": "received"
    }

    booking_queue.put((booking_id, booking_data))

    return {"status": "received"}
