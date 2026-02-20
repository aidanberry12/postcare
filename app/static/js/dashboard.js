/**
 * PostCare Dashboard — Frontend Logic
 */

const API = '/api';

// === Navigation ===
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        const section = e.target.dataset.section;
        
        // Update active nav
        document.querySelectorAll('.nav-links a').forEach(l => l.classList.remove('active'));
        e.target.classList.add('active');
        
        // Show section
        document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
        document.getElementById(section).classList.add('active');
        
        // Load data for section
        loadSection(section);
    });
});


function loadSection(section) {
    switch (section) {
        case 'dashboard': loadDashboard(); break;
        case 'new-journey': loadProcedures(); break;
        case 'journeys': loadAllJourneys(); break;
        case 'procedures': loadProcedureTemplates(); break;
        case 'alerts': loadAlerts(); break;
    }
}


// === Dashboard ===
async function loadDashboard() {
    try {
        const res = await fetch(`${API}/dashboard`);
        const data = await res.json();
        
        // Update stats
        document.getElementById('stat-active').textContent = data.stats.active_journeys;
        document.getElementById('stat-completed').textContent = data.stats.completed_journeys;
        document.getElementById('stat-flagged').textContent = data.stats.flagged_concerns;
        document.getElementById('stat-messages').textContent = data.stats.total_messages_sent;
        
        // Update active journeys list
        const list = document.getElementById('active-journeys-list');
        if (data.active_journeys.length === 0) {
            list.innerHTML = '<p class="empty-state">No active journeys. Start one from the "New Journey" page!</p>';
        } else {
            list.innerHTML = data.active_journeys.map(j => `
                <div class="journey-item">
                    <div class="journey-info">
                        <div class="name">${j.client_name} ${j.concern_flagged ? '<span class="badge badge-concern">⚠️ CONCERN</span>' : '<span class="badge badge-active">Active</span>'}</div>
                        <div class="meta">${j.procedure} · Started ${formatDate(j.started_at)} · ${j.client_phone}</div>
                    </div>
                    <div class="journey-actions">
                        <button class="btn btn-sm btn-warning" onclick="pauseJourney(${j.id})">Pause</button>
                    </div>
                </div>
            `).join('');
        }
    } catch (err) {
        console.error('Failed to load dashboard:', err);
    }
}


// === New Journey ===
async function loadProcedures() {
    try {
        const res = await fetch(`${API}/procedures`);
        const procedures = await res.json();
        
        const select = document.getElementById('procedure-select');
        select.innerHTML = '<option value="">Select a procedure...</option>';
        procedures.forEach(p => {
            select.innerHTML += `<option value="${p.id}">${p.name} (${p.message_count} messages)</option>`;
        });
    } catch (err) {
        console.error('Failed to load procedures:', err);
    }
}


document.getElementById('new-journey-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const name = document.getElementById('client-name').value;
    const phone = document.getElementById('client-phone').value;
    const procedureId = document.getElementById('procedure-select').value;
    
    const resultDiv = document.getElementById('journey-result');
    
    try {
        const res = await fetch(`${API}/journeys/start`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                client_name: name,
                client_phone: phone,
                procedure_id: parseInt(procedureId)
            })
        });
        
        const data = await res.json();
        
        if (data.success) {
            resultDiv.style.display = 'block';
            resultDiv.className = 'result-message success';
            resultDiv.textContent = `✅ ${data.message}`;
            e.target.reset();
        } else {
            throw new Error(data.detail || 'Failed to start journey');
        }
    } catch (err) {
        resultDiv.style.display = 'block';
        resultDiv.className = 'result-message error';
        resultDiv.textContent = `❌ Error: ${err.message}`;
    }
});


// === All Journeys ===
async function loadAllJourneys() {
    try {
        const res = await fetch(`${API}/journeys?active_only=false`);
        const journeys = await res.json();
        
        const list = document.getElementById('all-journeys-list');
        if (journeys.length === 0) {
            list.innerHTML = '<p class="empty-state">No journeys yet.</p>';
        } else {
            list.innerHTML = journeys.map(j => {
                let badge = '';
                if (j.concern_flagged) badge = '<span class="badge badge-concern">⚠️ Concern</span>';
                else if (j.completed) badge = '<span class="badge badge-completed">Completed</span>';
                else if (j.paused) badge = '<span class="badge badge-completed">Paused</span>';
                else badge = '<span class="badge badge-active">Active</span>';
                
                return `
                    <div class="journey-item">
                        <div class="journey-info">
                            <div class="name">${j.client_name} ${badge}</div>
                            <div class="meta">${j.procedure} · ${j.messages_sent} messages sent · ${formatDate(j.started_at)}</div>
                        </div>
                    </div>
                `;
            }).join('');
        }
    } catch (err) {
        console.error('Failed to load journeys:', err);
    }
}


// === Procedure Templates ===
async function loadProcedureTemplates() {
    try {
        const res = await fetch(`${API}/procedures`);
        const procedures = await res.json();
        
        const container = document.getElementById('procedures-list');
        if (procedures.length === 0) {
            container.innerHTML = '<p class="empty-state">No procedures configured.</p>';
        } else {
            container.innerHTML = procedures.map(p => `
                <div class="procedure-card">
                    <h3>${p.name}</h3>
                    <div class="desc">${p.description || ''} · ${p.message_count} messages in sequence</div>
                    <div class="message-timeline">
                        ${p.messages.map(m => `
                            <div class="timeline-item">
                                <div class="timeline-time">${formatDelay(m.delay_hours)}</div>
                                <div class="timeline-text">${m.message_text.substring(0, 150)}${m.message_text.length > 150 ? '...' : ''}</div>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `).join('');
        }
    } catch (err) {
        console.error('Failed to load procedures:', err);
    }
}


// === Alerts ===
async function loadAlerts() {
    try {
        const res = await fetch(`${API}/dashboard`);
        const data = await res.json();
        
        const list = document.getElementById('alerts-list');
        if (data.flagged_concerns.length === 0) {
            list.innerHTML = '<p class="empty-state">No concerns flagged. 🎉</p>';
        } else {
            list.innerHTML = data.flagged_concerns.map(j => `
                <div class="journey-item">
                    <div class="journey-info">
                        <div class="name">⚠️ ${j.client_name} <span class="badge badge-concern">Needs Attention</span></div>
                        <div class="meta">${j.procedure} · ${j.client_phone} · ${j.concern_note || 'Client requested help'}</div>
                    </div>
                </div>
            `).join('');
        }
    } catch (err) {
        console.error('Failed to load alerts:', err);
    }
}


// === Actions ===
async function pauseJourney(id) {
    try {
        await fetch(`${API}/journeys/${id}/pause`, { method: 'POST' });
        loadDashboard();
    } catch (err) {
        console.error('Failed to pause journey:', err);
    }
}


// === Helpers ===
function formatDate(iso) {
    const d = new Date(iso);
    return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' });
}

function formatDelay(hours) {
    if (hours < 1) return `${Math.round(hours * 60)} minutes after`;
    if (hours < 24) return `${hours} hours after`;
    const days = Math.round(hours / 24);
    if (days < 7) return `Day ${days}`;
    const weeks = Math.round(days / 7);
    if (weeks < 4) return `Week ${weeks}`;
    const months = Math.round(days / 30);
    return `Month ${months}`;
}


// === Initial Load ===
loadDashboard();
