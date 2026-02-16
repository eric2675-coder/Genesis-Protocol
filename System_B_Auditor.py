import ollama

class System_B:
    def __init__(self, knowledge_file="knowledge_base.txt"):
        # Load Constitution
        self.constitution = self._load_constitution(knowledge_file)
        self.roles = self._define_roles()

    def _load_constitution(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return "[CRITICAL ERROR] Core constitution knowledge base missing."

    def _define_roles(self):
        base_prompt = self.constitution
        return {
            "physicist": {
                "model": "qwen2.5:7b",
                "prompt": f"{base_prompt}\n[ROLE]: Physical Boundary Auditor. Check Delta_Phi. If physical limits are violated, output 'FATAL_BLOCK' strictly."
            },
            "historian": {
                "model": "llama3.1:8b",
                "prompt": f"{base_prompt}\n[ROLE]: Global Truth Auditor. Check log epsilon. If the concept is pseudoscience or verifiable false, output 'FATAL_BLOCK'."
            },
            "critic": {
                "model": "gemma2:9b",
                "prompt": f"{base_prompt}\n[ROLE]: System Robustness Auditor. Attack the logic of 1/E logic shielding."
            },
            "judge": {
                "model": "qwen2.5:14b",
                "prompt": f"{base_prompt}\n[ROLE]: Supreme Judge. Execute the Final Verdict Logic. Output strictly 'PASS' or 'FATAL_BLOCK'."
            }
        }

    def _call_agent(self, agent_key, input_text):
        agent = self.roles[agent_key]
        try:
            # Use low temp (0.1) for rationality
            res = ollama.chat(model=agent['model'], messages=[
                {'role': 'system', 'content': agent['prompt']},
                {'role': 'user', 'content': input_text}
            ], options={"temperature": 0.1}) 
            return res['message']['content']
        except Exception as e:
            return f"Agent {agent_key} interrupted: {str(e)}"

    def audit_solution(self, sub_task, solution_text):
        """
        Main interface called by System A
        """
        # Execute Tri-party Audit
        report_phy = self._call_agent("physicist", solution_text)
        report_hist = self._call_agent("historian", solution_text)
        report_crit = self._call_agent("critic", solution_text)
        
        # Compile dossier for the Judge
        dossier = f"Sub-task: {sub_task}\nProposed Solution: {solution_text}\n\n[Physics Report]: {report_phy}\n\n[Truth Report]: {report_hist}\n\n[Logic Report]: {report_crit}"
        verdict = self._call_agent("judge", dossier)
        
        return {
            "reports": dossier,
            "final_verdict": verdict
        }