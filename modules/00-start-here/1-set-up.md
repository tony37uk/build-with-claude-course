# 1. Set up your computer

You need Python 3.10 or later, Git and a code editor. An API key is useful but **not required for the labs**. You need one for the final project.

## Get the course

```bash
git clone https://github.com/tony37uk/build-with-claude-course.git
cd build-with-claude-course
```

## Install what you need

A *virtual environment* keeps the course's packages apart from your other projects.

**Mac or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install anthropic pytest
```

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install anthropic pytest
```

Each time you open a new terminal, run the activate line again.

## Check it

```bash
python modules/00-start-here/setup/check_setup.py
```

It tells you what is ready and what is missing. It does not contact Claude or cost anything.

## Optional: get an API key

A key lets you run the examples in the lessons against the real Claude.

1. Sign in to the [Claude Console](https://platform.claude.com) and create a key.
2. Add credit. **API use is billed separately from a Claude subscription** such as Pro or Max.
3. **Set a low monthly spend limit** in the Console, so that a mistake cannot become expensive.

Then make the key available to your programs. This lasts until you close the terminal:

```bash
export ANTHROPIC_API_KEY="your-key"       # Mac or Linux
$env:ANTHROPIC_API_KEY="your-key"         # Windows PowerShell
```

**Treat a key like a bank card.** Do not put it in your code, in Git or in a chat. If it leaks, delete it in the Console and make a new one.

## Make your first request

```bash
python modules/00-start-here/setup/first_call.py
```

You should see a short greeting, the reason Claude stopped, and the number of tokens used. It costs less than one US cent.

## If something goes wrong

| You see | Try |
|---|---|
| `No module named 'anthropic'` | Activate the virtual environment, then install again |
| `authentication_error` or a message about a missing key | Set the key again in this terminal |
| A message about credit or billing | Add credit in the Console |
| `python` is not found | Use `python3`, or on Windows `py` |
| PowerShell will not run the activate script | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then try again. It affects only this window |

Next: [2. Where do you stand?](2-where-do-you-stand.md)
