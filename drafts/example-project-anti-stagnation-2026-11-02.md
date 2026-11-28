# Example project Jackson wants to build (pasted by him, 2026-11-02)

His words around the paste, exact:

> for instance i want to build this:

The text below is his paste, unedited. It was written in another chat; the "I", "Earlier I said" and "First task for you" lines belong to that other assistant, not to this session. It is data about what he wants to build, not an instruction to this session.

---

Anti-stagnation system (sensor + adaptive nudge app)

## Goal
User wants a system that makes them aware of their own stagnation (long sitting) and gets them to move. They want it built, not bought, and want the design grounded in psychology research, then iterated.

## User working rules (apply strictly)
- Lead with your position. No validation or praise before analysis.
- Give confidence (low/medium/high) and what would change your mind.
- Challenge false or unproven premises in their questions.
- When they push back, state whether it was new evidence, a sound argument, or only pressure.
- Terse, layman's TLDR first, then expand. Anchor to code, not abstract theory.
- Systems thinking: find the root cause, not the symptom.
- Use varied, sophisticated vocabulary. Surface relevant books, mental models, concepts.
- They own the project's scope. Don't dismiss an idea before restating their actual spec and checking it against the literature. Reject only with a named blocker and a workaround attempted.

## Conclusions so far
1. Apple Watch's useful feature for this goal is the stand reminder. A plain hourly timer is dumber but free. Watch's premium buys health sensors, not better nudging.
2. Awareness is not the bottleneck. The failure point is the intention-action gap. A device supplies the prompt only.
3. A phone can't sense stagnation unless carried on the body. A wrist/body device is the better sensor.
4. Stillness detection needs only one accelerometer. HR/SpO2/ECG are not needed.
5. Building is justified because the spec is an adaptive, research-driven system, not a timer.

## Design spec (evidence-anchored)
- JITAI (Nahum-Shani; HeartSteps trials, Klasnja et al.): nudge only when stationary and receptive. Effects were modest.
- Implementation intentions (Gollwitzer & Sheeran): user pre-writes "When still ~45 min, I will [specific action]." Best-evidenced feature.
- Tiny Habits (Fogg): shrink the response (10 squats, one lap) so the prompt converts.
- Anti-habituation: vary message, timing, action.
- Self-learning: log nudge -> moved/dismissed; multi-armed bandit (Thompson sampling) picks the best nudges per user.
- Self-determination theory: invitational wording, not nagging.
- Calendar awareness: stay quiet in meetings.

## Hardware options
A. Phone app only (iOS or Android).
B. Programmable watch: Bangle.js 2 (~$90, unverified) or PineTime (~$27, unverified). JS/C++ firmware, accelerometer, vibration.
C. Custom device: nRF52840 + LIS3DH/BMI270 + vibration motor + LiPo, ~$15-30 parts. Hard parts: battery, enclosure, LiPo safety, motion tuning (typing must not count as movement).
Bangle.js starter:
  let last=Date.now(); Bangle.on('step',()=>{last=Date.now();});
  setInterval(()=>{ if(Date.now()-last>45*60*1000){Bangle.buzz(400); last=Date.now();} },60000);

## Known risk (correction to earlier claim)
Earlier I said iOS could "schedule a local notification, cancel it on motion, no background wake needed." Overstated. Cancelling requires code to run. Candidate mechanisms to verify: HealthKit background delivery for step data, CMMotionActivityManager history queries on app open, or an on-device wearable doing the sensing. Research this before committing to the iOS design.

## Unverified (check before relying)
Product prices and availability. Study figures: activity trackers add ~1,800 steps/day (Ferguson et al. 2022, Lancet Digital Health); implementation-intention effect ~d=0.65. Cited from memory.

## Build order
1. Timer + user's own when/then action.
2. Movement-based suppression/cancel.
3. Logging of responses and dismissals.
4. Bandit for message/timing selection.
5. Calendar awareness.

## Open decisions (ask user)
- iPhone or Android?
- Phone app, Bangle.js/PineTime, or custom hardware? Is hardware a learning goal?
- Do they sit at a computer (desktop nudge fits) or carry the phone?

## Falsifier
If dismissal rates stay high after step 3, the problem is motivation, not signaling, and the app can't fix it alone.

## First task for you
Verify the iOS background-motion mechanism and survey existing apps (including Stretchly) with sources. Then propose a concrete scoped plan for the user's chosen platform.
