#!/usr/bin/env python3
"""
Automated Compliance Checker (basic)
- Checks local files by default; optionally connect to remote host via SSH (paramiko)
- Sample checks:
  * SSH: PermitRootLogin no, PasswordAuthentication no
  * /etc/login.defs for PASS_MAX_DAYS/PASS_MIN_LEN
  * ufw status (if available)
Usage:
  python compliance_check.py --local
  python compliance_check.py --remote --host 1.2.3.4 --user ubuntu --key /path/to/key
"""
import argparse, subprocess, re, os
import paramiko

def run_local(cmd):
    try:
        out = subprocess.check_output(cmd, shell=True, stderr=subprocess.DEVNULL, universal_newlines=True)
        return out
    except Exception as e:
        return ""

def run_ssh(host, user, key_path, cmd):
    k = paramiko.RSAKey.from_private_key_file(key_path) if key_path else None
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(hostname=host, username=user, pkey=k, timeout=10)
    stdin, stdout, stderr = ssh.exec_command(cmd)
    return stdout.read().decode()

def check_ssh_config(content):
    res = {}
    m = re.search(r'^\s*PermitRootLogin\s+(\S+)', content, re.MULTILINE)
    res['PermitRootLogin'] = m.group(1) if m else 'missing'
    m = re.search(r'^\s*PasswordAuthentication\s+(\S+)', content, re.MULTILINE)
    res['PasswordAuthentication'] = m.group(1) if m else 'missing'
    return res

def check_login_defs(content):
    res = {}
    m = re.search(r'^\s*PASS_MAX_DAYS\s+(\d+)', content, re.MULTILINE)
    if m: res['PASS_MAX_DAYS'] = int(m.group(1))
    m = re.search(r'^\s*PASS_MIN_LEN\s+(\d+)', content, re.MULTILINE)
    if m: res['PASS_MIN_LEN'] = int(m.group(1))
    return res

def check_firewall(output):
    if "inactive" in output.lower() or output.strip()=="":
        return "inactive"
    else:
        return "active"

def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--local", action="store_true")
    group.add_argument("--remote", action="store_true")
    parser.add_argument("--host")
    parser.add_argument("--user")
    parser.add_argument("--key")
    args = parser.parse_args()

    if args.local:
        ssh_conf = run_local("cat /etc/ssh/sshd_config")
        login_defs = run_local("cat /etc/login.defs")
        ufw = run_local("ufw status") or run_local("systemctl status firewalld")
    else:
        ssh_conf = run_ssh(args.host, args.user, args.key, "cat /etc/ssh/sshd_config")
        login_defs = run_ssh(args.host, args.user, args.key, "cat /etc/login.defs")
        ufw = run_ssh(args.host, args.user, args.key, "ufw status || systemctl status firewalld || echo 'no-fw'")

    report = {}
    report['ssh'] = check_ssh_config(ssh_conf)
    report['login_defs'] = check_login_defs(login_defs)
    report['firewall'] = check_firewall(ufw)
    print(report)

if __name__ == "__main__":
    main()
