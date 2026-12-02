<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=180&text=ROUTE%20GENAI%20DIPLOMA&fontSize=46&fontColor=ffffff&fontAlignY=42&desc=Assignments%20%7C%20Projects%20%7C%20Learning%20Log&descAlignY=66&descSize=16" width="100%" alt="Route GenAI Diploma"/>

# Noureldin Atef Ragab

**Generative AI Diploma Student — Route Academy**

*Building a strong engineering foundation for production-grade AI systems.*

<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+"/>
  <img src="https://img.shields.io/badge/asyncio-Concurrency-2C5364?style=for-the-badge&logo=python&logoColor=white" alt="asyncio"/>
  <img src="https://img.shields.io/badge/Generative%20AI-Diploma-1F2937?style=for-the-badge" alt="Generative AI"/>
  <img src="https://img.shields.io/badge/Status-In%20Progress-0E7C3A?style=for-the-badge" alt="In progress"/>
</p>

<p>
    <a href="https://github.com/NourAtef112"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>
  <!-- TODO add LinkedIn handle: <a href="https://www.linkedin.com/in/YOUR-LINKEDIN-HANDLE"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a> -->
</p>

</div>

---

## Table of Contents

1. [About Me](#about-me)
2. [About This Repository](#about-this-repository)
3. [Assignments](#assignments)
4. [Featured Work: Python Concurrency](#featured-work-python-concurrency--async-execution)
5. [Repository Structure](#repository-structure)
6. [Getting Started](#getting-started)
7. [Contact](#contact)

---

## About Me

I am a student in the **Route Generative AI Diploma**, progressing from rigorous Python fundamentals toward designing and shipping AI-powered applications.

<table>
<tr>
<td width="50%" valign="top">

### Focus Areas

- **Clean, well-documented Python**
- **Understanding behavior, not just results** — knowing *why* code works
- **Concurrency and performance** — the backbone of scalable AI services
- **Path ahead:** LLMs, Retrieval-Augmented Generation, and AI agents

</td>
<td width="50%" valign="top">

### Technical Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![asyncio](https://img.shields.io/badge/asyncio-2C5364?style=flat-square&logo=python&logoColor=white)
![threading](https://img.shields.io/badge/threading-306998?style=flat-square&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white)

</td>
</tr>
</table>

---

## About This Repository

This repository is the **official record of my assignments and projects** for the Route GenAI Diploma. Every topic is self-contained in its own directory and follows the same standard:

| Standard | Description |
|---|---|
| **Runnable code** | Each assignment runs with a single command and no external dependencies. |
| **Dedicated documentation** | Each folder has its own README explaining every task and what to observe. |
| **Concept-driven structure** | Tasks build progressively, so each concept is clear by the end. |

> [!NOTE]
> This is an active repository. New assignments are added as the diploma progresses.

---

## Assignments

| No. | Assignment | Topic | Key Concepts | Status |
|:---:|---|---|---|:---:|
| **01** | [**Async and Sync Functions**](Async-and-Sync-Functions/) | Python Concurrency | `asyncio.gather` · event loop · `asyncio.to_thread` · `threading.Lock` | **Completed** |
| **02** | *Upcoming* | — | — | Pending |

---

## Featured Work: Python Concurrency & Async Execution

**Source:** [`Async-and-Sync-Functions/concurrency_assignment.py`](Async-and-Sync-Functions/concurrency_assignment.py)

Eight focused tasks, each isolating one principle of concurrent execution in Python — and the failure modes that come with it.

```mermaid
flowchart LR
    A["1. Synchronous<br/>~8 s"] --> B["2. Async, sequential await<br/>~8 s"]
    B --> C["3. asyncio.gather<br/>~1 s"]
    C --> D["4. CPU work<br/>blocks the event loop"]
    D --> E["5. Cooperative yield<br/>sleep(0)"]
    D --> F["6. asyncio.to_thread"]
    F --> G["7. Race condition<br/>resolved with Lock"]
    G --> H["8. Async + threads<br/>+ lock combined"]
```

<details>
<summary><b>Task Breakdown</b></summary>

<br/>

| Task | Scenario | Key Takeaway |
|:---:|---|---|
| **1** | 8 tasks × `time.sleep(1)` executed sequentially | Synchronous code blocks on each task: **~8 s** |
| **2** | The same tasks as coroutines, awaited in a loop | `async` alone does not create concurrency: **~8 s** |
| **3** | All 8 coroutines scheduled with `asyncio.gather` | Waits overlap: **~1 s** |
| **4** | A CPU-bound loop runs on the event loop | The ticker **freezes** — CPU work starves the loop |
| **5** | The loop yields via `await asyncio.sleep(0)` every 100k steps | Returning control keeps the ticker responsive |
| **6** | CPU work offloaded with `asyncio.to_thread` | The event loop stays free while a worker thread computes |
| **7** | 5 threads increment a shared counter | Without a lock the result is **incorrect**; `threading.Lock` fixes it |
| **8** | `gather` + `to_thread` workers + shared lock | All mechanisms integrated, with a correct final total |

</details>

---

## Repository Structure

```text
Assignments/
├── README.md
├── .gitignore
└── Async-and-Sync-Functions/
    ├── README.md                    Task breakdown
    └── concurrency_assignment.py    All 8 tasks
```

---

## Getting Started

**Requirements:** Python **3.9 or later** (required for `asyncio.to_thread`). No third-party packages.

```bash
# Clone the repository
git clone https://github.com/NourAtef112/GenAI-Projects.git
cd GenAI-Projects

# Run an assignment
python Async-and-Sync-Functions/concurrency_assignment.py
```

> [!TIP]
> In Tasks 4–6, observe whether the `tick` lines continue printing while the heavy computation runs. That behavior is the core lesson of those tasks.

---

## Contact

<div align="center">

**Open to connecting with fellow learners and professionals in Python and Generative AI.**

<a href="https://github.com/NourAtef112"><img src="https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github" alt="GitHub"/></a>
<!-- TODO add LinkedIn handle: <a href="https://www.linkedin.com/in/YOUR-LINKEDIN-HANDLE"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn"/></a> -->
<br/>

<sub><b>© 2026 Noureldin Atef Ragab — Route GenAI Diploma</b></sub>

</div>
