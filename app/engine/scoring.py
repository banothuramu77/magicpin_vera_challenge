from app.engine.actions import Action


class ScoringEngine:

    def score(self, features):
        scores = {action: 0 for action in Action}

        trigger = features.get("trigger_kind")
        urgency = features.get("urgency", 0)
        performance = features.get("performance", {})
        subscription = features.get("subscription", {})
        signals = features.get("signals", [])
        offers = features.get("offers", [])
        conversations = features.get("conversation_history", [])
        reviews = features.get("reviews", []) or features.get("review_themes", [])
        payload = features.get("payload", {})
        customer_aggregate = features.get("customer_aggregate", {})
        category = features.get("category")

        trigger_scores = {
            "research_digest": Action.SEND_RESEARCH_DIGEST,
            "regulation_change": Action.SEND_COMPLIANCE_ALERT,
            "recall_due": Action.SEND_RECALL_REMINDER,
            "perf_dip": Action.SEND_PERFORMANCE_MESSAGE,
            "festival_upcoming": Action.SEND_FESTIVAL_CAMPAIGN,
            "winback_eligible": Action.SEND_WINBACK_CAMPAIGN,
            "ipl_match_today": Action.SEND_IPL_PROMOTION,
            "review_theme_emerged": Action.SEND_REVIEW_RESPONSE,
            "active_planning_intent": Action.SEND_PLANNING_ASSISTANCE,
            "supply_alert": Action.SEND_SUPPLY_ALERT,
            "chronic_refill_due": Action.SEND_REFILL_REMINDER,
            "perf_spike": Action.SEND_SPIKE_MESSAGE,
            "dormant_with_vera": Action.SEND_DORMANCY_NUDGE,
        }

        if category == "restaurants":
            scores[Action.SEND_IPL_PROMOTION] += 15
            scores[Action.SEND_FESTIVAL_CAMPAIGN] += 8
        elif category == "dentists":
            scores[Action.SEND_RESEARCH_DIGEST] += 10
            scores[Action.SEND_COMPLIANCE_ALERT] += 10
            scores[Action.SEND_PLANNING_ASSISTANCE] += 5
        elif category == "salons":
            scores[Action.SEND_FESTIVAL_CAMPAIGN] += 15
            scores[Action.SEND_PLANNING_ASSISTANCE] += 6
        elif category == "gyms":
            scores[Action.SEND_PERFORMANCE_MESSAGE] += 10
            scores[Action.SEND_WINBACK_CAMPAIGN] += 8
        elif category == "pharmacies":
            scores[Action.SEND_SUPPLY_ALERT] += 20
            scores[Action.SEND_REFILL_REMINDER] += 15
            scores[Action.SEND_COMPLIANCE_ALERT] += 8

        if trigger in trigger_scores:
            scores[trigger_scores[trigger]] += 60

        if urgency:
            for action in scores:
                scores[action] += urgency * 4

        delta = performance.get("delta_7d", {})
        calls = delta.get("calls_pct", 0)
        views = delta.get("views_pct", 0)

        if calls < -0.20:
            scores[Action.SEND_PERFORMANCE_MESSAGE] += 20
        if calls > 0.20:
            scores[Action.SEND_SPIKE_MESSAGE] += 15
        if views < -0.20:
            scores[Action.SEND_PERFORMANCE_MESSAGE] += 10
        if views > 0.20:
            scores[Action.SEND_SPIKE_MESSAGE] += 10

        active_offers = [offer for offer in offers if isinstance(offer, dict) and offer.get("status") == "active"]
        if active_offers:
            scores[Action.SEND_FESTIVAL_CAMPAIGN] += 10
            scores[Action.SEND_IPL_PROMOTION] += 10
            scores[Action.SEND_WINBACK_CAMPAIGN] += 5

        status = subscription.get("status")
        if status == "expired":
            scores[Action.SEND_WINBACK_CAMPAIGN] += 15
        elif status == "trial":
            scores[Action.SEND_PERFORMANCE_MESSAGE] += 5

        if "perf_dip_severe" in signals:
            scores[Action.SEND_PERFORMANCE_MESSAGE] += 25
        if "renewal_due_soon:12d" in signals:
            scores[Action.SEND_WINBACK_CAMPAIGN] += 10
        if "active_planning" in signals:
            scores[Action.SEND_PLANNING_ASSISTANCE] += 20
        if "supply_risk" in signals:
            scores[Action.SEND_SUPPLY_ALERT] += 15
        if "compliance_risk" in signals:
            scores[Action.SEND_COMPLIANCE_ALERT] += 15
        if "dormant" in signals:
            scores[Action.SEND_DORMANCY_NUDGE] += 12

        retention = customer_aggregate.get("retention_6mo_pct")
        if retention is not None and retention < 0.40:
            scores[Action.SEND_WINBACK_CAMPAIGN] += 8

        if conversations:
            last = conversations[-1]
            engagement = last.get("engagement", "")
            if engagement in ["merchant_replied", "intent_question", "intent_action", "intent_planning"]:
                scores[Action.SEND_PLANNING_ASSISTANCE] += 15

        if payload.get("match"):
            scores[Action.SEND_IPL_PROMOTION] += 5
        if payload.get("festival"):
            scores[Action.SEND_FESTIVAL_CAMPAIGN] += 5
        if payload.get("deadline_iso"):
            scores[Action.SEND_COMPLIANCE_ALERT] += 5

        for review in reviews:
            if isinstance(review, dict) and review.get("sentiment") == "neg":
                scores[Action.SEND_REVIEW_RESPONSE] += 10
            elif isinstance(review, dict) and review.get("sentiment") == "pos":
                scores[Action.SEND_PERFORMANCE_MESSAGE] += 3

        return scores


scoring_engine = ScoringEngine()