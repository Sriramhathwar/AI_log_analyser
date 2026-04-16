import subprocess

def fetch_macos_logs(duration="1m", max_lines=200):
    cmd = ["log", "show", "--last", duration, "--style", "syslog"]
    return subprocess.check_output(cmd, text=True)