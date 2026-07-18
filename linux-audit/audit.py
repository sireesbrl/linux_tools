from audit.console import (
    print_suid_files,
    print_system,
    print_sudo_users,
    print_users,
    print_world_writable_directories,
    print_world_writable_files,
)
from audit.permissions import (
    get_suid_files,
    get_world_writable_directories,
    get_world_writable_files,
)
from audit.report import Report
from audit.system import get_system_info
from audit.users import (
    get_sudo_users,
    get_users,
)


def main():
    system = get_system_info()
    print_system(system)
    human_users, system_users = get_users()
    sudo_users = get_sudo_users()
    suid_files = get_suid_files()
    world_writable_files = get_world_writable_files()
    world_writable_directories = get_world_writable_directories()
    print_users(human_users, system_users)
    print_sudo_users(sudo_users)
    print_suid_files(suid_files)
    print_world_writable_files(world_writable_files)
    print_world_writable_directories(world_writable_directories)
    report = Report()
    report.system(system)
    report.users(human_users, system_users)
    report.sudo_users(sudo_users)
    report.permissions(
        suid_files,
        world_writable_files,
        world_writable_directories,
    )
    report.save()


if __name__ == "__main__":
    main()