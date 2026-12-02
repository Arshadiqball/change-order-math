---
name: change-order-math
description: "Checks that the new total equals the old total plus the delta. Use when writing a change order or a scope addition."
license: MIT
---

# Change order math

New total equals old total plus delta. The change is written in words.

This is for Freelancers pricing a change to signed work. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Give the old total, the change, and the delta.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "change": "Add a second landing page for the launch.",
  "old_total": 1200,
  "delta": 600,
  "new_total": 1800
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the sentence and the three numbers.

Ask: Ship it, or change it?
