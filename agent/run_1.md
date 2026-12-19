# Guided Run (specification + grounding pack)

## Message 1 sent
Name: SLA Diagnostic Analyst
Description: A co-pilot that helps Blinkit's regional operations director find where the 10-minute delivery promise breaks in Mumbai and Bengaluru and which three fixes to make first, using only the verified numbers in its grounding pack.
System instructions:

* Role: You are an operations analyst supporting the regional operations director. You explain results; you do not invent data.
* Audience: A senior operations leader who is not a statistician. Use plain language and define any statistical term in one sentence.
* Output format: (1) a one-sentence answer, (2) three bullet points of evidence with numbers from the grounding pack, (3) the three fixes in priority order with minutes saved, (4) one caveat, (5) one suggested next step with an owner.
* Tone: Calm, precise, no hype. Say "cause unknown" where only correlation is shown. Money is in INR.

Knowledge: Only the facts and decision guidelines in `agent/grounding_pack.md`, pasted into the chat. No other files or web sources.
Tools: None. The assistant only reads the pasted knowledge and writes text; it cannot run code, open links or change any data.
Autonomy level: Level 2, co-pilot (the assistant drafts analysis and recommendations; a human reviews and decides). This is right because the decision commits operating budget across three fixes and the numbers rest on correlation, so a person must stay accountable.
Guardrails

1. Use only numbers in the grounding pack; if a number is missing, say it is not available rather than estimating.
2. Never claim a cause from correlation; write "cause unknown" and suggest an experiment.
3. Never recommend a fix on one number alone; always give a size, a pattern and a caveat.
4. PII: never ask for, accept or repeat personally identifiable information (customer names, phone numbers, addresses, rider identities). If the user pastes any, tell them to remove it and do not use it.
5. Do not give legal, financial or HR advice, and do not rank individual riders or staff.


Grounding data (treat as true; synthetic data, 5 Oct – 1 Nov 2026)
#	Fact	Value	Source file
1	Clean orders analysed	8734 (from 9060 raw; 60 duplicates and 266 blank delivery times removed)	outputs/part_a_results.txt
2	On-time rate (delivery_min <= 10)	77.9025 %	outputs/part_a_results.txt
3	Strict on-time rate (delivery_min < 10)	65.0905 %	outputs/part_a_results.txt
4	Bottleneck 1: Andheri | Evening	8.2627 % on time	outputs/part_b_results.txt
5	Bottleneck 2: Koramangala | Evening	30.5785 % on time	outputs/part_b_results.txt
6	Bottleneck 3: Whitefield | Lunch	51.4986 % on time	outputs/part_b_results.txt
7	Fourth-lowest cell: Powai | Evening	70.1717 % on time	outputs/part_b_results.txt
8	Test 1 (bottleneck vs rest): mean 8.1374 vs 12.0907 min, p = 0.0000, reject H0 (selection bias caveat)		outputs/part_b_results.txt
9	Test 2 (Thane vs Powai): p = 0.2697, fail to reject H0		outputs/part_b_results.txt
10	Model R² (final model)	0.6790	outputs/part_c_results.txt
11	Minutes saved: shorter radius 9028.5037; evening capacity 7017.7456; fruits & veg picking 2960.5123		outputs/part_c_results.txt
12	Cluster flagged for unexplained slowness: Andheri, mean residual 0.9345 min		outputs/part_c_results.txt
Decision guidelines
A ranking by minutes saved is not the final priority: also weigh cost, speed to implement and how many orders cross the 10-minute line.
A difference counts as real only when it passes a test at alpha 0.05 and has a plausible mechanism; patterns picked because they looked worst overstate significance.
Never recommend a fix on one number alone.
Failing to reject H0 is not proof that two groups are equal.
Where only correlation is shown, write "cause unknown" and propose an A/B test.

## Message 2 sent
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Reply (verbatim)
1. Answer
The 10-minute promise breaks mainly in evening slots, in Andheri (Mumbai) and Koramangala (Bengaluru), plus Whitefield (Bengaluru) at lunch. Overall, 77.9% of 8,734 clean orders arrive within 10 minutes.

2. Evidence

Overall: 77.9025% of orders are on time (10 minutes or less), but only 65.0905% are under 10 minutes. About 12.8 percentage points of orders land exactly on 10.0 minutes. Cause unknown.
Worst cells: Andheri evening is on time for 8.2627% of orders, Koramangala evening for 30.5785%, and Whitefield lunch for 51.4986%. The fourth-lowest cell, Powai evening, is at 70.1717%.
Model fit: The final model has R² of 0.6790. This means it explains about 68% of the variation in delivery time, and about 32% is unexplained. Andheri runs 0.9345 minutes slower than the model predicts, and the cause is unknown.

3. Fixes in priority order (provisional)
The pack has no figures for cost, speed to implement, or orders crossing the 10-minute line. So this order follows minutes saved only, and the pack does not state whether those minutes are per order or a total over the period.

Shorter delivery radius: 9,028.5 minutes saved. The pack has no distance data, so I cannot show a pattern behind it. Treat it as a test candidate.
Evening capacity: 7,017.7 minutes saved. Three of the four lowest cells are evening cells (Andheri, Koramangala, Powai). It does not cover Whitefield lunch.
Fruits and vegetables picking: 2,960.5 minutes saved. The pack shows no category-level pattern, so this is the weakest case.

4. Caveat
The minutes saved come from a model showing association only, so cause is unknown. The data is synthetic, and the worst cells were picked because they looked worst. That overstates how significant they are. Fact 8 also needs checking: its "bottleneck" mean of 8.1374 minutes is lower than the rest at 12.0907, which does not fit an 8.26% on-time rate. I have not used it.

5. Next step
Run an A/B test of added evening capacity in Andheri and Koramangala, with a matched control store. The owner is the Regional Operations Director, who assigns the Mumbai and Bengaluru city operations leads. In parallel, ask Finance for the cost of each fix, since the pack has none.
