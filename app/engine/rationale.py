class RationaleBuilder:

    def build(self, decision):

        # If the decision already contains detailed reasons,
        # return them directly.
        reasons = decision.get("reasons")

        if reasons:
            return reasons

        action = decision.get("action")
        score = decision.get("score", 0)

        return [
            f"Selected action: {action}",
            f"Final score: {score}"
        ]


rationale_builder = RationaleBuilder()