class Personalizer:

    def personalize(self, merchant):

        identity = merchant.get("identity", {})

        performance = merchant.get("performance", {})

        subscription = merchant.get("subscription", {})

        offers = merchant.get("offers", [])

        signals = merchant.get("signals", [])

        reviews = merchant.get("review_themes", [])

        conversation_history = merchant.get("conversation_history", [])

        return {

            "merchant_name": identity.get("name"),

            "owner": identity.get("owner_first_name"),

            "city": identity.get("city"),

            "category": merchant.get("category_slug"),

            "offers": offers,

            "signals": signals,

            "reviews": reviews,

            "performance": performance,

            "subscription": subscription,

            "last_conversation": conversation_history

        }


personalizer = Personalizer()