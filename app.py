from flask import Flask, render_template, request, jsonify, session, send_file, Response
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
from datetime import datetime, timedelta
import json
import re
from io import BytesIO, StringIO
import csv

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///qa_testgen.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

db = SQLAlchemy(app)

# Create test_cases directory if it doesn't exist
if not os.path.exists('test_cases'):
    os.makedirs('test_cases')

# Initialize AI
ai_available = False
ai_client = None
ai_model = None

print("=" * 60)
print("INITIALIZING QA TEST CASE GENERATOR")
print("=" * 60)

# Try to initialize Groq API
try:
    from groq import Groq
    
    api_key = os.environ.get("GROQ_API_KEY")
    
    if api_key:
        print("\n🤖 Initializing Groq AI (Llama 3.3)...")
        ai_client = Groq(api_key=api_key)
        ai_model = "llama-3.3-70b-versatile"
        ai_available = True
        print("✅ Groq AI loaded successfully!")
        print("🎯 Mode: AI-POWERED (Groq)")
    else:
        print("⚠️  GROQ_API_KEY not found in environment")
        print("🎯 Mode: TEMPLATE-BASED ONLY")
        
except ImportError:
    print("⚠️  Groq library not installed. Run: pip install groq")
    print("🎯 Mode: TEMPLATE-BASED ONLY")
except Exception as e:
    print(f"⚠️  AI initialization failed: {e}")
    print("🎯 Mode: TEMPLATE-BASED ONLY")

print("=" * 60)


# ============================================================================
# DATABASE MODELS
# ============================================================================

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    projects = db.relationship('Project', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Project(db.Model):
    __tablename__ = 'projects'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    requirement = db.Column(db.Text, nullable=False)
    test_cases = db.Column(db.JSON, nullable=False)
    generation_mode = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# Create tables
with app.app_context():
    db.create_all()
    print("✅ Database initialized")


# ============================================================================
# AUTHENTICATION DECORATORS
# ============================================================================

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function


# ============================================================================
# AI GENERATION FUNCTIONS
# ============================================================================

def generate_with_groq_ai(requirement_text, num_test_cases=5):
    """Generate test cases using Groq AI (Llama 3.3)"""
    if not ai_client:
        return None
    
    try:
        print(f"\n🤖 Using Groq AI to generate {num_test_cases} test cases...")
        
        prompt = f"""You are a QA test case generator. Generate {num_test_cases} detailed software test cases for the following requirement:

Requirement: {requirement_text}

For each test case, provide:
1. A clear title
2. Test steps (numbered list)
3. Expected result
4. Priority (High/Medium/Low)

Format each test case EXACTLY like this:

TEST CASE 1:
Title: [Descriptive title]
Steps:
1. [First step]
2. [Second step]
3. [Third step]
Expected: [Expected result]
Priority: [High/Medium/Low]

TEST CASE 2:
Title: [Descriptive title]
Steps:
1. [First step]
2. [Second step]
Expected: [Expected result]
Priority: [High/Medium/Low]

Generate all {num_test_cases} test cases now."""

        chat_completion = ai_client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert QA engineer who creates detailed, practical test cases."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model=ai_model,
            temperature=0.7,
            max_tokens=2000,
        )
        
        generated_text = chat_completion.choices[0].message.content
        print("✅ AI generation successful!")
        
        test_cases = parse_ai_output(generated_text, requirement_text, num_test_cases)
        
        if test_cases and len(test_cases) > 0:
            print(f"✅ Parsed {len(test_cases)} test cases from AI output")
            return test_cases
        else:
            print("⚠️  AI parsing failed, using templates")
            return None
            
    except Exception as e:
        print(f"❌ AI generation error: {e}")
        return None


