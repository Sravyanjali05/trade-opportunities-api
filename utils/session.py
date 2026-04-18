sessions = {}

def track_session(user):
    if user not in sessions:
        sessions[user] = {"requests": 1}
    else:
        sessions[user]["requests"] += 1

    return sessions[user]