Excellent prompt. Below is a **fully browsed, curated, exact‑link list** of the **best concrete blogs / articles** on **multi‑agent systems and their evaluation**, written by teams or practitioners who actually *built* these systems.

I’ve filtered aggressively for:

*   real engineering content (not hype)
*   explicit multi‑agent architectures
*   concrete eval ideas you can replicate

Where possible, I group links you should read *together*.

***

# 🔹 Anthropic — Real Multi‑Agent Systems in Production

### ✅ How We Built Our Multi‑Agent Research System

**(Must‑read. This is as real as it gets.)**

*   <https://www.anthropic.com/engineering/multi-agent-research-system>    [\[anthropic.com\]](https://www.anthropic.com/engineering/multi-agent-research-system)

Why this matters:

*   Planner → parallel sub‑agents → aggregator
*   Explicit discussion of **coordination, reliability, and evaluation pain points**
*   Directly replicable architecture

***

### ✅ Anthropic’s Multi‑Agent Harness (Critique & Evaluation)

*   <https://mergeshield.dev/blog/anthropic-multi-agent-harness-whats-missing>    [\[mergeshield.dev\]](https://mergeshield.dev/blog/anthropic-multi-agent-harness-whats-missing)

Why this matters:

*   Generator / Evaluator agent loop
*   Discussion of **shared blind spots**
*   Great inspiration for *eval ablations*

***

### ✅ Multi‑Agent Code Review (Parallel Agents + Aggregator)

*   <https://thenewstack.io/anthropic-launches-a-multi-agent-code-review-tool-for-claude-code/>    [\[thenewstack.io\]](https://thenewstack.io/anthropic-launches-a-multi-agent-code-review-tool-for-claude-code/)

Why this matters:

*   Multiple specialist agents
*   Aggregation + prioritization
*   Real performance metrics and false‑positive analysis

***

# 🔹 OpenAI — Agents + Evaluation Infrastructure

### ✅ OpenAI Agent Evals: How to Actually Test Agents

*   <https://team400.ai/blog/2026-03-openai-agent-evals-practical-guide>    [\[team400.ai\]](https://team400.ai/blog/2026-03-openai-agent-evals-practical-guide)

Why this matters:

*   Evaluating **agent trajectories**, not outputs
*   Tool correctness, stopping behavior, retries
*   Concrete eval harness structure

***

### ✅ OpenAI Agents SDK (Reference Architecture)

*   <https://openai.github.io/openai-agents-python/>    [\[openai.github.io\]](https://openai.github.io/openai-agents-python/)

Why this matters:

*   Handoffs between agents
*   Built‑in tracing + eval hooks
*   You can literally implement most blog patterns using this

***

### ✅ Building Multi‑Agents with OpenAI Agent SDK

*   <https://medium.com/@johnidouglasmarangon/building-multi-agents-with-openai-agent-sdk-8dd9ecfb7663>    [\[medium.com\]](https://medium.com/@johnidouglasmarangon/building-multi-agents-with-openai-agent-sdk-8dd9ecfb7663)

Replication value:

*   Clean multi‑agent delegation example
*   Real code, not pseudo‑architecture

***

# 🔹 Hugging Face — Best Writing on Agent Evaluation

### ✅ Rethinking Agent Evaluation Reporting

**(Possibly the best agent‑eval post right now.)**

*   <https://huggingface.co/spaces/open-agent-leaderboard/blog>    [\[huggingface.co\]](https://huggingface.co/spaces/open-agent-leaderboard/blog)

Why this matters:

*   Why pass/fail is useless for agents
*   Cost, steps, tool crashes, blame assignment
*   Highly replicable eval dimensions

***

### ✅ Agent Observability and Evaluation (Hands‑on)

*   <https://deepwiki.com/huggingface/agents-course/4.2-agent-observability-and-evaluation>    [\[deepwiki.com\]](https://deepwiki.com/huggingface/agents-course/4.2-agent-observability-and-evaluation)

Why this matters:

*   Traces, spans, tool success metrics
*   Practical observability + eval integration