def parse_ai_output(ai_text, requirement, num_cases):
    """Parse AI-generated text into structured test cases"""
    try:
        test_cases = []
        
        sections = re.split(r'TEST CASE \d+:', ai_text, flags=re.IGNORECASE)
        
        for i, section in enumerate(sections[1:num_cases+1], 1):
            title_match = re.search(r'Title:\s*(.+?)(?:\n|Steps:)', section, re.IGNORECASE)
            title = title_match.group(1).strip() if title_match else f"Test Case {i}"
            
            steps_match = re.search(r'Steps:\s*(.+?)(?:Expected:|Priority:|TEST CASE|$)', section, re.IGNORECASE | re.DOTALL)
            steps_text = steps_match.group(1).strip() if steps_match else ""
            steps = [s.strip() for s in re.findall(r'\d+\.\s*(.+)', steps_text) if s.strip()]
            
            expected_match = re.search(r'Expected:\s*(.+?)(?:\n|Priority:|TEST CASE|$)', section, re.IGNORECASE)
            expected = expected_match.group(1).strip() if expected_match else "Verify correct behavior"
            
            priority_match = re.search(r'Priority:\s*(High|Medium|Low)', section, re.IGNORECASE)
            priority = priority_match.group(1).capitalize() if priority_match else ["High", "Medium", "Low"][i % 3]
            
            if not steps:
                steps = [
                    "Navigate to the feature",
                    "Perform the test action",
                    "Verify the result"
                ]
            
            test_case = {
                'id': f'TC_{str(i).zfill(3)}',
                'title': title[:150],
                'description': f"Test case for: {requirement[:100]}",
                'preconditions': 'System is accessible and user has necessary permissions',
                'steps': steps[:15],
                'expected_result': expected[:300],
                'priority': priority
            }
            
            test_cases.append(test_case)
        
        return test_cases if test_cases else None
        
    except Exception as e:
        print(f"❌ Parsing error: {e}")
        return None


def extract_keywords(text):
    """Extract key action words and entities from requirement text"""
    text_lower = text.lower()
    
    actions = ['login', 'register', 'signup', 'signin', 'submit', 'create', 'update', 
               'delete', 'edit', 'modify', 'search', 'filter', 'browse', 'upload', 
               'download', 'verify', 'validate', 'authenticate', 'authorize', 'book',
               'order', 'purchase', 'pay', 'checkout', 'add', 'remove', 'cancel',
               'reset', 'change', 'view', 'display', 'show', 'send', 'receive']
    
    entities = ['user', 'customer', 'admin', 'account', 'profile', 'form', 'data', 
                'file', 'document', 'record', 'information', 'details', 'credentials',
                'password', 'email', 'product', 'item', 'cart', 'order', 'payment',
                'address', 'contact', 'message', 'notification', 'settings']
    
    found_action = None
    found_entity = None
    
    for action in actions:
        if action in text_lower:
            found_action = action
            break
    
    for entity in entities:
        if entity in text_lower:
            found_entity = entity
            break
    
    if not found_action:
        found_action = 'perform action'
    if not found_entity:
        found_entity = 'data'
    
    return {
        'action': found_action,
        'entity': found_entity
    }


