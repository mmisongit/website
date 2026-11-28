// Run: node --test stayfile/tests/
// Cases mirror Stayfile's SchengenRuleTests.swift, including the results entered by hand into the
// European Commission's short-stay calculator on 2026-11-15.
const test = require("node:test");
const assert = require("node:assert/strict");
const S = require("../schengen-calculator/schengen.js");

const d = (iso) => {
    const day = S.parse(iso);
    if (day === null) throw new Error("Bad fixture date " + iso);
    return day;
};
const book = (...trips) => S.ledger(trips.map(([a, b]) => ({ entry: d(a), exit: d(b) })));
const iso = (day) => (day === null ? null : S.format(day));

test("dates", () => {
    assert.equal(S.parse("2026-02-29"), null);
    assert.equal(S.parse("2024-02-29"), d("2024-02-28") + 1);
    assert.equal(S.parse("26-01-01"), null);
    assert.equal(S.parse(""), null);
    assert.equal(S.format(d("2026-12-31") + 1), "2027-01-01");
});

const cases = [
    ["single 10-day trip", [["2026-01-01", "2026-01-10"]], "2026-01-10", 10],
    ["first day still inside on day 180", [["2026-01-01", "2026-01-10"]], "2026-06-29", 10],
    ["first day drops out on day 181", [["2026-01-01", "2026-01-10"]], "2026-06-30", 9],
    ["trip fully outside the period", [["2026-01-01", "2026-01-10"]], "2026-07-09", 0],
    ["same-day trip counts one day", [["2026-03-01", "2026-03-01"]], "2026-03-01", 1],
    ["90 continuous days", [["2026-01-01", "2026-03-31"]], "2026-03-31", 90],
    ["two trips add up", [["2026-01-01", "2026-01-30"], ["2026-03-01", "2026-03-30"]], "2026-03-30", 60],
    ["two trips, later reference", [["2026-01-01", "2026-01-30"], ["2026-03-01", "2026-03-30"]], "2026-05-31", 60],
    ["summer stay of 90 days", [["2026-06-01", "2026-08-29"]], "2026-08-29", 90],
    ["old trip partly outside", [["2026-01-01", "2026-02-19"]], "2026-06-30", 49],
    ["planned trip inside the period", [["2026-01-01", "2026-01-20"], ["2026-05-01", "2026-05-30"]], "2026-05-30", 50],
    ["leap day counts", [["2024-02-28", "2024-03-01"]], "2024-03-01", 3],
    ["overlapping trips count a day once", [["2026-05-01", "2026-05-05"], ["2026-05-05", "2026-05-08"]], "2026-05-08", 8],
];
for (const [name, trips, reference, expected] of cases) {
    test("days used: " + name, () => {
        const result = S.evaluate(book(...trips), d(reference));
        assert.equal(result.used, expected);
        assert.equal(result.left, 90 - expected);
        assert.equal(result.to - result.from + 1, 180);
    });
}

test("90 days is allowed, 91 is not", () => {
    const full = book(["2026-01-01", "2026-03-31"]);
    assert.deepEqual(S.overstayDates(full), []);
    assert.equal(S.evaluate(full, d("2026-03-31")).over, false);

    const over = book(["2026-01-01", "2026-04-01"]);
    assert.deepEqual(S.overstayDates(over).map(iso), ["2026-04-01"]);
    assert.equal(S.evaluate(over, d("2026-04-01")).left, -1);
    assert.deepEqual(S.overstayDates(S.ledger([])), []);
});

test("re-entry after 90 days is 180 days after the first day", () => {
    const full = book(["2026-01-01", "2026-03-31"]);
    for (const length of [1, 10, 90]) {
        assert.equal(iso(S.earliestEntry(full, length, d("2026-04-01"))), "2026-06-30");
    }
});

