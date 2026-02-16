import ollama
import sys
import os
import time
import ast
from ddgs import DDGS
from System_B_Auditor import System_B

class Colors:
    HEADER, BLUE, GREEN, RED, YELLOW, CYAN, PURPLE, ENDC, BOLD = \
    '\033[95m', '\033[94m', '\033[92m', '\033[91m', '\033[93m', '\033[96m', '\033[35m', '\033[0m', '\033[1m'

# Ensure these models are pulled in Ollama
MODEL_NAME = "Genesis-14B" # Make sure you have this or change to qwen2.5:14b etc.
KNOWLEDGE_FILE = "knowledge_base.txt"
EXTREME_MODE = True

print(f"{Colors.PURPLE}Initializing System B Audit Module...{Colors.ENDC}")
if not os.path.exists(KNOWLEDGE_FILE):
    print(f"{Colors.RED}❌ WARNING: {KNOWLEDGE_FILE} not found. System B will not function correctly.{Colors.ENDC}")
auditor_b = System_B(KNOWLEDGE_FILE)


OPTIONS_PHASE_0 = {
    "temperature": 0.7,      
    "num_ctx": 4096,        
    "num_predict": 1024,     
}

OPTIONS_STANDARD = {"temperature": 0.8, "num_predict": 1024, "num_ctx": 4096}
OPTIONS_PHASE_1 = {
    "temperature": 1.3,      # High temp for divergence
    "num_ctx": 16384,        
    "num_predict": 8192,     
    "top_p": 0.95,           
}

OPTIONS_PHASE_2 = {
    "temperature": 0.5,      # Medium temp for convergence
    "num_ctx": 16384,
    "num_predict": 4096,
    "top_k": 40,             
    "top_p": 0.85,           
}

OPTIONS_PHASE_3 = {
    "temperature": 0.0,      # Absolute rationality
    "num_ctx": 16384,
    "num_predict": 2048,
    "top_k": 1,              
    "top_p": 0.1,
}

OPTIONS_PHASE_4 = {
    "temperature": 0.1,      # Low temp for integration
    "num_ctx": 32768,        
    "num_predict": 4096,
    "top_k": 5,
    "top_p": 0.2,
}

def load_knowledge_base():
    if not os.path.exists(KNOWLEDGE_FILE): return "❌ Survival Topology Codex not found."
    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f: return f.read()

def _translate_to_en(text):
    if not EXTREME_MODE: return text
    print(f"{Colors.YELLOW}🌐 Executing Academic Translation (EN-Query)...{Colors.ENDC}")
    prompt = f"Translate the core problem into professional English search terms: {text}"
    res = ollama.chat(model=MODEL_NAME, messages=[{'role':'user', 'content':prompt}], options=OPTIONS_PHASE_3)
    return res['message']['content'].strip()

def _search_log_epsilon(query):
    print(f"{Colors.YELLOW}🔍 Syncing with Knowledge Base (log ε)...{Colors.ENDC}")
    try:
        with DDGS() as ddgs:
            results = [r['body'] for r in ddgs.text(query, max_results=8)] 
        return "\n".join(results) if results else "No data found."
    except Exception as e:
        return f"Search interrupted: {e}"


def phase_0_planning(grand_objective):
    print(f"\n{Colors.BLUE}╔══ Phase 0: Strategic Task Decomposition (Temp: 0.7) ══╗{Colors.ENDC}")
    
    prompt = f"""
    [Grand Objective] {grand_objective}
    
    [Instruction]
    You are a System Architect. Break down the above complex physical/engineering objective into at least 3 logically coherent "Sub-tasks".
    These sub-tasks must be integrated later, and the logic must be self-consistent.
    
    Please output strictly in the following Python List format, no extra text:
    
    [
        "Sub-task 1: Perception Layer Design - Goal...",
        "Sub-task 2: Control Law Derivation - Goal...",
        "Sub-task 3: Hardware Mapping & Verification - Goal..."
    ]
    """
    
    res = ollama.chat(model=MODEL_NAME, messages=[{'role': 'user', 'content': prompt}], options=OPTIONS_PHASE_0)
    
    content = res['message']['content']

    try:
        start = content.find('[')
        end = content.rfind(']') + 1
        if start != -1 and end != -1:
            return ast.literal_eval(content[start:end])
        else:
            return [grand_objective]
    except Exception as e:
        return [grand_objective]

