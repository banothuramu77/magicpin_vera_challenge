from app.engine.feature_extractor import feature_extractor
from app.engine.scoring import scoring_engine
from app.engine.suppression_engine import suppression_engine

class DecisionEngine:

    def decide(self, merchant, trigger):
        features = feature_extractor.extract(
            merchant,
            trigger
        )

        if not suppression_engine.should_send(
            merchant,
            trigger
        ):

            return {

                "action": "SUPPRESSED",

                "score": 0,

                "features": features,

                "reasons": [
                "Recommendation suppressed because the same message was already sent within the the last 24 hours."
        ]

    }

        scores = scoring_engine.score(features)

        best_action, best_score = max(scores.items(), key=lambda item: item[1])

        reasons = self._build_reasons(features, best_action, best_score, scores)
        total = sum(scores.values())

        confidence = 0

        if total > 0:
            confidence = round(best_score / total, 2)

        return {
            "action": best_action,
            "score": best_score,
            "features": features,
            "all_scores": scores,
            "reasons": reasons,
            "confidence": confidence,
        }

    def _build_reasons(self, features, best_action, best_score, scores):
        reasons = []
        category = features.get("category")
        trigger_kind = features.get("trigger_kind")
        urgency = features.get("urgency", 0)

        if trigger_kind:
            reasons.append(f"trigger matched: {trigger_kind}")

        if category:
            reasons.append(f"category fit: {category}")

        if urgency >= 3:
            reasons.append("high urgency increased priority")

        performance = features.get("performance", {})
        delta_7d = performance.get("delta_7d", {})
        if delta_7d.get("calls_pct", 0) < -0.20 or delta_7d.get("views_pct", 0) < -0.20:
            reasons.append("performance trend indicates a dip")

        if features.get("signals"):
            reasons.append("merchant signals were considered")

        if features.get("review_themes"):
            reasons.append("review themes were considered")

        if features.get("conversation_history"):
            reasons.append("recent conversation context was considered")

        if best_score > 0:
            reasons.append(f"selected {best_action} because it had the highest score ({best_score})")

        return reasons


decision_engine = DecisionEngine()