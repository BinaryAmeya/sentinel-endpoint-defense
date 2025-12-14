import os
from response.audit_log import log_event

def restrict_outbound():
    log_event("Firewall restriction simulated (no system changes).")
    print("Outbound traffic temporarily restricted (SIMULATION).")
