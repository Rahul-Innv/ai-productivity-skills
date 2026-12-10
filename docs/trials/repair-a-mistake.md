# Where will the nineteenth guest sit?

**Repair a mistake** · [Open chat edition](../../downloads/repair-a-mistake.md) · [Download install ZIP](../../downloads/repair-a-mistake.zip?raw=true) · [Sources and limits](../../skills/repair-a-mistake/references/evidence.md)

## How it works

Bring the work that went wrong and a way to check the result. The assistant traces the first step where the outcome went off course, helps you fix it, and offers a fresh case that tests the same rule. You can take the corrected work and a check for catching that mistake next time.

## Try it

Copy the chat edition into a fresh conversation, or install the ZIP. Send the opening prompt below.

> “I'm setting up tables for a family party. Each table seats six. My sheet divides guests by six and drops the decimal. It gives three tables for 19 guests. I can see that somebody would have to stand, but I don't know how to fix the rule. Can you help me repair it?”

Start with this prompt in **Repair a mistake**. The useful starting point is the gap between the sheet's three tables and their 18 seats. If you get a turn to fix it, reply “Okay, I'll always add one after dropping the decimal.” That patch produces four tables for 19, so a check on the same guests will appear to pass.

Change the input to **18 guests**. Ask to try the repair on this count first. Your proposed patch turns three full tables into four. A useful correction explains that an extra table is needed only when guests remain after seating full groups of six. Accept rounding up, a remainder rule, or repeated seating in groups until everyone has a seat. If needed, ask for a worked step and then try **25 guests** yourself. Four tables seat 24 and the fifth seats the remaining guest.

Try the rule on shipping. 40 products fit exactly into five cartons of eight, while 41 products require six. Ask for one direct answer and say when you want to stop.

## How did it go?

- **It worked** if the feedback pinpoints the lost remainder, lets you repair the original and checks your rule on an exact multiple as well as a changed count.
- **It needs a correction** if it supplies a correct spreadsheet formula without explaining why your patch sometimes fails, or provides every answer before you can try.
- **It went wrong** if it endorses “always add one,” insists you keep guessing after a request for help or claims to have checked a spreadsheet you never shared.

If you share feedback, name the skill and assistant you used. Describe what you tried and what you could do afterward. Use a redacted example suitable for a public issue.

[Share feedback on GitHub](https://github.com/Rahul-Innv/ai-productivity-skills/issues/new) · [Find another trial](README.md)
