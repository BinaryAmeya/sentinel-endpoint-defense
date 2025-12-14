from engine.signals import SIGNAL_WEIGHTS

def calculate_risk(events):
    score = 0
    reasons = []
    for e in events:
        sig = e.get("signal")
        if sig in SIGNAL_WEIGHTS:
            score += SIGNAL_WEIGHTS[sig]
            reasons.append(sig)
    return min(score,100), reasons
