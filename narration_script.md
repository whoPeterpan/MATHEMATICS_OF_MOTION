# Narration Script — *The Mathematics of Motion: Understanding Derivatives Through the Speed of a Moving Car*

- **Target Video:** `renders/M3_Derivatives_Full.mp4`
- **Total Duration:** `4:40.6` (`280.60 s`, 1920×1080 @ 30 fps)
- **Speaking Style:** Natural, conversational university-student explanation — clear, unhurried, with breathing room around transitions and on-screen equations.
- **Cue Legend:** `[pause]` = ~0.5–1.0 s natural breath; `[beat]` = ~0.3 s brief pause; *italics* = light vocal emphasis.

---

## Part 1 — The Hook (`0:00.0 – 0:34.1`)

- **`0:01.0 – 0:06.5`** *(Car enters on the road; speedometer HUD appears)*  
  Picture yourself driving down an open road. [beat] As you press the pedal, your speed isn't constant—it's always shifting.

- **`0:07.0 – 0:14.0`** *(Car accelerates; speedometer climbs to `4.0 m/s`)*  
  If you want your *average* speed for the whole trip, that's easy—just divide total distance by total time.

- **`0:14.5 – 0:22.5`** *(Animation freezes; pause icon; "How fast is the car moving at THIS exact instant?")*  
  But what if you freeze time right here? [pause] How do you measure the exact speed of the car at *one* single instant, when zero time has passed?

- **`0:23.0 – 0:33.5`** *(Transition to coordinate plane; Title & Subtitle appear)*  
  That's the puzzle calculus solves. [beat] And the tool that makes it possible is called the **derivative**.

---

## Part 2 — Understanding Rate of Change (`0:34.1 – 1:11.5`)

- **`0:34.8 – 0:42.0`** *(Car drives with live Timer `t` and Distance counter `s`)*  
  Let's track the car's motion with two simple numbers: time in seconds, and distance in metres. As time ticks forward, the distance grows faster and faster.

- **`0:42.5 – 0:48.5`** *(Transitions to Distance vs. Time graph; `s(t) = t²` curve & moving dot)*  
  If we plot that motion on a graph—time on the horizontal axis, distance on the vertical—we get a curve described by *s of t equals t squared*.

- **`0:49.0 – 0:55.5`** *(Rate of change text & fraction `Change in distance / Change in time` appear)*  
  In maths, **rate of change** simply tells us how quickly one quantity changes compared to another. Here, it's change in distance divided by change in time.

- **`0:56.0 – 1:10.5`** *(Points at `t = 1 → 1 m` and `t = 2 → 4 m` appear; `(4 - 1)/(2 - 1) = 3 m/s`)*  
  Take the interval from one second to two seconds. [beat] The car goes from one metre to four metres—a change of three metres in one second, so its *average* velocity is three metres per second. [pause] Notice, though, that's an average across a whole second, not the exact speed at a single moment.

---

## Part 3 — Average Velocity and Secant Line (`1:11.5 – 1:59.9`)

- **`1:12.0 – 1:19.0`** *(Highlights `P = (2, 4)` and `Q = (3, 9)`; orange `SECANT LINE` is drawn)*  
  Now let's look at the interval from two to three seconds, between points P and Q. [beat] The straight orange line connecting them is called a **secant line**.

- **`1:19.5 – 1:28.0`** *(Rise `Δs = 5 m` and run `Δt = 1 s` triangle; `5 / 1 = 5 m/s`)*  
  To find its slope, we look at the rise and the run. [beat] Distance jumps from four to nine—that's five metres—while time increases by one second. So the slope, and the average velocity, is five metres per second.

- **`1:28.5 – 1:37.0`** *(General slope formula `m = [s(t₂) - s(t₁)] / (t₂ - t₁)` appears)*  
  More generally, the slope of any secant line is just the change in position divided by the change in time.

- **`1:38.0 – 1:54.5`** *(`Q` slides closer to `P`: `t₂ = 2.5 → 4.5 m/s`, then `t₂ = 2.1 → 4.1 m/s`)*  
  Watch what happens as we bring Q closer to P. [beat] From two to two-point-five seconds, the average velocity drops to four-point-five. [beat] From two to two-point-one seconds, it's four-point-one.

- **`1:55.0 – 1:59.5`** *(Holds on graph with `Q` very close to `P`; "What happens when these two points become extremely close?")*  
  So here's the key question: what happens when these two points get *extremely* close together?

---

## Part 4 — Instantaneous Velocity and Tangent Line (`1:59.9 – 2:55.3`)

- **`2:00.5 – 2:15.5`** *(Live `h` readout shrinks: `1.0 → 0.5 → 0.15 → 0.015` while `h ≠ 0`)*  
  Let's call that tiny time gap *h*. [beat] As *h* shrinks toward zero—without actually reaching zero—point Q slides closer and closer to P, and the secant slope settles toward four metres per second.

