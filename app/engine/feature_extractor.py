class FeatureExtractor:

    def extract(self, merchant, trigger):
        features = {}

        merchant = merchant or {}
        trigger = trigger or {}

        features["category"] = merchant.get("category_slug")
        features["signals"] = merchant.get("signals", [])
        features["offers"] = merchant.get("offers", [])
        features["subscription"] = merchant.get("subscription", {})
        features["performance"] = merchant.get("performance", {})
        features["conversation_history"] = merchant.get("conversation_history", [])
        features["review_themes"] = merchant.get("review_themes", [])
        features["reviews"] = features["review_themes"]
        features["customer_aggregate"] = merchant.get("customer_aggregate", {})
        features["identity"] = merchant.get("identity", {})

        features["trigger_kind"] = trigger.get("kind") or trigger.get("type")
        features["suppression_key"] = trigger.get("suppression_key")
        features["urgency"] = trigger.get("urgency", 0)
        features["payload"] = trigger.get("payload", {})

        return features


feature_extractor = FeatureExtractor()