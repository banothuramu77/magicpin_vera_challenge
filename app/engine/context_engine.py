class ContextEngine:

    def should_continue(self, history):

        if not history:
            return False

        last = history[-1]

        engagement = last.get("engagement", "")

        return engagement in [
            "merchant_replied",
            "intent_question",
            "intent_action",
            "intent_planning"
        ]


context_engine = ContextEngine()