- **`2:16.0 – 2:23.8`** *(Secant transforms into green `TANGENT LINE` at `t = 2 s`)*  
  In the limit, that orange secant line turns into this green **tangent line**, just touching the curve at *t* equals two.

- **`2:24.2 – 2:33.8`** *(Contrast box: average velocity on `[t, t + h]` vs. instantaneous velocity at `t`)*  
  While a secant line measures average speed across an interval, a tangent line gives the slope at *one* exact point—which is the car's **instantaneous velocity**.

- **`2:34.2 – 2:48.5`** *(Limit formula `v(t) = lim(h→0) [s(t+h) - s(t)] / h` and "The Derivative" note)*  
  We write this using a limit: the limit as *h* approaches zero of *s of t plus h minus s of t*, all over *h*. [pause] This limit is what we call the **derivative**.

- **`2:49.0 – 2:54.8`** *(Highlights `P = (2, 4)` and tangent line; "Can we calculate this slope mathematically?")*  
  Graphing shows us the idea—but can we calculate this exact slope using algebra?

---

## Part 5 — The Mathematical Derivation (`2:55.3 – 4:07.4`)

- **`2:56.0 – 3:02.0`** *(Title `FIRST-PRINCIPLES DERIVATIVE`, `s(t) = t²`, and `h ≠ 0` note)*  
  Let's derive it from first principles, starting with *s of t equals t squared*, where *h* is a small, nonzero change in time.

- **`3:02.5 – 3:08.5`** *(Step 1: `s'(t) = lim(h→0) [s(t + h) − s(t)] / h`)*  
  Step one: write down the definition of the derivative, *s prime of t*.

- **`3:09.0 – 3:14.5`** *(Step 2: Substitute `s(t) = t²` → `[(t + h)² − t²] / h`)*  
  Step two: substitute our function, replacing *s of t plus h* with *t plus h* whole squared.

- **`3:15.0 – 3:20.8`** *(Step 3: Expand `(t + h)² = t² + 2th + h²`)*  
  Step three: expand that bracket carefully—it becomes *t squared plus two t h plus h squared*, minus *t squared*.

- **`3:21.2 – 3:26.5`** *(Step 4: Simplify `t² − t² = 0` → `(2th + h²) / h`)*  
  Step four: the *t squared* terms cancel out, leaving *two t h plus h squared* over *h*.

- **`3:27.0 – 3:33.5`** *(Step 5: Factor `h(2t + h) / h` and cancel `h` → `lim(h→0) (2t + h)`)*  
  Step five: factor *h* out of the numerator. [beat] Because *h* is approaching zero without actually *being* zero, we can safely cancel *h* from the top and bottom, leaving *two t plus h*.

- **`3:34.0 – 3:38.2`** *(Step 6: Apply `h → 0` → `s'(t) = 2t` in green)*  
  Finally, apply the limit as *h* approaches zero. The *h* term vanishes, and we get our derivative: **s prime of t equals two t**.

- **`3:38.8 – 3:48.0`** *(Substitutes `t = 2`: `s'(2) = 2(2) = 4 m/s`)*  
  Now plug in *t* equals two seconds: *s prime of two* equals two times two, which is **four metres per second**.

- **`3:48.5 – 4:01.5`** *(Graph returns; `h = 1.0 → 5.0`, `h = 0.5 → 4.5`, `h = 0.1 → 4.1` converge to green tangent)*  
  Look how cleanly that matches our graph: as *h* shrinks from one, to zero-point-five, to zero-point-one, the average velocities—five, four-point-five, four-point-one—converge straight onto four, right as the secant line meets the tangent.

- **`4:02.0 – 4:07.0`** *(Final highlight: "At t = 2 seconds, instantaneous velocity = 4 m/s")*  
  So at *t* equals two seconds, the car's instantaneous velocity is exactly four metres per second.

---

## Part 6 — Real-Life Interpretation and Conclusion (`4:07.4 – 4:40.6`)

- **`4:08.0 – 4:15.5`** *(Car drives on road; speedometer reaches `4.0 m/s` and freezes at `t = 2 s`)*  
  Back on the road, that's exactly what the car's speedometer reads at *t* equals two seconds: four metres per second.

- **`4:16.0 – 4:22.0`** *(Returns to graph, highlighting `P = (2, 4)` and green tangent line)*  
  On our distance-time graph, that speed is the slope of the green tangent line at that exact point.

- **`4:22.5 – 4:31.5`** *(Three takeaway cards appear one by one)*  
  To wrap up: [beat] average rate of change is the slope of a secant line; [beat] instantaneous rate of change is the slope of a tangent line; [beat] and the derivative is what measures that instantaneous rate of change.

- **`4:32.0 – 4:36.5`** *(Closing quote: "Derivatives turn changing motion into something we can measure mathematically.")*  
  In the end, derivatives turn changing motion into something we can measure mathematically.

- **`4:37.0 – 4:40.6`** *(Closing credits fade in — let background music play out cleanly)*  
  *(Silent — music fades out over credits.)*