def generate_test_cases_with_templates(requirement_text, num_test_cases=5):
    """Template-based test case generation (fallback method)"""
    print(f"\n📝 Using TEMPLATES to generate {num_test_cases} test cases...")
    
    test_cases = []
    keywords = extract_keywords(requirement_text)
    action = keywords['action']
    entity = keywords['entity']
    
    templates = [
        {
            'title': f'Verify {action} with valid {entity}',
            'steps': [
                'Navigate to the application/feature',
                f'Enter valid test data in {entity} fields',
                f'Submit the {action} request',
                'Verify successful completion',
                f'Confirm {entity} is properly saved/processed'
            ],
            'expected': f'The {action} operation should complete successfully with valid {entity}',
            'priority': 'High',
            'description': f'Positive test case to verify {action} functionality with valid inputs'
        },
        {
            'title': f'Verify {action} with invalid {entity}',
            'steps': [
                'Navigate to the application/feature',
                f'Enter invalid test data in {entity} fields',
                f'Attempt to submit the {action} request',
                'Verify appropriate error message is displayed',
                f'Confirm {entity} is not saved/processed'
            ],
            'expected': 'System should display clear error message and reject invalid input',
            'priority': 'High',
            'description': f'Negative test case to verify proper error handling for invalid {entity}'
        },
        {
            'title': f'Verify {action} with empty/missing {entity}',
            'steps': [
                'Navigate to the application/feature',
                f'Leave required {entity} fields empty',
                f'Attempt to {action}',
                'Verify validation error messages appear',
                'Confirm mandatory field indicators are shown'
            ],
            'expected': 'System should prevent submission and show field validation errors',
            'priority': 'High',
            'description': f'Validation test for required {entity} fields'
        },
        {
            'title': f'Verify {action} with boundary values for {entity}',
            'steps': [
                'Navigate to the application/feature',
                f'Enter minimum allowed value in {entity} field',
                f'Verify {action} succeeds',
                f'Enter maximum allowed value in {entity} field',
                f'Verify {action} succeeds',
                'Test values just outside valid range',
                'Verify appropriate error handling'
            ],
            'expected': 'System should accept valid boundary values and reject invalid ones',
            'priority': 'Medium',
            'description': f'Boundary value analysis for {entity} inputs'
        },
        {
            'title': f'Verify {action} performance and response time',
            'steps': [
                f'Prepare test {entity} data',
                'Start timer',
                f'Execute {action} operation',
                'Measure response time',
                'Verify operation completes within acceptable timeframe'
            ],
            'expected': f'{action.capitalize()} should complete within performance requirements',
            'priority': 'Medium',
            'description': f'Performance test for {action} operation'
        },
        {
            'title': f'Verify {action} with special characters in {entity}',
            'steps': [
                'Navigate to the application/feature',
                f'Enter {entity} with special characters (e.g., !@#$%)',
                f'Attempt to {action}',
                'Verify system handles special characters correctly',
                'Check for any encoding or display issues'
            ],
            'expected': 'System should properly handle or sanitize special characters',
            'priority': 'Medium',
            'description': f'Test special character handling in {entity} fields'
        },
        {
            'title': f'Verify {action} with concurrent users',
            'steps': [
                f'Have multiple users access the {action} feature simultaneously',
                f'Each user attempts to {action} with different {entity}',
                'Verify no data conflicts or race conditions occur',
                'Confirm each operation completes independently',
                'Check system stability under concurrent load'
            ],
            'expected': 'System should handle concurrent operations without conflicts',
            'priority': 'Medium',
            'description': f'Concurrency test for {action} feature'
        },
        {
            'title': f'Verify {action} UI/UX and accessibility',
            'steps': [
                f'Navigate to the {action} page/section',
                'Verify all UI elements are visible and properly aligned',
                f'Check labels, placeholders, and help text for {entity} fields',
                'Verify button states and accessibility',
                'Test tab navigation order',
                'Test with screen reader if applicable'
            ],
            'expected': 'All UI elements should be properly displayed and accessible',
            'priority': 'Low',
            'description': f'UI/UX and accessibility verification for {action} feature'
        },
        {
            'title': f'Verify {action} error recovery and retry',
            'steps': [
                'Navigate to the application/feature',
                f'Initiate {action} with valid {entity}',
                'Simulate a system error or timeout',
                'Verify error message is clear and actionable',
                'Attempt retry operation',
                'Verify successful completion on retry'
            ],
            'expected': 'System should handle errors gracefully and allow retry',
            'priority': 'High',
            'description': f'Error handling and recovery for {action} operation'
        },
        {
            'title': f'Verify {action} security and authorization',
            'steps': [
                'Log in with unauthorized user',
                f'Attempt to {action} with {entity}',
                'Verify access is denied with appropriate message',
                'Log in with authorized user',
                f'Attempt to {action} with same {entity}',
                'Verify access is granted and operation succeeds'
            ],
            'expected': 'Only authorized users should be able to perform the operation',
            'priority': 'High',
            'description': f'Security and authorization test for {action}'
        }
    ]
    
    for i in range(min(num_test_cases, len(templates))):
        template = templates[i]
        
        test_case = {
            'id': f'TC_{str(i+1).zfill(3)}',
            'title': template['title'],
            'description': template['description'],
            'preconditions': 'User is logged in and has necessary permissions to access the feature',
            'steps': template['steps'],
            'expected_result': template['expected'],
            'priority': template['priority']
        }
        
        test_cases.append(test_case)
    
    print(f"✅ Generated {len(test_cases)} template-based test cases")
    return test_cases


