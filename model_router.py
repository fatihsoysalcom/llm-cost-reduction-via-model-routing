import time

# Simulated LLM tiers with different costs and capabilities
MODELS = {
    "gpt-4o": {"cost_per_1k_tokens": 0.03, "tier": "complex"},
    "gpt-4o-mini": {"cost_per_1k_tokens": 0.0015, "tier": "medium"},
    "gpt-3.5-turbo": {"cost_per_1k_tokens": 0.0005, "tier": "simple"}
}

def analyze_complexity(prompt: str) -> str:
    """Analyze prompt complexity to determine the cheapest capable model."""
    prompt_lower = prompt.lower()
    word_count = len(prompt.split())
    
    # Complex tasks: coding, system architecture, deep analysis
    if any(kw in prompt_lower for kw in ["code", "architecture", "refactor", "algorithm"]) or word_count > 50:
        return "gpt-4o"
    
    # Medium tasks: summarization, translation, extraction
    elif any(kw in prompt_lower for kw in ["summarize", "translate", "extract"]) or word_count > 15:
        return "gpt-4o-mini"
    
    # Simple tasks: sentiment check, classification, greetings
    else:
        return "gpt-3.5-turbo"

def mock_llm_call(model_name: str, prompt: str) -> dict:
    """Simulate the LLM response and cost calculation."""
    tokens = len(prompt.split()) * 2  # rough token estimate
    cost = (tokens / 1000) * MODELS[model_name]["cost_per_1k_tokens"]
    return {
        "model": model_name,
        "tokens": tokens,
        "cost_usd": round(cost, 6),
        "response": f"[{model_name}] Processed: '{prompt[:30]}...'"
    }

def process_request(prompt: str):
    """Route the request to the cheapest appropriate model."""
    selected_model = analyze_complexity(prompt)
    result = mock_llm_call(selected_model, prompt)
    return result

if __name__ == "__main__":
    # Test cases demonstrating dynamic model routing based on task complexity
    test_prompts = [
        "Hi",
        "Classify the sentiment of this review: Great product!",
        "Summarize the key findings of the Q3 financial report in 3 bullet points.",
        "Write a Python script implementing a distributed raft consensus algorithm with async/await."
    ]
    
    total_routed_cost = 0.0
    total_monolith_cost = 0.0  # Cost if everything went to GPT-4o
    
    print("--- LLM Model Routing Test ---\n")
    for i, prompt in enumerate(test_prompts, 1):
        res = process_request(prompt)
        monolith_res = mock_llm_call("gpt-4o", prompt)
        
        total_routed_cost += res["cost_usd"]
        total_monolith_cost += monolith_res["cost_usd"]
        
        print(f"Prompt {i}: \"{prompt}\"")
        print(f"  -> Routed to: {res['model']} (Cost: ${res['cost_usd']})")
        print(f"  -> Monolith GPT-4o Cost: ${monolith_res['cost_usd']}\n")
    
    savings = ((total_monolith_cost - total_routed_cost) / total_monolith_cost) * 100
    print(f"Total Cost with Monolith (GPT-4o): ${round(total_monolith_cost, 6)}")
    print(f"Total Cost with Smart Routing:     ${round(total_routed_cost, 6)}")
    print(f"Cost Reduction:                    {round(savings, 2)}%")
