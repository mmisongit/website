/* Schengen 90/180 day counting. Same rules and test cases as Stayfile's DayRules package
   (SchengenRule.swift): the 180-day period ends on the day being checked and includes it;
   entry and exit days both count; at most 90 days in any such period.

   Dates are day numbers (days since 1970-01-01), so no time zones are involved. */
(function (root) {
    "use strict";

    var MAX_DAYS = 90;
    var PERIOD = 180;

    /** "2026-03-01" → day number, or null if the text is not a real date. */
    function parse(iso) {
        var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
        if (!m) return null;
        var y = +m[1], mo = +m[2], d = +m[3];
        var ms = Date.UTC(y, mo - 1, d);
        var back = new Date(ms);
        if (back.getUTCFullYear() !== y || back.getUTCMonth() !== mo - 1 || back.getUTCDate() !== d) return null;
        return Math.round(ms / 86400000);
    }

    function format(day) {
        return new Date(day * 86400000).toISOString().slice(0, 10);
    }

    /** Trips are {entry, exit} day numbers, both inclusive. Overlapping trips count each day once. */
    function ledger(trips) {
        var days = new Set();
        var last = null;
        trips.forEach(function (t) {
            for (var d = t.entry; d <= t.exit; d++) days.add(d);
            if (last === null || t.exit > last) last = t.exit;
        });
        return { days: days, last: last };
    }

    function withStay(book, entry, exit) {
        var days = new Set(book.days);
        for (var d = entry; d <= exit; d++) days.add(d);
        return { days: days, last: book.last === null ? exit : Math.max(book.last, exit) };
    }

    /** Days spent in the 180 days ending on `day`. */
    function daysUsed(book, day) {
        var n = 0;
        for (var d = day - PERIOD + 1; d <= day; d++) if (book.days.has(d)) n++;
        return n;
    }

    function evaluate(book, day) {
        var used = daysUsed(book, day);
        return { from: day - PERIOD + 1, to: day, used: used, left: MAX_DAYS - used, over: used > MAX_DAYS };
    }

    /** First day in [from, to] that is spent in the area with more than 90 days in its period, or null. */
    function firstOverstay(book, from, to) {
        var count = daysUsed(book, from - 1);
        for (var d = from; d <= to; d++) {
            if (book.days.has(d)) count++;
            if (book.days.has(d - PERIOD)) count--;
            if (count > MAX_DAYS && book.days.has(d)) return d;
        }
        return null;
    }

    /** Every day spent in the area on which the 180-day period holds more than 90 days. */
    function overstayDates(book) {
        var result = [];
        if (book.last === null) return result;
        var first = Math.min.apply(null, Array.from(book.days));
        var from = first;
        for (;;) {
            var hit = firstOverstay(book, from, book.last);
            if (hit === null) return result;
            result.push(hit);
            from = hit + 1;
        }
    }

    /** Whether a stay adds no overstay from its first day on, counting later known trips too. */
    function isAllowed(book, entry, exit) {
        var planned = withStay(book, entry, exit);
        return firstOverstay(planned, entry, planned.last) === null;
    }

    /** Last day a stay starting on `entry` can run to, or null if entering that day is not possible. */
    function latestExit(book, entry) {
        var latest = null;
        for (var length = 1; length <= MAX_DAYS; length++) {
            var exit = entry + length - 1;
            if (!isAllowed(book, entry, exit)) break;
            latest = exit;
        }
        return latest;
    }

    /** First day on or after `notBefore` on which a stay of `length` days can start, or null. */
    function earliestEntry(book, length, notBefore, searchDays) {
        if (!(length >= 1 && length <= MAX_DAYS)) return null;
        var limit = searchDays === undefined ? 400 : searchDays;
        for (var offset = 0; offset <= limit; offset++) {
            var start = notBefore + offset;
            if (isAllowed(book, start, start + length - 1)) return start;
        }
        return null;
    }

    var api = {
        MAX_DAYS: MAX_DAYS, PERIOD: PERIOD,
        parse: parse, format: format, ledger: ledger, withStay: withStay, daysUsed: daysUsed,
        evaluate: evaluate, overstayDates: overstayDates, isAllowed: isAllowed,
        latestExit: latestExit, earliestEntry: earliestEntry
    };
    if (typeof module !== "undefined" && module.exports) module.exports = api;
    else root.Schengen = api;
})(typeof self !== "undefined" ? self : this);
