# Recurrence expansion

[ical4j · src/main/java/net/fortuna/ical4j/model/Recur.java](https://github.com/ical4j/ical4j/blob/66adffe1256526361c72ea35b03ad5ea7e64464a/src/main/java/net/fortuna/ical4j/model/Recur.java)

Recur stores count, interval and until independently. A configurable increment bound protects searches for the next event. A limit on returned events alone is insufficient when a rule rarely matches.

Bound time-off and shift schedule expansion and maintain a separate authoritative pay calendar.
