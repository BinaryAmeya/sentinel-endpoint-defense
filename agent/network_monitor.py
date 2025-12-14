import psutil

def network_activity():
    conns = psutil.net_connections()
    outbound = [c for c in conns if c.raddr]
    if len(outbound) > 20:
        return {
            "type": "network",
            "signal": "possible_beaconing",
            "connections": len(outbound)
        }
    return None

if __name__ == "__main__":
    print(network_activity())
