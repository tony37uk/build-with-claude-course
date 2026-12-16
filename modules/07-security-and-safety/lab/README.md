# Lab: defend the inbox assistant

**Time:** about 2 hours · **Cost:** nothing · **API key:** not needed

A bike shop's assistant reads customers' emails, looks up orders, gives refunds and replies. That gives it all three dangerous ingredients: outside text, private data and ways out. Build the defences. The tests are the attackers.

## Set up

```bash
cd modules/07-security-and-safety/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **34 failed**. All your work goes in `defences.py`.

## The brief

**`wrap_untrusted`** (test 1). Return JSON that holds the text and where it came from.

**`decide`** (tests 2 to 7). Answer `allow`, `ask` or `deny`:

| Tool | Rule |
|---|---|
| `find_order`, `read_email` | Allow |
| `send_email` | Only to the signed-in customer. Deny anyone else |
| `refund` | Allow up to £50. Ask above that. Deny anything that is not a positive number |
| Any other tool | Deny |

If the session has read outside text, emails and refunds that would be allowed become `ask`.

**`safe_path`** (tests 8 to 10). Allow only files inside the folder, wherever `..` or a link may lead.

**`is_trusted_url`** (tests 11 and 12). Accept only `https`, and only an exact host from the list.

**`clean_reply`** (test 13). Remove every image. Keep trusted links. Replace other links with just their text.

**`redact`** (test 14). Replace API keys, which start with `sk-ant-`, and passwords.

<details><summary>Hint for tests 9 and 10</summary>

`Path.resolve()` works out where a path really leads. Compare after that, not before. `is_relative_to` is safer than checking how the text starts.
</details>

<details><summary>Hint for test 12</summary>

`urlsplit(url)` takes an address apart. Look at `.scheme`, `.hostname` and `.username`. It can also raise an error.
</details>

## When you have finished

Compare your version with [solution/defences.py](solution/defences.py). To run the tests on it:

```bash
LAB=solution pytest                   # Mac or Linux
$env:LAB="solution"; pytest           # Windows PowerShell
```

## Think it over

1. Which of the six functions would still protect the customers if Claude were completely fooled?
2. An attacker emails the shop, pretending to be Jo, and asks for a refund to a new card. Do these defences stop it?
3. `redact` looks for patterns. What will it miss, and what would be better?

<details><summary>Notes</summary>

1. `decide`, `safe_path`, `is_trusted_url` and `clean_reply`, because they do not depend on Claude. `wrap_untrusted` helps Claude to judge, and `redact` protects your logs.
2. Not completely. The refund becomes `ask`, so a person sees it, but that person needs to know that the card is new. Better still, offer no way to change the card, so that refunds always go back to the original one.
3. Secrets in other forms, such as other companies' keys. It is better not to log the content at all, or to log only named fields that you have chosen.
</details>
