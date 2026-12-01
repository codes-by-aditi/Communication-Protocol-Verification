"""Finite-state protocol model and product-automaton exploration."""
from collections import deque

# Product state is (sender_state, receiver_state).
TRANSITIONS = {
    ("IDLE", "IDLE", "send_request"): ("REQUEST_SENT", "IDLE"),
    ("REQUEST_SENT", "IDLE", "request_received"): ("REQUEST_SENT", "REQUEST_RECEIVED"),
    ("REQUEST_SENT", "REQUEST_RECEIVED", "auth_success"): ("AUTHENTICATED", "AUTH_OK"),
    ("REQUEST_SENT", "REQUEST_RECEIVED", "auth_failure"): ("FAILED", "FAILED"),
    ("AUTHENTICATED", "AUTH_OK", "send_message"): ("WAIT_ACK", "AUTH_OK"),
    ("WAIT_ACK", "AUTH_OK", "message_received"): ("WAIT_ACK", "MESSAGE_RECEIVED"),
    ("WAIT_ACK", "MESSAGE_RECEIVED", "send_ack"): ("WAIT_ACK", "ACK_SENT"),
    ("WAIT_ACK", "ACK_SENT", "ack_received"): ("DONE", "ACK_SENT"),
    ("DONE", "ACK_SENT", "complete"): ("DONE", "DONE"),
    ("WAIT_ACK", "AUTH_OK", "timeout"): ("TIMEOUT", "AUTH_OK"),
    ("TIMEOUT", "AUTH_OK", "retransmit"): ("RETRANSMIT", "AUTH_OK"),
    ("RETRANSMIT", "AUTH_OK", "message_received"): ("RETRANSMIT", "MESSAGE_RECEIVED"),
    ("RETRANSMIT", "MESSAGE_RECEIVED", "send_ack"): ("RETRANSMIT", "ACK_SENT"),
    ("RETRANSMIT", "ACK_SENT", "ack_received"): ("DONE", "ACK_SENT"),
}

SENDER_STATES = ["IDLE", "REQUEST_SENT", "AUTHENTICATED", "WAIT_ACK", "TIMEOUT", "RETRANSMIT", "DONE", "FAILED"]
RECEIVER_STATES = ["IDLE", "REQUEST_RECEIVED", "AUTH_OK", "MESSAGE_RECEIVED", "ACK_SENT", "DONE", "FAILED"]

def verify_sequence(actions):
    state = ("IDLE", "IDLE")
    trace = [state]
    errors = []
    for action in actions:
        next_state = TRANSITIONS.get((state[0], state[1], action))
        if next_state is None:
            errors.append(f"Invalid action '{action}' from product state {state}.")
            trace.append(("INVALID", action))
            break
        state = next_state
        trace.append(state)
    return {
        "trace": trace,
        "final_state": state,
        "errors": errors,
        "accepted": state == ("DONE", "DONE") and not errors,
        "complete": state in (("DONE", "DONE"), ("FAILED", "FAILED")),
    }

def explore_product():
    start = ("IDLE", "IDLE")
    queue = deque([start])
    seen = {start}
    edges = []
    while queue:
        state = queue.popleft()
        for (s, r, action), nxt in TRANSITIONS.items():
            if (s, r) == state:
                edges.append({"from": state, "action": action, "to": nxt})
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)

    all_states = {(s, r) for s in SENDER_STATES for r in RECEIVER_STATES}
    terminal = {("DONE", "DONE"), ("FAILED", "FAILED")}
    sources = {edge["from"] for edge in edges}
    deadlocks = sorted(state for state in seen if state not in sources and state not in terminal)
    unreachable = sorted(all_states - seen)
    return {
        "reachable": sorted(seen),
        "unreachable": unreachable,
        "deadlocks": deadlocks,
        "edges": edges,
        "counts": {"reachable": len(seen), "unreachable": len(unreachable), "deadlocks": len(deadlocks)}
    }
