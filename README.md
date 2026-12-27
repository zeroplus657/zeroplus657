# Research data & AI evaluation

I build **Python and SQL pipelines** for research teams. I trace records back to their sources, check for overlap between training and test sets, and build tools for reviewing AI-generated citations.

## What a duplicate check missed

I made **600 unique rows** from 200 synthetic sources, each with a record, a summary and a table. When I split the rows at random, **93 sources** appeared in more than one set. Grouping by source brought that count to **zero** while keeping 480 training, 60 validation and 60 test rows.

[![Each grid shows the same 200 sources. With a random row split, 93 sources appear in multiple sets. With a split by source, none do.](images/split-audit.svg)](examples/split-audit/)

**[Run the audit](examples/split-audit/)** · [Python](examples/split-audit/audit.py) · [SQL](examples/split-audit/audit.sql) · [Tests](examples/split-audit/test_audit.py)

## TrueCite · Checking a citation against a claim

I built a React and TypeScript workbench for reviewing references. A paper can exist, match the citation exactly and still leave the writer’s claim unsupported.

**[Walk through a citation review](case-studies/truecite/)** · [View the original interface](images/truecite.png)

## Interactive projects in Chinese

| Web design · 审美与网页设计 | Rhythm game · 击鼓传花 |
| --- | --- |
| [![Two examples of how a website’s audience shapes its layout](images/aesthetics.png)](https://zeroplus657.github.io/ai-aesthetics-2026/) | [![A 3v3 rhythm game in which teams pass a flower to the beat](images/jigu.png)](https://zeroplus657.github.io/jigu-chuanhua-demo/) |
| [Explore the designs](https://zeroplus657.github.io/ai-aesthetics-2026/) · [Code](https://github.com/zeroplus657/ai-aesthetics-2026) | [Play the game](https://zeroplus657.github.io/jigu-chuanhua-demo/) · [Code](https://github.com/zeroplus657/jigu-chuanhua-demo) |

研究结论要能回到材料，界面要适合实际使用的人，原型要让人真的试得到。
