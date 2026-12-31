# Clock evidence

[kimai · src/Entity/Timesheet.php](https://github.com/kimai/kimai/blob/727e36739ac2fa0f29fae8ea41c86ef3d684a44b/src/Entity/Timesheet.php)

Timesheet records integer duration and break seconds, reapplies the recorded zone for presentation and distinguishes null duration from an explicit override.

Present a local-time editor beside elapsed UTC seconds. Preserve source punches and record every override as a new reviewed interval.