def generate_test_cases(requirement_text, num_test_cases=5):
    """Main function to generate test cases - Tries AI first, falls back to templates"""
    print("\n" + "="*60)
    print(f"GENERATING {num_test_cases} TEST CASES")
    print("="*60)
    print(f"Requirement: {requirement_text[:100]}...")
    
    if ai_available and ai_client:
        ai_result = generate_with_groq_ai(requirement_text, num_test_cases)
        if ai_result:
            return ai_result
        print("⚠️  AI failed, falling back to templates...")
    
    return generate_test_cases_with_templates(requirement_text, num_test_cases)


# ============================================================================
# AUTHENTICATION ROUTES
# ============================================================================

@app.route('/signup', methods=['POST'])
def signup():
    """User registration"""
    try:
        data = request.json
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        name = data.get('name', '').strip()
        
        if not email or not password:
            return jsonify({'error': 'Email and password are required'}), 400
        
        if len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already registered'}), 400
        
        user = User(email=email, name=name)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        session['user_id'] = user.id
        session['user_email'] = user.email
        session['user_name'] = user.name
        session.permanent = True
        
        print(f"✅ New user registered: {email}")
        
        return jsonify({
            'success': True,
            'user': {
                'id': user.id,
                'email': user.email,
                'name': user.name
            }
        })
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Signup error: {e}")
        return jsonify({'error': 'Registration failed'}), 500


@app.route('/login', methods=['POST'])
def login():
    """User login"""
    try:
        data = request.json
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        
        if not email or not password:
            return jsonify({'error': 'Email and password are required'}), 400
        
        user = User.query.filter_by(email=email).first()
        
        if not user or not user.check_password(password):
            return jsonify({'error': 'Invalid email or password'}), 401
        
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        session['user_id'] = user.id
        session['user_email'] = user.email
        session['user_name'] = user.name
        session.permanent = True
        
        print(f"✅ User logged in: {email}")
        
        return jsonify({
            'success': True,
            'user': {
                'id': user.id,
                'email': user.email,
                'name': user.name
            }
        })
    
    except Exception as e:
        print(f"❌ Login error: {e}")
        return jsonify({'error': 'Login failed'}), 500


@app.route('/logout', methods=['POST'])
def logout():
    """User logout"""
    session.clear()
    return jsonify({'success': True})


@app.route('/check-auth', methods=['GET'])
def check_auth():
    """Check if user is authenticated"""
    if 'user_id' in session:
        return jsonify({
            'authenticated': True,
            'user': {
                'id': session['user_id'],
                'email': session['user_email'],
                'name': session.get('user_name', '')
            }
        })
    return jsonify({'authenticated': False})


# ============================================================================
# PROJECT/HISTORY ROUTES
# ============================================================================

@app.route('/save-project', methods=['POST'])
@login_required
def save_project():
    """Save generated test cases as a project"""
    try:
        data = request.json
        requirement = data.get('requirement', '')
        test_cases = data.get('test_cases', [])
        mode = data.get('mode', 'Unknown')
        
        if not requirement or not test_cases:
            return jsonify({'error': 'Invalid data'}), 400
        
        project = Project(
            user_id=session['user_id'],
            requirement=requirement,
            test_cases=test_cases,
            generation_mode=mode
        )
        
        db.session.add(project)
        db.session.commit()
        
        print(f"✅ Project saved: {project.id}")
        
        return jsonify({
            'success': True,
            'project_id': project.id
        })
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Save project error: {e}")
        return jsonify({'error': 'Failed to save project'}), 500


@app.route('/history', methods=['GET'])
@login_required
def get_history():
    """Get user's project history"""
    try:
        projects = Project.query.filter_by(user_id=session['user_id'])\
                               .order_by(Project.created_at.desc())\
                               .all()
        
        history = []
        for p in projects:
            history.append({
                'id': p.id,
                'requirement': p.requirement[:100] + ('...' if len(p.requirement) > 100 else ''),
                'test_case_count': len(p.test_cases),
                'generation_mode': p.generation_mode,
                'created_at': p.created_at.isoformat(),
                'updated_at': p.updated_at.isoformat()
            })
        
        return jsonify({
            'success': True,
            'projects': history
        })
    
    except Exception as e:
        print(f"❌ Get history error: {e}")
        return jsonify({'error': 'Failed to load history'}), 500


