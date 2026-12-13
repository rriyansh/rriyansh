# Reyansh Dixit

**AI systems engineer & full-stack developer**

I build local-first tools for working with AI, debugging CI and creating developer-facing demos. My projects include document Q&A with traceable citations, tooling that cuts unnecessary model calls, and browser workflows that turn source files into something people can use.

[Portfolio](https://iamreyansh.online/) · [Technical case studies](https://iamreyansh.online/projects) · [LinkedIn](https://www.linkedin.com/in/rriyansh) · [Email](mailto:riyanshs@proton.me)

![Project map: document intelligence, AI infrastructure and web tools](docs/media/project-map.svg)

## Quickstart & Run Commands

This is the GitHub profile README, not a runnable app. GitHub renders it automatically; there is no dependency install, environment setup, backend, or frontend server.

```bash
git clone https://github.com/rriyansh/rriyansh.git
cd rriyansh
cat README.md
```

For the runnable projects, use their own setup guides below.

## Start here

| Project | What it helps you do | Latest release in this showcase |
| --- | --- | --- |
| [MotionWeb](https://github.com/rriyansh/MotionWeb#readme) | Edit HTML/CSS animations, scrub the timeline and render MP4, WebM, GIF or PNG frames locally. Editing and export do not need an AI key. | [v1.0.0](https://github.com/rriyansh/MotionWeb/releases/tag/v1.0.0) |
| [Open Agent Skills](https://github.com/rriyansh/open-agent-skills#readme) | Review and install Markdown playbooks one at a time instead of replacing a project's agent instructions. The local CLI supports filterable JSON output. | [v0.2.0](https://github.com/rriyansh/open-agent-skills/releases/tag/v0.2.0) |
| [JUnit Triage](https://github.com/rriyansh/junit-triage#readme) | Compare JUnit XML reports to separate new and known failures. The GitHub Action can emit a count-only job summary. | [v2.1.0](https://github.com/rriyansh/junit-triage/releases/tag/v2.1.0) |
| [Packgate](https://github.com/rriyansh/packgate#readme) | Check and compare npm tarballs, Python wheels and ZIP files without extracting them. | [v0.2.0](https://github.com/rriyansh/packgate/releases/tag/v0.2.0) |
| [MCP API Bridge](https://github.com/rriyansh/mcp-api-bridge#readme) | Turn existing OpenAPI, Postman, REST manifest or GraphQL definitions into MCP tools without paying for an LLM call. | [v0.1.1](https://github.com/rriyansh/mcp-api-bridge/releases/tag/v0.1.1) |
| [Local RAG Pipeline Visualizer](https://github.com/rriyansh/Local-Rag-Pipeline-Visualizer#readme) | Inspect how ingestion, chunking and retrieval affect answers in an educational RAG prototype. | [v0.1.0](https://github.com/rriyansh/Local-Rag-Pipeline-Visualizer/releases/tag/v0.1.0) |

## Applied AI and web projects

- **[Reso Agent](https://github.com/rriyansh/RAG-Assistant):** Ask questions across documents and open the source pages behind an answer.
- **[Hybrid RAG with Reranking](https://github.com/rriyansh/hybrid-rag-with-reranking):** Combine BM25, vector search and reranking for PDF Q&A with page citations.
- **[LLM Cost Router](https://github.com/rriyansh/llm-cost-router):** Route requests between fast and reasoning models and reuse semantically similar answers.
- **[Invoice JSON Extractor](https://github.com/rriyansh/slm-invoice-json-extractor-lora):** Convert invoice text to validated JSON with Ollama and Pydantic; includes an experimental LoRA workflow, not a trained artifact.
- **[Mac Agent](https://github.com/rriyansh/macagent):** Run a local Ollama assistant on a Mac you control, with a mobile web interface.
- **[CRÈME café website](https://github.com/rriyansh/cremecake):** A Next.js café site with a filterable menu and a table inquiry handoff.

## Open-source contributions

- **[Coven Code #657](https://github.com/OpenCoven/coven-code/pull/657):** Proposed checking a fixed base commit so the merge-readiness command can detect a base update instead of reporting a misleading result.
- **[Arrow #1433](https://github.com/arrow-py/arrow/pull/1433):** Proposed a correction for past times being labeled as future when multi-unit formatting rounds displayed units to zero.

**Stack:** Python, TypeScript, FastAPI, React, Next.js, Ollama, Chroma, Qdrant and GitHub Actions.
