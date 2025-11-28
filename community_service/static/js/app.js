// API Base URL
const API_BASE = '';

// Load statistics on page load
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    loadIdeas();
});

// Load statistics
async function loadStats() {
    try {
        const response = await fetch(`${API_BASE}/api/stats`);
        const stats = await response.json();

        document.getElementById('total-ideas').textContent = stats.total_ideas || 0;
        document.getElementById('today-ideas').textContent = stats.today_ideas || 0;
        document.getElementById('avg-feasibility').textContent = stats.avg_feasibility || '0.0';
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Load ideas
async function loadIdeas(page = 1) {
    showLoading();

    try {
        const response = await fetch(`${API_BASE}/api/ideas?page=${page}&per_page=20`);
        const data = await response.json();

        displayIdeas(data.ideas);
    } catch (error) {
        console.error('Error loading ideas:', error);
        showNoResults();
    }
}

// Load random ideas
async function loadRandomIdeas() {
    showLoading();

    // Update active button
    document.querySelectorAll('.view-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    try {
        const response = await fetch(`${API_BASE}/api/random?count=12`);
        const data = await response.json();

        displayIdeas(data.ideas);
    } catch (error) {
        console.error('Error loading random ideas:', error);
        showNoResults();
    }
}

// Display ideas in grid
function displayIdeas(ideas) {
    const grid = document.getElementById('ideas-grid');
    const loading = document.getElementById('loading');
    const noResults = document.getElementById('no-results');

    loading.style.display = 'none';

    if (!ideas || ideas.length === 0) {
        grid.innerHTML = '';
        noResults.style.display = 'block';
        return;
    }

    noResults.style.display = 'none';

    grid.innerHTML = ideas.map(idea => createIdeaCard(idea)).join('');
}

// Create idea card HTML
function createIdeaCard(idea) {
    const feasibilityClass = idea.feasibility_score >= 0.8 ? 'score-high' : 'score-medium';
    const sdgBadges = idea.sdg_goals ? idea.sdg_goals.slice(0, 3).map(sdg =>
        `<span class="meta-tag">SDG ${sdg}</span>`
    ).join('') : '';

    return `
        <div class="idea-card" onclick="showIdeaDetail(${idea.id})">
            <div class="idea-header">
                <h3 class="idea-title">${idea.title}</h3>
            </div>
            
            <div class="idea-meta">
                <span class="meta-tag">${idea.generation_engine || 'template'}</span>
                ${sdgBadges}
            </div>
            
            <p class="idea-description">${idea.description}</p>
            
            <div class="idea-footer">
                <div class="feasibility-score ${feasibilityClass}">
                    ⭐ ${(idea.feasibility_score || 0).toFixed(2)}
                </div>
                <div class="impact-badge">
                    ${idea.estimated_impact || 'High Impact'}
                </div>
            </div>
        </div>
    `;
}

// Create idea detail HTML
function createIdeaDetailHTML(idea) {
    const steps = idea.implementation_steps || [];
    const resources = idea.resource_requirements || {};
    const sdgGoals = idea.sdg_goals || [];
    const analysis = idea.depth_analysis || {};
    const insights = analysis.insights || [];

    return `
        <h2 style="margin-bottom: 1.5rem; color: var(--text-primary);">${idea.title}</h2>
        
        <div style="margin-bottom: 2rem;">
            <h3 style="color: var(--primary); margin-bottom: 0.5rem;">📋 Description</h3>
            <p style="color: var(--text-secondary); line-height: 1.8;">${idea.description}</p>
        </div>
        
        <div style="margin-bottom: 2rem;">
            <h3 style="color: var(--primary); margin-bottom: 0.5rem;">🎯 Problem Addressed</h3>
            <p style="color: var(--text-secondary); line-height: 1.8;">${idea.problem_addressed}</p>
        </div>
        
        <div style="margin-bottom: 2rem;">
            <h3 style="color: var(--primary); margin-bottom: 0.5rem;">💡 Solution Approach</h3>
            <p style="color: var(--text-secondary); line-height: 1.8;">${idea.solution_approach}</p>
        </div>
        
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 2rem;">
            <div style="padding: 1rem; background: var(--bg-tertiary); border-radius: var(--radius-md);">
                <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.25rem;">Feasibility Score</div>
                <div style="font-size: 1.5rem; font-weight: 700; color: var(--success);">⭐ ${(idea.feasibility_score || 0).toFixed(2)}</div>
            </div>
            <div style="padding: 1rem; background: var(--bg-tertiary); border-radius: var(--radius-md);">
                <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.25rem;">Depth Score</div>
                <div style="font-size: 1.5rem; font-weight: 700; color: #3498db;">${(idea.depth_score || 0).toFixed(2)}</div>
            </div>
            <div style="padding: 1rem; background: var(--bg-tertiary); border-radius: var(--radius-md);">
                <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.25rem;">Estimated Impact</div>
                <div style="font-size: 1.2rem; font-weight: 600; color: var(--text-primary);">${idea.estimated_impact}</div>
            </div>
            <div style="padding: 1rem; background: var(--bg-tertiary); border-radius: var(--radius-md);">
                <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.25rem;">Budget</div>
                <div style="font-size: 1.2rem; font-weight: 600; color: var(--text-primary);">${idea.estimated_budget}</div>
            </div>
        </div>

        <div class="detail-section" style="margin-bottom: 2rem; background: rgba(255, 255, 255, 0.03); padding: 1.5rem; border-radius: 8px;">
            <h3 style="color: var(--primary); margin-bottom: 1rem;"><i class="fas fa-layer-group"></i> Depth Analysis</h3>
            <div class="depth-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem; margin-bottom: 1rem;">
                <div class="depth-metric" style="text-align: center;">
                    <span class="label" style="display: block; font-size: 0.8rem; color: var(--text-secondary);">Level</span>
                    <span class="value" style="font-size: 1.1rem; font-weight: 600; color: var(--text-primary);">${(idea.depth_level || 'N/A').toUpperCase()}</span>
                </div>
                <div class="depth-metric" style="text-align: center;">
                    <span class="label" style="display: block; font-size: 0.8rem; color: var(--text-secondary);">Completeness</span>
                    <span class="value" style="font-size: 1.1rem; font-weight: 600; color: var(--text-primary);">${Math.round((analysis.completeness || 0) * 100)}%</span>
                </div>
                <div class="depth-metric" style="text-align: center;">
                    <span class="label" style="display: block; font-size: 0.8rem; color: var(--text-secondary);">Actionability</span>
                    <span class="value" style="font-size: 1.1rem; font-weight: 600; color: var(--text-primary);">${Math.round((analysis.actionability || 0) * 100)}%</span>
                </div>
            </div>
            ${insights.length > 0 ? `
            <div class="insights-list">
                ${insights.map(insight => `
                    <div class="insight-item" style="padding: 0.5rem; margin-bottom: 0.5rem; background: rgba(255, 255, 255, 0.02); border-radius: 4px; font-size: 0.9rem; color: var(--text-secondary);">
                        ${insight}
                    </div>
                `).join('')}
            </div>
            ` : ''}
        </div>
        
        ${steps.length > 0 ? `
        <div style="margin-bottom: 2rem;">
            <h3 style="color: var(--primary); margin-bottom: 1rem;">📝 Implementation Steps</h3>
            <ol style="color: var(--text-secondary); line-height: 2; padding-left: 1.5rem;">
                ${steps.map(step => `<li>${step}</li>`).join('')}
            </ol>
        </div>
        ` : ''}
        
        ${sdgGoals.length > 0 ? `
        <div style="margin-bottom: 2rem;">
            <h3 style="color: var(--primary); margin-bottom: 0.5rem;">🌍 UN SDG Goals</h3>
            <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
                ${sdgGoals.map(sdg => `<span class="meta-tag">SDG ${sdg}</span>`).join('')}
            </div>
        </div>
        ` : ''}
        
        <div style="margin-bottom: 1rem;">
            <h3 style="color: var(--primary); margin-bottom: 0.5rem;">👥 Target Beneficiaries</h3>
            <p style="color: var(--text-secondary);">${idea.target_beneficiaries}</p>
        </div>
    `;
}

// Close modal
function closeModal() {
    document.getElementById('idea-modal').style.display = 'none';
}

// Generate new ideas
async function generateIdeas() {
    const modal = document.getElementById('generation-modal');
    const progressFill = document.getElementById('progress-fill');
    const statusText = document.getElementById('generation-status');

    modal.style.display = 'flex';
    progressFill.style.width = '0%';
    statusText.textContent = 'Initializing generation engines...';

    try {
        // Simulate progress
        progressFill.style.width = '30%';
        statusText.textContent = 'Combining issues and solution patterns...';

        const response = await fetch(`${API_BASE}/api/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                count: 50,
                engine: 'template'
            })
        });

        progressFill.style.width = '70%';
        statusText.textContent = 'Validating uniqueness and feasibility...';

        const result = await response.json();

        progressFill.style.width = '100%';
        statusText.textContent = `✅ Generated ${result.stats.accepted} new ideas!`;

        // Reload stats and ideas
        setTimeout(() => {
            modal.style.display = 'none';
            loadStats();
            loadIdeas();
        }, 1500);

    } catch (error) {
        console.error('Error generating ideas:', error);
        statusText.textContent = '❌ Error generating ideas. Please try again.';
        setTimeout(() => {
            modal.style.display = 'none';
        }, 2000);
    }
}

// Search ideas
async function searchIdeas() {
    const query = document.getElementById('search-input').value.trim();

    if (!query) {
        loadIdeas();
        return;
    }

    showLoading();

    try {
        const response = await fetch(`${API_BASE}/api/search?q=${encodeURIComponent(query)}`);
        const data = await response.json();

        displayIdeas(data.ideas);
    } catch (error) {
        console.error('Error searching ideas:', error);
        showNoResults();
    }
}

// Handle search on Enter key
function handleSearch(event) {
    if (event.key === 'Enter') {
        searchIdeas();
    }
}

// Show loading state
function showLoading() {
    document.getElementById('ideas-grid').innerHTML = '';
    document.getElementById('loading').style.display = 'block';
    document.getElementById('no-results').style.display = 'none';
}

// Show no results state
function showNoResults() {
    document.getElementById('ideas-grid').innerHTML = '';
    document.getElementById('loading').style.display = 'none';
    document.getElementById('no-results').style.display = 'block';
}

// Close modal when clicking outside
window.onclick = function (event) {
    const ideaModal = document.getElementById('idea-modal');
    if (event.target === ideaModal) {
        ideaModal.style.display = 'none';
    }
}
