# LibSeat Booking API – Performance Testing

## 1. Project Objective

The objective of this project is to evaluate two different booking API approaches for the LibSeat system using FastAPI and Locust.

The project compares synchronous booking confirmation (V1) with background queue processing (V2) under different concurrent user loads.

The performance target is a 95th percentile (p95) response time of no more than 1 second.

## 2. Project Overview

The project implements two booking endpoints:

- **V1 – Synchronous Booking:** Processes booking confirmation inside the API request before returning a response.
- **V2 – Asynchronous Booking:** Adds booking confirmation work to a background queue and immediately returns a `received` response.

Locust is used to simulate concurrent users and measure API response times, throughput, and failures.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API development |
| Uvicorn | ASGI application server |
| Locust | Performance and load testing |
| Queue | Background task management |
| Threading | Background worker execution |

## 4. API Endpoints

### V1 – Synchronous Booking

**Endpoint:** `POST /v1/bookings`

The V1 endpoint processes the confirmation synchronously. It waits for the confirmation operation to complete before returning the response.

Expected response:

```json
{
  "booking_id": "generated-booking-id",
  "status": "confirmed"
}
```

### V2 – Background Queue Booking

**Endpoint:** `POST /v2/bookings`

The V2 endpoint places the confirmation task into a background queue. It immediately acknowledges the request while a worker processes the confirmation separately.

Expected response:

```json
{
  "status": "received"
}
```

A `received` response means the request was accepted for processing; it does not mean the booking has already been confirmed.

## 5. Project Structure

```text
Booking Api/
│
├── main.py
├── locustfile.py
├── requirements.txt
├── README.md
├── Q3_RESULTS.md
│
├── results_v1_100_stats.csv
├── results_v1_100_stats_history.csv
├── results_v1_100_failures.csv
├── report_v1_100.html
│
├── results_v1_200_stats.csv
├── results_v1_200_stats_history.csv
├── results_v1_200_failures.csv
├── report_v1_200.html
│
├── results_v2_100_stats.csv
├── results_v2_100_stats_history.csv
├── results_v2_100_failures.csv
├── report_v2_100.html
│
├── results_v2_200_stats.csv
├── results_v2_200_stats_history.csv
├── results_v2_200_failures.csv
├── report_v2_200.html
│
└── venv/
```

Generated report files should be included only if they exist in the project folder.

## 6. Installation

### Step 1: Install Python

Install Python and verify its installation:

```bash
python --version
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install fastapi uvicorn locust
```

## 7. Running the FastAPI Application

Start the application using:

```bash
python -m uvicorn main:app --reload
```

Open the following URL to access the Swagger documentation:

http://127.0.0.1:8000/docs

Both booking endpoints can be tested through the Swagger interface.

## 8. Running Locust Performance Tests

Keep the FastAPI server running in one terminal.

Open a second terminal in the project directory and activate the virtual environment.

### V1 – 100 Users

```powershell
$env:API_VERSION="v1"
python -m locust -f locustfile.py --headless -u 100 -r 5 -t 2m --host http://127.0.0.1:8000 --csv=results_v1_100 --html=report_v1_100.html
```

### V1 – 200 Users

```powershell
python -m locust -f locustfile.py --headless -u 200 -r 5 -t 2m --host http://127.0.0.1:8000 --csv=results_v1_200 --html=report_v1_200.html
```

### V2 – 100 Users

```powershell
$env:API_VERSION="v2"
python -m locust -f locustfile.py --headless -u 100 -r 5 -t 2m --host http://127.0.0.1:8000 --csv=results_v2_100 --html=report_v2_100.html
```

### V2 – 200 Users

```powershell
python -m locust -f locustfile.py --headless -u 200 -r 5 -t 2m --host http://127.0.0.1:8000 --csv=results_v2_200 --html=report_v2_200.html
```

## 9. Performance Metrics

The Locust reports provide the following metrics:

- **Total Requests:** Number of HTTP requests sent during the test.
- **Average Response Time:** Average time taken to respond to requests.
- **p95 Response Time:** Response time within which 95% of requests complete.
- **Requests per Second:** Request throughput.
- **Failures:** Number of failed requests.

The assignment target is:

**p95 response time ≤ 1,000 milliseconds (1 second).**

Actual test measurements and comparisons are documented in `Q3_RESULTS.md`.

## 10. Generated Reports

Locust generates CSV and HTML reports for each test.

- `*_stats.csv`: Aggregated request statistics.
- `*_stats_history.csv`: Time-series performance statistics.
- `*_failures.csv`: Recorded request failures.
- `report_*.html`: HTML performance report.

These reports provide evidence for comparing the performance of V1 and V2.

## 11. Architectural Trade-offs

### V1 – Synchronous Processing

Advantages:
- Returns a final confirmation response.
- Simple request-processing flow.
- Easier to understand and test.

Disadvantages:
- The client waits for confirmation processing.
- Longer processing time can increase response latency.

### V2 – Background Queue Processing

Advantages:
- Returns an acknowledgment without waiting for confirmation.
- Separates request acceptance from background processing.
- Can help handle temporary traffic bursts.

Disadvantages:
- Confirmation is delayed.
- The application needs a way to communicate final booking status.
- An in-memory queue does not provide durable job storage.
- Additional error handling and reliability mechanisms are required.

## 12. Limitations

This project is an educational performance-testing prototype and is not intended for production deployment.

Its limitations include:

- In-memory booking storage.
- In-process background queue.
- No persistent message broker.
- No database transaction or durable booking storage.
- No complete production-grade authentication or authorization.
- No demonstrated protection against concurrent double-booking.
- No persistent retry or dead-letter mechanism.

The load tests measure HTTP acknowledgment response times. They do not independently measure the complete time required for a V2 booking to reach the confirmed state.

## 13. Conclusion

This project demonstrates two approaches to processing booking requests and evaluates their HTTP performance under different concurrent user loads.

The Locust test reports provide measurable evidence for analyzing response time, throughput, and failures. The results are documented separately in `Q3_RESULTS.md`.

The comparison helps explain the trade-offs between synchronous confirmation and background queue processing, particularly response speed, completion delay, and reliability.notepad .