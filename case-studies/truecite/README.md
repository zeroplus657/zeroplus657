# TrueCite · Does the paper support the claim?

I built TrueCite to help writers review AI-generated references. The interface separates two decisions. **Can I identify the paper?** And **can I use it to support this sentence?**

[![TrueCite’s original Chinese interface, showing the starting point for a reference check](../../images/truecite.png)](../../images/truecite.png)

## One citation, two decisions

This worked example uses an invented study and figures to illustrate the review process. It requires no account or API key.

> **Draft claim**<br>
> Extending library hours raised students’ exam scores by 12%.

**1. Identify the source.** Imagine that the title, authors and year match one catalog record. The writer can now locate the paper. The causal claim still needs evidence.

**2. Read the relevant passage.** The study compares students who chose to use the library after hours with those who did not. The first group averaged 84 points and the second averaged 75. The researchers did not track either group before the change.

**3. Check the number and the wording.** The difference is 9 points, or 12% relative to 75. It measures a gap between two groups. It cannot establish how the same students’ scores changed or whether longer hours caused the gap.

> **Revised claim**<br>
> In this study, students who used the library after hours averaged 84 points on the exam, compared with 75 for other students.

## How I built the review flow

I used **React, TypeScript and Vite** to put reference lookup and evidence review in one workspace. The lookup step compares candidate records from Crossref, OpenAlex and DataCite. The reviewer can then compare the draft with a passage from the paper and decide whether to keep, narrow or remove the claim.

If the full text is unavailable, I leave the claim unverified. A catalog match alone can only settle the bibliographic question.

[Back to selected work](../../README.md)
