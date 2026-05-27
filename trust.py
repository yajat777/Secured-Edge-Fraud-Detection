import time

users = {}

def get_trust(user_id):
    current_time = time.time()

    if user_id not in users:
        users[user_id] = {
            "trust": 70,
            "last": current_time,
            "streak": 0
        }
    else:
        last_seen = users[user_id]["last"]
        gap = current_time - last_seen
        days = gap / (60*60*24)

        # reduced decay
        if days >= 10:
            users[user_id]["trust"] -= 4
        elif days >= 5:
            users[user_id]["trust"] -= 2
        elif days >= 1:
            users[user_id]["trust"] -= 1

        users[user_id]["trust"] = max(0, users[user_id]["trust"])
        users[user_id]["last"] = current_time

    return users[user_id]["trust"]


def update_trust(user_id, decision):
    trust = users[user_id]["trust"]

    if decision == "BLOCK":
        trust -= 12
        users[user_id]["streak"] = 0

    elif decision == "VERIFY":
        trust -= 3
        users[user_id]["streak"] = 0

    elif decision == "ALLOW":
        users[user_id]["streak"] += 1

        # controlled growth
        if trust < 60:
            trust += 3
        elif trust < 80:
            trust += 2
        else:
            trust += 1

    trust = max(0, min(85, trust))

    users[user_id]["trust"] = trust
    users[user_id]["last"] = time.time()

    return trust