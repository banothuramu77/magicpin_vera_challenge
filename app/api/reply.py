from fastapi import APIRouter

from app.storage.context_store import context_store

router = APIRouter()

conversations = {}


@router.post("/reply")
def reply(data: dict):
    merchant_id = data.get("merchant_id", "")
    message = data.get("message", "")
    conv_id = data.get("conversation_id", "")
    turn = data.get("turn_number", 1)

    merchant_entry = context_store.get("merchant", merchant_id)
    merchant = (merchant_entry or {}).get("payload", {})

    if conv_id not in conversations:
        conversations[conv_id] = {"turn": 0, "history": []}
    conv = conversations[conv_id]
    conv["turn"] = turn
    conv["history"].append({"role": "merchant", "message": message})

    body_lower = message.lower()
    hostile_phrases = ["stop messaging", "useless spam", "stop", "unsubscribe", "leave me alone"]
    auto_reply_phrases = ["thank you for contacting", "our team will respond", "we will get back"]

    if any(h in body_lower for h in hostile_phrases):
        return {"action": "end", "body": "Sorry to hear that. I will stop messaging you.", "conversation_id": conv_id}

    if turn >= 4 and any(a in body_lower for a in auto_reply_phrases):
        return {"action": "wait", "wait_seconds": 3600, "conversation_id": conv_id}

    if turn >= 2 and any(a in body_lower for a in auto_reply_phrases):
        return {"action": "wait", "wait_seconds": 300, "conversation_id": conv_id}

    commitment_phrases = ["ok lets do it", "lets do it", "whats next", "what next", "let's do it", "i'm in", "im in"]
    if any(c in body_lower for c in commitment_phrases):
        return {"action": "send", "body": "Great! Let me draft a campaign for you. Ill send it over shortly.", "conversation_id": conv_id}

    merchant_name = (merchant.get("identity") or {}).get("name", "there")
    return {"action": "send", "body": f"Thanks for your response, {merchant_name}. I will look into this and get back to you.", "conversation_id": conv_id}
