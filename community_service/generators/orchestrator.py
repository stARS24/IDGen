from generators.template_engine import TemplateEngine
from validators.uniqueness import UniquenessValidator
from validators.feasibility import FeasibilityScorer
from database.db_manager import DatabaseManager
from typing import List, Dict
import random

class IdeaOrchestrator:
    """
    Central coordinator for all idea generation engines
    Manages generation, validation, and storage
    """
    
    def __init__(self):
        self.template_engine = TemplateEngine()
        self.uniqueness_validator = UniquenessValidator()
        self.feasibility_scorer = FeasibilityScorer()
        self.db = DatabaseManager()
        
        # Add depth analyzer
        from validators.depth_analyzer import DepthAnalyzer
        self.depth_analyzer = DepthAnalyzer()
        print("✅ Depth analyzer initialized")
        
        # Try to load creative engine if OpenAI is available
        self.creative_engine = None
        try:
            from generators.creative_engine import CreativeEngine
            engine = CreativeEngine()
            if engine.enabled:
                self.creative_engine = engine
                print("✅ Creative LLM engine enabled in orchestrator")
            else:
                print("ℹ️ Creative LLM engine disabled (initialization failed)")
        except Exception as e:
            print(f"ℹ️ Creative engine not available: {e}")
            import traceback
            traceback.print_exc()
    
    def generate_batch(self, count: int = 100, engine: str = 'template') -> Dict:
        """
        Generate a batch of ideas
        
        Args:
            count: Number of ideas to generate
            engine: Which engine to use ('template', 'creative', or 'all')
        
        Returns:
            Dictionary with generation statistics
        """
        stats = {
            'requested': count,
            'generated': 0,
            'accepted': 0,
            'rejected_uniqueness': 0,
            'rejected_feasibility': 0
        }
        
        # Get existing embeddings for uniqueness check
        existing_embeddings = self.db.get_all_embeddings()
        
        # Generate ideas based on engine
        print(f"🔍 Generating {count} ideas using {engine} engine...")
        if engine == 'template':
            raw_ideas = self.template_engine.generate_ideas(count)
        elif engine == 'creative' and self.creative_engine:
            raw_ideas = self.creative_engine.generate_ideas(count)
        elif engine == 'all':
            # Use both engines
            template_count = int(count * 0.7)  # 70% template
            creative_count = count - template_count  # 30% creative
            
            raw_ideas = self.template_engine.generate_ideas(template_count)
            if self.creative_engine:
                raw_ideas.extend(self.creative_engine.generate_ideas(creative_count))
        else:
            # Default to template
            raw_ideas = self.template_engine.generate_ideas(count)
        
        print(f"🔍 Generated {len(raw_ideas)} raw ideas")
        stats['generated'] = len(raw_ideas)
        
        # Validate uniqueness
        unique_ideas = self.uniqueness_validator.batch_validate(raw_ideas, existing_embeddings)
        print(f"🔍 Uniqueness check: {len(unique_ideas)} unique out of {len(raw_ideas)}")
        stats['rejected_uniqueness'] = stats['generated'] - len(unique_ideas)
        
        # Validate feasibility
        feasible_ideas = []
        for idea in unique_ideas:
            if self.feasibility_scorer.is_feasible(idea):
                # Add depth analysis
                idea = self.depth_analyzer.add_depth_analysis(idea)
                feasible_ideas.append(idea)
            else:
                stats['rejected_feasibility'] += 1
        
        print(f"🔍 Feasibility check: {len(feasible_ideas)} feasible out of {len(unique_ideas)}")
        
        # Store accepted ideas
        for idea in feasible_ideas:
            self.db.add_idea(idea)
            stats['accepted'] += 1
        
        return stats
    
    def generate_daily_quota(self) -> Dict:
        """
        Generate ideas to meet daily quota (1000+ ideas)
        Uses all engines in parallel
        """
        if self.creative_engine:
            # Use all engines
            total_stats = {
                'template_engine': self.generate_batch(600, 'template'),
                'creative_engine': self.generate_batch(400, 'creative'),
                'total_accepted': 0
            }
        else:
            # Template only
            total_stats = {
                'template_engine': self.generate_batch(1200, 'template'),
                'total_accepted': 0
            }
        
        total_stats['total_accepted'] = sum(
            engine_stats['accepted'] 
            for engine_stats in total_stats.values() 
            if isinstance(engine_stats, dict)
        )
        
        return total_stats
    
    def get_random_ideas(self, count: int = 10) -> List[Dict]:
        """Get random ideas from database"""
        all_ideas = self.db.get_all_ideas(limit=1000)
        if len(all_ideas) <= count:
            return all_ideas
        return random.sample(all_ideas, count)
    
    def search_ideas(self, query: str) -> List[Dict]:
        """Search ideas by keyword"""
        return self.db.search_ideas(query)
    
    def get_statistics(self) -> Dict:
        """Get generation statistics"""
        return self.db.get_stats()
