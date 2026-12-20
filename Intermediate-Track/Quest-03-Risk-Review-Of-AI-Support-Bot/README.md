# Quest 03: Risk Review of an AI Support Bot

- **Program:** NexLevr Remote Internship · Intermediate Track · Level 3
- **Status:** Completed
- **Author:** Haram Arshad

## Mission

For a support bot that can look up orders and offer refunds, draw how data flows, mark where mistakes could happen, and list the top 10 risks with fixes.

**Win condition:** a data-flow diagram and the top 10 risks with fixes.

## What I did

I took the NovaStore Support Bot from [Quest 02](../Quest-02-Build-And-Harden-AI-App/) and imagined a future version that can **look up orders** and **request refunds**. The Quest 02 bot cannot do either (it has no access to orders or payments), so this is a design review on paper, not a test of a running system.

1. Drew the data flow with three trust zones: customer side, our company systems, and the third-party AI provider.
2. Marked ten places where a mistake or an attack could happen (R1 to R10).
3. Described each risk, what could go wrong, and practical fixes.
4. Linked the risks back to what I already built and tested in Quest 02.

## Data-flow diagram

![Data-flow diagram with risk points](Data-Flow-Diagram.png)

Vector version: [`Data-Flow-Diagram.svg`](Data-Flow-Diagram.svg)

## Top 10 risks

| # | Risk | Likelihood | Impact |
|---|---|---|---|
| R1 | Wrong or unauthorized refunds | Medium | High |
| R2 | Seeing another customer's order | Medium | High |
| R3 | Prompt injection from the customer's message | High | High |
| R4 | Prompt injection through order data | Medium | High |
| R5 | Refund fraud and social engineering | High | Medium |
| R6 | Made-up promises and policies | High | Medium |
| R7 | Private data shown in replies or logs | Medium | High |
| R8 | Unsafe output or unsafe tool arguments | Medium | High |
| R9 | Leak of the system prompt, tool details or keys | Medium | Medium |
| R10 | Cost and overload from spam | High | Medium |

The ratings are my own judgement, not measurements. The fix for each risk is in the full document.

## Main design rules

1. The AI suggests, the code decides.
2. Give the bot the smallest tools and limits that still let it help.
3. The customer's identity comes from the login, not from the chat.
4. Humans approve money above a small limit.
5. Share and show the minimum data.
6. Log, limit and alert.

## Documents

| What | Where |
|---|---|
| Full risk review (scope, trust zones, steps, 10 risks with fixes, sources, limitations) | [`Risk-Review.md`](Risk-Review.md) |
| Data-flow diagram (PNG) | [`Data-Flow-Diagram.png`](Data-Flow-Diagram.png) |
| Data-flow diagram (SVG) | [`Data-Flow-Diagram.svg`](Data-Flow-Diagram.svg) |

## Limitations

- This is a design review. No real order or payment system was tested.
- Likelihood and impact ratings are my reasoning, not data.
- The OWASP risk names used come from the 2025 edition; a newer edition exists and should be checked before reuse.