***

### ✅ Building Agents with Hugging Face MCP + Sub‑Agents

*   <https://www.arcade.dev/blog/building-agents-with-hugging-faces-mcp-server-and-fast-agent>    [\[arcade.dev\]](https://www.arcade.dev/blog/building-agents-with-hugging-faces-mcp-server-and-fast-agent)

Why this matters:

*   Multi‑agent delegation
*   Tool routing
*   Model specialization (critical for evals)

***

# 🔹 LangChain — Agent Harnesses & Evaluation Loops

### ✅ Agent Observability Powers Agent Evaluation

*   <https://blog.langchain.com/agent-observability-powers-agent-evaluation/>    [\[blog.langchain.com\]](https://blog.langchain.com/agent-observability-powers-agent-evaluation/)

Why this matters:

*   Evaluation driven by **execution traces**
*   How to debug reasoning failures
*   Very translatable to any agent framework

***

### ✅ The Anatomy of an Agent Harness

*   <https://blog.langchain.com/>  
    *(Look for “The Anatomy of an Agent Harness”)*    [\[blog.langchain.com\]](https://blog.langchain.com/)

Why this matters:

*   Explicit harness abstractions
*   Planner / executor / evaluator roles

***

### ✅ LangChain’s AI Agent Evaluation Checklist

*   <https://asksurf.ai/pulse/en/langchain-ai-agent-evaluation-checklist-practical-guide>    [\[asksurf.ai\]](https://asksurf.ai/pulse/en/langchain-ai-agent-evaluation-checklist-practical-guide)

Why this matters:

*   Pragmatic eval workflow
*   Capability vs regression evals
*   Failure categorization

***

# 🔹 Independent but Extremely Valuable

### ✅ Chip Huyen — Agents & Evaluation

**(Framework‑level thinking, must‑read)**

*   <https://huyenchip.com/2025/01/07/agents.html>    [\[huyenchip.com\]](https://huyenchip.com/2025/01/07/agents.html)

Why this matters:

*   Agent failure modes
*   Evaluation philosophy
*   Planning vs tool selection trade‑offs

***

### ✅ Eugene Yan — Building News Agents + Evals

*   <https://eugeneyan.com/2025/04/20/building-news-agents-for-daily-news-recaps-with-mcp-q-and-tmux/>    [\[eugeneyan.com\]](https://eugeneyan.com/)

Why this matters:

*   Multi‑agent orchestration
*   Dataset + eval thinking
*   Production mindset

***

### ✅ Product Evals in Three Simple Steps

*   <https://eugeneyan.com/2025/11/23/product-evals-in-three-simple-steps/>    [\[eugeneyan.com\]](https://eugeneyan.com/)

Why this matters:

*   Translates cleanly to agent systems
*   Small labeled sets + eval harnesses

***

# 🔹 Academic‑but‑Engineering Useful (Optional)

### ✅ Robust Evaluation of Multi‑Agent Systems (Microsoft)

*   <https://techcommunity.microsoft.com/blog/healthcareandlifesciencesblog/towards-robust-evaluation-of-multi-agent-systems-in-clinical-settings/4435119>    [\[techcommun...rosoft.com\]](https://techcommunity.microsoft.com/blog/healthcareandlifesciencesblog/towards-robust-evaluation-of-multi-agent-systems-in-clinical-settings/4435119)

Worth skimming for:

*   Coordination failure metrics
*   Domain‑specific factuality evals

***

# ✅ Suggested Reading Order (Do This)

1.  Anthropic multi‑agent research system
2.  Hugging Face “Rethinking Agent Evaluation”
3.  OpenAI Agent Evals practical guide
4.  LangChain observability + harness posts
5.  Chip Huyen agents post

After this, you’ll be *ahead of most teams*.

***

If you want, next I can:

*   extract **replicable eval metrics** from these posts into a checklist
*   design a **minimal agent‑eval repo** aligned with these architectures
*   propose a **novel multi‑agent eval idea** that’s currently under‑explored

Just tell me which direction you want to go.
