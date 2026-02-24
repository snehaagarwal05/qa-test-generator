// Global variables
let currentTestCases = [];
let currentRequirement = '';
let currentUser = null;
let currentMode = '';

// Example requirements
const examples = {
    login: `As a user, I want to be able to login to the system using my email and password so that I can access my personalized dashboard. The system should validate credentials and show appropriate error messages for invalid attempts.`,
    
    registration: `As a new user, I want to register for an account by providing my name, email, phone number, and password. The system should validate all inputs, check for duplicate emails, and send a verification email upon successful registration.`,
    
    search: `As a user, I want to search for products using keywords, filters (price range, category, brand), and sorting options (price, popularity, rating) so that I can easily find items I'm interested in purchasing.`,
    
    payment: `As a customer, I want to complete my purchase using credit card, debit card, or digital wallet. The system should validate payment details, process the transaction securely, and provide a confirmation receipt with order details.`
};

// DOM Elements
const requirementInput = document.getElementById('requirementInput');
const numCasesInput = document.getElementById('numCases');
const generateBtn = document.getElementById('generateBtn');
const saveBtn = document.getElementById('saveBtn');
const saveProjectBtn = document.getElementById('saveProjectBtn');
const exportBtn = document.getElementById('exportBtn');
const exportExcelBtn = document.getElementById('exportExcelBtn');
const exportJiraBtn = document.getElementById('exportJiraBtn');
const resultsSection = document.getElementById('resultsSection');
const testCasesContainer = document.getElementById('testCasesContainer');
const statsContainer = document.getElementById('statsContainer');

// Auth elements
const authButtons = document.getElementById('authButtons');
const userInfo = document.getElementById('userInfo');
const userName = document.getElementById('userName');
const loginBtn = document.getElementById('loginBtn');
const signupBtn = document.getElementById('signupBtn');
const logoutBtn = document.getElementById('logoutBtn');
const historyBtn = document.getElementById('historyBtn');
const darkModeToggle = document.getElementById('darkModeToggle');

// Modals
const authModal = document.getElementById('authModal');
const authModalClose = document.getElementById('authModalClose');
const authModalTitle = document.getElementById('authModalTitle');
const authForm = document.getElementById('authForm');
const nameGroup = document.getElementById('nameGroup');
const emailInput = document.getElementById('emailInput');
const passwordInput = document.getElementById('passwordInput');
const nameInput = document.getElementById('nameInput');
const authSubmitBtn = document.getElementById('authSubmitBtn');
const authToggleText = document.getElementById('authToggleText');
const authToggleLink = document.getElementById('authToggleLink');

const historyModal = document.getElementById('historyModal');
const historyModalClose = document.getElementById('historyModalClose');
const historyContainer = document.getElementById('historyContainer');

const refinementModal = document.getElementById('refinementModal');
const refinementModalClose = document.getElementById('refinementModalClose');
const refinementFeedback = document.getElementById('refinementFeedback');
const applyRefinement = document.getElementById('applyRefinement');

// ===========================================================================
// INITIALIZATION
// ===========================================================================

// Check authentication on page load
document.addEventListener('DOMContentLoaded', async () => {
    await checkAuth();
    loadDarkModePreference();
});

async function checkAuth() {
    try {
        const response = await fetch('/check-auth');
        const data = await response.json();
        
        if (data.authenticated) {
            currentUser = data.user;
            showAuthenticatedUI();
        } else {
            showUnauthenticatedUI();
        }
    } catch (error) {
        console.error('Auth check error:', error);
        showUnauthenticatedUI();
    }
}

function showAuthenticatedUI() {
    authButtons.style.display = 'none';
    userInfo.style.display = 'flex';
    userName.textContent = currentUser.name || currentUser.email;
    saveProjectBtn.style.display = 'inline-flex';
}

function showUnauthenticatedUI() {
    authButtons.style.display = 'flex';
    userInfo.style.display = 'none';
    saveProjectBtn.style.display = 'none';
}

// ===========================================================================
// DARK MODE
// ===========================================================================

function loadDarkModePreference() {
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    if (isDarkMode) {
        document.body.classList.add('dark-mode');
        darkModeToggle.textContent = '☀️';
    }
}

