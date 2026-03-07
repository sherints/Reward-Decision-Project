# Reward Decision Service

A low-latency **Reward Decision Microservice** built with FastAPI.
The service evaluates transactions and returns deterministic reward outcomes while ensuring **idempotency, policy-driven logic, caching, and performance discipline**.



## Environment Setup

python -m venv venv
source venv/bin/activate

## Install dependencies


pip install -r requirements.txt

## Redis setup

docker run -d -p 6379:6379 redis


## Start server

uvicorn app.main:app --reload

Server runs at:
http://localhost:8000


API docs:
http://localhost:8000/docs

# Pytest
Run:
python -m pytest


# Load Testing

Load testing is performed using **Locust**.

Run:
locust -f load_test/locustfile.py

Open:
http://localhost:8089


Simulate users sending reward requests.


Local tests achieved approximately:
Performance Test

Tool: Locust
Users: 50
Spawn rate: 5 users/sec

Results (local machine):
Requests/sec: ~250
p95 latency: 17 ms
p99 latency: 40 ms
Failure rate: 0%

* ~300 requests/sec
* low latency responses



# Assumptions

* Persona data is mocked.
* Reward weights are simplified.
* Redis is optional; in-memory cache acts as fallback.
* Monetary reward value is calculated as a percentage of transaction amount.



# Architecture Overview

The service follows a **modular microservice-style architecture** separating concerns across API, services, utilities, and configuration.
```
reward-decision-service
│
├── app
│   ├── main.py
│   ├── apis
│   │     └── reward.py
│   ├── core
│   │     ├── config.py
│   │     └── cache.py
│   ├── models
│   │     ├── request.py
│   │     └── response.py
│   ├── services
│   │     ├── reward_service.py
│   │     ├── idempotency_service.py
│   │     └── cac_service.py
│   └── utils
│         ├── persona.py
│         └── policy_loader.py
│
├── config
│     └── reward_policy.yaml
│
├── tests
│
├── load_test
```
Key principles followed:

* Separation of concerns
* Config-driven reward logic
* Cache-first architecture
* Deterministic decision making
* Testable service layer


# API

## POST /reward/decide

Determines the reward outcome for a transaction.

### Request


{
  "txn_id": "txn_123",
  "user_id": "user_1",
  "merchant_id": "merchant_9",
  "amount": 100,
  "txn_type": "PAYMENT",
  "ts": "2025-01-01T00:00:00"
}


### Response


{
  "decision_id": "uuid",
  "policy_version": "v1",
  "reward_type": "XP",
  "reward_value": 0,
  "xp": 200,
  "reason_codes": ["BASE_POLICY"],
  "meta": {
    "persona": "NEW"
  }
}


# Idempotency Strategy

The service guarantees **idempotent reward decisions** for repeated requests.

Idempotency key:


txn_id + user_id + merchant_id


Cache key format:

idem:{txn_id}:{user_id}:{merchant_id}


If the same request is received again, the previously stored response is returned.

This prevents duplicate reward allocations and ensures deterministic behavior.

TTL is configurable (default: **24 hours**).


# Deterministic Reward Logic

Reward selection must be deterministic for identical transactions.

To ensure this, reward types are selected using a hash of the transaction id:


reward_index = hash(txn_id) % len(reward_types)


This guarantees:

* Same transaction → same reward
* No randomness
* Predictable outcomes


# XP Calculation

XP is calculated using the following formula:

xp = min(
    amount * xp_per_rupee * persona_multiplier,
    max_xp_per_txn
)


Example:

amount = 100
xp_per_rupee = 2
persona_multiplier = 1.5

xp = 300



# Persona Handling

User personas are mocked via an in-memory mapping.

Supported personas:

* NEW
* RETURNING
* POWER

Each persona has:

* XP multiplier
* Daily CAC cap

Example:

persona_multipliers:
  NEW: 1.5
  RETURNING: 1.2
  POWER: 2.0



# Daily CAC Cap Enforcement

To prevent excessive monetary rewards, a **daily Customer Acquisition Cost (CAC) cap** is enforced per user.

If the cap is exceeded:

* Monetary rewards are blocked
* XP reward is returned instead

Example:

daily_cac_cap:
  NEW: 200
  RETURNING: 100
  POWER: 50


# Caching Strategy

The service uses a **cache-first design**.

Priority:

1. Redis (if available)
2. In-memory fallback

Cache keys used:

idem:{txn_id}:{user_id}:{merchant_id}
persona:{user_id}
cac:{user_id}:{date}


This ensures:

* Low latency responses
* Reduced computation
* Efficient idempotency handling

# Author

Sherin TS

Backend Stack:
FastAPI, Python, Redis, Pytest
