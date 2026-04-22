import argparse
import datetime
import os
import platform
import shutil
import socket
import subprocess
from pathlib import Path


def run_command(command: list[str]) -> str:
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            return result.stdout.strip() or "(no output)"
        return f"(command failed: {' '.join(command)})\n{result.stderr.strip()}"
    except FileNotFoundError:
        return f"(command not found: {command[0]})"
    except Exception as e:
        return f"(error: {e})"


def get_date() -> str:
    return datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")


def get_hostname() -> str:
    return socket.gethostname()


def get_os_info() -> str:
    return f"{platform.system()} {platform.release()} ({platform.machine()})"


def get_uptime() -> str:
    if shutil.which("uptime"):
        return run_command(["uptime"])
    return "(uptime command not available)"


def get_load_average() -> str:
    try:
        load1, load5, load15 = os.getloadavg()
        return f"{load1:.2f} {load5:.2f} {load15:.2f}"
    except (OSError, AttributeError):
        return "(load average not available)"


def get_memory_info() -> str:
    if shutil.which("free"):
        return run_command(["free", "-h"])
    if platform.system() == "Darwin":
        return run_command(["vm_stat"])
    return "(memory command not available)"


def get_disk_info() -> str:
    if shutil.which("df"):
        return run_command(["df", "-h"])
    return "(df command not available)"


def get_logged_in_users() -> str:
    if shutil.which("who"):
        output = run_command(["who"])
        return output if output else "(no logged-in users)"
    return "(who command not available)"


def get_listening_ports() -> str:
    if shutil.which("ss"):
        return run_command(["ss", "-tulpn"])
    if shutil.which("netstat"):
        return run_command(["netstat", "-tulpn"])
    if platform.system() == "Darwin" and shutil.which("lsof"):
        return run_command(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN"])
    return "(no supported command found: ss/netstat/lsof)"


def get_failed_services() -> str:
    if shutil.which("systemctl"):
        return run_command(["systemctl", "--failed", "--no-pager"])
    return "(systemctl not available)"


def get_recent_logs() -> str:
    if shutil.which("journalctl"):
        return run_command(["journalctl", "-p", "3", "-n", "20", "--no-pager"])
    log_paths = [
        Path("/var/log/syslog"),
        Path("/var/log/messages"),
    ]
    for path in log_paths:
        if path.exists() and shutil.which("tail"):
            return run_command(["tail", "-n", "20", str(path)])
    return "(no supported log source found)"


def build_report() -> str:
    sections = {
        "System": [
            f"- Date: {get_date()}",
            f"- Hostname: {get_hostname()}",
            f"- OS: {get_os_info()}",
            f"- Load Average: {get_load_average()}",
        ],
        "Uptime": [f"```text\n{get_uptime()}\n```"],
        "Memory": [f"```text\n{get_memory_info()}\n```"],
        "Disk Usage": [f"```text\n{get_disk_info()}\n```"],
        "Logged-in Users": [f"```text\n{get_logged_in_users()}\n```"],
        "Listening Ports": [f"```text\n{get_listening_ports()}\n```"],
        "Failed Services": [f"```text\n{get_failed_services()}\n```"],
        "Recent Error Logs": [f"```text\n{get_recent_logs()}\n```"],
    }

    lines = ["# ops-check status report", ""]
    for title, content_lines in sections.items():
        lines.append(f"## {title}")
        lines.extend(content_lines)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def run_status(output: str | None) -> None:
    report = build_report()
    print(report)

    if output:
        path = Path(output)
        path.write_text(report, encoding="utf-8")
        print(f"Saved report to: {path}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="ops-check")
    subparsers = parser.add_subparsers(dest="command")

    status_parser = subparsers.add_parser(
        "status", help="Show basic system status")
    status_parser.add_argument(
        "-o",
        "--output",
        help="Write report to a Markdown file",
    )

    args = parser.parse_args()

    if args.command == "status":
        run_status(args.output)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
