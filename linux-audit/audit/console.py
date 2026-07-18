def print_section(title: str):
    print(f"\n{title}")
    print("=" * len(title))


def print_table(title: str, headers, rows):
    print_section(title)
    if not rows:
        print("None found.")
        return
    widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(str(value)))
    header = "  ".join(
        str(headers[i]).ljust(widths[i])
        for i in range(len(headers))
    )
    print(header)
    print("-" * len(header))
    for row in rows:
        print(
            "  ".join(
                str(row[i]).ljust(widths[i])
                for i in range(len(row))
            )
        )


def print_system(info):
    print_section("System Information")
    rows = [
        ("Hostname", info["hostname"]),
        ("OS", info["os"]),
        ("Kernel", info["kernel"]),
    ]
    width = max(len(name) for name, _ in rows)
    for name, value in rows:
        print(f"{name:<{width}} : {value}")


def print_users(human_users, system_users):
    print_table(
        f"Human Users ({len(human_users)})",
        ["Username", "UID", "Home"],
        [
            (
                user["username"],
                user["uid"],
                user["home"],
            )
            for user in human_users
        ],
    )
    print_table(
        f"System Users ({len(system_users)})",
        ["Username", "UID", "Shell"],
        [
            (
                user["username"],
                user["uid"],
                user["shell"],
            )
            for user in system_users
        ],
    )


def print_sudo_users(users):
    print_table(
        f"Sudo Users ({len(users)})",
        ["Username"],
        [(user,) for user in users],
    )


def print_suid_files(files):
    print_table(
        f"SUID Files ({len(files)})",
        ["Path"],
        [(path,) for path in files],
    )


def print_world_writable_files(files):
    print_table(
        f"World Writable Files ({len(files)})",
        ["Path"],
        [(path,) for path in files],
    )


def print_world_writable_directories(directories):
    print_table(
        f"World Writable Directories ({len(directories)})",
        ["Directory", "Permissions", "Sticky", "Risk"],
        [
            (
                directory["path"],
                directory["permissions"],
                "Yes" if directory["sticky"] else "No",
                "SAFE" if directory["sticky"] else "HIGH",
            )
            for directory in directories
        ],
    )