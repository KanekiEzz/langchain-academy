# 🦜🕸️ LangChain Academy — LangGraph & Agentic Workflows

> **Forked & Extended from [langchain-ai/langchain-academy](https://github.com/langchain-ai/langchain-academy)** — Hands-on notebooks, custom experiments, and implementations exploring **LangChain** and **LangGraph** architectures, covering state management, graph routing, tool calling, custom embeddings, and human-in-the-loop workflows.

---

## 📂 Repository Structure

```text
langchain-academy/
├── langchain-academy/                       # Core academy source files & utilities
├── module-0/                                # Initial setup & environment configuration
├── module-1/                                # Core LangGraph concepts, routers, & deployment notebooks
├── module-2/                                # Arithmetic tools, state reducers, & human-in-the-loop approval
├── GenerativeAIEmbeddings_integration.ipynb # Custom Generative AI embeddings integration
├── graph.png                                # Visual representation of compiled LangGraph workflow
├── pyproject.toml                           # Project dependencies & configuration
├── uv.lock                                  # Locked dependency tree (managed via uv)
└── License                                  # MIT License
```

---

## 🚀 Key Topics Covered

* **Module 0 — Foundations:** Environment setup, API configuration, and basic model invocations.
* **Module 1 — Graph Architecture & Deployment:** Building stateful graphs, conditional routing, memory persistence, and deployment workflows.
* **Module 2 — Tool Calling & Human-in-the-Loop:** Integrating custom arithmetic tools into LangGraph workflows with user approval interrupts.
* **Embeddings Integration:** Working with Generative AI embedding models (`GenerativeAIEmbeddings_integration.ipynb`).

---

## 🛠️ Setup & Installation

This project uses **[uv](https://github.com/astral-sh/uv)** for fast Python dependency management.

### 1. Clone the repository
```bash
git clone https://github.com/KanekiEzz/langchain-academy.git
cd langchain-academy
```

### 2. Install dependencies
```bash
uv sync
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your API keys:
```env
OPENAI_API_KEY=your_openai_api_key
GOOGLE_API_KEY=your_google_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
```

### 4. Launch Jupyter
```bash
uv run jupyter lab
```

---

## 📊 Workflow Visualization

![LangGraph Workflow](./graph.png)

---

## 🙏 Acknowledgments

Based on the official **[LangChain Academy](https://github.com/langchain-ai/langchain-academy)** curriculum by LangChain AI, with additional notebooks and custom integrations.

## 📄 License

This project is licensed under the **MIT License** — see the [License](./License) file for details.
