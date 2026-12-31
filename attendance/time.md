---
id: attendance.time
domain: attendance
depends_on: [people.lifecycle]
produces: [punch normalization, scheduling, overtime inputs, approved timecards]
---
# Scheduling and actual time

Scheduling defines anticipated work. Attendance records observed work. Approval classifies the observation for payroll. A published shift cannot by itself establish payment or erase unplanned time.

## Staffing

A shift binds employer, location, assignment or open job, UTC endpoints and local zone, role, planned breaks, cost dimensions, headcount unit and note. Reject end ≤ start and unavailable job. A recurring series has a base local interval, exception dates and bounded expansion through 13 weeks. Preview skipped or repeated local times. Publish changes with an employee-visible difference and acknowledgement. A worker may request open shift, swap or coverage. Recheck overlap, capability, location, leave, effective assignment and policy restrictions at approval in one atomic commit. Replacement invalidates the prior assignment without deleting history.

Show planned versus actual by worker and local day. Staffing warnings do not alter observed punches. All location capture, geofence or kiosk identity controls require approved configuration. Record only necessary evidence, provide an alternative manual correction and never silently discard work performed away from a configured site.

## Punch reducer

Accept source event ID, employment, assignment, location, device, recorded instant, observed zone and offset, server receipt time, kind and optional correction reference. Store original offline sequence. Reject duplicate ID with conflicting values. Missing context, implausible device time or conflicting device streams enters an exception queue. A duplicate identical event is inert. Time supervisor can resolve using a signed correction identifying the original, reason and employee notification.

| Current state | Event | Result |
|---|---|---|
| off | start assignment | working with open segment |
| working | start break | close work segment and open named break |
| on break | return | close break and resume prior assignment |
| working | switch assignment | close prior segment and open next at the same instant |
| working | stop | close segment and mark off |
| on break | stop | close break and mark off, flag policy if return was expected |
| any other combination | incompatible event | preserve raw event and open repair task |

Build a candidate stream by effective instant then trusted source sequence. An unresolved tie across sources requires explicit order. Apply half-open intervals. Never auto-cap a missing stop at scheduled end. Notify worker and supervisor after configured maximum shift span, default 16 hours. A retroactive punch replays the smallest affected contiguous stream between known off states and invalidates dependent approvals.

## Segmentation

Cut the stream at workweek boundaries, local midnight where classification changes, pay period, job or rate change, travel between work jurisdictions, approved break boundaries and policy version changes. Measure actual elapsed seconds from UTC. When a device records only minute precision retain that source precision. Reject unsourced rounding and report conversion variance. Daylight saving spring shift 01:30 at offset −05 to 03:30 at offset −04 has 3600 elapsed seconds. Repeated local 01:30 requires explicit offset.

Assign each positive interval one primary kind, work, compensable break, noncompensable break, leave or nonwork. Secondary flags such as night premium may overlap only under a reviewed stacking rule. No two ordinary work segments for one person may overlap, even for different jobs. An authorized concurrent assignment must use one elapsed interval with cost allocation, never duplicate hours. Report overlap with leave, contradictory employment dates and unmatched source records separately.

The labor rules adapter receives the complete applicable workweek, earlier paid segments, remuneration and site history even when a pay period cuts through the week. It returns included seconds, excluded seconds, premium categories, multiplier basis, any regular-rate adjustments and signed exceptions. Require an approved rule version per jurisdiction. Never infer overtime eligibility from job title or schedule alone. No silent default if classifications conflict.

### Synthetic classification example

For a test policy only, let weekly threshold H=144000 seconds and prior countable time p. For next countable duration d assign ordinary min(d,max(0,H−p)), premium d−ordinary. Update p by d. Base earnings apply to all countable seconds and an additional premium of one-half the same rate applies only to premium seconds in this isolated example. At 2000 cents per hour, 41 hours produce 82000 base and 1000 premium. If a previous run already paid 39 hours, the following two hours earn 4000 base and 1000 premium. Do not pay earlier base again. This fixture does not choose live workweek, daily thresholds or regular-rate law.

## Timecard lifecycle

Open → submitted by employee or authorized importer → approved by eligible supervisor → frozen in a specific run → consumed at provider commitment. Returned cards reopen with reasons. No self-approval. Segment correction before execution invalidates affected approval and calculation generation. After consumption retain original and create delta for correction. Canceling a run releases only those reservations proven unused. An ambiguous submission keeps time reserved. One active payroll allocation per source segment and earning purpose, with additive premium references explicitly marked.

Bulk approval displays exceptions, actual hours, breaks, premium seconds and changes per worker. Selected versions are exact. Process each timecard independently and return successes and failures. The payroll readiness view reconciles approved segments, intentional exclusions with reviewed disposition and unresolved cards. Never conceal a missing timecard as a zero-hour shift.
