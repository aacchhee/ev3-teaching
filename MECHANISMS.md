# IMAG2024 · Mechanisms for spring 2027

These briefs are preliminary unless a design choice is marked as agreed. Based on the [semester plan](PLAN.md) and the [model inventory](https://github.com/aacchhee/ev3-models/blob/45fb1bd780d7bfd1a4b10297f110a6495c602354/MODEL-INVENTORY.md). The tests below are proposals. Physical performance and completion times remain open.

| Main build | Projects | Alternatives |
| --- | --- | --- |
| Robot Educator | A3 distance, B1a markings, B1b speed, D3 ferry | — |
| Cordero Pérez scanner and paper feed | A1 terrain, B2 image restoration, C1 transport | BANNER PRINT3R feed for C1 |
| H25 swivel | A2 light tracker, D1 carousel | MindCub3r Home turntable for D1 |
| Dragon Builders crank and slider | C2 pulse, reflection and standing waves | Robot Educator motorised lift |

## 1. Robot Educator · A3 motion and D3 ferry

- **A3.** Keep the [45544 base](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/BUILD.md) and [front ultrasonic attachment](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/ultrasonic/BUILD.md) intact. Face the wall and reverse away from it. Give the robot clear space behind it. Compare repeated stopped distances with a tape and wheel rotations at two power settings.
- **D3. Agreed design, pending physical tests.** Keep the Robot Educator chassis from one 45544 set. Use both EV3 touch sensors, one in the [standard front mount](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/touch/BUILD.md) and one in a new rear mount. Fit side guides and a stop at each dock. Drive back and forth without turning. Only the destination switch confirms arrival. On timeout, stop and leave the recorded bank unchanged.
- **D3 build and test.** Adapt the [colour sensor mount](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-front/BUILD.md) to read one passenger pocket. Students load and unload by hand. Check each passenger and the empty pocket, then test ten alternating crossings with and without cargo.

## 2. Paper transport · A1 terrain, B2 image restoration and C1 conveyor

**Agreed design, pending physical tests.** Use Cordero Pérez’s scanner for A1 and B2 and its paper feed as the first choice for C1. Keep BANNER PRINT3R as a separate C1 alternative.

- **A1 and B2.** Follow the [original build photos](https://github.com/Cuperino/LEGO-EV3-Image-Scanner/tree/master/Instructions) for the frame, feed and moving head. The [author](https://javiercordero.info/software/ev3-image-scanner/) specifies an Education set plus a large wheel. Keep one scanner assembled across both modules. Check the guides with A4 paper and adapt them if needed. Start with an 11 × 11 scan in software. Scan a grey staircase and registration marks twice. Check raw reflectance, row alignment and cable pull. Add a second rail only if the head tilts.
- **C1.** Park the head and fit a borrowed colour sensor downstream on the same track. Run the feed continuously. If space is tight or a separate feeder is needed, use the [31313 BANNER PRINT3R (PLOTT3R in the library)](https://github.com/aacchhee/ev3-models/blob/45fb1bd780d7bfd1a4b10297f110a6495c602354/cad/bonus/geometry/models/plott3r/BUILD.md) roller drive and guide. See steps 5–21, 93–97 and 118 with their supporting frame. Its paper limit is 55 mm wide. Confirm the same printed peak passes both sensors at a repeatable delay at two speeds.

The library’s [Pattern Board Scanner](https://github.com/aacchhee/ev3-models/blob/45fb1bd780d7bfd1a4b10297f110a6495c602354/cad/licensed/geometry/models/jander-pattern-board-scanner/SOURCES.md) reads a rigid board and needs 455 extra pieces beyond one Core Set even with colour substitutions. Leave it out of the first build.

## 3. Rotary mechanisms · A2 light tracker and D1 carousel

**Agreed design, pending physical tests.** Use the [Robot Arm H25](https://github.com/aacchhee/ev3-models/blob/45fb1bd780d7bfd1a4b10297f110a6495c602354/cad/education/geometry/models/robot-arm/BUILD.md) swivel from one 45544 as the common platform. Steps 1–78 cover the base. The two versions differ at the stop in steps 27–30. The stock 12-tooth gear drives a 36-tooth gear, giving 3:1 reduction.

- **A2 light tracker.** Keep the stop and touch sensor for horizontal zero. Sweep the ambient light sensor on one axis first. Move the lamp and check that the measured peak moves with it. Reuse the lift drive starting at step 79 and the 5:1 gearing at step 110. Fit a short tilting link with the colour sensor close to the axes. Check tilt range, cable slack and both zero positions before a powered scan.
- **D1 carousel.** Adapt the stop assembly for continuous rotation, preserving axle support and spacing. Leave off the lift. Fit a light twelve-sector disc, a fixed colour sensor and a visible zero mark. Check a full turn by hand with power off. With the H25 gearing, 90° at the motor advances the disc 30°, or one position. Use [Color Sorter samples](https://github.com/aacchhee/ev3-models/blob/main/cad/rovers/geometry/models/color-sorter/BUILD.md#samples-and-console) for calibration. Verify all twelve positions and the return to zero over several turns.
- **D1 alternative.** If the modified base binds or misses positions, try the [MindCub3r Home Edition turntable](https://mindcuber.com/mindcub3r/mindcub3r.html) from one 31313. The Education build also requires 45560. Check the gearing and disc mount separately.

## 4. Robot Educator · B1a markings and B1b speed

**Agreed options, pending physical tests.** Keep B1a, B1b and B2 as separate choices. B1a and B1b each need one 45544 and share a heat equation template. B2 keeps the Cordero scanner in section 2 for image restoration with Laplace’s equation.

- **B1a.** Use the [downward colour sensor](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/color-down/BUILD.md) and [LEGO’s line detection exercise](https://education.lego.com/en-us/lessons/ev3-robot-trainer/4-colors-and-lines/). Log reflected light against wheel travel on clean and marked paper. Check that the sensor can see the narrow marks before smoothing and distinguish two nearby broad stripes. Test the chosen settings on a fresh strip.
- **B1b.** Reuse the A3 base and front ultrasonic attachment. Reverse away from a wall with clear space behind the robot. Log distance, time and both wheel angles throughout each run. Check the sampling rate during changes of speed and braking. Compare speed from smoothed distances with wheel speed on a separate run. Watch for slip. See the [EV3 velocity lab](https://stemrobotics.cs.pdx.edu/node/8147.html).

## 5. Wave driver · C2

**Agreed design, pending physical tests.** Use the Dragon Builders crank and slider for both experiments. A connecting rod moves a guided slider across the direction of the cord. Secure the frame and the far end, keep tension and travel low, and keep hands clear of the gears.

- **Reference design.** The [2020 competition entry](https://liga.robotika.sk/?id-assignment=74&id-team=213&page=solution) includes a [report](https://liga.robotika.sk/components/download_attachment.php?id=5a509a2a6aac3513c53664999c899a94) with photos on pages 2–4 and gearing on page 5, a [video](https://youtu.be/8bC2o26liMA) and the [EV3 program](https://liga.robotika.sk/components/download_attachment.php?id=bfc5d8530b122dc09d73ed170a2e4838). The team reports three harmonics with a 36-tooth gear driving a 12-tooth gear. Their power settings are specific to their rig. The report gives no kit number or step-by-step guide. Check the frame, linkage and gears against the [45544 inventory](https://le-www-live-s.legocdn.com/sc/media/files/element-surveys/ev3/45544_element_survey-e40199b2a68b9ce583e2ad99844ce865.pdf), list any borrowed parts and draw the assembly steps.
- **Pulse and reflection.** Start at one end of the slider travel. Try one full crank turn back to rest. A fixed phone should capture a distinct outgoing pulse and its inverted reflection. This is a proposed test for C2.
- **Standing waves.** Keep the length and tension unchanged. Run continuously and check for a stable interior node. Count crank turns per motor revolution and use the motor angle log to calculate the actual frequency. Confirm it against the video.
- **Alternative.** Use the [Robot Educator motorised lift, steps 110–149](https://github.com/aacchhee/ev3-models/blob/main/cad/education/geometry/models/driving-base/medium/BUILD.md) or follow the [original LEGO instructions](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt9f94cc95ebe17900/5f8801dd69efd81ab4debf02/ev3-medium-motor-driving-base.pdf?locale=en-us) for the same build. Oscillate the arm through a small angle within its travel limits. Test both the pulse and the attainable frequency under load.

## Release sequence after approval

Prove the stock A3 build and paper feed first. Test light response and wave motion early, before detailed drawings. For each successful rig, retain the original illustrated steps and credits, identify any extra parts and draw the modifications. Check joints, collisions, assembly order and kit counts. Have a new group build from the guide and repeat the measurement before offering it in class.

## Parked idea · Heated rod

Use the [existing rod experiment](https://github.com/aacchhee/ev3-teaching/blob/spring27-dev/g2024-v2/ingmat2/modules/robot/g2024v2/robot-04-fields.qmd). One shared station uses all three NXT probes. Confirm simultaneous logging for 20 minutes before drawing holders. Fit three identical clips at 6, 12 and 18 cm on a 24 cm aluminium rod. Check contact and cooling time between groups. Keep electronics and connectors clear of water.
