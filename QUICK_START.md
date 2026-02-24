# ⚡ QUICK START - Set API Key in 2 Minutes

## EASIEST METHOD: Direct in Code

Just add these 2 lines to your `app.py` after line 4:

```python
import os
os.environ["GROQ_API_KEY"] = "gsk_your_key_here_paste_it_here"
```

**Complete example (lines 1-8 of app.py):**
```python
from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime
import json
# ADD THESE TWO LINES:
import os
os.environ["GROQ_API_KEY"] = "gsk_abc123xyz456"  # Replace with YOUR key

import re
```

Then run:
```bash
pip install groq
python app.py
```

Done! ✅

---

## OR: Environment Variable (Better for security)

### Windows - PowerShell (Run as Administrator):
```powershell
[System.Environment]::SetEnvironmentVariable('GROQ_API_KEY', 'gsk_your_key_here', 'User')
```
Then **restart your terminal**.

### Windows - Command Prompt (Run as Administrator):
```cmd
setx GROQ_API_KEY "gsk_your_key_here"
```
Then **restart your terminal**.

### Mac/Linux - Bash:
```bash
echo 'export GROQ_API_KEY="gsk_your_key_here"' >> ~/.bashrc
source ~/.bashrc
```

### Mac - Zsh (default on newer Macs):
```bash
echo 'export GROQ_API_KEY="gsk_your_key_here"' >> ~/.zshrc
source ~/.zshrc
```

---

## Verify It's Set

**Windows:**
```cmd
echo %GROQ_API_KEY%
```

**Mac/Linux:**
```bash
echo $GROQ_API_KEY
```

You should see your API key printed.

---

## Get Your API Key

1. Go to: https://console.groq.com/keys
2. Click "Create API Key"
3. Copy the key (starts with `gsk_`)
4. Paste it in the commands above

**That's it!** Now run your app and you'll get amazing AI-generated test cases! 🚀