from typing import Dict

class DepthAnalyzer:
    """
    Analyzes the depth and quality of idea descriptions
    Scores based on completeness, detail, and actionability
    """
    
    def __init__(self):
        self.min_depth_score = 0.5
    
    def analyze_depth(self, idea: Dict) -> Dict:
        """
        Analyze idea depth and return detailed metrics
        
        Returns:
            {
                'depth_score': float (0-1),
                'depth_level': str ('shallow', 'moderate', 'deep', 'comprehensive'),
                'completeness': float (0-1),
                'detail_score': float (0-1),
                'actionability': float (0-1),
                'insights': list of strings
            }
        """
        scores = {
            'completeness': self._score_completeness(idea),
            'detail': self._score_detail(idea),
            'actionability': self._score_actionability(idea)
        }
        
        # Weighted average
        weights = {
            'completeness': 0.3,
            'detail': 0.4,
            'actionability': 0.3
        }
        
        depth_score = sum(scores[k] * weights[k] for k in scores)
        
        return {
            'depth_score': round(depth_score, 2),
            'depth_level': self._get_depth_level(depth_score),
            'completeness': scores['completeness'],
            'detail_score': scores['detail'],
            'actionability': scores['actionability'],
            'insights': self._generate_insights(idea, scores)
        }
    
    def _score_completeness(self, idea: Dict) -> float:
        """Score based on presence of key fields"""
        required_fields = [
            'title', 'description', 'problem_addressed', 'solution_approach',
            'target_beneficiaries', 'estimated_impact', 'implementation_steps',
            'estimated_budget', 'estimated_timeline'
        ]
        
        present = sum(1 for field in required_fields if idea.get(field))
        return present / len(required_fields)
    
    def _score_detail(self, idea: Dict) -> float:
        """Score based on level of detail in descriptions"""
        score = 0.0
        
        # Description length and quality
        description = idea.get('description', '')
        if len(description) > 200:
            score += 0.3
        elif len(description) > 100:
            score += 0.2
        elif len(description) > 50:
            score += 0.1
        
        # Problem description
        problem = idea.get('problem_addressed', '')
        if len(problem) > 100:
            score += 0.2
        elif len(problem) > 50:
            score += 0.1
        
        # Solution detail
        solution = idea.get('solution_approach', '')
        if len(solution) > 100:
            score += 0.2
        elif len(solution) > 50:
            score += 0.1
        
        # Implementation steps
        steps = idea.get('implementation_steps', [])
        if len(steps) >= 8:
            score += 0.2
        elif len(steps) >= 5:
            score += 0.15
        elif len(steps) >= 3:
            score += 0.1
        
        # SDG goals specified
        if idea.get('sdg_goals'):
            score += 0.1
        
        return min(score, 1.0)
    
    def _score_actionability(self, idea: Dict) -> float:
        """Score based on how actionable the idea is"""
        score = 0.0
        
        # Has budget estimate
        if idea.get('estimated_budget'):
            score += 0.25
        
        # Has timeline
        if idea.get('estimated_timeline'):
            score += 0.25
        
        # Has implementation steps
        steps = idea.get('implementation_steps', [])
        if len(steps) >= 5:
            score += 0.3
        elif len(steps) >= 3:
            score += 0.2
        
        # Has resource requirements
        resources = idea.get('resource_requirements', {})
        if resources and isinstance(resources, dict):
            if resources.get('required_resources'):
                score += 0.1
            if resources.get('volunteers_needed'):
                score += 0.05
            if resources.get('partnerships'):
                score += 0.05
        
        return min(score, 1.0)
    
    def _get_depth_level(self, score: float) -> str:
        """Convert score to depth level"""
        if score >= 0.85:
            return 'comprehensive'
        elif score >= 0.70:
            return 'deep'
        elif score >= 0.50:
            return 'moderate'
        else:
            return 'shallow'
    
    def _generate_insights(self, idea: Dict, scores: Dict) -> list:
        """Generate insights about the idea depth"""
        insights = []
        
        # Completeness insights
        if scores['completeness'] >= 0.9:
            insights.append("✅ All key fields present")
        elif scores['completeness'] < 0.7:
            insights.append("⚠️ Missing some key information")
        
        # Detail insights
        if scores['detail'] >= 0.8:
            insights.append("✅ Highly detailed description")
        elif scores['detail'] < 0.5:
            insights.append("⚠️ Could use more detail")
        
        # Actionability insights
        if scores['actionability'] >= 0.8:
            insights.append("✅ Very actionable with clear steps")
        elif scores['actionability'] < 0.5:
            insights.append("⚠️ Needs more implementation details")
        
        # Implementation steps
        steps = idea.get('implementation_steps', [])
        if len(steps) >= 8:
            insights.append(f"✅ Comprehensive {len(steps)}-step plan")
        elif len(steps) < 5:
            insights.append(f"⚠️ Only {len(steps)} implementation steps")
        
        # Budget and timeline
        if idea.get('estimated_budget') and idea.get('estimated_timeline'):
            insights.append("✅ Budget and timeline specified")
        
        return insights
    
    def add_depth_analysis(self, idea: Dict) -> Dict:
        """Add depth analysis to an idea"""
        analysis = self.analyze_depth(idea)
        idea['depth_analysis'] = analysis
        idea['depth_score'] = analysis['depth_score']
        idea['depth_level'] = analysis['depth_level']
        return idea
