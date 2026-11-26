#!/usr/bin/env python3
"""Summarize a mailbox export: top senders, messages per month, largest messages.

Usage:
    python3 mbox_organizer.py PATH [--organize DIR] [--top N]

PATH is an .mbox file or a folder of .eml files. With --organize, messages
are copied into per-sender-domain folders under DIR.
"""

import argparse
import email
import mailbox
import shutil
import sys
from collections import Counter
from email.utils import parseaddr, parsedate_to_datetime
from pathlib import Path


def message_info(msg, size, name):
    """Return (domain, month, subject, size, name, raw_bytes) for one message."""
    sender = parseaddr(msg.get("From", ""))[1] or "unknown"
    domain = sender.rsplit("@", 1)[-1].lower() if "@" in sender else "unknown"
    try:
        date = parsedate_to_datetime(msg.get("Date", ""))
        month = date.strftime("%Y-%m") if date else "unknown"
    except (TypeError, ValueError):
        month = "unknown"
    subject = msg.get("Subject", "(no subject)")
    return domain, month, subject, size, name, msg.as_bytes()


def read_mbox(path):
    """Yield (message, size, name) from an .mbox file."""
    box = mailbox.mbox(path, create=False)
    for key in box.keys():
        msg = box[key]
        yield msg, len(msg.as_bytes()), f"message-{key}"


def read_eml_dir(path):
    """Yield (message, size, name) from a folder of .eml files."""
    for eml in sorted(Path(path).glob("*.eml")):
        data = eml.read_bytes()
        msg = email.message_from_bytes(data)
        yield msg, len(data), eml.name


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help=".mbox file or folder of .eml files")
    parser.add_argument("--organize", metavar="DIR",
                        help="copy messages into per-sender-domain folders under DIR")
    parser.add_argument("--top", type=int, default=10,
                        help="how many top senders and largest messages to show (default: 10)")
    args = parser.parse_args(argv)

    path = Path(args.path)
    if path.is_file() and path.suffix.lower() == ".mbox":
        messages = list(read_mbox(path))
    elif path.is_dir():
        messages = list(read_eml_dir(path))
    else:
        print(f"Error: {args.path} is not an .mbox file or a folder of .eml files.",
              file=sys.stderr)
        return 1

    if not messages:
        print(f"No messages found in {args.path}.")
        return 0

    infos = [message_info(msg, size, name) for msg, size, name in messages]
    domains = Counter(info[0] for info in infos)
    months = Counter(info[1] for info in infos)
    largest = sorted(infos, key=lambda info: info[3], reverse=True)[:args.top]

    print(f"Messages: {len(infos)}")
    print(f"Total size: {sum(info[3] for info in infos)} bytes")

    print(f"\nTop senders by domain (top {args.top}):")
    for domain, count in domains.most_common(args.top):
        print(f"  {count:>5}  {domain}")

    print("\nMessages per month:")
    for month in sorted(months):
        print(f"  {month}  {months[month]}")

    print(f"\nLargest messages (top {args.top}):")
    for domain, month, subject, size, name, _raw in largest:
        print(f"  {size:>8} bytes  [{domain}] {subject} ({name})")

    if args.organize:
        out = Path(args.organize)
        for domain, _month, _subject, _size, name, raw in infos:
            folder = out / domain
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / (name if name.endswith(".eml") else name + ".eml")
            target.write_bytes(raw)
        print(f"\nOrganized {len(infos)} message(s) into {out}/")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
