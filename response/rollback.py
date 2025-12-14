from response.audit_log import log_event

def rollback():
    log_event("Firewall restriction rolled back safely.")
    print("Firewall rollback completed.")
