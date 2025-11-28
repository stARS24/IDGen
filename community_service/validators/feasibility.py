from typing import Dict

class FeasibilityScorer:
    """
    Scores idea feasibility based on multiple factors
    Minimum acceptable score: 0.6
    """
    
    def __init__(self):
        self.min_score = 0.6
    
    def score_idea(self, idea: Dict) -> float:
        """Calculate comprehensive feasibility score"""
        
        # If already has a score from generator, validate it
        if 'feasibility_score' in idea and idea['feasibility_score'] is not None:
            return idea['feasibility_score']
        
        # Otherwise calculate new score
        scores = {
            'resource_availability': self._score_resources(idea),
            'implementation_complexity': self._score_complexity(idea),
            'impact_potential': self._score_impact(idea),
            'scalability': self._score_scalability(idea)
        }
        
        # Weighted average
        weights = {
            'resource_availability': 0.3,
            'implementation_complexity': 0.3,
            'impact_potential': 0.25,
            'scalability': 0.15
        }
        
        final_score = sum(scores[k] * weights[k] for k in scores)
        return round(final_score, 2)
    
    def _score_resources(self, idea: Dict) -> float:
        """Score based on resource requirements"""
        resources = idea.get('resource_requirements', {})
        complexity = resources.get('complexity', 'medium')
        
        complexity_scores = {
            'low': 0.9,
            'medium': 0.7,
            'high': 0.5
        }
        
        return complexity_scores.get(complexity, 0.7)
    
    def _score_complexity(self, idea: Dict) -> float:
        """Score based on implementation complexity"""
        steps = idea.get('implementation_steps', [])
        
        # Fewer steps = simpler = higher score
        if len(steps) <= 5:
            return 0.9
        elif len(steps) <= 8:
            return 0.75
        else:
            return 0.6
    
    def _score_impact(self, idea: Dict) -> float:
        """Score based on estimated impact"""
        impact = idea.get('estimated_impact', '')
        
        # Parse impact string to estimate beneficiaries
        if '10,000+' in impact or 'global' in impact.lower():
            return 0.9
        elif '1,000' in impact or '5,000' in impact:
            return 0.8
        elif '500' in impact or '200' in impact:
            return 0.7
        else:
            return 0.6
    
    def _score_scalability(self, idea: Dict) -> float:
        """Score based on scalability potential"""
        solution = idea.get('solution_approach', '').lower()
        
        # Digital/online solutions are more scalable
        if 'digital' in solution or 'platform' in solution or 'online' in solution:
            return 0.9
        elif 'network' in solution or 'campaign' in solution:
            return 0.8
        else:
            return 0.7
    
    def is_feasible(self, idea: Dict) -> bool:
        """Check if idea meets minimum feasibility threshold"""
        score = self.score_idea(idea)
        return score >= self.min_score
    
    def filter_feasible_ideas(self, ideas: list) -> list:
        """Filter list to only include feasible ideas"""
        feasible = []
        
        for idea in ideas:
            score = self.score_idea(idea)
            idea['feasibility_score'] = score
            
            if score >= self.min_score:
                feasible.append(idea)
        
        return feasible
