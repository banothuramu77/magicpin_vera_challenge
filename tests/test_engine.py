import unittest

from app.engine.actions import Action
from app.engine.composer import composer
from app.engine.decision_engine import decision_engine


class EngineTests(unittest.TestCase):
    def test_decision_engine_returns_reasons(self):
        merchant = {
            "merchant_id": "m_001",
            "category_slug": "restaurants",
            "identity": {"name": "Pizza Junction", "city": "Delhi"},
            "performance": {"delta_7d": {"calls_pct": -0.30, "views_pct": -0.10}},
            "offers": [{"title": "Weekend Combo", "status": "active"}],
            "subscription": {"status": "active"},
            "signals": [],
            "review_themes": [],
            "conversation_history": [],
            "customer_aggregate": {},
        }
        trigger = {
            "kind": "ipl_match_today",
            "suppression_key": "ipl:test",
            "urgency": 3,
            "payload": {"match": "RCB vs KKR"},
        }

        decision = decision_engine.decide(merchant, trigger)

        self.assertEqual(decision["action"], Action.SEND_IPL_PROMOTION)
        self.assertIn("reasons", decision)
        self.assertTrue(decision["reasons"])

    def test_composer_builds_category_specific_message(self):
        merchant = {
            "merchant_id": "m_002",
            "category_slug": "restaurants",
            "identity": {"name": "Spice House", "city": "Mumbai"},
            "performance": {"delta_7d": {"calls_pct": -0.25, "views_pct": -0.05}},
            "offers": [{"title": "Dinner Buffet", "status": "active"}],
            "subscription": {"status": "active"},
            "signals": [],
            "review_themes": [],
            "conversation_history": [],
            "customer_aggregate": {},
        }
        decision = {
            "action": Action.SEND_IPL_PROMOTION,
            "score": 80,
            "features": {
                "category": "restaurants",
                "payload": {"match": "Today"},
                "suppression_key": "ipl:test",
                "conversation_history": [],
                "offers": merchant["offers"],
                "signals": [],
                "performance": merchant["performance"],
                "subscription": merchant["subscription"],
                "review_themes": [],
                "customer_aggregate": {},
            },
            "all_scores": {},
            "reasons": ["category fit"],
            "merchant": merchant,
        }

        response = composer.compose(decision)

        self.assertEqual(response["suppression_key"], "ipl:test")
        self.assertIn("Vera", response["message"])
        self.assertIn("IPL", response["message"])


if __name__ == "__main__":
    unittest.main()