darkModeToggle.addEventListener('click', () => {
    document.body.classList.toggle('dark-mode');
    const isDark = document.body.classList.contains('dark-mode');
    localStorage.setItem('darkMode', isDark);
    darkModeToggle.textContent = isDark ? '☀️' : '🌙';
    showToast(isDark ? 'Dark mode enabled' : 'Light mode enabled', 'info');
});

// ===========================================================================
// AUTHENTICATION
// ===========================================================================

let isSignupMode = false;

loginBtn.addEventListener('click', () => {
    isSignupMode = false;
    showAuthModal();
});

signupBtn.addEventListener('click', () => {
    isSignupMode = true;
    showAuthModal();
});

function showAuthModal() {
    authModal.style.display = 'block';
    
    if (isSignupMode) {
        authModalTitle.textContent = 'Create Account';
        nameGroup.style.display = 'block';
        authSubmitBtn.textContent = 'Sign Up';
        authToggleText.innerHTML = 'Already have an account? <a href="#" id="authToggleLink">Login here</a>';
    } else {
        authModalTitle.textContent = 'Login';
        nameGroup.style.display = 'none';
        authSubmitBtn.textContent = 'Login';
        authToggleText.innerHTML = 'Don\'t have an account? <a href="#" id="authToggleLink">Sign up here</a>';
    }
    
    // Re-attach toggle link listener
    document.getElementById('authToggleLink').addEventListener('click', (e) => {
        e.preventDefault();
        isSignupMode = !isSignupMode;
        showAuthModal();
    });
    
    emailInput.value = '';
    passwordInput.value = '';
    nameInput.value = '';
}

authModalClose.addEventListener('click', () => {
    authModal.style.display = 'none';
});

authSubmitBtn.addEventListener('click', async () => {
    const email = emailInput.value.trim();
    const password = passwordInput.value;
    const name = nameInput.value.trim();
    
    if (!email || !password) {
        showToast('Please enter email and password', 'error');
        return;
    }
    
    if (isSignupMode && password.length < 6) {
        showToast('Password must be at least 6 characters', 'error');
        return;
    }
    
    authSubmitBtn.disabled = true;
    authSubmitBtn.textContent = 'Please wait...';
    
    try {
        const endpoint = isSignupMode ? '/signup' : '/login';
        const body = isSignupMode ? { email, password, name } : { email, password };
        
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(body)
        });
        
        const data = await response.json();
        
        if (response.ok && data.success) {
            currentUser = data.user;
            showAuthenticatedUI();
            authModal.style.display = 'none';
            showToast(isSignupMode ? 'Account created successfully!' : 'Logged in successfully!', 'success');
        } else {
            showToast(data.error || 'Authentication failed', 'error');
        }
    } catch (error) {
        showToast('Connection error. Please try again.', 'error');
    } finally {
        authSubmitBtn.disabled = false;
        authSubmitBtn.textContent = isSignupMode ? 'Sign Up' : 'Login';
    }
});

logoutBtn.addEventListener('click', async () => {
    try {
        await fetch('/logout', { method: 'POST' });
        currentUser = null;
        showUnauthenticatedUI();
        showToast('Logged out successfully', 'info');
        
        // Clear current data
        currentTestCases = [];
        currentRequirement = '';
        resultsSection.style.display = 'none';
    } catch (error) {
        console.error('Logout error:', error);
    }
});

// ===========================================================================
// HISTORY
// ===========================================================================

historyBtn.addEventListener('click', async () => {
    historyModal.style.display = 'block';
    historyContainer.innerHTML = '<div class="loading">Loading your projects...</div>';
    
    try {
        const response = await fetch('/history');
        const data = await response.json();
        
        if (response.ok && data.success) {
            displayHistory(data.projects);
        } else {
            historyContainer.innerHTML = '<div class="loading">Failed to load history</div>';
        }
    } catch (error) {
        historyContainer.innerHTML = '<div class="loading">Error loading history</div>';
    }
});

historyModalClose.addEventListener('click', () => {
    historyModal.style.display = 'none';
});

