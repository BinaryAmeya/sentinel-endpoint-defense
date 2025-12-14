from response.audit_log import log_event
from response.rollback import rollback
import time

def restrict_outbound(duration=15):
    log_event("Outbound restriction applied (SIMULATION).")
    print("Outbound traffic restricted (SIMULATED).")

    time.sleep(2)  # simulate duration handling

    rollback()
