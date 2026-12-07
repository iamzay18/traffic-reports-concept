# Dashcam reporting: evidence summary

Date: 6 December 2026. Desk research only. No interviews yet.

This is the working research. The focus later narrowed to what happens after you report. The [deck](../deck.pdf) and [wireframe](../wireframe/) show the final scope.

## The question

People who watch dashcam clips believe the Traffic Police (TP) take no action on reported offences, even obvious ones. Why do they believe this, and what could change it?

## 1. How reporting works today

Source: the police e-service page "Submit Feedback on Road Users Committing Traffic Violations".

- **What you need:** Singpass, an email address, the date, time and location, the vehicle plate(s), and evidence "if available" (up to two files, 200MB each). Estimated time: 15 minutes.
- **Who can report:** "You must have personally witnessed the traffic violation" and "You must be willing to testify in court regarding the traffic violation that you are reporting."
- **When TP act:** "TP will investigate and take action against violators when the offence was clearly recorded and posed a danger to other road users."
- **What you hear back:** "As our investigations are confidential and we are dealing with a large number of reports, TP will not be providing any update on our findings, unless you are required to testify in Court."
- **Speeding:** TP cannot act on speeding from another vehicle's dashcam alone, because the speed cannot be verified (MHA written reply).

### The journey, screen by screen

Walked through on 6 December 2026, stopping before submission. Screenshots are not published, because they show personal details.

**Hop 1. SPF information page.** Lists the conditions above. Says the e-service takes "15 min". The button "Submit via FormSG" leads to hop 2.

**Hop 2. A FormSG router, "Feedback on Road Users".** Built on FormSG, OGP's own product. Says "2 mins estimated time to complete". It is a decision tree, not a report:
1. "Are you reporting illegal parking?" Yes or No.
2. "Are you reporting offences in carparks other than illegal parking?" Yes or No.
3. "Please select a topic you would like to report on", with numbered internal codes, for example "3.8 Traffic Violations and Other Reports".
4. "Other topics for selection are", for example "4.4 Traffic violations (e.g. running red light, careless driving, crossing double white lines)".
5. "Are you able to provide corroborative evidence (photographs/video clips) of the violation or independent eyewitness, AND willing to testify in court if required?"

If the answer is Yes, the form shows a link ("4.4 Log in with Singpass to report @ go.gov.sg/singpass-login-feedback-road-users"), the button turns into "Submission disabled" and a note says "No form submission is required". The router sends people to the right agency, then hands them off.

**Hop 3. The SPF e-service itself.** A separate system with its own look. It is not FormSG. It has four tabs and warns: "Do not use the Back or Forward button on your browser as this may end your transaction."
1. **About You:** NRIC/FIN, name, email and phone, filled in from Myinfo. "A copy of your report will be sent to this email address."
2. **Witness/Evidence:** "I confirmed that I have corroborative evidence and/or an independent eyewitness." This repeats the router's question. There is a table to add witnesses (ID, name, contact, email, confirm email). For video: "If your video file is too large to be uploaded, you may provide a link to the video. Video Link (URL)."
3. **Violation:** Violation type (a dropdown), date, a typed 12-hour time ("hh:mm aa"), location as **free text**, a table to add vehicles (number, make, colour) and a description of up to 4,000 characters.
4. **Confirmation.**

### The sibling service: "Lodge Traffic Accident Report"

Screenshots taken 6 December 2026 (not published, because they show personal details). This is a different service from the violation report, but it shows how SPF already handles traffic reports.

- **Singpass login and Myinfo prefill.** Name, ID, contact details and address are filled in automatically.
- **Role picker includes "Witness"**, next to driver, rider, passenger, pedestrian, cyclist, pillion and vehicle owner.
- **Screening questions first:** fatal, hit and run, drink driving, attended by police, public property damage, injury, pedestrian, cyclist.
- **Honest expectation setting.** If every answer is No, a banner says: "Police will not investigate into such cases and you are advised to report the matter to your insurance company instead. Click on the Proceed button to lodge the report anyway." This is the pattern our "who was put at risk" question needs: tell people up front, but still let them file.
- **Five steps:** Accident details, Vehicles involved, Persons involved, Attachments, Confirmation. It has "Save as draft" and "4 steps left".
- **Map picker** for the place, plus dropdowns for road surface, weather, traffic flow, control and volume.
- **Attachment limit is small.** The description field asks: "Please indicate if you have videos/pictures exceeding 2MB." A dashcam clip is almost always over 2MB.

