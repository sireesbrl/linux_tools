import grp

def get_users():
    human = []
    system = []
    with open("/etc/passwd") as f:
        for line in f:
            username, _, uid, gid, comment, home, shell = line.strip().split(":")
            user = {
                "username": username,
                "uid": int(uid),
                "shell": shell,
                "home": home,
            }
            if user["uid"] >= 1000:
                human.append(user)
            else:
                system.append(user)
    return human, system


def get_sudo_users():
    sudo_users = {"root"}
    for group in ("sudo", "wheel"):
        try:
            sudo_users.update(grp.getgrnam(group).gr_mem)
        except KeyError:
            pass
    return sorted(sudo_users)