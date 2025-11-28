import json
import random
from typing import List, Dict
from datetime import datetime

class TemplateEngine:
    """
    Template-based combinatorial idea generator
    Target: 500 ideas per day
    Strategy: Combine problems × solutions × contexts
    """
    
    def __init__(self):
        self.issues = self._load_issues()
        self.patterns = self._load_patterns()
        self.contexts = self._get_contexts()
    
    def _load_issues(self) -> List[Dict]:
        """Load community issues database"""
        with open('data/issues_database.json', 'r') as f:
            data = json.load(f)
        return data['issues']
    
    def _load_patterns(self) -> List[Dict]:
        """Load solution patterns database"""
        with open('data/solution_patterns.json', 'r') as f:
            data = json.load(f)
        return data['patterns']
    
    def _get_contexts(self) -> List[Dict]:
        """Define various contexts for ideas"""
        return [
            {"location": "urban", "scale": "neighborhood", "duration": "3 months"},
            {"location": "rural", "scale": "village", "duration": "6 months"},
            {"location": "suburban", "scale": "city-wide", "duration": "1 year"},
            {"location": "urban", "scale": "community center", "duration": "ongoing"},
            {"location": "rural", "scale": "regional", "duration": "2 years"},
            {"location": "mixed", "scale": "local", "duration": "6 months"},
            {"location": "urban", "scale": "district", "duration": "1 year"},
            {"location": "online", "scale": "global", "duration": "ongoing"},
        ]
    
    def generate_ideas(self, count: int = 50) -> List[Dict]:
        """Generate ideas by combining issues, patterns, and contexts"""
        ideas = []
        
        for _ in range(count):
            issue = random.choice(self.issues)
            pattern = random.choice(self.patterns)
            context = random.choice(self.contexts)
            
            idea = self._create_idea(issue, pattern, context)
            ideas.append(idea)
        
        return ideas
    
    def _create_idea(self, issue: Dict, pattern: Dict, context: Dict) -> Dict:
        """Create a structured idea from components"""
        
        # Generate title
        title = f"{pattern['name']} for {issue['title']} in {context['location'].title()} Areas"
        
        # Generate description
        description = (
            f"A {context['scale']} initiative using a {pattern['name'].lower()} approach "
            f"to address {issue['description'].lower()}. "
            f"This {context['duration']} program will {pattern['description'].lower()}."
        )
        
        # Estimate impact
        impact = self._estimate_impact(context['scale'])
        
        # Create implementation steps
        steps = self._generate_steps(pattern, issue, context)
        
        # Estimate budget
        budget = self._estimate_budget(pattern['implementation_complexity'], context['scale'])
        
        # Resource requirements
        resources = {
            "complexity": pattern['implementation_complexity'],
            "required_resources": pattern['typical_resources'],
            "volunteers_needed": self._estimate_volunteers(context['scale']),
            "partnerships": self._suggest_partnerships(issue['category'])
        }
        
        return {
            "title": title,
            "description": description,
            "category": "Community Service & Social Impact",
            "problem_addressed": issue['description'],
            "solution_approach": pattern['description'],
            "target_beneficiaries": issue['affected_population'],
            "estimated_impact": impact,
            "sdg_goals": issue['sdg_goals'],
            "feasibility_score": self._calculate_feasibility(pattern, context),
            "resource_requirements": resources,
            "implementation_steps": steps,
            "estimated_budget": budget,
            "estimated_timeline": context['duration'],
            "generation_engine": "template",
            "is_validated": True
        }
    
    def _estimate_impact(self, scale: str) -> str:
        """Estimate number of beneficiaries based on scale"""
        impact_map = {
            "neighborhood": "50-200 people",
            "village": "100-500 people",
            "city-wide": "1,000-10,000 people",
            "community center": "200-1,000 people",
            "regional": "5,000-50,000 people",
            "local": "500-2,000 people",
            "district": "2,000-20,000 people",
            "global": "10,000+ people"
        }
        return impact_map.get(scale, "500-2,000 people")
    
    def _generate_steps(self, pattern: Dict, issue: Dict, context: Dict) -> List[str]:
        """Generate implementation steps"""
        base_steps = [
            "Conduct community needs assessment and stakeholder mapping",
            f"Recruit and train volunteers/staff on {issue['category'].lower()} issues",
            f"Establish partnerships with local organizations",
            f"Set up necessary infrastructure and resources",
            f"Launch pilot program in {context['location']} area",
            "Monitor progress and collect feedback",
            "Evaluate outcomes and adjust approach",
            "Scale successful components and share learnings"
        ]
        return base_steps
    
    def _estimate_budget(self, complexity: str, scale: str) -> str:
        """Estimate budget based on complexity and scale"""
        base_costs = {
            "low": {"neighborhood": "$2,000-5,000", "village": "$3,000-7,000", "city-wide": "$10,000-25,000"},
            "medium": {"neighborhood": "$5,000-15,000", "village": "$8,000-20,000", "city-wide": "$25,000-75,000"},
            "high": {"neighborhood": "$15,000-40,000", "village": "$20,000-60,000", "city-wide": "$75,000-200,000"}
        }
        
        if complexity in base_costs and scale in base_costs[complexity]:
            return base_costs[complexity][scale]
        return "$10,000-30,000"
    
    def _estimate_volunteers(self, scale: str) -> str:
        """Estimate volunteer needs"""
        volunteer_map = {
            "neighborhood": "5-10 volunteers",
            "village": "10-20 volunteers",
            "city-wide": "50-100 volunteers",
            "community center": "15-30 volunteers",
            "regional": "100+ volunteers",
            "local": "20-40 volunteers",
            "district": "40-80 volunteers",
            "global": "Varies by location"
        }
        return volunteer_map.get(scale, "20-40 volunteers")
    
    def _suggest_partnerships(self, category: str) -> List[str]:
        """Suggest potential partners based on category"""
        partnerships = {
            "Education": ["Schools", "Libraries", "Education NGOs", "Universities"],
            "Healthcare": ["Hospitals", "Clinics", "Health NGOs", "Medical professionals"],
            "Environment": ["Environmental NGOs", "Local government", "Green businesses"],
            "Poverty & Inequality": ["Social services", "Food banks", "Employment agencies"],
            "Social Issues": ["Community centers", "Social workers", "Support groups"],
            "Technology Access": ["Tech companies", "Libraries", "Digital literacy NGOs"],
            "Disability Support": ["Disability advocacy groups", "Healthcare providers"],
            "Youth Development": ["Schools", "Youth organizations", "Recreation centers"]
        }
        return partnerships.get(category, ["Local NGOs", "Community organizations", "Government agencies"])
    
    def _calculate_feasibility(self, pattern: Dict, context: Dict) -> float:
        """Calculate feasibility score (0-1)"""
        complexity_scores = {"low": 0.9, "medium": 0.75, "high": 0.6}
        base_score = complexity_scores.get(pattern['implementation_complexity'], 0.7)
        
        # Adjust based on context
        if context['location'] == 'online':
            base_score += 0.05  # Easier to scale
        if context['duration'] == 'ongoing':
            base_score -= 0.05  # Requires sustained commitment
        
        return min(max(base_score, 0.5), 1.0)  # Clamp between 0.5 and 1.0
