# Open Brain

**A shared brain for developers who build.** Notes, ideas, projects, prompts, tools and learning paths on AI, software and everything around it, written by anyone, merged automatically.

No gatekeeping: if your pull request only touches the content folders and passes the checks, it merges itself. See [GOVERNANCE.md](GOVERNANCE.md).

## What's inside

| Folder | What goes there | Template |
|---|---|---|
| [`knowledge/`](knowledge/) | Explanations and guides, by topic: `ai-ml`, `agents`, `web`, `mobile`, `backend`, `devops`, `data`, `security`, `open-source`, `career` | [`note.md`](templates/note.md) |
| [`ideas/`](ideas/) | Things worth building, open for anyone to pick up | [`idea.md`](templates/idea.md) |
| [`projects/`](projects/) | What people here are building, with a log | [`project.md`](templates/project.md) |
| [`prompts/`](prompts/) | Tested prompts with example output | [`prompt.md`](templates/prompt.md) |
| [`tools/`](tools/) | Curated, dated tool lists | - |
| [`learn/`](learn/) | Learning paths from zero to useful | - |
| [`showcase/`](showcase/) | Finished things and what you learned | - |

New topic? Make a folder under `knowledge/` with a README.

## Contribute in 3 minutes

1. Fork, then copy a template: `cp templates/note.md knowledge/agents/tool-use-basics.md`.
2. Fill it in. Keep one topic per file and cite sources.
3. Open a pull request. The `content` check runs; if it passes, it merges.

Check locally first:

```bash
python3 scripts/check_content.py knowledge/agents/tool-use-basics.md
```

## Use it with an AI agent

The whole repo is plain Markdown with frontmatter, so agents can read it directly. Point Claude Code, Codex or Cursor at a clone and ask: "read `knowledge/agents/` and summarise what the community recommends for tool calling".

## Licence

Writing: CC BY 4.0. Code: MIT. See [GOVERNANCE.md](GOVERNANCE.md).