## 2. What the journey shows

1. **Three hops and two systems.** An info page, then a FormSG router, then Singpass, then a separate four-tab e-service. The time estimates disagree: 15 minutes on the info page, 2 minutes on the router.
2. **The router exposes internal codes** ("3.8", "4.4") and ends with a disabled submit button. The FormSG part works as a signpost, not a form.
3. **The same question is asked twice.** The router and page 2 both ask about evidence, witnesses and testifying.
4. **Large clips are pushed to a public link.** If the file is too big, the form asks for a video URL, so people upload the clip somewhere first, often publicly. Reporting nudges people towards posting, which is the behaviour we want to reduce, and it puts other people's plates and faces online.
5. **Time and place are typed by hand.** A dashcam file already holds the time and often GPS. The accident report form has a map picker, but this one only has a free-text box.
6. **Danger is never asked.** TP act when an offence "posed a danger to other road users", but the form has no question about who was put at risk. That information only gets in if the reporter happens to mention it in the description.
7. **A copy of the report is emailed.** That is the only thing the reporter hears back, and it is the obvious place to add a way to track the report.

## 3. What this means

1. **"Obvious" is not the bar. "Posed a danger" is.** A clear wrong-lane turn on an empty road may be an offence but not a danger, so no action can be the correct outcome. The reporter cannot tell this apart from being ignored.
2. **Silence is the policy.** Action taken and no action look exactly the same to the reporter. The police give two reasons: confidentiality and volume.
3. **Only the filmer can report.** Viewers of a clip on Facebook or YouTube cannot report it, because they did not see it themselves. Much of the "no action" anger online comes from people who could not have reported.
4. **The court condition puts people off.** Being willing to testify is required up front, before anyone knows if the case will go to court.

## 4. What people say

Small sample from HardwareZone (a 2025 thread and a 2014 thread). Reddit, Facebook and YouTube are not covered yet (see `post-log.md`).

- **No feedback:** "Despite Police won't share the outcome after u submitted the video." (2025)
- **Doubt:** "if TP is lazy and after uploading, they do nothing for obvious cases then don't bother." (2025)
- **Filmed but did not report:** "Sometimes I see errant drivers and I have video evidence. Not sure if I should take the trouble to report them." (2025)
- **Post instead of report:** "many post online." (2025)
- **Court burden:** "are u willing to testify in court... if any of it is no, most probably they wont entertain u." (2014)
- **Second-hand proof that it works:** "My friend was fined for beating red light before and that was from someone who send the video to the TP." (2025)

Pattern: in 23 posts, only one person says they actually reported, and they don't say what happened. Most posts are from viewers guessing.

## 5. Action does happen, but only big cases are visible

- Bartley Road East, February 2026: a driver going against traffic was caught on another car's dashcam and charged with dangerous driving.
- Kitchener Road, July 2026: after a video circulated online, a driver was arrested for dangerous driving causing hurt.

So the public only sees action in serious cases that make the news. Ordinary reports that end in a warning or a fine are invisible.

## 6. Precedent: the UK's Operation Snap

The UK police run a national dashcam submission scheme. Figures below come from news reports and FOI data, because the police force pages blocked automated access.

- **National:** about 232,700 videos from January 2022 to May 2025. 29% led to warnings, 14% to driver courses and 5% to prosecution, so roughly half led to some action.
- **Lincolnshire, 2025:** 2,841 uploads. 1,376 passed on as offences, 759 warnings and 706 no further action. The force publishes a table.
- **South Yorkshire:** tells each submitter a positive or negative outcome and publishes outcome data.

At large volumes, a police force can tell reporters the outcome and publish the numbers. When it does, "they do nothing" becomes a figure people can check.

