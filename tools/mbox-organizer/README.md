# mbox-organizer

Read a mailbox export — an `.mbox` file (for example from Google Takeout) or a folder of `.eml` files — and print a summary: top senders by domain, messages per month, and the largest messages. With `--organize`, it also copies messages into per-sender-domain folders.

## Usage

```bash
# Summarize an .mbox export
python3 mbox_organizer.py /path/to/your/export.mbox

# Summarize a folder of .eml files
python3 mbox_organizer.py /path/to/eml-folder/

# Copy messages into folders by sender domain
python3 mbox_organizer.py /path/to/your/export.mbox --organize ./organized

# Show more (or fewer) top senders and largest messages
python3 mbox_organizer.py /path/to/your/export.mbox --top 5
```

Requires Python 3.8 or newer. No extra packages.

## Example output

```
Messages: 4
Total size: 1843 bytes

Top senders by domain (top 10):
      2  example.com
      1  newsletter.org
      1  shop.example

Messages per month:
  2026-10  3
  2026-11  1

Largest messages (top 10):
     712 bytes  [newsletter.org] Weekly Digest (message-2.eml)
     431 bytes  [example.com] Project update (message-0.eml)
```

## Notes

- The input is only read, never changed. `--organize` writes copies into a new folder.
- Sender grouping uses the domain of the `From` address. Messages without a sender go under `unknown`.
- Dates come from the `Date` header; messages without a readable date go under `unknown`.