def phase_1_innovation(grand_objective, sub_task):
    print(f"\n{Colors.CYAN}╔══ Phase 1: Limit Divergence Derivation ══╗{Colors.ENDC}")
    
    ext_data = ""
    if EXTREME_MODE:
        en_query = _translate_to_en(sub_task)
        ext_data = _search_log_epsilon(en_query)

    prompt = f"""
    [Codex] {load_knowledge_base()}
    [Grand Objective] {grand_objective}
    [Current Sub-task] {sub_task}
    [External Data] {ext_data}
    
    [Absolute Instruction: Independent Deep Thinking]
    Temporarily ignore implementation details of other subsystems. Focus on finding the theoretical optimal solution for the "Current Sub-task".
    Do not compromise with other departments yet; pursue physical perfection in this domain.
    
    Please proceed with:
    1. Contradiction Identification: What is the core difficulty?
    2. Dead-end Attempt: Why do conventional methods fail?
    3. Tunneling Jump: Find a non-linear solution path.
    4. Architecture Hypothesis: Propose 3 extreme hypothetical solutions.
    
    (Note: Be as detailed as possible, show every layer of your thinking process.)
    """

    res = ollama.chat(model=MODEL_NAME, messages=[{'role': 'user', 'content': prompt}], options=OPTIONS_PHASE_1)
    return res['message']['content']


def phase_2_derivation(sub_task, hypotheses):
    print(f"\n{Colors.GREEN}╔══ Phase 2: Structural Convergence ══╗{Colors.ENDC}")

    prompt = f"""
    [Current Sub-task] {sub_task} 
    [Divergent Ideas] {hypotheses} 
    
    [Cooldown Instruction: Structural Convergence]
    Converge the above divergent ideas into a "Professional Solution" for this sub-task.
    
    【Key Principle: Use Domain Native Language】
    
    1. Identify the professional domain and use its "Standard Formal Language":
       - If [Science/Engineering]: Use formulas, parameters, chemical equations.
       - If [Software/Algorithm]: Use Pseudocode, Data Structures.
       - If [Business/Law]: Use clauses, execution steps, SOP.
       - If [Arts]: Use composition theory, chord progressions.
    
    2. Output must be "Actionable".
    """
    
    res = ollama.chat(model=MODEL_NAME, messages=[{'role': 'user', 'content': prompt}], options=OPTIONS_PHASE_2)
    return res['message']['content']

def phase_3_verification(sub_task, derived_solution):
    print(f"\n{Colors.PURPLE}╔══ Phase 3: System B Forced Audit ══╗{Colors.ENDC}")
    print(f"{Colors.PURPLE}>>> System A dormant. Initiating System B Tri-party Audit...{Colors.ENDC}")

    audit_result = auditor_b.audit_solution(sub_task, derived_solution)

    return audit_result
    
    
def phase_4_integration(grand_objective, all_results):
    print(f"\n{Colors.BLUE}╔══ Phase 4: Grand Unification ══╗{Colors.ENDC}")
    print(f"{Colors.BLUE}>>> System B disengaged. System A regaining control...{Colors.ENDC}")

    combined_report = ""
    for i, res in enumerate(all_results):
        combined_report += f"\n--- [Module {i+1}] ---\n{res['task']}\n[Solution]:\n{res['solution']}\n[Audit Status]: {res['status']}\n"

    prompt = f"""
    [Grand Objective] {grand_objective}
    [Audited Results]
    {combined_report}
    
    You are the Chief Engineer. Integrate the passed solutions into a final Technical Protocol.
    """
    
    res = ollama.chat(model=MODEL_NAME, messages=[{'role': 'user', 'content': prompt}], options=OPTIONS_PHASE_4)
    return res['message']['content']

