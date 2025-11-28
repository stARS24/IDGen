# 🔑 Setup Instructions for OpenAI API

## Step 1: Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (starts with `sk-...`)

## Step 2: Add Key to Your Project

1. Create a `.env` file in the `community_service` folder
2. Add this line (replace with your actual key):
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

## Step 3: Install OpenAI Package

```bash
pip install openai==1.3.0
```

## Step 4: Restart the Application

```bash
# Stop the current server (Ctrl+C)
# Then restart:
python app.py
```

You should see: `✅ Creative LLM engine enabled`

## Step 5: Generate High-Quality Ideas

In the dashboard, click "Generate Ideas" - now you'll get a mix of:
- 70% Template-based (fast, structured)
- 30% GPT-4 Creative (innovative, compelling)

## 💰 Cost Estimate

- **Per idea**: ~$0.01-0.02 (using GPT-4)
- **100 ideas**: ~$1-2
- **1000 ideas/day**: ~$10-20/day

**Tip**: Start with small batches (50-100 ideas) to test quality before scaling up.

## 🎯 Quality Difference

### Without API Key (Current)
- Template-based combinations
- Consistent but formulaic
- Good for volume

### With API Key
- Creative, innovative ideas
- Natural, compelling language
- Specific, actionable solutions
- Much more inspiring and unique

## ⚙️ Advanced: Adjust Generation Mix

In `generators/orchestrator.py`, you can change the ratio:

```python
# Current: 70% template, 30% creative
template_count = int(count * 0.7)
creative_count = count - template_count

# For higher quality: 50% template, 50% creative
template_count = int(count * 0.5)
creative_count = count - template_count
```

## 🚀 Ready to Go!

Once you add your API key, the system will automatically use the creative engine for much better ideas!
