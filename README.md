# 🤖 Vera AI Decision Engine

An intelligent recommendation engine built using **FastAPI** that powers personalized merchant recommendations for the **Magicpin Vera AI Challenge**.

The system analyzes merchant information, business signals, customer insights, and event triggers to recommend the most appropriate business action while providing explainable reasoning behind every decision.

---

# 🚀 Features

- AI-powered recommendation engine
- Rule-based decision scoring
- Personalized merchant messaging
- Category-specific recommendations
- Context-aware conversations
- Suppression engine to avoid duplicate notifications
- Explainable AI (decision rationale)
- FastAPI REST APIs
- Swagger API documentation

---

# 🏗️ Project Architecture

```
                Merchant Data
                      │
                      ▼
             Feature Extractor
                      │
                      ▼
          Suppression Engine
                      │
                      ▼
             Scoring Engine
                      │
                      ▼
            Decision Engine
                      │
                      ▼
        Personalizer + Category Engine
                      │
                      ▼
                 Composer
                      │
                      ▼
             JSON API Response
```

---

# 📂 Project Structure

```
app/
│
├── api/
│   ├── health.py
│   ├── reply.py
│   ├── metadata.py
│   └── context.py
│
├── engine/
│   ├── actions.py
│   ├── composer.py
│   ├── context_engine.py
│   ├── decision_engine.py
│   ├── feature_extractor.py
│   ├── personalizer.py
│   ├── rationale.py
│   ├── scoring.py
│   ├── suppression_engine.py
│   ├── category_engine.py
│   └── category_rules.py
│
├── main.py
│
requirements.txt
README.md
```

---

# ⚙️ Decision Pipeline

The recommendation process follows these steps:

1. Receive merchant and trigger information.
2. Extract all relevant business features.
3. Check suppression rules to avoid duplicate recommendations.
4. Calculate scores for every possible recommendation.
5. Select the highest scoring action.
6. Personalize the response.
7. Generate an explainable rationale.
8. Return the final recommendation.

---

# 🧠 Supported Recommendation Types

| Action | Description |
|---------|-------------|
| SEND_IPL_PROMOTION | IPL campaign recommendation |
| SEND_FESTIVAL_CAMPAIGN | Festival marketing campaign |
| SEND_PERFORMANCE_MESSAGE | Business performance improvement |
| SEND_RESEARCH_DIGEST | Industry research insights |
| SEND_COMPLIANCE_ALERT | Compliance reminders |
| SEND_PLANNING_ASSISTANCE | Business planning suggestions |
| SEND_WINBACK_CAMPAIGN | Customer re-engagement |
| SEND_REFILL_REMINDER | Pharmacy refill reminders |
| SEND_SUPPLY_ALERT | Inventory or supply alerts |
| SEND_SPIKE_MESSAGE | Performance spike notification |
| SEND_DORMANCY_NUDGE | Dormant merchant activation |
| SEND_REVIEW_RESPONSE | Review response assistance |
| SEND_RECALL_REMINDER | Customer recall reminder |

---

# 🏪 Supported Merchant Categories

- Restaurants
- Salons
- Dentists
- Pharmacies
- Gyms
- General Businesses

---

# 📡 API Endpoints

## Health Check

```
GET /health
```

---

## Generate Recommendation

```
POST /reply
```

Example Request

```json
{
  "merchant": {
    "category_slug": "restaurants",
    "identity": {
      "name": "Pizza Hub"
    },
    "offers": [
      {
        "title": "20% OFF on Large Pizza"
      }
    ]
  },
  "trigger": {
    "kind": "ipl_match_today",
    "urgency": 4
  }
}
```

Example Response

```json
{
  "message": "Vera here, following up with Pizza Hub — IPL energy is high with CSK vs RCB, and your offer '20% OFF on Large Pizza' is a strong candidate for a weekend crowd puller.",
  "cta": "Promote Offer",
  "send_as": "vera",
  "suppression_key": "ipl_001",
  "rationale": [
    "Trigger matched IPL event.",
    "Restaurant category detected.",
    "Merchant has active offers.",
    "Selected SEND_IPL_PROMOTION because it received the highest score."
  ]
}
```

---

# 🛡️ Suppression Engine

To prevent repetitive recommendations, the system checks previously sent notifications.

If the same suppression key was sent within the last 24 hours, the recommendation is skipped.

Example:

```
Yesterday:
SEND_IPL_PROMOTION

Today:
Same Trigger

↓

Recommendation Suppressed
```

---

# 🧠 Explainable AI

Instead of only returning the selected recommendation, the engine explains **why** the decision was made.

Example rationale:

```
Trigger matched IPL event.
Restaurant category detected.
Merchant has active offers.
High urgency increased recommendation priority.
Selected SEND_IPL_PROMOTION because it received the highest score.
```

---

# 🛠️ Technologies Used

- Python 3
- FastAPI
- Uvicorn
- Pydantic
- REST APIs

---

# ▶️ Running the Project

Install dependencies

```bash
pip install -r requirements.txt
```

Start the server

```bash
uvicorn app.main:app --reload
```

Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# 🧪 Testing

The system has been tested for:

- IPL Promotion
- Festival Campaign
- Research Digest
- Performance Alerts
- Refill Reminders
- Supply Alerts
- Winback Campaigns
- Suppression Logic
- Category-specific Responses
- Personalized Messaging

---

# 🔮 Future Improvements

- Machine Learning based scoring
- LLM-powered message generation
- Redis-based suppression cache
- Database persistence
- Authentication & Authorization
- Analytics Dashboard
- Automated Unit Tests
- Docker Deployment
- CI/CD Pipeline

---

# 👨‍💻 Author

**Banothu Ramu**

B.Tech Artificial Intelligence & Data Science

National Institute of Technology Delhi