def run_research_lab_auto(grand_objective):
    print(f"{Colors.HEADER}=== GENESIS: Generative(A)-Adversarial(B) Co-Development (Auto-Correction) === {Colors.ENDC}")
    start_time = time.time()

    # Step 1: Auto Task Decomposition
    sub_tasks = phase_0_planning(grand_objective)
    print(f"{Colors.YELLOW}>>> Task Queue: {sub_tasks}{Colors.ENDC}")    
        
    results_pool = [] 
    
    MAX_RETRIES = 3
    
    for i, current_task in enumerate(sub_tasks):
        print(f"\n{Colors.HEADER}--------------------------------------------------{Colors.ENDC}")
        print(f"{Colors.HEADER}>>> Processing Sub-task {i+1}/{len(sub_tasks)}{Colors.ENDC}")
        
        attempt = 0
        status = "PENDING"
        previous_rejection_reason = "" 
        final_solution = ""
        final_verdict = ""

        while attempt < MAX_RETRIES:
            attempt += 1
            print(f"\n{Colors.CYAN}--- Attempt {attempt} (Task {i+1}) ---{Colors.ENDC}")
            
            # Phase 1: System A Divergence
            if attempt > 1:
                print(f"{Colors.YELLOW}⚠️ System A correcting based on System B rejection...{Colors.ENDC}")
                refined_task_prompt = f"{current_task}\n[IMPORTANT CORRECTION] Previous solution rejected. Reason: {previous_rejection_reason}. Avoid this error and propose a compromise."
                hypo = phase_1_innovation(grand_objective, refined_task_prompt)
            else:
                hypo = phase_1_innovation(grand_objective, current_task)
            
            # Phase 2: System A Convergence
            solu = phase_2_derivation(current_task, hypo)
            print(f"{Colors.GREEN}[System A] Solution v{attempt} generated. Handing over to System B...{Colors.ENDC}")
            
            # Phase 3: System B Audit
            audit_package = phase_3_verification(current_task, solu)
            verdict_text = audit_package['final_verdict']
            
            print(f"{Colors.PURPLE}[System B Verdict (v{attempt})]:\n{verdict_text}{Colors.ENDC}")
            
            if "FATAL_BLOCK" in verdict_text or "FAIL" in verdict_text:
                print(f"{Colors.RED}❌ Solution v{attempt} REJECTED!{Colors.ENDC}")
                previous_rejection_reason = verdict_text
                status = "BLOCKED"
                final_solution = solu 
                final_verdict = verdict_text
            else:
                print(f"{Colors.BLUE}✅ Solution v{attempt} VERIFIED! (E -> 0){Colors.ENDC}")
                status = "PASS"
                final_solution = solu
                final_verdict = verdict_text
                break 

        if status == "BLOCKED":
            print(f"{Colors.RED}💀 Sub-task {i+1} failed after {MAX_RETRIES} attempts. Skipping module.{Colors.ENDC}")

        results_pool.append({
            "task": current_task,
            "solution": final_solution,
            "audit_report": final_verdict,
            "status": status,
            "attempts": attempt
        })

    # Step 3: Phase 4 (Integration)
    print(f"\n{Colors.HEADER}=================================================={Colors.ENDC}")
    
    valid_results = [r for r in results_pool if r['status'] == 'PASS']
    
    if valid_results:
        final_integration = phase_4_integration(grand_objective, valid_results)
        print(f"\n{Colors.BLUE}>>> [Final System Integration Report]{Colors.ENDC}\n{final_integration}")
    else:
        print(f"{Colors.RED}SYSTEM FAILURE: All solutions rejected by System B.{Colors.ENDC}")

    end_time = time.time()
    print(f"\n{Colors.YELLOW}✨ Process Complete. Total Time: {end_time - start_time:.2f}s{Colors.ENDC}")

if __name__ == "__main__":
    grand_task = """
    Apply "Survival Topology Equation" to design an [Adaptive Magnetic Control Protocol for Nuclear Fusion].
    Goal: Prove that when Plasma Kink Mode instability occurs, 
    the system can adjust T within < 1ms to force E (instability) back to 0.
    """
    run_research_lab_auto(grand_task)