import os
import stat
from audit.utils import run_command

def get_suid_files():
    output = run_command([
        "find",
        "/",
        "-perm",
        "-4000",
    ])
    return output.splitlines() if output else []


def get_world_writable_directories():
    output = run_command([
        "find",
        "/",
        "-xdev",
        "-type",
        "d",
        "-perm",
        "-0002",
    ])
    directories = []
    if not output:
        return directories
    for path in output.splitlines():
        try:
            mode = os.stat(path).st_mode
            directories.append({
                "path": path,
                "permissions": stat.filemode(mode),
                "sticky": bool(mode & stat.S_ISVTX),
            })
        except OSError:
            pass
    return directories


def get_world_writable_files():
    files = run_command([
        "find",
        "/",
        "-xdev",
        "-type",
        "f",
        "-perm",
        "-0002",
    ])

    return files.splitlines() if files else []