## 7. What this changes in our direction

Written before the final scope. The final design uses three outcomes (action taken, sent for investigation, or no action with a reason and a tip) and leaves the report form for a later step.

| Part | Before | After the research |
| --- | --- | --- |
| Report flow | Make reporting as easy as posting | **One flow instead of three hops.** Upload the clip directly (no public link), take time and place from the clip or a map, ask once about testifying, and ask **who was put at risk**, because danger is the bar TP use |
| Status for the reporter | Received, reviewed, outcome | Keep it to **two outcomes** like South Yorkshire: action taken, or no further action with one reason (not clearly recorded, no danger to others, plate unreadable, driver not identified, reporter unavailable to testify) |
| Officer view | Triage queue | Setting the outcome must take **one click**, because police cite volume as the reason for silence |
| Public numbers | Optional | **Stronger case now.** The UK shows it can work at scale |
| Pitch | Improve police reporting | **OGP's FormSG already does the routing.** The next step is to bring the report itself, and the follow-up, into one modern flow |

## 8. Still unknown

- How many reports TP get in Singapore, and what share lead to action. Not published anywhere I could find. Worth a search of Hansard (sprs.parl.gov.sg).
- The options in the "Violation type" dropdown, the upload limits on the Witness/Evidence page, and what the Confirmation page and the emailed copy look like.
- Whether the Police@SG app route is any different.
- Whether reporters are ever contacted when the outcome is a warning or a fine, or only when it goes to court.

## Sources

- [SPF: Submit Feedback on Road Users Committing Traffic Violations](https://www.police.gov.sg/E-Services/Submit-Feedback-on-Road-Users-Committing-Traffic-Violations)
- [MHA: written reply on lorry speeding and dashcam evidence](https://www.mha.gov.sg/media-room/newsroom/written-reply-to-pq-on-the-rules-of-engagement-when-the-traffic-police-spots-a-lorry-travelling-at-a-speed-higher-than-60km-h-by-mr-k-shanmugam-minister-for-home-affairs-and-minister-for-law/)
- [MHA: oral reply on road safety and enforcement](https://www.mha.gov.sg/mediaroom/parliamentary/oral-reply-to-pq-on-road-safety-measures-enforcement-efforts-and-adequacy-of-penalties-to-deter-dangerous-driving/)
- [HardwareZone: Errant drivers, would you bother to report them? (2025)](https://forums.hardwarezone.com.sg/threads/errant-drivers-would-you-bother-to-report-them.7165713/)
- [HardwareZone: Can I report to Traffic Police? (2014)](https://forums.hardwarezone.com.sg/threads/can-i-report-to-traffic-police.4856889/)
- [Mothership: driving against traffic, Bartley Road East (Feb 2026)](https://mothership.sg/2026/02/drive-against-traffic-bartley-road-east/)
- [SPF: motorist to be charged with dangerous driving (24 Feb 2026)](https://www.police.gov.sg/Media-Hub/News/2026/02/20260224_motorist_to_be_charged_with_dangerous_driving)
- [Mothership: man arrested after collision with motorcyclist, Jalan Besar (Jul 2026)](https://mothership.sg/2026/07/man-arrested-collide-motorcyclist-jalan-besar/)
- [Confused.com: 230,000 dangerous driving offences captured since 2022](https://www.confused.com/press/releases/2025/vigilant-road-users-capture-dangerous-driving-offences)
- [Lincs Online: 2,800 videos submitted to Lincolnshire Police in 2025](https://www.lincsonline.co.uk/lincoln/more-than-2-800-videos-of-bad-driving-submitted-to-police-by-9454665/)
- [South Yorkshire Police: Operation Snap](https://www.southyorkshire.police.uk/police-forces/south-yorkshire-police/areas/campaigns/campaigns/operation-snap--get-involved/) (blocked automated access; detail taken from search results)
- [Northamptonshire: 12 prosecutions in six months from Operation Snap](https://www.hellorayo.co.uk/greatest-hits/northamptonshire/news/12-dangerous-driving-prosecutions-thanks-to-operation-snap)
