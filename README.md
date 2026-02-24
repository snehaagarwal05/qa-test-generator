# 🤖 AI-Powered QA Test Case Generator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![AI](https://img.shields.io/badge/AI-Groq%20%2F%20Llama%203.3-purple)

**Automatically generate comprehensive, professional test cases from user stories and requirements using AI.**

Transform your requirement into detailed test cases in seconds! This tool uses state-of-the-art AI (Groq/Llama 3.3 70B) to generate high-quality QA test cases with proper structure, steps, and expected results.

---

## ✨ Features

- 🚀 **AI-Powered Generation**: Uses Groq's Llama 3.3 70B for intelligent test case creation
- 📝 **Template Fallback**: Works without AI using smart templates
- 🎯 **Comprehensive Coverage**: Generates positive, negative, boundary, and edge case tests
- 💾 **Multiple Export Formats**: Save as JSON, TXT, or copy to clipboard
- ✏️ **Interactive Editing**: Refine and customize generated test cases
- 🎨 **Beautiful UI**: Modern, responsive web interface
- ⚡ **Fast**: Get 5 test cases in 2-3 seconds
- 🆓 **100% Free**: No costs, no subscriptions (using free Groq API)

---

## 📸 Screenshots

### Main Interface
```
┌────────────────────────────────────────────────────────────┐
│  🤖 AI-Powered QA Test Case Generator                      │
│  Automatically generate comprehensive test cases           │
├────────────────────────────────────────────────────────────┤
│  Enter Your Requirement or User Story                      │
│  ┌────────────────────────────────────────────────────┐   │
│  │ As a user, I want to login to the system...       │   │
│  │                                                     │   │
│  └────────────────────────────────────────────────────┘   │
│  Number of Test Cases: [5] [Generate Test Cases]          │
└────────────────────────────────────────────────────────────┘
```

