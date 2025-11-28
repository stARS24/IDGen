-- Ideas table
CREATE TABLE IF NOT EXISTS ideas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    category TEXT NOT NULL,
    
    -- Problem & Solution
    problem_addressed TEXT,
    solution_approach TEXT,
    
    -- Metadata
    target_beneficiaries TEXT,
    estimated_impact TEXT,
    sdg_goals TEXT,  -- JSON array of UN SDG goals
    
    -- Feasibility
    feasibility_score REAL,
    resource_requirements TEXT,  -- JSON object
    implementation_steps TEXT,   -- JSON array
    estimated_budget TEXT,
    estimated_timeline TEXT,
    
    -- Depth Analysis
    depth_score REAL,
    depth_level TEXT,  -- shallow, moderate, deep, comprehensive
    depth_analysis TEXT,  -- JSON object with detailed metrics
    
    -- Technical
    embedding_vector TEXT,  -- JSON array of floats
    generation_engine TEXT,  -- template, rag, or creative
    
    -- Timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Flags
    is_validated BOOLEAN DEFAULT 0,
    is_featured BOOLEAN DEFAULT 0
);

-- Generation statistics table
CREATE TABLE IF NOT EXISTS generation_stats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    engine_type TEXT NOT NULL,
    ideas_generated INTEGER DEFAULT 0,
    ideas_accepted INTEGER DEFAULT 0,
    ideas_rejected INTEGER DEFAULT 0,
    avg_feasibility_score REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_ideas_category ON ideas(category);
CREATE INDEX IF NOT EXISTS idx_ideas_created_at ON ideas(created_at);
CREATE INDEX IF NOT EXISTS idx_ideas_feasibility ON ideas(feasibility_score);
CREATE INDEX IF NOT EXISTS idx_stats_date ON generation_stats(date);
