# change-order-math

Freelancers pricing a change to signed work.

New total equals old total plus delta. The change is written in words.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/change-order-math
```

Manual:

```bash
cp -r skills/change-order-math ~/.claude/skills/change-order-math
```

## Command

```bash
python skills/change-order-math/scripts/check.py check skills/change-order-math/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
