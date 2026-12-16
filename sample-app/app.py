
from flask import Flask, jsonify, render_template
from prometheus_client import Counter, Gauge, generate_latest
from prometheus_client import CONTENT_TYPE_LATEST
import logging
import random
import time

app = Flask(__name__)

# Application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter(
    "devops_app_requests_total",
    "Total number of application requests"
)

ERROR_COUNT = Counter(
    "devops_app_errors_total",
    "Total application errors"
)

APP_UPTIME = Gauge(
    "devops_app_uptime_seconds",
    "Application uptime in seconds"
)

CPU_USAGE = Gauge(
    "devops_app_simulated_cpu_usage_percent",
    "Simulated CPU usage percentage"
)

MEMORY_USAGE = Gauge(
    "devops_app_simulated_memory_usage_percent",
    "Simulated memory usage percentage"
)

START_TIME = time.time()

incidents = [
    {
        "id": 1,
        "service": "API Gateway",
        "severity": "Low",
        "message": "Application started successfully",
        "status": "Resolved"
    }
]


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/health")
def health():
    REQUEST_COUNT.inc()

    return jsonify({
        "status": "Healthy",
        "application": "DevOps Monitoring Platform",
        "timestamp": time.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    })


@app.route("/api/metrics-summary")
def metrics_summary():
    REQUEST_COUNT.inc()

    uptime = round(time.time() - START_TIME, 2)
    cpu = round(random.uniform(15, 75), 2)
    memory = round(random.uniform(25, 80), 2)

    APP_UPTIME.set(uptime)
    CPU_USAGE.set(cpu)
    MEMORY_USAGE.set(memory)

    return jsonify({
        "uptime": uptime,
        "cpu": cpu,
        "memory": memory,
        "requests": REQUEST_COUNT._value.get(),
        "errors": ERROR_COUNT._value.get()
    })


@app.route("/api/incidents")
def get_incidents():
    REQUEST_COUNT.inc()
    return jsonify(incidents)


@app.route("/api/simulate-error")
def simulate_error():
    REQUEST_COUNT.inc()
    ERROR_COUNT.inc()

    incident = {
        "id": len(incidents) + 1,
        "service": "Backend API",
        "severity": "High",
        "message": "Simulated application failure",
        "status": "Open"
    }

    incidents.insert(0, incident)

    logger.error("Simulated application failure")

    return jsonify({
        "message": "Test incident generated",
        "incident": incident
    }), 500


@app.route("/metrics")
def prometheus_metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }


if __name__ == "__main__":
    logger.info("Starting DevOps Monitoring Platform")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