@app.route('/project/<int:project_id>', methods=['GET'])
@login_required
def get_project(project_id):
    """Get specific project details"""
    try:
        project = Project.query.filter_by(id=project_id, user_id=session['user_id']).first()
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        return jsonify({
            'success': True,
            'project': {
                'id': project.id,
                'requirement': project.requirement,
                'test_cases': project.test_cases,
                'generation_mode': project.generation_mode,
                'created_at': project.created_at.isoformat(),
                'updated_at': project.updated_at.isoformat()
            }
        })
    
    except Exception as e:
        print(f"❌ Get project error: {e}")
        return jsonify({'error': 'Failed to load project'}), 500


@app.route('/project/<int:project_id>', methods=['DELETE'])
@login_required
def delete_project(project_id):
    """Delete a project"""
    try:
        project = Project.query.filter_by(id=project_id, user_id=session['user_id']).first()
        
        if not project:
            return jsonify({'error': 'Project not found'}), 404
        
        db.session.delete(project)
        db.session.commit()
        
        print(f"✅ Project deleted: {project_id}")
        
        return jsonify({'success': True})
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Delete project error: {e}")
        return jsonify({'error': 'Failed to delete project'}), 500


# ============================================================================
# MAIN ROUTES
# ============================================================================

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    """Generate test cases from requirement"""
    try:
        data = request.json
        requirement = data.get('requirement', '')
        num_cases = int(data.get('num_cases', 5))
        
        if not requirement:
            return jsonify({'error': 'No requirement provided'}), 400
        
        if num_cases < 1 or num_cases > 10:
            return jsonify({'error': 'Number of cases must be between 1 and 10'}), 400
        
        test_cases = generate_test_cases(requirement, num_cases)
        
        return jsonify({
            'success': True,
            'test_cases': test_cases,
            'mode': 'AI-Powered (Groq)' if ai_available else 'Template-Based',
            'count': len(test_cases)
        })
    
    except Exception as e:
        print(f"❌ Error in /generate: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/save', methods=['POST'])
def save_test_cases():
    """Save generated test cases to file"""
    try:
        data = request.json
        test_cases = data.get('test_cases', [])
        requirement = data.get('requirement', '')
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'test_cases/test_cases_{timestamp}.json'
        
        output_data = {
            'requirement': requirement,
            'generated_at': datetime.now().isoformat(),
            'mode': 'AI-Powered (Groq)' if ai_available else 'Template-Based',
            'test_cases': test_cases
        }
        
        with open(filename, 'w') as f:
            json.dump(output_data, f, indent=2)
        
        text_filename = f'test_cases/test_cases_{timestamp}.txt'
        with open(text_filename, 'w') as f:
            f.write(f"QA TEST CASES\n")
            f.write(f"{'='*80}\n\n")
            f.write(f"Requirement: {requirement}\n")
            f.write(f"Generated at: {output_data['generated_at']}\n")
            f.write(f"Mode: {output_data['mode']}\n")
            f.write(f"Total Test Cases: {len(test_cases)}\n")
            f.write(f"{'='*80}\n\n")
            
            for tc in test_cases:
                f.write(f"Test Case ID: {tc['id']}\n")
                f.write(f"Title: {tc['title']}\n")
                f.write(f"Priority: {tc['priority']}\n")
                f.write(f"Description: {tc['description']}\n")
                f.write(f"Preconditions: {tc['preconditions']}\n")
                f.write(f"\nTest Steps:\n")
                for i, step in enumerate(tc['steps'], 1):
                    f.write(f"  {i}. {step}\n")
                f.write(f"\nExpected Result: {tc['expected_result']}\n")
                f.write(f"\n{'-'*80}\n\n")
        
        print(f"\n✅ Test cases saved to:\n  - {filename}\n  - {text_filename}")
        
        return jsonify({
            'success': True,
            'filename': filename,
            'text_filename': text_filename
        })
    
    except Exception as e:
        print(f"❌ Error saving: {e}")
        return jsonify({'error': str(e)}), 500


# ============================================================================
# EXPORT ROUTES (NEW FEATURES)
# ============================================================================

@app.route('/export-excel', methods=['POST'])
def export_excel():
    """Export test cases to Excel format"""
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
        
        data = request.json
        test_cases = data.get('test_cases', [])
        requirement = data.get('requirement', '')
        
        wb = Workbook()
        ws = wb.active
        ws.title = "Test Cases"
        
        # Add title row
        ws.merge_cells('A1:F1')
        title_cell = ws['A1']
        title_cell.value = "QA Test Cases"
        title_cell.font = Font(size=16, bold=True, color="FFFFFF")
        title_cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        title_cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Add requirement row
        ws.merge_cells('A2:F2')
        req_cell = ws['A2']
        req_cell.value = f"Requirement: {requirement}"
        req_cell.font = Font(italic=True)
        req_cell.alignment = Alignment(wrap_text=True)
        
        # Headers (row 4)
        ws.append([])  # Empty row 3
        headers = ['Test ID', 'Title', 'Priority', 'Preconditions', 'Test Steps', 'Expected Result']
        ws.append(headers)
        
        # Style headers
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        for cell in ws[4]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
            cell.border = border
        
        # Add data
        for tc in test_cases:
            steps_text = '\n'.join([f"{i+1}. {step}" for i, step in enumerate(tc['steps'])])
            
            row = [
                tc['id'],
                tc['title'],
                tc['priority'],
                tc['preconditions'],
                steps_text,
                tc['expected_result']
            ]
            ws.append(row)
            
            # Style data rows
            row_num = ws.max_row
            for cell in ws[row_num]:
                cell.alignment = Alignment(wrap_text=True, vertical='top')
                cell.border = border
        
        # Adjust column widths
        ws.column_dimensions['A'].width = 12
        ws.column_dimensions['B'].width = 30
        ws.column_dimensions['C'].width = 12
        ws.column_dimensions['D'].width = 30
        ws.column_dimensions['E'].width = 40
        ws.column_dimensions['F'].width = 30
        
        # Adjust row heights
        ws.row_dimensions[1].height = 30
        ws.row_dimensions[2].height = 40
        for row in range(5, ws.max_row + 1):
            ws.row_dimensions[row].height = 60
        
        # Save to BytesIO
        output = BytesIO()
        wb.save(output)
        output.seek(0)
        
        filename = f'test_cases_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
        
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=filename
        )
    
    except Exception as e:
        print(f"❌ Excel export error: {e}")
        return jsonify({'error': f'Excel export failed: {str(e)}'}), 500