function displayHistory(projects) {
    if (projects.length === 0) {
        historyContainer.innerHTML = '<div class="loading">No saved projects yet. Generate and save test cases to see them here!</div>';
        return;
    }
    
    historyContainer.innerHTML = '';
    
    projects.forEach(project => {
        const item = document.createElement('div');
        item.className = 'history-item';
        
        const date = new Date(project.created_at).toLocaleString();
        
        item.innerHTML = `
            <div class="history-header">
                <div class="history-title">${project.requirement}</div>
            </div>
            <div class="history-meta">
                📊 ${project.test_case_count} test cases | 
                🤖 ${project.generation_mode} | 
                📅 ${date}
            </div>
            <div class="history-actions">
                <button class="btn btn-primary btn-small load-project" data-id="${project.id}">
                    📂 Load
                </button>
                <button class="btn btn-secondary btn-small delete-project" data-id="${project.id}">
                    🗑️ Delete
                </button>
            </div>
        `;
        
        historyContainer.appendChild(item);
    });
    
    // Attach event listeners
    document.querySelectorAll('.load-project').forEach(btn => {
        btn.addEventListener('click', async (e) => {
            const projectId = e.target.getAttribute('data-id');
            await loadProject(projectId);
        });
    });
    
    document.querySelectorAll('.delete-project').forEach(btn => {
        btn.addEventListener('click', async (e) => {
            const projectId = e.target.getAttribute('data-id');
            if (confirm('Are you sure you want to delete this project?')) {
                await deleteProject(projectId);
            }
        });
    });
}

async function loadProject(projectId) {
    try {
        const response = await fetch(`/project/${projectId}`);
        const data = await response.json();
        
        if (response.ok && data.success) {
            const project = data.project;
            currentTestCases = project.test_cases;
            currentRequirement = project.requirement;
            currentMode = project.generation_mode;
            
            requirementInput.value = currentRequirement;
            displayTestCases(currentTestCases);
            displayStatistics(currentTestCases);
            resultsSection.style.display = 'block';
            historyModal.style.display = 'none';
            
            resultsSection.scrollIntoView({ behavior: 'smooth' });
            showToast('Project loaded successfully!', 'success');
        }
    } catch (error) {
        showToast('Failed to load project', 'error');
    }
}

