# Building a searchable policy database

I use Python and SQL to turn public documents into records that researchers can filter, compare and trace back to the text. My policy research work spans **119+ documents** across levels of government and **2,737 structured records**.

## When two pages describe one policy

A provincial agency issues a policy. A city publishes a copy a week later. A researcher counting policies should find one. A researcher studying local distribution needs to see both pages.

This example illustrates how I approach database design. It uses no records from a research partner.

| What I keep | What it lets a researcher do |
| --- | --- |
| **Document** · issuing body, document number, title and issue date | Count policies by the authority that issued them. |
| **Source** · publisher, page address and posting date | Follow each publication back to the page where it appeared. |
| **Passage** · document reference, section and text | Check the exact wording behind a coded observation. |

## From collection to review

I keep the original text alongside normalized fields so that cleaning a date or standardizing an agency name is reversible. A matching title gives me a candidate pair to review. I compare the issuing body, document number and text before merging. A revised provision needs its own version even when the title stays the same.

When I check the result, I count documents and source pages separately. I also look for passages without a parent document and records without a source. That last check matters when someone needs to defend a number in a report.

[Back to the portfolio](../../README.md) · [How I review citation evidence in TrueCite](../truecite/)
