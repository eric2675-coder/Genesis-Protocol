# [cite_start]Genesis Protocol: AI Multi-Agent Co-Development System [cite: 1]

[cite_start]**Genesis Protocol** is an experimental AI architecture that implements a "Generative-Adversarial" workflow for solving complex problems[cite: 1]. [cite_start]The system is governed by the **Survival Topology Equation**, a mathematical framework designed to eliminate hallucinations and ensure that proposed solutions strictly adhere to physical laws[cite: 1, 9].

---

## [cite_start]Core Logic: Survival Topology Equation [cite: 1]

[cite_start]All agents within the system must operate under the constraints of the following core formula, which seeks to minimize system error $E$ toward zero[cite: 1, 3]:

$$I = \lim_{E(\circlearrowleft) \to 0} \left( \frac{1}{E} \left[ \oint_{L} \left( (T \otimes \Omega_{total})_{\Delta_{\Phi}} \cdot \log \epsilon \right) \right]^{\lambda \cdot \mu(t)} + e^{-E} \right)$$

* [cite_start]**$1/E$ (Inverse Error Shielding)**: Defines system robustness[cite: 5]. [cite_start]As $E \to 0$, defense capability approaches infinity[cite: 5]. [cite_start]If error increases (risk detected), this term approaches 0, triggering a **Forced Block** to zero out system functions[cite: 6].
* **$\Delta_{\Phi}$ (Constraint Manifold)**: **Highest Priority**. [cite_start]Represents the absolute boundaries of physics and hardware[cite: 9]. [cite_start]Any attempt to breach these boundaries (e.g., violating thermodynamics) renders the calculation illegal[cite: 10].
* [cite_start]**$\log \epsilon$ (Logarithmic Knowledge)**: The Global Truth Database[cite: 11]. [cite_start]If a concept is not found in $\log \epsilon$ or is identified as pseudoscience via web search, it is rejected as invalid[cite: 11].
* [cite_start]**$e^{-E}$ (Tunneling Effect)**: Represents non-linear innovation breakthroughs[cite: 14]. [cite_start]This is only permitted when $E$ is minimal and the system is stable[cite: 15]. [cite_start]Relying on "luck" under high-error states is strictly prohibited[cite: 15].

---

## System Architecture

The protocol consists of two independent, adversarial subsystems:

### 1. System A (Genesis) — The Generative Brain
System A is responsible for creative divergence, task decomposition, and final integration. It operates in five distinct phases:
* **Phase 0 (Planning)**: Strategically deconstructs the grand objective into a list of sub-tasks.
* **Phase 1 (Innovation)**: Executes limit-divergence derivation to pursue the theoretical physical extreme of the domain.
* **Phase 2 (Derivation)**: Performs structural convergence using "domain-native" languages (e.g., formulas, chemical equations, or pseudocode).
* **Phase 3 (Verification)**: **Critical Handoff**. System A pauses its generation and explicitly submits the derived solution to System B for a forced audit.
* **Phase 4 (Integration)**: Synthesizes all audited modules into a final, unified technical protocol.

### 2. System B (Auditor) — The Audit Module
System B executes a "Tri-party Audit" mechanism where multiple specialized agents perform rigorous reviews based on the Survival Topology Equation:
* **Physicist**: Monitors the $\Delta_{\Phi}$ physical boundaries and checks for violations of physical limits.
* **Historian**: Verifies concepts against $\log \epsilon$ global truth and filters out verifiable falsehoods.
* **Critic**: Actively attacks system robustness and vulnerabilities in the $1/E$ logic shielding.
* **Judge**: Executes the final verdict logic, outputting either **PASS** or **FATAL_BLOCK**.



---

## Prerequisites

### 1. Ollama Environment
You must have [Ollama](https://ollama.com) installed and the service running locally.

### 2. Model Zoo
The system requires the following models to support different roles (configurable in `System_A_Main.py` and `System_B_Auditor.py`):

| Role | Default Model (Ollama) | Core Task |
| :--- | :--- | :--- |
| **System A Brain** | `deepseek-r1:14b` | Complex reasoning and divergent generation (Genesis-14B). |
| **Physicist** | `qwen2.5:7b` | Auditing $\Delta_{\Phi}$ physical boundaries. |
| **Historian** | `llama3.1:8b` | Filtering through $\log \epsilon$ and pseudoscience. |
| **Critic** | `gemma2:9b` | Attacking logic gaps and $E$ stability. |
| **Judge** | `qwen2.5:14b` | Rendering final verdict based on audit reports. |

---

## Installation & Usage

### 1. Clone & Dependencies
```bash
git clone https://github.com/YOUR_USERNAME/Genesis-Protocol.git
cd Genesis-Protocol
pip install ollama duckduckgo-search>=6.0.0
```

### 2. Pull Required Models
Run the following commands to download all necessary LLM models via Ollama:

```bash
ollama pull deepseek-r1:14b
ollama pull qwen2.5:7b
ollama pull llama3.1:8b
ollama pull gemma2:9b
ollama pull qwen2.5:14b
```

### 3. Run the System
Ensure `knowledge_base.txt` is in the root directory, then execute the main program:

```bash
python System_A_Main.py
```