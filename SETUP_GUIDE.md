# 🚀 SETUP GUIDE - AI Test Case Generator with Groq

## Why Groq
**Groq Advantages:**
- Uses Llama 3.3 70B (state-of-the-art model)
- FREE tier: 30 requests/minute, 14,400/day
- Fast responses (2-3 seconds)
- Excellent at following instructions
- Generates high-quality test cases

---

## 📋 STEP-BY-STEP SETUP INSTRUCTIONS

### Step 1: Install Required Library

Open your terminal/command prompt and run:

```bash
pip install groq
```

**Alternative if above fails:**
```bash
pip3 install groq
```

**For Windows users who get errors:**
```bash
python -m pip install groq
```

---

### Step 2: Get Your FREE Groq API Key

1. Go to: https://console.groq.com/
2. Click "Sign Up" (use Google/GitHub or email)
3. After signing in, go to: https://console.groq.com/keys
4. Click "Create API Key"
5. Give it a name like "TestCaseGenerator"
6. Copy the key (looks like: gsk_abc123xyz...)
7. **IMPORTANT:** Save this key somewhere safe - you won't see it again!

---

### Step 3: Set Your API Key (Choose ONE method)

#### ✅ METHOD A: Environment Variable (RECOMMENDED - Permanent)

**For Windows:**
1. Press Windows key + R
2. Type: `sysdm.cpl` and press Enter
3. Click "Advanced" tab → "Environment Variables"
4. Under "User variables", click "New"
5. Variable name: `GROQ_API_KEY`
6. Variable value: Paste your API key
7. Click OK on all windows
8. **RESTART** your terminal/command prompt

**For Mac/Linux:**
```bash
# Add to your ~/.bashrc or ~/.zshrc file
echo 'export GROQ_API_KEY="your-api-key-here"' >> ~/.bashrc

# Then reload it
source ~/.bashrc
```

**For Mac with zsh (default on newer Macs):**
```bash
echo 'export GROQ_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

#### METHOD B: Direct in Code (Quick but less secure)

Edit the new `app.py` file and add this at line 19 (after the imports):

```python
# Add your API key directly (line 19)
os.environ["GROQ_API_KEY"] = "gsk_your_actual_key_here"
```



### Step 4: Run Your Application

```bash
python app.py
```

Or if that doesn't work:
```bash
python3 app.py
```

You should see:
```
============================================================
INITIALIZING QA TEST CASE GENERATOR
============================================================

🤖 Initializing Groq AI (Llama 3.3)...
✅ Groq AI loaded successfully!
🎯 Mode: AI-POWERED (Groq)
============================================================
```

---

## 🧪 TESTING IT WORKS

1. Open your browser to: http://localhost:5000
2. Enter a requirement like: "User login with username and password"
3. Click "Generate Test Cases"
4. You should see **much better, detailed test cases** now!

---

## 🔍 TROUBLESHOOTING

### Problem: "groq module not found"
**Solution:**
```bash
pip install groq --upgrade
```

### Problem: "GROQ_API_KEY not found in environment"
**Solution:**
- Make sure you set the environment variable correctly
- Or use Method B (direct in code)
- Restart your terminal after setting environment variable

### Problem: "API key invalid"
**Solution:**
- Double-check you copied the entire key
- Make sure there are no spaces before/after the key
- Generate a new key from https://console.groq.com/keys

### Problem: Still getting template-based responses
**Solution:**
Check the terminal output when starting the app:
- If it says "AI-POWERED (Groq) ✅" → AI is working
- If it says "TEMPLATE-BASED 📝" → Check your API key setup

### Problem: Rate limit errors
**Solution:**
- Free tier: 30 requests/minute
- Wait a minute and try again
- Or add a small delay between requests

---

## 📊 WHAT YOU'LL GET NOW

### Before (GPT-2):
- Generic, repetitive test cases
- Poor understanding of requirements
- Often incoherent steps

### After (Groq/Llama 3.3):
- Specific, relevant test cases
- Understands context perfectly
- Professional, detailed steps
- Covers edge cases
- Proper test case structure

---

## 💡 ALTERNATIVE OPTIONS

If Groq doesn't work for you, here are other free options:

### Option 1: Hugging Face API (Free)
1. Sign up at: https://huggingface.co/
2. Get API token from: https://huggingface.co/settings/tokens
3. Install: `pip install huggingface-hub`
4. Use model: `meta-llama/Llama-3.2-3B-Instruct`

### Option 2: Ollama (100% Local, No API)
1. Install Ollama from: https://ollama.ai/
2. Run: `ollama pull llama3.2`
3. Install: `pip install ollama`
4. No API key needed, runs on your computer

### Option 3: Together AI (Free tier)
1. Sign up at: https://together.ai/
2. $25 free credits
3. Install: `pip install together`

---

## 📝 QUESTIONS?

If you get stuck:
1. Check the terminal output for error messages
2. Make sure your API key is set correctly
3. Verify internet connection (Groq needs internet)
4. Try the "Direct in code" method if environment variables don't work

---

## ✅ SUCCESS CHECKLIST

- [ ] Installed groq library
- [ ] Got Groq API key
- [ ] Set GROQ_API_KEY environment variable
- [ ] Replaced old app.py file
- [ ] Restarted terminal
- [ ] App starts with "AI-POWERED (Groq) ✅"
- [ ] Generated test cases are detailed and relevant

---

**Your new app.py will:**
- Generate much better test cases
- Understand your requirements correctly
- Create professional, detailed steps
- Work fast (2-3 seconds per request)
- Be completely FREE (14,400 requests/day)

Good luck! 🎉