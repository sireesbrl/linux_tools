from datetime import datetime
from pathlib import Path


class Report:
    def __init__(self):
        self.lines = []

    def heading(self, text: str, level: int = 1):
        self.lines.append(f'{"#" * level} {text}')
        self.lines.append("")

    def bullet(self, text: str):
        self.lines.append(f"- {text}")

    def table(self, headers, rows):
        if not rows:
            self.lines.append("*None found.*")
            self.lines.append("")
            return
        self.lines.append("| " + " | ".join(headers) + " |")
        self.lines.append("| " + " | ".join("---" for _ in headers) + " |")
        for row in rows:
            self.lines.append(
                "| " + " | ".join(str(col) for col in row) + " |"
            )
        self.lines.append("")

    def system(self, info):
        self.heading("Linux Security Audit")
        self.heading("System Information", 2)
        self.table(
            ["Property", "Value"],
            [
                ("Hostname", info["hostname"]),
                ("OS", info["os"]),
                ("Kernel", info["kernel"]),
            ],
        )

    def users(self, human_users, system_users):
        self.heading("Users", 2)
        self.heading(f"Human Users ({len(human_users)})", 3)
        self.table(
            ["Username", "UID", "Home"],
            [
                (
                    u["username"],
                    u["uid"],
                    u["home"],
                )
                for u in human_users
            ],
        )
        self.heading(f"System Users ({len(system_users)})", 3)
        self.table(
            ["Username", "UID", "Shell"],
            [
                (
                    u["username"],
                    u["uid"],
                    u["shell"],
                )
                for u in system_users
            ],
        )

    def sudo_users(self, users):
        self.heading(f"Sudo Users ({len(users)})", 2)
        self.table(
            ["Username"],
            [[user] for user in users],
        )

    def permissions(
        self,
        suid_files,
        world_writable_files,
        world_writable_directories,
    ):
        self.heading("Permissions", 2)
        self.heading(f"SUID Files ({len(suid_files)})", 3)
        self.table(
            ["Path"],
            [[path] for path in suid_files],
        )
        self.heading(
            f"World Writable Files ({len(world_writable_files)})",
            3,
        )
        self.table(
            ["Path"],
            [[path] for path in world_writable_files],
        )
        self.heading(
            f"World Writable Directories ({len(world_writable_directories)})",
            3,
        )
        self.table(
            ["Directory", "Permissions", "Sticky", "Risk"],
            [
                (
                    d["path"],
                    d["permissions"],
                    "Yes" if d["sticky"] else "No",
                    "SAFE" if d["sticky"] else "HIGH",
                )
                for d in world_writable_directories
            ],
        )

    def save(self):
        reports = Path("reports")
        reports.mkdir(exist_ok=True)
        filename = reports / (
            f"audit_{datetime.now():%Y-%m-%d_%H-%M-%S}.md"
        )
        filename.write_text(
            "\n".join(self.lines),
            encoding="utf-8",
        )
        print(f"\nReport saved to {filename}")