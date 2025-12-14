import os

CRITICAL_FILES = [
    "engine/risk_engine.py",
    "policy/policies.yaml",
    "response/firewall_orchestrator.py"
]

def integrity_check():
    missing = [f for f in CRITICAL_FILES if not os.path.exists(f)]
    if missing:
        raise RuntimeError(f"Integrity failure: {missing}")
    print("Integrity check passed.")

if __name__ == "__main__":
    integrity_check()

