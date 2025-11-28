from flask import Flask, render_template, jsonify, request
from generators.orchestrator import IdeaOrchestrator
from database.db_manager import DatabaseManager
import os

app = Flask(__name__, 
            template_folder='../templates',
            static_folder='static')

# Initialize components
orchestrator = IdeaOrchestrator()
db = DatabaseManager()

@app.route('/')
def index():
    """Main dashboard"""
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    """Get generation statistics"""
    stats = orchestrator.get_statistics()
    return jsonify(stats)

@app.route('/api/ideas')
def get_ideas():
    """Get all ideas with pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    offset = (page - 1) * per_page
    ideas = db.get_all_ideas(limit=per_page, offset=offset)
    
    return jsonify({
        'ideas': ideas,
        'page': page,
        'per_page': per_page
    })

@app.route('/api/ideas/<int:idea_id>')
def get_idea(idea_id):
    """Get specific idea by ID"""
    idea = db.get_idea_by_id(idea_id)
    if idea:
        return jsonify(idea)
    return jsonify({'error': 'Idea not found'}), 404

@app.route('/api/search')
def search_ideas():
    """Search ideas"""
    query = request.args.get('q', '')
    if not query:
        return jsonify({'ideas': []})
    
    ideas = orchestrator.search_ideas(query)
    return jsonify({'ideas': ideas})

@app.route('/api/generate', methods=['POST'])
def generate_ideas():
    """Generate new ideas"""
    data = request.get_json() or {}
    count = data.get('count', 50)
    engine = data.get('engine', 'template')
    
    stats = orchestrator.generate_batch(count, engine)
    
    return jsonify({
        'success': True,
        'stats': stats
    })

@app.route('/api/random')
def get_random():
    """Get random ideas for showcase"""
    count = request.args.get('count', 10, type=int)
    ideas = orchestrator.get_random_ideas(count)
    return jsonify({'ideas': ideas})

if __name__ == '__main__':
    # Ensure database is initialized
    print("🚀 Starting IDGen Community Service Idea Generator...")
    print("📊 Initializing database...")
    
    # Check if we have ideas, if not, generate some samples
    stats = db.get_stats()
    if stats['total_ideas'] == 0:
        print("📝 No ideas found. Generating initial batch...")
        result = orchestrator.generate_batch(100)
        print(f"✅ Generated {result['accepted']} ideas")
    else:
        print(f"✅ Database has {stats['total_ideas']} ideas")
    
    print("\n" + "="*50)
    print("🌟 IDGen Dashboard Ready!")
    print("="*50)
    print("📍 Open your browser and go to: http://localhost:5000")
    print("="*50 + "\n")
    
    app.run(debug=True, port=5000)
