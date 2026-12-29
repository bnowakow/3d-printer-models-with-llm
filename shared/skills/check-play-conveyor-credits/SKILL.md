---
name: check-play-conveyor-credits
description: Read the remaining monthly credits for the user's Play Conveyor membership on Thangs with Computer Use.
---

Use Computer Use to check the user's own Thangs account at https://thangs.com/designer/Play%20Conveyor. This is a read-only check. Never claim a balance based on a public designer page or an old observation.

1. Open the designer page in Google Chrome through Computer Use. If Chrome is signed out, follow Thangs' normal sign-in UI. The user permits using their existing 1Password sign-in; use Chrome's normal 1Password autofill flow if available. If unlocking 1Password, entering a one-time code, or a required manual sign-in step cannot be performed, hand the browser over to the user and resume after sign-in. Do not copy passwords, session cookies, tokens, or one-time codes into repository files, logs, screenshots, or the final answer.
2. Do not create a `.env` file for a browser session. If the user later chooses an environment-variable workflow, agree on the exact variables and mechanism before implementing it; never put credentials in the tracked repository. Do not use an undocumented Thangs API or scrape the site's private requests to bypass its UI.
3. From the signed-in account, open the membership/subscriptions or credit-usage interface for **Play Conveyor**. Distinguish designer-specific monthly download credits from site-wide points, store credit, or another designer's allowance. Read the displayed number remaining, total allowance if shown, and the renewal/reset date if shown. If Thangs shows usage instead of remaining credits, calculate the remainder only when both the allowance and used count are visible for the same period.
4. Report the exact visible balance, the period/reset date (if shown), and the page where it appeared. If the interface is ambiguous or hides the balance, say what was visible and do not invent a number. Do not redeem credits, subscribe, purchase, or download anything.

Run with `make play-conveyor-credits` from the repository root in an environment that offers Computer Use. The user may also invoke this skill directly in a Computer Use session.