### Generated Test Cases
- Professional formatting with test case IDs
- Clear sections: Description, Preconditions, Steps, Expected Results
- Priority indicators (High/Medium/Low)
- Edit and Copy buttons for each test case

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- A Groq account (free) - [Sign up here](https://console.groq.com/)

### Installation

**1. Clone or Download this repository**
```bash
git clone <your-repo-url>
cd qa-test-case-generator
```

**2. Install Dependencies**
```bash
pip install -r requirements.txt
```

**3. Install Groq (for AI features)**
```bash
pip install groq
```

**4. Get Your Free Groq API Key**
- Go to [https://console.groq.com/keys](https://console.groq.com/keys)
- Sign up (takes 1 minute)
- Create an API key
- Copy it (starts with `gsk_`)

**5. Set Your API Key**

Choose one of these methods:

**Method A: Environment Variable (Recommended)**

*Windows (PowerShell):*
```powershell
[System.Environment]::SetEnvironmentVariable('GROQ_API_KEY', 'gsk_your_key_here', 'User')
```

*Windows (Command Prompt):*
```cmd
setx GROQ_API_KEY "gsk_your_key_here"
```

*Mac/Linux (Bash):*
```bash
echo 'export GROQ_API_KEY="gsk_your_key_here"' >> ~/.bashrc
source ~/.bashrc
```

*Mac (Zsh - default on newer Macs):*
```bash
echo 'export GROQ_API_KEY="gsk_your_key_here"' >> ~/.zshrc
source ~/.zshrc
```

**Method B: Direct in Code (Quick but less secure)**

Edit `app.py` and add after line 4:
```python
import os
os.environ["GROQ_API_KEY"] = "gsk_your_key_here"
```

**6. Run the Application**
```bash
python app.py
```

**7. Open in Browser**
```
http://localhost:5000
```

That's it! 🎉

---

## 📚 Usage Guide

### Generating Test Cases

1. **Enter Your Requirement**
   - Type or paste your user story/requirement in the text area
   - Or click an example button to load sample requirements

2. **Set Number of Test Cases**
   - Choose between 1-10 test cases (default: 5)

3. **Generate**
   - Click "Generate Test Cases"
   - Wait 2-3 seconds for AI to process
   - Review your professional test cases!

### Example Requirements

**Login Feature:**
```
As a user, I want to be able to login to the system using 
my email and password so that I can access my personalized 
dashboard. The system should validate credentials and show 
appropriate error messages for invalid attempts.
```

**E-commerce Search:**
```
As a user, I want to search for products using keywords, 
filters (price range, category, brand), and sorting options 
(price, popularity, rating) so that I can easily find items 
I'm interested in purchasing.
```

### Working with Generated Test Cases

**Edit a Test Case:**
- Click "✏️ Edit" button
- Add feedback or modifications
- Click "Apply Refinement"

**Copy to Clipboard:**
- Click "📋 Copy" button
- Paste into your test management tool

**Save All Test Cases:**
- Click "💾 Save Test Cases"
- Files saved to `test_cases/` folder in JSON and TXT formats

**Export to Text:**
- Click "📄 Export to Text"
- Downloads a formatted text file

---

## 🏗️ Project Structure

```
qa-test-case-generator/
├── app.py                  # Main Flask application (with Groq AI)
├── requirements.txt        # Python dependencies
├── templates/
│   └── index.html         # Main web interface
├── static/
│   ├── style.css          # Styling
│   └── script.js          # Frontend logic
├── test_cases/            # Generated test cases saved here
├── README.md              # This file
├── SETUP_GUIDE.md         # Detailed setup instructions
└── QUICK_START.md         # 2-minute quick start guide
```

---

## 🔧 Configuration

### API Settings

**Groq API (Default - Recommended)**
- Model: `llama-3.3-70b-versatile`
- Free tier: 30 requests/minute, 14,400/day
- Very fast (2-3 seconds)
- Excellent quality

### Template Mode

If AI is unavailable, the app automatically falls back to template-based generation:
- Uses smart keyword extraction
- 10 predefined test case templates
- Covers common scenarios: positive, negative, boundary, security, performance

---

## 📊 What You Get

Each generated test case includes:

- ✅ **Test Case ID**: Unique identifier (TC_001, TC_002, etc.)
- 📝 **Title**: Clear, descriptive title
- 📋 **Description**: Purpose and scope
- 🔐 **Preconditions**: Requirements before testing
- 🔢 **Test Steps**: Numbered, detailed steps
- 🎯 **Expected Result**: What should happen
- ⚡ **Priority**: High/Medium/Low classification

### Example Output

```
Test Case ID: TC_001
Title: Verify login with valid credentials
Priority: High

Description: Test case for user authentication with valid inputs

Preconditions: 
- User account exists in the system
- System is accessible

Test Steps:
1. Navigate to the login page
2. Enter valid email address
3. Enter correct password
4. Click the "Login" button
5. Verify successful authentication
6. Confirm user is redirected to dashboard

Expected Result: 
User should successfully login and be redirected to their 
personalized dashboard with all account information displayed.
```

---

## 🆚 AI vs Template Mode

| Feature | AI Mode (Groq) | Template Mode |
|---------|----------------|---------------|
| Quality | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐ Good |
| Relevance | Highly contextual | Generic patterns |
| Speed | 2-3 seconds | Instant |
| Requirements | API key needed | None |
| Cost | Free (14,400/day) | Free (unlimited) |
| Internet | Required | Not required |
| Understanding | Understands nuance | Keyword-based |

---

## 🔍 Troubleshooting

### "groq module not found"
```bash
pip install groq --upgrade
```

### "GROQ_API_KEY not found"
- Verify you set the environment variable correctly
- Restart your terminal after setting it
- Or use the direct-in-code method

### Still getting template-based responses
Check terminal output:
- ✅ "AI-POWERED (Groq)" = AI working
- ⚠️ "TEMPLATE-BASED" = No API key detected

### Rate limit errors
- Free tier: 30 requests/minute
- Wait 60 seconds and try again

### Port 5000 already in use
```bash
# Kill the process using port 5000
# Or change the port in app.py (last line):
app.run(debug=True, port=5001)  # Use 5001 instead
```

---

## 🎯 Use Cases

Perfect for:

- ✅ **QA Engineers**: Generate test cases quickly
- ✅ **Business Analysts**: Convert requirements to tests
- ✅ **Project Managers**: Review test coverage
- ✅ **Developers**: Create tests before coding
- ✅ **Students**: Learn test case writing
- ✅ **Startups**: Professional testing without hiring
- ✅ **Agencies**: Rapid test documentation

---

## 🔐 API Key Security

**Best Practices:**

1. ✅ **DO** use environment variables
2. ✅ **DO** keep keys private
3. ✅ **DO** use `.gitignore` to exclude keys from version control
4. ❌ **DON'T** commit API keys to GitHub
5. ❌ **DON'T** share keys publicly

**Recommended .gitignore entry:**
```
# Environment variables
.env
*.env

# Personal config files
config_local.py
```

---

## 🌟 Advanced Features

### Multiple AI Provider Support

Want to use a different AI provider? Easy to adapt!

**Supported alternatives:**
- Hugging Face API (free)
- Together AI (free tier)
- Ollama (100% local, no API)
- OpenAI (paid)
- Anthropic Claude (paid)

See `SETUP_GUIDE.md` for provider-specific instructions.

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

**Ideas for contributions:**
- Additional test case templates
- Support for more AI providers
- Export to JIRA/TestRail formats
- Additional languages support
- Test case versioning
- Team collaboration features

---

## 📝 Roadmap

- [ ] Excel/CSV export
- [ ] JIRA integration
- [ ] Test case versioning
- [ ] Multi-language support
- [ ] API endpoint for integration
- [ ] Batch processing from files
- [ ] Custom template builder
- [ ] Team collaboration features

---

## 🐛 Known Issues

- The refinement feature currently only appends feedback (doesn't regenerate)
- Special characters in requirements may need escaping
- Very long requirements (>5000 chars) may be truncated

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

```
MIT License

Copyright (c) 2024 QA Test Case Generator

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgments

- **Groq** for providing free, fast AI API
- **Meta** for the Llama 3.3 model
- **Flask** community for the excellent web framework
- All contributors and users of this tool

---

## 📞 Support

Need help?

- 📖 Read the [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions
- ⚡ Check [QUICK_START.md](QUICK_START.md) for fast setup
- 🐛 [Open an issue](https://github.com/yourusername/qa-test-case-generator/issues) on GitHub
- 💬 Contact: your-email@example.com

---

## 🌟 Star History

If you find this project helpful, please consider giving it a star! ⭐

---

## 📊 Stats

- 🚀 **Generation Time**: 2-3 seconds (AI mode)
- 📝 **Test Case Quality**: Professional-grade
- 💰 **Cost**: $0 (using free Groq API)
- 🔄 **Daily Limit**: 14,400 requests
- ⚡ **Speed**: 30 requests/minute

---

**Made with ❤️ for the QA Community**

---

## 🔥 Quick Command Reference

```bash
# Install everything
pip install -r requirements.txt
pip install groq

# Set API key (Linux/Mac)
export GROQ_API_KEY="gsk_your_key_here"

# Set API key (Windows)
setx GROQ_API_KEY "gsk_your_key_here"

# Run the app
python app.py

# Access the app
# Open browser to: http://localhost:5000
```

---

**Happy Testing! 🧪✨**