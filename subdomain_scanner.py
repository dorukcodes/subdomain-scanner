#!/usr/bin/env python3
# subdomain_scanner.py — dorukcodes

import argparse
import socket
import threading
from queue import Queue

import requests

BANNER = """
╔══════════════════════════════════════╗
║        SUBDOMAIN SCANNER             ║
║        github.com/dorukcodes         ║
╚══════════════════════════════════════╝
"""

DEFAULT_WORDLIST = [
    "admin","api","app","auth","beta","blog","cdn","cpanel","dashboard",
    "dev","docs","ftp","git","help","login","mail","monitor","mysql",
    "ns1","ns2","portal","remote","shop","smtp","ssh","staging",
    "static","status","support","test","vpn","webmail","www"
]

found = set()
lock = threading.Lock()
queue = Queue()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (dorukcodes scanner)"
}


def resolve_subdomain(subdomain):
    try:
        socket.gethostbyname(subdomain)
        return True
    except:
        return False


def check_subdomain(domain, timeout):
    while not queue.empty():
        word = queue.get()
        subdomain = f"{word}.{domain}"

        try:
            if not resolve_subdomain(subdomain):
                continue

            for protocol in ["http://", "https://"]:
                url = f"{protocol}{subdomain}"

                try:
                    resp = requests.get(url, timeout=timeout, headers=HEADERS, allow_redirects=True)

                    with lock:
                        if subdomain not in found:
                            print(f"[+] {subdomain} ({resp.status_code})")
                            found.add(subdomain)

                except:
                    pass

        finally:
            queue.task_done()


def load_wordlist(path):
    with open(path, "r") as f:
        return [line.strip() for line in f if line.strip()]


def resolve_domain(domain):
    try:
        return socket.gethostbyname(domain)
    except:
        return None


def main():
    print(BANNER)

    parser = argparse.ArgumentParser(description="Subdomain Scanner — dorukcodes")
    parser.add_argument("-d", "--domain", required=True)
    parser.add_argument("-w", "--wordlist")
    parser.add_argument("-t", "--threads", type=int, default=20)
    parser.add_argument("--timeout", type=float, default=3.0)
    args = parser.parse_args()

    domain = args.domain.strip().lower().replace("http://","").replace("https://","").rstrip("/")

    ip = resolve_domain(domain)
    if not ip:
        print("[!] Domain could not be resolved")
        return

    print(f"[*] Target  : {domain}")
    print(f"[*] IP      : {ip}")

    wordlist = load_wordlist(args.wordlist) if args.wordlist else DEFAULT_WORDLIST

    for word in wordlist:
        queue.put(word)

    for _ in range(min(args.threads, len(wordlist))):
        t = threading.Thread(target=check_subdomain, args=(domain, args.timeout), daemon=True)
        t.start()

    queue.join()

    print("\nScan complete.\n")


if __name__ == "__main__":
    main()
