from app.engine.actions import Action
from app.engine.category_engine import category_engine
from app.engine.context_engine import context_engine
from app.engine.personalizer import personalizer
from app.engine.rationale import rationale_builder


class Composer:

    def _build_response(
        self,
        message,
        cta,
        suppression_key,
        decision,
        send_as="vera"
    ):
        """Create a standardized response object."""
        return {
            "message": message,
            "cta": cta,
            "send_as": send_as,
            "suppression_key": suppression_key,
            "rationale": rationale_builder.build(decision)
        }

    def _resolve_inputs(self, merchant, decision=None):
        if decision is None:
            decision = merchant
            merchant = decision.get("merchant", {}) if isinstance(decision, dict) else {}

        if merchant is None:
            merchant = {}

        if not isinstance(decision, dict):
            decision = {}

        return merchant, decision

    def _normalize_action(self, action):
        return getattr(action, "value", action)

    def _merchant_name(self, profile, merchant):
        return profile.get("merchant_name") or merchant.get("identity", {}).get("name") or "your business"

    def _offer_title(self, offers):
        if not offers:
            return None

        for offer in offers:
            if isinstance(offer, dict) and offer.get("title"):
                return offer.get("title")

        return None

    def _conversation_prefix(self, history, merchant_name):
        if context_engine.should_continue(history):
            return f"Vera here, following up with {merchant_name} — "

        return f"Vera here — "

    def _category_cta(self, category, fallback):
        rule = category_engine.get_rule(category)
        if rule:
            return rule.get("cta", fallback)
        return fallback

    def _build_message(self, merchant_name, history, body):
        return f"{self._conversation_prefix(history, merchant_name)}{body}"

    def compose(self, merchant, decision=None):
        merchant, decision = self._resolve_inputs(merchant, decision)

        profile = personalizer.personalize(merchant)
        category = (profile.get("category") or merchant.get("category_slug") or "general").lower()
        rule = category_engine.get_rule(category)

        action = self._normalize_action(decision.get("action"))
        features = decision.get("features", {}) or {}
        payload = features.get("payload", {}) or {}
        suppression_key = features.get("suppression_key")
        merchant_name = self._merchant_name(profile, merchant)
        offers = profile.get("offers", []) or features.get("offers", []) or []
        history = merchant.get("conversation_history", []) or features.get("conversation_history", []) or []
        if action == "SUPPRESSED":

            return self._build_response(
                message=(
                    f"Vera here, {merchant_name}. "
                    "We recently shared a similar recommendation, so we won't send it again right now. "
                    "We'll notify you when there's a new opportunity."
                ),
                cta=None,
                suppression_key=suppression_key,
                decision=decision
            )
        if action == Action.SEND_PERFORMANCE_MESSAGE.value:
            metric = payload.get("metric", "customer enquiries")
            delta = abs(payload.get("delta_pct", 0)) * 100
            body = (
                f"We noticed your {metric} have slipped by {delta:.0f}% this week. "
                "Would you like me to suggest three practical ways to improve visibility?"
            )
            if category == "gyms":
                body = (
                    f"We noticed your member activity has softened by {delta:.0f}% this week. "
                    "I can suggest a retention plan that improves attendance and member value."
                )
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Show Suggestions"),
                suppression_key,
                decision
            )

        if action == Action.SEND_FESTIVAL_CAMPAIGN.value:
            festival = payload.get("festival", "the upcoming festival")
            offer = self._offer_title(offers)
            if category == "salons":
                body = (
                    f"{festival.title() if isinstance(festival, str) else festival} is approaching, and I can help you position a bridal or beauty package that feels timely and relevant."
                )
                if offer:
                    body = (
                        f"{festival.title() if isinstance(festival, str) else festival} is approaching, and your current offer '{offer}' can be refreshed for a festive beauty push."
                    )
            elif category == "restaurants":
                body = (
                    f"{festival.title() if isinstance(festival, str) else festival} is approaching, and I can help you turn your best offer into a weekend-ready promotion."
                )
                if offer:
                    body = (
                        f"{festival.title() if isinstance(festival, str) else festival} is approaching, and your active offer '{offer}' is a strong fit for a local campaign."
                    )
            else:
                body = (
                    f"{festival.title() if isinstance(festival, str) else festival} is approaching. "
                    "I can help you shape a timely campaign that fits your category."
                )
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Launch Campaign"),
                suppression_key,
                decision
            )

        if action == Action.SEND_IPL_PROMOTION.value:
            match = payload.get("match", "today's IPL match")
            offer = self._offer_title(offers)
            if category == "restaurants":
                body = (
                    f"IPL energy is high with {match}. I can help you frame a match-day offer that feels useful for diners rather than generic."
                )
                if offer:
                    body = (
                        f"IPL energy is high with {match}, and your offer '{offer}' is a strong candidate for a weekend crowd puller."
                    )
            else:
                body = (
                    f"{match} is a good moment to put a focused promotion in front of nearby customers."
                )
                if offer:
                    body = f"{body} I can help you position '{offer}' for the moment."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Promote Offer"),
                suppression_key,
                decision
            )

        if action == Action.SEND_RESEARCH_DIGEST.value:
            if category == "dentists":
                body = (
                    "I have a fresh research update that could help you explain the value of recall visits to patients in a more credible way."
                )
            elif category == "gyms":
                body = (
                    "I have a recent market insight that can help you sharpen membership growth and retention messaging."
                )
            else:
                body = (
                    f"I have a new insight for {category} that could help you make a better next move."
                )
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "View Research"),
                suppression_key,
                decision
            )

        if action == Action.SEND_COMPLIANCE_ALERT.value:
            deadline = payload.get("deadline_iso")
            if deadline:
                body = f"There is a compliance update that should be reviewed before {deadline}."
            else:
                body = "There is a compliance update that should be reviewed soon."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Review Update"),
                suppression_key,
                decision
            )

        if action == Action.SEND_PLANNING_ASSISTANCE.value:
            topic = payload.get("intent_topic", "your next growth move")
            body = (
                f"I can help you plan '{topic}' with a clear structure, pricing ideas, and outreach steps."
            )
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Start Planning"),
                suppression_key,
                decision
            )

        if action == Action.SEND_WINBACK_CAMPAIGN.value:
            body = (
                "I see some past customers who may respond well to a thoughtful re-engagement offer."
            )
            if category == "gyms":
                body = "I can help you build a simple retention campaign for members who have gone quiet."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Create Campaign"),
                suppression_key,
                decision
            )

        if action == Action.SEND_REFILL_REMINDER.value:
            medicines = payload.get("molecule_list", [])
            if medicines:
                body = f"A reminder for {', '.join(medicines)} looks timely for your pharmacy customers."
            else:
                body = "A refill reminder looks timely for one of your pharmacy customers."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Send Reminder"),
                suppression_key,
                decision
            )

        if action == Action.SEND_SUPPLY_ALERT.value:
            molecule = payload.get("molecule", "a medicine")
            body = f"There is a supply concern around {molecule}, and I recommend reviewing inventory and batches promptly."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "View Alert"),
                suppression_key,
                decision
            )

        if action == Action.SEND_SPIKE_MESSAGE.value:
            body = "Your recent performance looks strong, and I can help you turn that momentum into a more deliberate next step."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Review Growth"),
                suppression_key,
                decision
            )

        if action == Action.SEND_DORMANCY_NUDGE.value:
            body = "It has been a while since we checked in, and I can help you re-open the conversation with a relevant offer or reminder."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Re-engage"),
                suppression_key,
                decision
            )

        if action == Action.SEND_REVIEW_RESPONSE.value:
            body = "I can help you draft a calm, useful response that acknowledges the feedback and protects the relationship."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Draft Response"),
                suppression_key,
                decision
            )

        if action == Action.SEND_RECALL_REMINDER.value:
            body = "A reminder looks timely for a customer who may benefit from a follow-up."
            return self._build_response(
                self._build_message(merchant_name, history, body),
                self._category_cta(category, "Send Reminder"),
                suppression_key,
                decision
            )

        body = "No action required right now, but I can help you prepare a useful next step when the right signal appears."
        return self._build_response(
            self._build_message(merchant_name, history, body),
            None,
            suppression_key,
            decision
        )


composer = Composer()