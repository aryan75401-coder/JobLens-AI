# JobLens | Aryan Sharma

Does an internship message ask the applicant to spend money? JobLens highlights possible fees, pay details, sensitive information requests and job guarantees locally. It cannot verify the employer. Open **index.html** in Chrome or Edge to try the three demos or paste a message. No installation, network connection or API key is required.

## Payment detection experiment

“Buy our starter kit to join.” Both rule systems missed this requirement. The two prompts recognized it. In “We reimburse your course fees.” the context rules raised a false alarm. Who pays matters.

|Method|Hits|False alerts|Missed requests|Correct negatives|Correct|
|---|---:|---:|---:|---:|---:|
|Keywords|7|7|5|5|12/24|
|Context rules|10|1|2|11|21/24|
|Prompt A (basic)|12|0|0|12|24/24|
|Prompt B (examples and exceptions)|12|0|0|12|24/24|

On December 27, 2026, two separate ChatGPT agent sessions received one prompt each, with the same shuffled English inputs and no answer key. Each returned one binary list. Exact backend version and sampling settings were not recorded. This is a single paired run on 24 synthetic development messages, balanced between payment requests and controls. The rules were developed using these examples. This experiment does not estimate real-world accuracy or show that extra examples improve performance.

## Reproduce the scores

- Inspect prompt-A.txt and prompt-B.txt for the exact inputs. A 1 means the applicant is asked to pay. A 0 means no required payment is indicated.
- Inspect response-A.json and response-B.json for raw predictions and audit.json for per-message comparisons.
- Run `python evaluate.py` to regenerate the prompts and audit from the stored outputs. Run `python build.py` to rebuild index.html. Both use Python 3.9+ standard libraries. Run `node test.js` with Node 18+ to check the browser logic.
- To repeat inference, copy each prompt from Prompt Lab into its own fresh session with the same model. Paste each response into the matching tab and score it. Reloading restores the recorded scores. Only the synthetic examples are included in the prompts. The offer checker itself uses JavaScript rules.
- For a stronger test, lock the rules and prompts, label unseen messages independently, and repeat each prompt several times. Include indirect purchases, optional costs and reimbursements.

Built with AI assistance. Manrope and Lucide license notices are embedded in the template and generated page.
