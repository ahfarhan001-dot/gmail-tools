# gmail-tools

Open-source tools and reusable skills for managing a Gmail inbox. Small, practical things that help you sort mail, answer faster, and unsubscribe from what you never read — built in the open, free for everyone to use.

## What's inside

### Skills (`skills/`)

Reusable skill packs you can drop into your AI coding setup. Each skill is a single folder with a `SKILL.md` that tells the AI exactly how to do one job well.

| Skill | What it does |
| --- | --- |
| [gmail-triage](skills/gmail-triage/) | Sorts an inbox into urgent, newsletters, and subscriptions — and drafts short replies and an unsubscribe list. |

### Tools (`tools/`)

Small command-line tools you can run right away. No setup, no dependencies beyond Python 3.

| Tool | What it does |
| --- | --- |
| [mbox-organizer](tools/mbox-organizer/) | Reads an `.mbox` export or a folder of `.eml` files and prints a summary: top senders, messages per month, largest messages. |

## Quick start

```bash
git clone https://github.com/ahfarhan001-dot/gmail-tools.git
cd gmail-tools

# Summarize a Gmail export (Google Takeout .mbox file)
python3 tools/mbox-organizer/mbox_organizer.py /path/to/your/export.mbox
```

Skills are plain Markdown — copy a skill folder into your AI tool's skills directory and it just works.

## About this project

This is a new project, started in November 2026. It is small and growing — there are no download counts or user numbers to show yet, and none are claimed here.

## Roadmap

- More skills: reply-drafter, newsletter-digest
- More tools: attachment finder, duplicate-mail detector
- Every addition stays small, documented, and dependency-free where possible

## Contributing

Found a bug or want to add a skill or tool? Open an issue or a pull request on GitHub. Keep it small, keep it documented, keep it working.

## License

MIT — see [LICENSE](LICENSE).