test("latest exit", () => {
    const full = book(["2026-01-01", "2026-03-31"]);
    assert.equal(S.latestExit(full, d("2026-06-29")), null);
    assert.equal(iso(S.latestExit(full, d("2026-06-30"))), "2026-09-27");

    const used = book(["2026-01-01", "2026-03-01"]);
    assert.equal(S.evaluate(used, d("2026-03-01")).used, 60);
    assert.equal(iso(S.latestExit(used, d("2026-04-01"))), "2026-04-30");
});

test("a planned trip limits an earlier stay", () => {
    const planned = book(["2026-06-01", "2026-06-30"]);
    assert.equal(iso(S.latestExit(planned, d("2026-03-01"))), "2026-04-29");
    assert.equal(S.isAllowed(planned, d("2026-03-01"), d("2026-04-29")), true);
    assert.equal(S.isAllowed(planned, d("2026-03-01"), d("2026-04-30")), false);
});

test("impossible stays", () => {
    const empty = S.ledger([]);
    assert.equal(S.earliestEntry(empty, 91, d("2026-01-01")), null);
    assert.equal(S.earliestEntry(empty, 0, d("2026-01-01")), null);
    const full = book(["2026-01-01", "2026-03-31"]);
    assert.equal(S.earliestEntry(full, 1, d("2026-04-01"), 30), null);
    assert.equal(iso(S.earliestEntry(empty, 30, d("2026-01-01"))), "2026-01-01");
});

test("matches the official EU calculator", () => {
    const ninety = book(["2026-01-01", "2026-03-31"]);
    assert.equal(iso(S.latestExit(ninety, d("2026-06-30"))), "2026-09-27");
    assert.equal(S.latestExit(ninety, d("2026-06-29")), null);
    assert.equal(iso(S.earliestEntry(ninety, 90, d("2026-06-29"))), "2026-06-30");

    assert.equal(iso(S.latestExit(book(["2026-01-01", "2026-03-01"]), d("2026-04-01"))), "2026-04-30");

    const short = book(["2026-01-01", "2026-01-10"]);
    assert.equal(iso(S.latestExit(short, d("2026-06-29"))), "2026-09-26");
    assert.equal(iso(S.latestExit(short, d("2026-06-30"))), "2026-09-27");

    const over = book(["2026-01-01", "2026-04-01"]);
    const result = S.evaluate(over, d("2026-04-01"));
    assert.equal(iso(result.from), "2025-10-04");
    assert.equal(result.used, 91);

    const leap = book(["2023-12-01", "2024-03-01"]);
    assert.equal(iso(S.evaluate(leap, d("2024-03-01")).from), "2023-09-04");
    assert.equal(S.evaluate(leap, d("2024-03-01")).used, 92);
    assert.deepEqual(S.overstayDates(leap).map(iso), ["2024-02-29", "2024-03-01"]);
});

test("earliest entry agrees with a naive day-by-day check", () => {
    let state = 12345;
    const next = (lo, hi) => {
        state = (state * 1103515245 + 12345) % 2147483648;
        return lo + (state % (hi - lo + 1));
    };
    const naiveAllowed = (known, start, length) => {
        const planned = S.withStay(known, start, start + length - 1);
        for (let day = start; day <= planned.last; day++) {
            if (planned.days.has(day) && S.daysUsed(planned, day) > 90) return false;
        }
        return true;
    };
    const base = d("2026-01-01");
    for (let round = 0; round < 200; round++) {
        const trips = [];
        for (let i = next(2, 6); i > 0; i--) {
            const entry = base + next(0, 270);
            trips.push({ entry, exit: entry + next(0, 40) });
        }
        const known = S.ledger(trips);
        const length = next(1, 60);
        const notBefore = base + next(0, 300);
        const entry = S.earliestEntry(known, length, notBefore);
        assert.notEqual(entry, null);
        assert.equal(naiveAllowed(known, entry, length), true);
        if (entry > notBefore) assert.equal(naiveAllowed(known, entry - 1, length), false);
        assert.deepEqual(
            S.overstayDates(known),
            Array.from(known.days).sort((a, b) => a - b).filter((day) => S.daysUsed(known, day) > 90)
        );
    }
});
