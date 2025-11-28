from typing import List, Dict
import os
from config import Config

class CreativeEngine:
    """
    LLM-powered creative idea generator
    Target: 200 ideas per day
    Strategy: Use GPT-4 for innovative, out-of-box ideas
    """
    
    def __init__(self):
        self.api_key = Config.OPENAI_API_KEY
        self.model = Config.LLM_MODEL
        self.temperature = Config.LLM_TEMPERATURE
        
        print(f"🔍 Creative Engine Init - API Key present: {bool(self.api_key)}, Length: {len(self.api_key) if self.api_key else 0}")
        
        # Only import OpenAI if API key is available
        if self.api_key:
            try:
                print("🔍 Attempting to import OpenAI...")
                from openai import OpenAI
                print("🔍 OpenAI imported successfully")
                print("🔍 Creating OpenAI client...")
                self.client = OpenAI(api_key=self.api_key)
                print("🔍 OpenAI client created successfully")
                self.enabled = True
                print("✅ Creative LLM engine initialized successfully")
            except Exception as e:
                print(f"❌ OpenAI initialization error: {e}")
                import traceback
                traceback.print_exc()
                self.enabled = False
        else:
            self.enabled = False
            print("ℹ️ OpenAI API key not configured. Creative engine disabled.")
    
    def generate_ideas(self, count: int = 50) -> List[Dict]:
        """Generate creative ideas using GPT-4"""
        if not self.enabled:
            return []
        
        ideas = []
        
        # Generate in batches to manage API costs
        batch_size = 5
        batches = (count + batch_size - 1) // batch_size
        
        for batch_num in range(batches):
            batch_ideas = self._generate_batch(min(batch_size, count - len(ideas)))
            ideas.extend(batch_ideas)
            
            if len(ideas) >= count:
                break
        
        return ideas[:count]
    
    def _generate_batch(self, count: int) -> List[Dict]:
        """Generate a batch of ideas using GPT-4"""
        prompt = f"""Generate {count} innovative community service and social impact project ideas.

For each idea, provide:
1. Title (creative and specific)
2. Detailed description (2-3 sentences)
3. Problem addressed
4. Solution approach
5. Target beneficiaries
6. Estimated impact (number of people)
7. Implementation steps (list of 5-8 steps)
8. Estimated budget range
9. Timeline
10. Relevant UN SDG goals (numbers only)

Focus on:
- Innovation and creativity
- Feasibility and practicality
- Real-world impact
- Diverse categories (education, healthcare, environment, poverty, social issues, etc.)

Format as JSON array with this structure:
[
  {{
    "title": "...",
    "description": "...",
    "problem_addressed": "...",
    "solution_approach": "...",
    "target_beneficiaries": "...",
    "estimated_impact": "...",
    "implementation_steps": ["step1", "step2", ...],
    "estimated_budget": "...",
    "estimated_timeline": "...",
    "sdg_goals": [4, 10, ...]
  }}
]
"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert in community service and social impact project design. Generate innovative, feasible project ideas."},
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                max_tokens=4000
            )
            
            # Parse JSON response
            import json
            content = response.choices[0].message.content
            
            # Extract JSON from response (handle markdown code blocks)
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
            
            ideas_data = json.loads(content.strip())
            
            # Convert to our format
            ideas = []
            for idea_data in ideas_data:
                idea = {
                    "title": idea_data.get("title", ""),
                    "description": idea_data.get("description", ""),
                    "category": "Community Service & Social Impact",
                    "problem_addressed": idea_data.get("problem_addressed", ""),
                    "solution_approach": idea_data.get("solution_approach", ""),
                    "target_beneficiaries": idea_data.get("target_beneficiaries", ""),
                    "estimated_impact": idea_data.get("estimated_impact", ""),
                    "sdg_goals": idea_data.get("sdg_goals", []),
                    "feasibility_score": 0.75,  # Will be recalculated by feasibility scorer
                    "resource_requirements": {
                        "complexity": "medium",
                        "required_resources": [],
                        "volunteers_needed": "Varies",
                        "partnerships": []
                    },
                    "implementation_steps": idea_data.get("implementation_steps", []),
                    "estimated_budget": idea_data.get("estimated_budget", ""),
                    "estimated_timeline": idea_data.get("estimated_timeline", ""),
                    "generation_engine": "creative",
                    "is_validated": True
                }
                ideas.append(idea)
            
            return ideas
            
        except Exception as e:
            print(f"❌ Error generating creative ideas: {e}")
            return []
