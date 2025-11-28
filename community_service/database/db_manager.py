import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional
import os

class DatabaseManager:
    def __init__(self, db_path='database/ideas.db'):
        self.db_path = db_path
        self._ensure_database()
    
    def _ensure_database(self):
        """Create database and tables if they don't exist"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        with open('database/schema.sql', 'r') as f:
            schema = f.read()
        
        conn = sqlite3.connect(self.db_path)
        conn.executescript(schema)
        conn.commit()
        conn.close()
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def add_idea(self, idea_data: Dict) -> int:
        """Add a new idea to the database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO ideas (
                title, description, category, problem_addressed, solution_approach,
                target_beneficiaries, estimated_impact, sdg_goals, feasibility_score,
                resource_requirements, implementation_steps, estimated_budget,
                estimated_timeline, depth_score, depth_level, depth_analysis,
                embedding_vector, generation_engine, is_validated
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            idea_data.get('title'),
            idea_data.get('description'),
            idea_data.get('category'),
            idea_data.get('problem_addressed'),
            idea_data.get('solution_approach'),
            idea_data.get('target_beneficiaries'),
            idea_data.get('estimated_impact'),
            json.dumps(idea_data.get('sdg_goals', [])),
            idea_data.get('feasibility_score'),
            json.dumps(idea_data.get('resource_requirements', {})),
            json.dumps(idea_data.get('implementation_steps', [])),
            idea_data.get('estimated_budget'),
            idea_data.get('estimated_timeline'),
            idea_data.get('depth_score'),
            idea_data.get('depth_level'),
            json.dumps(idea_data.get('depth_analysis', {})),
            json.dumps(idea_data.get('embedding_vector', [])),
            idea_data.get('generation_engine'),
            idea_data.get('is_validated', True)
        ))
        
        idea_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return idea_id
    
    def get_all_ideas(self, limit: int = 100, offset: int = 0) -> List[Dict]:
        """Get all ideas with pagination"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM ideas 
            ORDER BY created_at DESC 
            LIMIT ? OFFSET ?
        ''', (limit, offset))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [self._row_to_dict(row) for row in rows]
    
    def get_idea_by_id(self, idea_id: int) -> Optional[Dict]:
        """Get a specific idea by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM ideas WHERE id = ?', (idea_id,))
        row = cursor.fetchone()
        conn.close()
        
        return self._row_to_dict(row) if row else None
    
    def get_all_embeddings(self) -> List[List[float]]:
        """Get all embedding vectors for similarity checking"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT embedding_vector FROM ideas WHERE embedding_vector IS NOT NULL')
        rows = cursor.fetchall()
        conn.close()
        
        embeddings = []
        for row in rows:
            if row[0]:
                embeddings.append(json.loads(row[0]))
        
        return embeddings
    
    def get_stats(self) -> Dict:
        """Get generation statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Total ideas
        cursor.execute('SELECT COUNT(*) FROM ideas')
        total_ideas = cursor.fetchone()[0]
        
        # Today's ideas
        cursor.execute('''
            SELECT COUNT(*) FROM ideas 
            WHERE DATE(created_at) = DATE('now')
        ''')
        today_ideas = cursor.fetchone()[0]
        
        # Average feasibility
        cursor.execute('SELECT AVG(feasibility_score) FROM ideas')
        avg_feasibility = cursor.fetchone()[0] or 0
        
        # By engine
        cursor.execute('''
            SELECT generation_engine, COUNT(*) 
            FROM ideas 
            GROUP BY generation_engine
        ''')
        by_engine = dict(cursor.fetchall())
        
        conn.close()
        
        return {
            'total_ideas': total_ideas,
            'today_ideas': today_ideas,
            'avg_feasibility': round(avg_feasibility, 2),
            'by_engine': by_engine
        }
    
    def search_ideas(self, query: str, limit: int = 50) -> List[Dict]:
        """Search ideas by keyword"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        search_term = f'%{query}%'
        cursor.execute('''
            SELECT * FROM ideas 
            WHERE title LIKE ? OR description LIKE ? OR problem_addressed LIKE ?
            ORDER BY created_at DESC
            LIMIT ?
        ''', (search_term, search_term, search_term, limit))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [self._row_to_dict(row) for row in rows]
    
    def _row_to_dict(self, row) -> Dict:
        """Convert SQLite row to dictionary"""
        if not row:
            return None
        
        data = dict(row)
        
        # Parse JSON fields
        json_fields = ['sdg_goals', 'resource_requirements', 'implementation_steps', 'embedding_vector', 'depth_analysis']
        for field in json_fields:
            if data.get(field):
                try:
                    data[field] = json.loads(data[field])
                except:
                    data[field] = [] if field != 'depth_analysis' else {}
        
        return data
