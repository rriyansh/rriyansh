# Reyansh Dixit

**AI systems engineer & full-stack developer**

I build document Q&A systems with traceable sources, tools that reduce unnecessary LLM calls, and web apps that make those workflows easy to use. I also build small CLI tools that catch broken releases and make CI results easier to act on. I work mainly in Python and TypeScript, and document what each project does, how to run it, and where its limits are.

[Portfolio](https://iamreyansh.online/) · [Technical case studies](https://iamreyansh.online/projects) · [LinkedIn](https://www.linkedin.com/in/rriyansh) · [Email](mailto:riyanshs@proton.me)

![Project map: document intelligence, AI infrastructure and web tools](docs/media/project-map.svg)

## Developer tools

| Project | Purpose |
| --- | --- |
| [Packgate](https://github.com/rriyansh/packgate#readme) | Check the files inside npm tarballs, Python wheels, and ZIPs before publishing; compare package contents in CI without extracting them. |
| [JUnit Triage](https://github.com/rriyansh/junit-triage#readme) | Compare JUnit XML reports to spot new test failures and changed failure signatures. [v0.2.0](https://github.com/rriyansh/junit-triage/releases/tag/v0.2.0) includes a native GitHub Action. |
| [MCP API Bridge](https://github.com/rriyansh/mcp-api-bridge) | A local tooling project for turning existing API definitions into MCP tool descriptions. |

## Selected projects

| Project | Purpose |
| --- | --- |
| [LLM Cost Router](https://github.com/rriyansh/llm-cost-router#architecture-preview) | Reuse semantically similar answers and route requests between fast and reasoning models. |
| [Reso Agent](https://github.com/rriyansh/RAG-Assistant) | Ask questions across documents and open the source pages behind an answer. |
| [Hybrid RAG with Reranking](https://github.com/rriyansh/hybrid-rag-with-reranking#architecture-preview) | Combine BM25, vector search and reranking for PDF Q&A with page citations. |
| [MotionWeb](https://github.com/rriyansh/MotionWeb#editor-preview) | Preview HTML/CSS animations and export MP4 using Chromium and FFmpeg. [Source beta](https://github.com/rriyansh/MotionWeb/releases/tag/v1.0.0-beta.1). |
| [Invoice JSON Extractor](https://github.com/rriyansh/slm-invoice-json-extractor-lora#architecture-preview) | Turn invoice text into validated JSON with Ollama and Pydantic. Includes an experimental LoRA workflow. |
| [Mac Agent](https://github.com/rriyansh/macagent) | Run a local Ollama assistant on a Mac you control, with a mobile web interface. |

I'm also building the [Local RAG Pipeline Visualizer](https://github.com/rriyansh/Local-Rag-Pipeline-Visualizer) as an educational prototype. The [CRÈME café site](https://github.com/rriyansh/cremecake) is a separate example of my Next.js web work.

## Open-source contributions

- **[Arrow #1433](https://github.com/arrow-py/arrow/pull/1433):** Proposed a fix for past times being labeled as future when multi-unit formatting rounds every displayed unit to zero. Includes English and Hebrew regression tests.

## Tools I use

**Languages:** Python, TypeScript, JavaScript and SQL  
**Web:** FastAPI, React, Next.js, Vite and Tailwind CSS  
**AI and data:** Ollama, Pydantic, Chroma, Qdrant and BM25  
**Delivery:** GitHub Actions, Cloudflare Workers and Vercel

For a deeper look at implementation tradeoffs, see the [case studies](https://iamreyansh.online/projects). For collaboration, [send me an email](mailto:riyanshs@proton.me).
