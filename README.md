# Reyansh Dixit

**AI Engineer & Full-Stack Developer** · Faridabad, India

I build local-first AI tools, retrieval systems with sources you can inspect, and browser apps that make technical work easier to see and use. I’m studying B.Tech CSE at Rawal Institute of Engineering and Technology (J.C. Bose University, YMCA).

[Portfolio](https://iamreyansh.online/) · [LinkedIn](https://www.linkedin.com/in/rriyansh) · [Instagram](https://www.instagram.com/f4reyansh/) · [X](https://x.com/folsriyansh) · [Email](mailto:riyanshs@proton.me)

## See the tools run

![Terminal playback: JUnit Triage compares two reports, Packgate checks a release archive, and MCP API Bridge inspects a local OpenAPI schema.](docs/media/terminal-showcase.gif)

The terminal replays real CLI output captured with synthetic fixtures. No hosted credentials are required. [Commands and full output](docs/media/terminal-transcript.txt).

## Project workbench

| Project | What you can do |
| --- | --- |
| [RAG Assistant](https://github.com/rriyansh/RAG-Assistant) | Ask questions about documents, inspect cited pages, and keep company knowledge separate. [Setup](https://github.com/rriyansh/RAG-Assistant#quickstart--run-commands) |
| [MotionWeb](https://github.com/rriyansh/MotionWeb) | Edit and scrub HTML/CSS scenes, then export MP4, WebM, GIF, PNG frames, or standalone code. [Setup](https://github.com/rriyansh/MotionWeb#quickstart--run-commands) |
| [JUnit Triage](https://github.com/rriyansh/junit-triage) | Compare JUnit XML and fail CI only on the regressions you choose to gate. [Install](https://github.com/rriyansh/junit-triage#quickstart--run-commands) |
| [Packgate](https://github.com/rriyansh/packgate) | Diff release archives and check that required files ship, without extracting them. [Install](https://github.com/rriyansh/packgate#quickstart) |
| [MCP API Bridge](https://github.com/rriyansh/mcp-api-bridge) | Turn existing API definitions into local MCP tools without an LLM API key. [Install](https://github.com/rriyansh/mcp-api-bridge#quickstart--run-commands) |
| [Open Agent Skills](https://github.com/rriyansh/open-agent-skills) | Inspect and install practical agent instructions without replacing a project’s existing guidance. [Install](https://github.com/rriyansh/open-agent-skills#quickstart-pick-a-task) |

### Try the CLIs

```sh
python -m pip install 'https://github.com/rriyansh/junit-triage/archive/refs/tags/v2.1.0.tar.gz'
python -m pip install 'git+https://github.com/rriyansh/packgate.git@v0.2.0'
python -m pip install 'git+https://github.com/rriyansh/mcp-api-bridge.git@v0.1.1'
npx --yes --package='git+https://github.com/rriyansh/open-agent-skills.git#v0.2.0' open-agent-skills --help
```

For the web apps, run `npm ci --ignore-scripts && npm run dev` in a MotionWeb checkout or follow the RAG Assistant environment setup before `docker compose up --build api frontend`.

## Stack

![Python, TypeScript, JavaScript, React, Next.js, FastAPI, Node.js, Docker, Playwright, Ollama, Supabase and GitHub Actions](docs/media/stack-strip.svg)

See [all repositories](https://github.com/rriyansh?tab=repositories) to find something worth starring, or [follow my work](https://github.com/rriyansh).
