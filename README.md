# 🔗 LangChain Using NIM

Hands-on notebooks and runnable agents adapted from LangChain Academy's **Foundation: Introduction to LangChain - Python** ([`lca-lc-foundations`](https://github.com/langchain-ai/lca-lc-foundations) · [Getting Set Up](https://academy.langchain.com/courses/take/foundation-introduction-to-langchain-python/texts/71234844-getting-set-up-text)) to run with **NVIDIA NIM** (`langchain-nvidia-ai-endpoints`) instead of OpenAI, plus **Google Gemini** (`langchain-google-genai`) for audio and video inputs in Module 1.

---

## 🚀 Setup

### Prerequisites
- The **Chrome** browser is recommended (for LangGraph Studio / web previews)
- **git** is recommended
- A package/project manager: **[`uv`](https://docs.astral.sh/uv/) (recommended)** or `pip`
  - *Note:* `uv` is also required in Module 2, Lesson 1 (`2.1_mcp.ipynb`) to run `mcp-server-time` with `uvx`
- **Python `>=3.12, <3.14`** (this workspace uses **Python 3.13**; `uv` can manage it for you)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/rahulp73/LangChain-Using-NIM.git
   cd LangChain-Using-NIM
   ```

2. **Copy `.env.example` to `.env`**

   **Windows (PowerShell)**
   ```powershell
   Copy-Item .env.example .env
   ```

   **macOS / Linux**
   ```bash
   cp .env.example .env
   ```

3. **Edit `.env` and add your API keys**
   - **NVIDIA API Key** (`NVIDIA_API_KEY`) — used across Modules 1–3 for `ChatNVIDIA` and `NVIDIAEmbeddings`. Get one from [NVIDIA Build](https://build.nvidia.com/).
   - **Tavily API Key** (`TAVILY_API_KEY`) — used for web search (Module 1 `1.2_web_search.ipynb`, `1.5_personal_chef.*`; Module 2 `2.1_mcp_server.py`, `2.4_wedding_planners.ipynb`; Module 3 `3.4_dynamic_tools.ipynb`). [Tavily](https://tavily.com/) offers a free tier.
   - **Gemini API Key** (`GEMINI_API_KEY`) — used for audio and video inputs in Module 1 (`1.4_multimodal_messages.ipynb`). Get one from [Google AI Studio](https://aistudio.google.com/).
   - **Optional — LangSmith** — for tracing, debugging, and evaluation.

   ```env
   # Required
   NVIDIA_API_KEY='your_nvidia_api_key_here'
   TAVILY_API_KEY='your_tavily_api_key_here'
   GEMINI_API_KEY='your_gemini_api_key_here'

   # Optional for evaluation and tracing
   #LANGSMITH_API_KEY='your_langsmith_api_key_here'
   #LANGSMITH_TRACING=true
   #LANGSMITH_PROJECT=langchain-using-nim
   # Uncomment the following if you are on the EU instance:
   #LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
   ```

4. **Create a virtual environment and install dependencies**

   **Using `uv` (recommended)**
   ```bash
   uv venv --python 3.13
   ```

   Activate the environment:
   - Windows (PowerShell): `.\.venv\Scripts\Activate.ps1`
   - macOS / Linux: `source .venv/bin/activate`

   Install packages from `requirements.txt`:
   ```bash
   uv pip install -r requirements.txt
   ```

   **Using `pip`**
   ```bash
   python -m venv .venv
   # Activate (.venv\Scripts\Activate.ps1 on Windows, source .venv/bin/activate on macOS/Linux)
   pip install -r requirements.txt
   ```

### Run Notebooks

**Using `uv` (recommended)**
```bash
uv run jupyter lab
```

**Using `pip` (with `.venv` activated)**
```bash
jupyter lab
```

> Keep each notebook's working directory set to its module folder (`module-1/`, `module-2/`, or `module-3/`) so relative paths such as `resources/Chinook.db` and `resources/2.1_mcp_server.py` resolve correctly.

### Run Studio (optional)

Move into `module-1` or `module-3` first (each folder contains a `langgraph.json` pointing to `../.env`):

**Personal Chef agent (`module-1/1.5_personal_chef.py`)**
```bash
cd module-1
uv run langgraph dev
```

**Email agent (`module-3/3.5_email_agent.py`)**
```bash
cd module-3
uv run langgraph dev
```

*(With `.venv` activated, you can also run `langgraph dev` directly.)*

---

## 📚 Lessons

This repository contains three modules introducing LangChain's core agent-building features:

### Module 1: Create Agent
- **`1.1_foundational_models.ipynb`** — Initialize and invoke `ChatNVIDIA`, create a basic agent, and stream tokens.
- **`1.1_prompting.ipynb`** — Use system prompts, few-shot examples, structured prompts, and Pydantic structured output.
- **`1.2_tools.ipynb`** — Define custom tools with `@tool` and bind them to an agent.
- **`1.2_web_search.ipynb`** — Give an agent real-time web search using Tavily.
- **`1.3_memory.ipynb`** — Maintain multi-turn conversation memory with `InMemorySaver` and `thread_id`.
- **`1.4_multimodal_messages.ipynb`** — Send text and images to NVIDIA NIM, and audio/video to Gemini (`gemini-3.5-flash`).
- **Project — Personal Chef (`1.5_personal_chef.ipynb`, `1.5_personal_chef.py`, `langgraph.json`)** — Suggest recipes from leftover ingredients using web search, ready to serve with `langgraph dev`.

### Module 2: Advanced Agent
- **`2.1_mcp.ipynb` (`resources/2.1_mcp_server.py`)** — Connect an agent to a local stdio FastMCP server (Tavily + OpenClaw README) and the online `mcp-server-time` server via `uvx`.
- **`2.1_travel_agent.ipynb`** — Search flights through Kiwi's streamable HTTP MCP server (`https://mcp.kiwi.com`).
- **`2.2_runtime_context.ipynb`** — Pass read-only per-run configuration with `context_schema` and `ToolRuntime`.
- **`2.2_state.ipynb`** — Extend `AgentState` and read/update custom fields using `Command`.
- **`2.3_multi_agent.ipynb`** — Delegate math tasks from a coordinator agent to specialized subagents.
- **Project — Wedding Planner (`2.4_wedding_planners.ipynb`)** — Coordinate flight, venue, and playlist subagents using Kiwi MCP (with retries), Tavily search limits, and Chinook SQLite.
- **`bonus_rag.ipynb`** — Build a PDF RAG agent over `resources/acmecorp-employee-handbook.pdf` using `NVIDIAEmbeddings` and `InMemoryVectorStore`.
- **`bonus_sql.ipynb`** — Query the sample `resources/Chinook.db` SQLite database with a SQL agent.

### Module 3: Production-Ready Agent
- **`3.2_managing_messages.ipynb`** — Handle long threads with `SummarizationMiddleware` and trim `ToolMessage`s using `@before_agent` + `RemoveMessage`.
- **`3.3_hitl.ipynb`** — Pause tool execution for human approval, rejection, or edits with `HumanInTheLoopMiddleware`.
- **`3.4_dynamic_models.ipynb`** — Switch models at runtime with `@wrap_model_call` based on conversation length.
- **`3.4_dynamic_prompts.ipynb`** — Change the system prompt dynamically with `@dynamic_prompt` using runtime context.
- **`3.4_dynamic_tools.ipynb`** — Control which tools an agent can access based on `user_role`.
- **Project — Email Assistant (`3.5_email_agent.ipynb`, `3.5_email_agent.py`, `langgraph.json`)** — Authenticate users, unlock inbox/email tools dynamically, and require HITL approval before sending emails.
- **Bonus — Agent Chat UI (`module-3/agent-chat-ui/`)** — Next.js chat frontend for LangGraph servers (see [`module-3/agent-chat-ui/README.md`](module-3/agent-chat-ui/README.md)).

---

## 🤖 Models Used

| Model | Class | Used In |
| --- | --- | --- |
| `nvidia/nemotron-3.5-super-vl-120b-a12b` | `ChatNVIDIA` | Primary model across Modules 1–3 |
| `nvidia/nemotron-3.5-bolt-e4b` | `ChatNVIDIA` | Subagents in `module-2/2.3_multi_agent.ipynb` |
| `thinkingmachines/inkling-2-mini` | `ChatNVIDIA` | Short-conversation model in `module-3/3.4_dynamic_models.ipynb` |
| `qwen/qwen4-35b-a3b` | `ChatNVIDIA` | Base model placeholder in `module-3/3.4_dynamic_models.ipynb` |
| `nvidia/nemotron-3.5-embed-8b` | `NVIDIAEmbeddings` | Embeddings in `module-2/bonus_rag.ipynb` |
| `gemini-3.5-flash` | `ChatGoogleGenerativeAI` | Audio & video inputs in `module-1/1.4_multimodal_messages.ipynb` |

---

## 📖 Related Resources

### Model Providers
- The upstream LangChain Academy course uses OpenAI (`gpt-5-nano`) by default; this repo replaces it with **NVIDIA NIM** models via `langchain-nvidia-ai-endpoints` and uses **Google Gemini** (`gemini-3.5-flash`) for audio/video multimodal examples in Module 1.
- You can swap providers by updating `.env` and the model initialization calls. See the [LangChain chat models docs](https://docs.langchain.com/oss/python/integrations/chat) for other integrations.
- **Tavily** returns LLM-friendly web search results and provides a generous free tier.

### Getting Started with LangSmith (Optional)
1. Create a [LangSmith account](https://smith.langchain.com/) and generate a LangSmith API key.
2. Add `LANGSMITH_API_KEY` to your `.env` file and uncomment `LANGSMITH_TRACING=true` (and `LANGSMITH_PROJECT` / `LANGSMITH_ENDPOINT` if needed).
3. Make sure a valid `LANGSMITH_API_KEY` is set whenever `LANGSMITH_TRACING=true`.

### Environment Variables
- Notebooks and scripts use `python-dotenv` (`load_dotenv()`) to load values from `.env` — you do not need to export them globally.
- By default, `load_dotenv()` does **not** override environment variables already set in your system environment, so watch for conflicts if you have older keys exported globally.

### Development Environment
- Notebooks can be run via `jupyter lab` or directly in **VS Code**, **Cursor**, or **Windsurf** by selecting the `.venv` Python kernel.

### Repository Notes
- `module-3/` starts at `3.2_managing_messages.ipynb` (there is no `3.1` notebook).
- In `module-2/2.1_mcp.ipynb`, the local MCP server is launched with `"command": "python"`, so ensure `.venv` is activated on `PATH`.
- In `module-3/3.3_hitl.ipynb`, re-run the initial `agent.invoke(...)` cell (or use a fresh `thread_id`) before trying each decision flow (Approve / Reject / Edit), otherwise resuming a completed thread raises `KeyError: '__interrupt__'`.
- `module-3/3.5_email_agent.py` and `3.5_email_agent.ipynb` use placeholder demo credentials (`julie@example.com` / `password123`) in `EmailContext`.
- `module-3/agent-chat-ui` currently does not include `src/lib/` in this repository; restore those helper files or clone upstream [`langchain-ai/agent-chat-ui`](https://github.com/langchain-ai/agent-chat-ui) to run the UI from scratch.