async function deleteProject(projectId) {
    try {
        const response = await fetch(`/project/${projectId}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            showToast('Project deleted successfully', 'success');
            // Reload history
            historyBtn.click();
        }
    } catch (error) {
        showToast('Failed to delete project', 'error');
    }
}

// ===========================================================================
// EXAMPLE BUTTONS
// ===========================================================================

document.querySelectorAll('.example-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const exampleType = btn.getAttribute('data-example');
        requirementInput.value = examples[exampleType];
    });
});

// ===========================================================================
// GENERATE TEST CASES
// ===========================================================================

generateBtn.addEventListener('click', async () => {
    const requirement = requirementInput.value.trim();
    const numCases = parseInt(numCasesInput.value);
    
    if (!requirement) {
        showToast('Please enter a requirement or user story', 'error');
        return;
    }
    
    // Show loading state
    generateBtn.disabled = true;
    generateBtn.querySelector('.btn-text').style.display = 'none';
    generateBtn.querySelector('.spinner').style.display = 'inline';
    
    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                requirement: requirement,
                num_cases: numCases
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentTestCases = data.test_cases;
            currentRequirement = requirement;
            currentMode = data.mode;
            
            displayTestCases(data.test_cases);
            displayStatistics(data.test_cases);
            resultsSection.style.display = 'block';
            
            // Scroll to results
            resultsSection.scrollIntoView({ behavior: 'smooth' });
            showToast(`Generated ${data.count} test cases successfully!`, 'success');
        } else {
            showToast('Error: ' + data.error, 'error');
        }
    } catch (error) {
        showToast('Error generating test cases: ' + error.message, 'error');
    } finally {
        // Reset button state
        generateBtn.disabled = false;
        generateBtn.querySelector('.btn-text').style.display = 'inline';
        generateBtn.querySelector('.spinner').style.display = 'none';
    }
});

// ===========================================================================
// DISPLAY FUNCTIONS
// ===========================================================================

function displayStatistics(testCases) {
    const stats = {
        total: testCases.length,
        high: testCases.filter(tc => tc.priority === 'High').length,
        medium: testCases.filter(tc => tc.priority === 'Medium').length,
        low: testCases.filter(tc => tc.priority === 'Low').length,
        avgSteps: Math.round(
            testCases.reduce((sum, tc) => sum + tc.steps.length, 0) / testCases.length
        )
    };
    
    statsContainer.innerHTML = `
        <div class="stat-card">
            <div class="stat-number">${stats.total}</div>
            <div class="stat-label">Total Tests</div>
        </div>
        <div class="stat-card priority-high">
            <div class="stat-number">${stats.high}</div>
            <div class="stat-label">High Priority</div>
        </div>
        <div class="stat-card priority-medium">
            <div class="stat-number">${stats.medium}</div>
            <div class="stat-label">Medium Priority</div>
        </div>
        <div class="stat-card priority-low">
            <div class="stat-number">${stats.low}</div>
            <div class="stat-label">Low Priority</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">${stats.avgSteps}</div>
            <div class="stat-label">Avg Steps</div>
        </div>
    `;
}

function displayTestCases(testCases) {
    testCasesContainer.innerHTML = '';
    
    testCases.forEach((testCase, index) => {
        const card = createTestCaseCard(testCase, index);
        testCasesContainer.appendChild(card);
    });
}

function createTestCaseCard(testCase, index) {
    const card = document.createElement('div');
    card.className = 'test-case-card';
    
    const priorityClass = `priority-${testCase.priority.toLowerCase()}`;
    
    card.innerHTML = `
        <div class="test-case-header">
            <span class="test-case-id">${testCase.id}</span>
            <span class="priority ${priorityClass}">${testCase.priority} Priority</span>
        </div>
        
        <h3 class="test-case-title">${testCase.title}</h3>
        
        <div class="test-case-section">
            <div class="section-label">📝 Description</div>
            <div class="section-content">${testCase.description}</div>
        </div>
        
        <div class="test-case-section">
            <div class="section-label">✅ Preconditions</div>
            <div class="section-content">${testCase.preconditions}</div>
        </div>
        
        <div class="test-case-section">
            <div class="section-label">🔢 Test Steps</div>
            <ol class="test-steps">
                ${testCase.steps.map(step => `<li>${step}</li>`).join('')}
            </ol>
        </div>
        
        <div class="test-case-section">
            <div class="section-label">🎯 Expected Result</div>
            <div class="section-content">${testCase.expected_result}</div>
        </div>
        
        <div class="test-case-actions">
            <button class="btn btn-secondary btn-small edit-btn" data-index="${index}">
                ✏️ Edit
            </button>
            <button class="btn btn-secondary btn-small copy-btn" data-index="${index}">
                📋 Copy
            </button>
        </div>
    `;
    
    // Add event listeners
    const editBtn = card.querySelector('.edit-btn');
    const copyBtn = card.querySelector('.copy-btn');
    
    editBtn.addEventListener('click', () => openRefinementModal(index));
    copyBtn.addEventListener('click', () => copyTestCase(testCase));
    
    return card;
}

// ===========================================================================
// REFINEMENT
// ===========================================================================

let currentEditIndex = null;

function openRefinementModal(index) {
    currentEditIndex = index;
    refinementModal.style.display = 'block';
    refinementFeedback.value = '';
}

refinementModalClose.addEventListener('click', () => {
    refinementModal.style.display = 'none';
});

applyRefinement.addEventListener('click', async () => {
    const feedback = refinementFeedback.value.trim();
    
    if (!feedback) {
        showToast('Please enter your feedback', 'error');
        return;
    }
    
    try {
        const response = await fetch('/refine', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                test_case: currentTestCases[currentEditIndex],
                feedback: feedback
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentTestCases[currentEditIndex] = data.test_case;
            displayTestCases(currentTestCases);
            refinementModal.style.display = 'none';
            showToast('Test case updated successfully!', 'success');
        }
    } catch (error) {
        showToast('Error refining test case: ' + error.message, 'error');
    }
});

// ===========================================================================
// COPY
// ===========================================================================

function copyTestCase(testCase) {
    const text = `
Test Case ID: ${testCase.id}
Title: ${testCase.title}
Description: ${testCase.description}
Preconditions: ${testCase.preconditions}
Priority: ${testCase.priority}

Test Steps:
${testCase.steps.map((step, i) => `${i + 1}. ${step}`).join('\n')}

Expected Result: ${testCase.expected_result}
    `.trim();
    
    navigator.clipboard.writeText(text).then(() => {
        showToast('Test case copied to clipboard!', 'success');
    }).catch(err => {
        showToast('Failed to copy: ' + err.message, 'error');
    });
}

// ===========================================================================
// SAVE & EXPORT
// ===========================================================================

// Save to file system
saveBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/save', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                test_cases: currentTestCases,
                requirement: currentRequirement
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast('Test cases saved to files successfully!', 'success');
        }
    } catch (error) {
        showToast('Error saving test cases: ' + error.message, 'error');
    }
});

// Save to user history (database)
saveProjectBtn.addEventListener('click', async () => {
    if (!currentUser) {
        showToast('Please login to save projects', 'error');
        return;
    }
    
    try {
        const response = await fetch('/save-project', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                requirement: currentRequirement,
                test_cases: currentTestCases,
                mode: currentMode
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showToast('Project saved to your history!', 'success');
        }
    } catch (error) {
        showToast('Error saving project: ' + error.message, 'error');
    }
});

// Export to text
exportBtn.addEventListener('click', () => {
    let text = `REQUIREMENT:\n${currentRequirement}\n\n`;
    text += '='.repeat(80) + '\n\n';
    
    currentTestCases.forEach(tc => {
        text += `Test Case ID: ${tc.id}\n`;
        text += `Title: ${tc.title}\n`;
        text += `Description: ${tc.description}\n`;
        text += `Preconditions: ${tc.preconditions}\n`;
        text += `Priority: ${tc.priority}\n\n`;
        text += `Test Steps:\n`;
        tc.steps.forEach((step, i) => {
            text += `${i + 1}. ${step}\n`;
        });
        text += `\nExpected Result: ${tc.expected_result}\n`;
        text += '\n' + '-'.repeat(80) + '\n\n';
    });
    
    // Create download
    const blob = new Blob([text], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `test_cases_${Date.now()}.txt`;
    a.click();
    window.URL.revokeObjectURL(url);
    showToast('Text file downloaded!', 'success');
});

// Export to Excel
exportExcelBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/export-excel', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                test_cases: currentTestCases,
                requirement: currentRequirement
            })
        });
        
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `test_cases_${Date.now()}.xlsx`;
            a.click();
            window.URL.revokeObjectURL(url);
            showToast('Excel file downloaded!', 'success');
        } else {
            showToast('Excel export failed', 'error');
        }
    } catch (error) {
        showToast('Error exporting to Excel: ' + error.message, 'error');
    }
});

// Export to JIRA CSV
exportJiraBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/export-jira', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                test_cases: currentTestCases
            })
        });
        
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `jira_import_${Date.now()}.csv`;
            a.click();
            window.URL.revokeObjectURL(url);
            showToast('JIRA CSV downloaded!', 'success');
        } else {
            showToast('JIRA export failed', 'error');
        }
    } catch (error) {
        showToast('Error exporting to JIRA: ' + error.message, 'error');
    }
});

// ===========================================================================
// TOAST NOTIFICATIONS
// ===========================================================================

function showToast(message, type = 'success') {
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'slideOut 0.3s forwards';
        setTimeout(() => {
            document.body.removeChild(toast);
        }, 300);
    }, 3000);
}

// Add slideOut animation
const style = document.createElement('style');
style.textContent = `
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// ===========================================================================
// CLOSE MODALS ON OUTSIDE CLICK
// ===========================================================================

window.addEventListener('click', (event) => {
    if (event.target === authModal) {
        authModal.style.display = 'none';
    }
    if (event.target === historyModal) {
        historyModal.style.display = 'none';
    }
    if (event.target === refinementModal) {
        refinementModal.style.display = 'none';
    }
});