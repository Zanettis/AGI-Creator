---
topic: "AGI-Creator v2 Evolution"
status: research_complete
date: 2026-01-19
---

# Research and Requirements (PRD): AGI-Creator v2 Evolution

## 1. User Objective
- Evolve AGI-Creator from a terminal script to a modular platform for viral content creation.
- Implement specialized agents for:
    - **Persuasive Scripting**: Creating high-conversion social media scripts.
    - **Content Analysis**: Reverse-engineering successful videos to understand why they worked.
    - **Trend Discovery**: Finding the current "hype" and trending topics.
- Provide a premium User Experience with a Streamlit interface to manage scripts, monitored channels, and analysis results.

## 2. Current Codebase State (What we already have)
- **Related Components:**
    - [services.py](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/agents/services.py) - Central factory for `copywriter`, `trend_discovery`, and `content_analyst` agents.
    - [analysis_agent.py](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/agents/analysis_agent.py) - Tool-equipped agent for local folder/file analysis.
    - [app.py](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/app.py) - Main Streamlit entry point with sidebar navigation.
    - [pages/](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/pages/) - Dedicated UI pages for Trend Hub, Analysis Lab, and Studio.
    - [storage.py](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/agents/storage.py) - Postgres/Supabase session management.
    - [knowledge.py](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/agents/knowledge.py) - RAG system using PgVector and FastEmbed.
- **Available Utilities/Helpers:**
    - `get_db()`: Centralized Postgres connection.
    - `knowledge_base`: Pre-configured Agno Knowledge object.
    - `get_model()`: Centralized Groq LLM configuration.
- **Identified Patterns:**
    - **Modular Agent Factory**: Agents are instantiated via service functions to keep the UI decoupled.
    - **Local-First Analysis**: Transcriptions are stored as JSON in `Videos/` and read via local tools.
    - **Streamlit Navigation**: Multi-page app structure using `streamlit_option_menu` and the `pages/` directory.

## 3. Functional Requirements (The "What")
- [ ] **Unified Studio**: Finish integrating the `Studio` page to combine research and style blueprints into final scripts.
- [ ] **Trend Hub Refinement**: Fully implement the Trend Discovery agent's UI to display real-time "Hype" using Tavily.
- [ ] **Vault Implementation**: Create the "Vault" page to store and browse previously generated scripts and tracked creators.
- [ ] **Blueprint Persistance**: Save analysis results (Style Blueprints) to Supabase so they can be reused by the Copywriter agent without re-analyzing files.
- [ ] **Watchlist Hub**: UI section to manage "tracked channels" or "creators", integrating with the Analysis Lab.

## 4. What will NOT be done (Anti-Overengineering)
- **Direct Social APIs**: We will not use official TikTok/Instagram APIs (too complex/expensive). We stick to Tavily and hybrid web search.
- **Live Video Downloading**: The system expects manually provided transcriptions/JSON files in the `Videos/` folder.
- **Complex Auth**: The system will remain local-first/single-user for now.

## 5. Code References
- [services.py:L14](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/agents/services.py#L14) - Copywriter factory using `prompts/copywriter.md`.
- [analysis_agent.py:L25](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/agents/analysis_agent.py#L25) - Enhanced analysis agent with local file tools.
- [app.py:L34](file:///c:/Users/zanet/OneDrive/Desktop/Projetos/Agno%20-%20Agents/AGI-Creator/app.py#L34) - Main navigation layout.
