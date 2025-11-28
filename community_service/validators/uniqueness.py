from typing import List, Dict
import json
import hashlib

class UniquenessValidator:
    """
    Validates uniqueness of generated ideas using text-based similarity
    Threshold: similarity < 0.85
    """
    
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.threshold = 0.85
    
    def generate_embedding(self, idea: Dict) -> List[float]:
        """Generate simple embedding vector for an idea"""
        # Combine key fields for embedding
        text = f"{idea['title']} {idea['description']} {idea['problem_addressed']}"
        
        # Create a simple hash-based embedding (for demo purposes)
        # In production, this would use sentence-transformers
        words = text.lower().split()
        embedding = [0.0] * 384  # Standard embedding size
        
        for i, word in enumerate(words[:384]):
            hash_val = int(hashlib.md5(word.encode()).hexdigest(), 16)
            embedding[i] = (hash_val % 1000) / 1000.0
        
        return embedding
    
    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        if not vec1 or not vec2:
            return 0.0
        
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        magnitude1 = sum(a * a for a in vec1) ** 0.5
        magnitude2 = sum(b * b for b in vec2) ** 0.5
        
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        
        return dot_product / (magnitude1 * magnitude2)
    
    def is_unique(self, new_idea: Dict, existing_embeddings: List[List[float]]) -> bool:
        """Check if idea is unique compared to existing ideas"""
        if not existing_embeddings:
            return True
        
        new_embedding = self.generate_embedding(new_idea)
        
        # Calculate similarity with all existing ideas
        max_similarity = 0.0
        for existing_emb in existing_embeddings:
            similarity = self._cosine_similarity(new_embedding, existing_emb)
            max_similarity = max(max_similarity, similarity)
        
        return max_similarity < self.threshold
    
    def batch_validate(self, new_ideas: List[Dict], existing_embeddings: List[List[float]]) -> List[Dict]:
        """Validate a batch of ideas and return only unique ones"""
        unique_ideas = []
        current_embeddings = existing_embeddings.copy()
        
        for idea in new_ideas:
            if self.is_unique(idea, current_embeddings):
                # Add embedding to idea
                embedding = self.generate_embedding(idea)
                idea['embedding_vector'] = embedding
                unique_ideas.append(idea)
                current_embeddings.append(embedding)
        
        return unique_ideas
    
    def get_similarity_score(self, idea1: Dict, idea2: Dict) -> float:
        """Get similarity score between two ideas"""
        emb1 = self.generate_embedding(idea1)
        emb2 = self.generate_embedding(idea2)
        
        return self._cosine_similarity(emb1, emb2)

