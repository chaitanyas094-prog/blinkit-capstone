# Baseline Run (no specification, no grounding pack)

> **YOU MUST COMPLETE THIS FILE.** Open a fresh chat in a free assistant (ChatGPT, Gemini or Claude), paste the message below, then paste the reply verbatim under "Reply". Delete this note.

## Message sent
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Reply (verbatim)
Blinkit dropped the "10-minute delivery" claim in January 2026, after the Labour Ministry raised worker-safety concerns. The app still shows estimated times as low as eight minutes in select locations. So the promise is now an ETA, and the breakdown shows up as missed ETAs. theceoregister

I found no reliable public data splitting failures by Mumbai and Bengaluru. One GitHub project shows Bengaluru at about 79% compliance and Mumbai at about 74%, but it describes its data as generated, so I'd treat it as a synthetic portfolio exercise and ignore it. What follows is from reporting, and the fixes are my inference.

Where it breaks

The drive eats the budget. Eternal's Goyal said the average Blinkit order travels 2.03 km, with nearly eight minutes of driving. That leaves about two minutes for picking, packing and handoff. Any delay inside the store breaks the promise. inc42
Store-floor chaos in dense Bengaluru areas. A reporter who rode as a partner in Indiranagar found store-to-customer distances of 1–4 km. That is beyond the roughly 2 km catchment the model assumes. Riders also sit in packed traffic in areas like HSR Layout. theprint theprint
Order clubbing. Zepto, Blinkit and Instamart have reportedly started clubbing orders, which stretches delivery times. business-standard
Rider supply shocks. Unions have struck over time-bound delivery models and arbitrary ID blocking. Strikes remove capacity exactly when demand peaks. deccanherald
Wider range. Blinkit added laptops, printers and phones to fast delivery in Mumbai and Bengaluru. Bulkier, rarer items likely mean slower picks and more stock-outs. This is plausible but not documented. businessworld

Mumbai-specific causes (monsoon, building access, long vertical drop-offs) are likely but undocumented in what I found.

Three fixes to make first

Cap the delivery radius dynamically and add stores in the worst clusters. Shrink serviceable distance in real time when traffic or rain spikes, and open stores where orders routinely run 3–4 km. This addresses the eight-minute drive problem directly.
Speed up the store floor. With about two minutes of slack, focus on pick-path layout, peak-hour picker staffing, and a handoff zone so riders never wait. Track store-side time per order by store, and fix the bottom decile first.
Set clubbing and ETAs honestly, and stabilise rider supply. Limit clubbing at peak and show realistic, conditions-based ETAs instead of a fixed target. Pay on effort rather than punishing lateness. This protects rider safety and cuts churn and strike risk.
