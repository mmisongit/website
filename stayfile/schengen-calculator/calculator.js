/* Page behaviour for the Schengen calculator. The counting itself lives in schengen.js. */
(function () {
    "use strict";

    var S = window.Schengen;
    var STORE = "stayfile.schengen.v1";
    var tripsBox = document.getElementById("trips");
    var checkInput = document.getElementById("check-date");
    var lengthInput = document.getElementById("plan-length");
    var fromInput = document.getElementById("plan-from");
    var out = document.getElementById("result");
    var planOut = document.getElementById("plan-result");
    var rowCount = 0;

    var dateFormat = new Intl.DateTimeFormat(undefined, { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
    function show(day) { return dateFormat.format(new Date(day * 86400000)); }
    function days(n) { return n + (n === 1 ? " day" : " days"); }

    function today() {
        var now = new Date();
        return S.parse(now.getFullYear() + "-" + String(now.getMonth() + 1).padStart(2, "0") + "-" + String(now.getDate()).padStart(2, "0"));
    }

    function el(tag, attrs, text) {
        var node = document.createElement(tag);
        Object.keys(attrs || {}).forEach(function (key) { node.setAttribute(key, attrs[key]); });
        if (text !== undefined) node.textContent = text;
        return node;
    }

    function addRow(entry, exit) {
        rowCount += 1;
        var id = "trip-" + rowCount;
        var row = el("fieldset", { class: "trip" });
        row.appendChild(el("legend", { class: "visually-hidden" }, "Trip"));

        [["entry", "Entry", entry], ["exit", "Exit", exit]].forEach(function (field) {
            var wrap = el("div", { class: "field" });
            wrap.appendChild(el("label", { for: id + "-" + field[0] }, field[1]));
            var input = el("input", { type: "date", id: id + "-" + field[0], "data-role": field[0], min: "2013-10-18", max: "2100-12-31" });
            if (field[2]) input.value = field[2];
            wrap.appendChild(input);
            row.appendChild(wrap);
        });

        var remove = el("button", { type: "button", class: "trip-remove", "aria-label": "Remove this trip" }, "Remove");
        remove.addEventListener("click", function () {
            row.remove();
            if (!tripsBox.querySelector(".trip")) addRow();
            update();
        });
        row.appendChild(remove);
        row.appendChild(el("p", { class: "trip-note", "data-role": "note" }));
        tripsBox.appendChild(row);
        return row;
    }

    /** Reads the rows, writes each row's note, and returns the valid trips. */
    function readTrips() {
        var trips = [];
        var saved = [];
        tripsBox.querySelectorAll(".trip").forEach(function (row) {
            var entryText = row.querySelector('[data-role="entry"]').value;
            var exitText = row.querySelector('[data-role="exit"]').value;
            var note = row.querySelector('[data-role="note"]');
            var entry = S.parse(entryText);
            var exit = S.parse(exitText);
            note.classList.remove("is-error");
            if (entryText || exitText) saved.push([entryText, exitText]);
            if (entry === null && exit === null) {
                note.textContent = "";
            } else if (entry === null || exit === null) {
                note.textContent = "Add both dates.";
            } else if (exit < entry) {
                note.textContent = "The exit date is before the entry date.";
                note.classList.add("is-error");
            } else {
                note.textContent = days(exit - entry + 1);
                trips.push({ entry: entry, exit: exit });
            }
        });
        return { trips: trips, saved: saved };
    }

    function line(parent, cls, text) {
        var p = el("p", { class: cls }, text);
        parent.appendChild(p);
        return p;
    }

    function drawStrip(parent, book, result) {
        var strip = el("div", { class: "strip", "aria-hidden": "true" });
        for (var day = result.from; day <= result.to; day++) {
            strip.appendChild(el("span", book.days.has(day) ? { class: "on" } : {}));
        }
        parent.appendChild(strip);
        var ends = el("div", { class: "strip-ends", "aria-hidden": "true" });
        ends.appendChild(el("span", {}, show(result.from)));
        ends.appendChild(el("span", {}, show(result.to)));
        parent.appendChild(ends);
    }

    function update() {
        var read = readTrips();
        var book = S.ledger(read.trips);
        var check = S.parse(checkInput.value);
        if (check === null) { check = today(); checkInput.value = S.format(check); }

        var result = S.evaluate(book, check);
        out.textContent = "";

        var head = el("div", { class: "tally" + (result.over ? " is-over" : "") });
        var used = el("p", { class: "tally-used" });
        used.appendChild(el("strong", {}, String(result.used)));
        used.appendChild(document.createTextNode(" of 90 days used"));
        head.appendChild(used);
        line(head, "tally-left", result.over ? days(-result.left) + " over the limit" : days(result.left) + " left");
        out.appendChild(head);

        var bar = el("div", { class: "bar" + (result.over ? " is-over" : ""), role: "img", "aria-label": result.used + " of 90 days used" });
        var fill = el("span");
        fill.style.width = Math.min(100, (result.used / 90) * 100) + "%";
        bar.appendChild(fill);
        out.appendChild(bar);

        line(out, "period", "Counted period: " + show(result.from) + " to " + show(result.to) + " (180 days)");
        drawStrip(out, book, result);

        var over = S.overstayDates(book);
        if (over.length) {
            line(out, "alert", "These trips break the rule on " + days(over.length) + ", first on " + show(over[0]) + ".");
        }

        var facts = el("ul", { class: "facts" });
        var latest = S.latestExit(book, check);
        var next = null;
        if (latest !== null) {
            facts.appendChild(el("li", {}, "Staying from " + show(check) + ", you can remain until " + show(latest) + " (" + days(latest - check + 1) + ")."));
        } else {
            next = S.earliestEntry(book, 1, check);
            facts.appendChild(el("li", {}, next === null
                ? "You cannot be in the Schengen area on " + show(check) + "."
                : "You cannot be in the Schengen area on " + show(check) + ". The first possible day is " + show(next) + "."));
        }
        var full = S.earliestEntry(book, 90, check);
        if (full !== null && full !== check && full !== next) {
            facts.appendChild(el("li", {}, "A full 90-day stay is possible again from " + show(full) + "."));
        }
        out.appendChild(facts);

        var from = S.parse(fromInput.value);
        var length = parseInt(lengthInput.value, 10);
        planOut.textContent = "";
        planOut.classList.remove("is-error");
        if (lengthInput.value !== "") {
            if (!(length >= 1 && length <= 90)) {
                planOut.textContent = "Enter a length from 1 to 90 days.";
                planOut.classList.add("is-error");
            } else {
                var start = S.earliestEntry(book, length, from === null ? check : from);
                planOut.textContent = start === null
                    ? "No start date fits in the next 400 days with these trips."
                    : "Earliest entry: " + show(start) + ". Leave by " + show(start + length - 1) + ".";
            }
        }

        try {
            localStorage.setItem(STORE, JSON.stringify({ trips: read.saved, length: lengthInput.value }));
        } catch (error) { /* private window or blocked storage: the page still works */ }
    }

    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(STORE)); } catch (error) { saved = null; }
    if (saved && Array.isArray(saved.trips) && saved.trips.length) {
        saved.trips.slice(0, 60).forEach(function (t) { addRow(String(t[0] || ""), String(t[1] || "")); });
        if (typeof saved.length === "string") lengthInput.value = saved.length;
    } else {
        addRow();
    }
    checkInput.value = S.format(today());

    document.getElementById("add-trip").addEventListener("click", function () {
        addRow().querySelector("input").focus();
        update();
    });
    document.getElementById("clear-trips").addEventListener("click", function () {
        tripsBox.textContent = "";
        addRow();
        lengthInput.value = "";
        fromInput.value = "";
        checkInput.value = S.format(today());
        update();
    });
    document.getElementById("calculator").addEventListener("input", update);
    update();
})();
