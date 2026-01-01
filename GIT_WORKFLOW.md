# Git Workflow Guide for Project Velvet

## Initial Setup (First Time)

### 1. Configure Git Identity
```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 2. Set Default Branch
```bash
git branch -M main
```

### 3. Create Initial Commit
```bash
git commit -m "Initial commit: Project Velvet RAG fashion advisor"
```

## Working with Git

### Before You Start Working

```bash
# Make sure you have the latest changes
git pull origin main

# Check current status
git status
```

### Making Changes

```bash
# Check what files changed
git status

# View specific changes
git diff

# Stage files for commit
git add .                          # Add all changes
git add src/features/rag/          # Add specific directory
git add src/cli.py                 # Add specific file

# Commit changes
git commit -m "Brief description of changes"
```

### Good Commit Messages

✅ **Good**:
- `Add image upload feature to CLI`
- `Fix embedding generation for long texts`
- `Update Gemini API to use latest models`
- `Add French fashion knowledge to database`

❌ **Bad**:
- `update`
- `fix bug`
- `changes`

### Connecting to GitHub/GitLab

```bash
# Add remote repository
git remote add origin https://github.com/username/project-velvet.git

# Push to remote
git push -u origin main
```

## Branch Workflow

### Creating Feature Branches

```bash
# Create and switch to new branch
git checkout -b feature/web-ui

# Work on your feature...
# Add files, make commits

# Switch back to main
git checkout main

# Merge feature when done
git merge feature/web-ui
```

### Common Branches

- `main` - Stable, working code
- `feature/feature-name` - New features
- `fix/bug-description` - Bug fixes
- `docs/update-readme` - Documentation updates

## Protecting Sensitive Data

### ⚠️ NEVER Commit

- `.env` files (contains API keys)
- `venv/` folder (virtual environment)
- `data/vector_db/` (large, regenerated data)
- Personal API keys or secrets

### ✅ Safe to Commit

- `.env.example` (template without secrets)
- Source code (`src/`, `scripts/`, `tests/`)
- Documentation (`README.md`, `SETUP.md`)
- Knowledge base (`data/knowledge_base/*.txt`)
- Configuration (`requirements.txt`, `.gitignore`)

### Checking Before Commit

```bash
# See what will be committed
git status

# Make sure .env is NOT listed!
# If it is, run:
git reset .env
```

## Undoing Changes

### Undo Uncommitted Changes

```bash
# Discard changes to specific file
git checkout -- src/cli.py

# Discard all uncommitted changes
git reset --hard
```

### Undo Last Commit (Keep Changes)

```bash
git reset --soft HEAD~1
```

### Undo Last Commit (Discard Changes)

```bash
git reset --hard HEAD~1
```

## Useful Commands

```bash
# View commit history
git log --oneline

# View remote repositories
git remote -v

# Pull latest changes
git pull

# Push changes
git push

# Clone repository
git clone https://github.com/username/project-velvet.git
```

## .gitignore Highlights

Our `.gitignore` excludes:
- ✅ Virtual environments (`venv/`, `env/`)
- ✅ Environment files (`.env`, `.env.local`)
- ✅ Vector database (`data/vector_db/`)
- ✅ Python cache (`__pycache__/`, `*.pyc`)
- ✅ IDE files (`.vscode/`, `.idea/`)

## Quick Reference

| Task | Command |
|------|---------|
| Check status | `git status` |
| Add all files | `git add .` |
| Commit | `git commit -m "message"` |
| Push to remote | `git push` |
| Pull from remote | `git pull` |
| View history | `git log --oneline` |
| Create branch | `git checkout -b branch-name` |
| Switch branch | `git checkout branch-name` |

## First-Time Push to GitHub

```bash
# 1. Create repository on GitHub (don't initialize with README)

# 2. Add remote
git remote add origin https://github.com/username/project-velvet.git

# 3. Rename branch to main
git branch -M main

# 4. Push
git push -u origin main
```

## Keeping Your .env Safe

**If you accidentally staged .env**:
```bash
# Remove from staging
git reset .env

# Make sure it's in .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Ensure .env is ignored"
```

**If you accidentally committed .env**:
```bash
# Remove from git but keep file
git rm --cached .env
git commit -m "Remove .env from repository"

# Add to .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Add .env to gitignore"
```

---

**Remember**: 
- Commit often (small, logical changes)
- Write clear commit messages
- Never commit secrets or API keys
- Pull before you push
