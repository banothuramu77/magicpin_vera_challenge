from enum import Enum


class Action(str, Enum):

    SEND_RESEARCH_DIGEST = "send_research_digest"

    SEND_COMPLIANCE_ALERT = "send_compliance_alert"

    SEND_RECALL_REMINDER = "send_recall_reminder"

    SEND_PERFORMANCE_MESSAGE = "send_performance_message"

    SEND_FESTIVAL_CAMPAIGN = "send_festival_campaign"

    SEND_WINBACK_CAMPAIGN = "send_winback_campaign"

    SEND_IPL_PROMOTION = "send_ipl_promotion"

    SEND_REVIEW_RESPONSE = "send_review_response"

    SEND_PLANNING_ASSISTANCE = "send_planning_assistance"

    SEND_SUPPLY_ALERT = "send_supply_alert"

    SEND_REFILL_REMINDER = "send_refill_reminder"

    SEND_SPIKE_MESSAGE = "send_spike_message"

    SEND_DORMANCY_NUDGE = "send_dormancy_nudge"

    DO_NOTHING = "do_nothing"