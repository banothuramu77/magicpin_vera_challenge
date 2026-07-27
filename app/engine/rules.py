from app.engine.actions import Action


def evaluate_rules(context):

    scores = {
        Action.PROMOTE_OFFER: 0,
        Action.WINBACK: 0,
        Action.RESEARCH_UPDATE: 0,
        Action.FESTIVAL_GREETING: 0,
        Action.CUSTOMER_RECALL: 0
    }

    performance = context.get("performance", {})
    offers = context.get("offers", [])

    sales_drop = performance.get("sales_drop", 0)

    if sales_drop > 15:
        scores[Action.PROMOTE_OFFER] += 40

    if offers:
        scores[Action.PROMOTE_OFFER] += 20

    return scores