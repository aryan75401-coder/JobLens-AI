# Who actually pays the fee?

The rules caught direct fee requests but missed a required starter kit. They also flagged a reimbursement. The two stored prompt runs tied on this small development set.

## Inspect the result

Run from the repository root with Python 3.9 or later. The check reads [audit.json](audit.json) using the standard library. Run without the -O flag to keep assertions enabled.

```sh
python check_results.py
```

```text
Keyword        12/24 correct
Context rules  21/24 correct
Prompt A       24/24 correct
Prompt B       24/24 correct
```

## Try a change

Try a new message containing both a waived registration fee and a required purchase. Label it before testing either prompt.

## Scope

These are 24 synthetic messages. Recounting saved model responses does not test a fresh model or verify an employer.

[Portfolio](https://aryan75401-coder.github.io/#JobLens-AI) · [Project setup](README.md)