@app.route('/export-jira', methods=['POST'])
def export_jira():
    """Export test cases in JIRA-importable CSV format"""
    try:
        data = request.json
        test_cases = data.get('test_cases', [])
        
        output = StringIO()
        writer = csv.writer(output)
        
        # JIRA CSV headers
        writer.writerow(['Summary', 'Description', 'Priority', 'Test Steps', 'Expected Results'])
        
        for tc in test_cases:
            steps = '\\n'.join([f"{i+1}. {step}" for i, step in enumerate(tc['steps'])])
            
            writer.writerow([
                tc['title'],
                tc['description'],
                tc['priority'],
                steps,
                tc['expected_result']
            ])
        
        output.seek(0)
        filename = f'jira_import_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        
        return Response(
            output.getvalue(),
            mimetype='text/csv',
            headers={'Content-Disposition': f'attachment; filename={filename}'}
        )
    
    except Exception as e:
        print(f"❌ JIRA export error: {e}")
        return jsonify({'error': f'JIRA export failed: {str(e)}'}), 500


@app.route('/refine', methods=['POST'])
def refine_test_case():
    """Refine a specific test case based on user feedback"""
    try:
        data = request.json
        test_case = data.get('test_case', {})
        feedback = data.get('feedback', '')
        
        test_case['description'] += f"\n\nUser Refinement: {feedback}"
        
        return jsonify({
            'success': True,
            'test_case': test_case
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/status', methods=['GET'])
def status():
    """Return system status"""
    return jsonify({
        'ai_available': ai_available,
        'mode': 'AI-Powered (Groq)' if ai_available else 'Template-Based',
        'model': 'Llama 3.3 70B' if ai_available else 'None'
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 STARTING QA TEST CASE GENERATOR")
    print("="*60)
    print(f"📊 Status: {'AI-Powered (Groq) ✅' if ai_available else 'Template-Based 📝'}")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000)