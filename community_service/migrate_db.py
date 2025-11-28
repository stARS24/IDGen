import sqlite3
import json

def migrate_db():
    print("🔄 Starting database migration...")
    conn = sqlite3.connect('database/ideas.db')
    cursor = conn.cursor()
    
    try:
        # Add new columns
        columns = [
            ("depth_score", "REAL"),
            ("depth_level", "TEXT"),
            ("depth_analysis", "TEXT")
        ]
        
        for col_name, col_type in columns:
            try:
                cursor.execute(f"ALTER TABLE ideas ADD COLUMN {col_name} {col_type}")
                print(f"✅ Added column: {col_name}")
            except sqlite3.OperationalError as e:
                if "duplicate column name" in str(e):
                    print(f"ℹ️ Column {col_name} already exists")
                else:
                    print(f"❌ Error adding {col_name}: {e}")
        
        conn.commit()
        print("✅ Schema migration complete")
        
        # Backfill existing ideas
        print("🔄 Backfilling depth analysis for existing ideas...")
        from validators.depth_analyzer import DepthAnalyzer
        analyzer = DepthAnalyzer()
        
        cursor.execute("SELECT id, title, description, problem_addressed, solution_approach, implementation_steps, estimated_budget, estimated_timeline FROM ideas")
        rows = cursor.fetchall()
        
        for row in rows:
            idea_id = row[0]
            # Reconstruct partial idea dict for analysis
            idea = {
                'title': row[1],
                'description': row[2],
                'problem_addressed': row[3],
                'solution_approach': row[4],
                'implementation_steps': json.loads(row[5]) if row[5] else [],
                'estimated_budget': row[6],
                'estimated_timeline': row[7]
            }
            
            analysis = analyzer.analyze_depth(idea)
            
            cursor.execute("""
                UPDATE ideas 
                SET depth_score = ?, depth_level = ?, depth_analysis = ?
                WHERE id = ?
            """, (
                analysis['depth_score'],
                analysis['depth_level'],
                json.dumps(analysis),
                idea_id
            ))
            
        conn.commit()
        print(f"✅ Backfilled {len(rows)} ideas")
        
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_db()
