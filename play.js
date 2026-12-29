// "Fold a box": each tap plays one fold. Every visit starts with a different box.
// Every box is a row of pictures in assets/fold/<name>/, FOLD pictures for each tap.
(function () {
  "use strict";
  var game = document.querySelector("[data-fold]");
  if (!game || !window.Promise || !window.IntersectionObserver) return;

  var FOLD = 18;
  var BOXES = [
    {
      name: "carton", title: "Regular carton", flat: "It travels flat to save space.",
      taps: [
        ["Open it out", "One sheet makes all four walls."],
        ["Close the base", "Short flaps first, then the long ones."],
        ["Stand it up", "Ready to pack."],
        ["Close the top", "Used for packing goods in bulk. Tape along the middle seals it."]
      ]
    },
    {
      name: "mailer", title: "Mailer box", flat: "It starts as a single sheet, cut to shape.",
      taps: [
        ["Raise the walls", "The corners fold in to hold the sides."],
        ["Fold in the sides", "Double walls make the sides strong."],
        ["Close the lid", "Used for online orders. It folds and locks, with no tape."]
      ]
    },
    {
      name: "tuck", title: "Tuck-end carton", flat: "Printed first, then cut, folded and glued.",
      taps: [
        ["Open it out", "One glued seam holds the shape."],
        ["Tuck in the base", "The flap slides inside, so no tape is needed."],
        ["Stand it up", "Ready to fill."],
        ["Tuck in the top", "Used for perfume, creams and other small products."]
      ]
    },
    {
      name: "shoe", title: "Shoe box", flat: "Two sheets: one for the base, one for the lid.",
      taps: [
        ["Fold the base", "The corner tabs tuck in behind the walls."],
        ["Fold the lid", "The lid is slightly bigger than the base, so it slides over."],
        ["Put the lid on", "Used for shoes. It stacks neatly on a shelf."]
      ]
    }
  ];

  var canvas = game.querySelector("canvas");
  var title = game.querySelector("[data-title]");
  var text = game.querySelector("[data-text]");
  var button = game.querySelector("button");
  var pen = canvas.getContext("2d");
  var still = window.matchMedia("(prefers-reduced-motion: reduce)");

  // phones get smaller pictures
  var small = Math.min(window.innerWidth, 620) * (window.devicePixelRatio || 1) <= 640 || window.innerWidth <= 700;
  if (small) { canvas.width = 620; canvas.height = 551; }

  var box, tap, busy = true, early, pictures; // early: tapped before the first picture arrived

  // Remembers which boxes this visitor has seen, so none repeats until all have been shown.
  function pick() {
    var seen = [];
    try { seen = JSON.parse(localStorage.getItem("boxes-seen")) || []; } catch (e) { /* private browsing */ }
    if (!Array.isArray(seen)) seen = [];
    if (box && seen.indexOf(box.name) < 0) seen.push(box.name);
    var left = BOXES.filter(function (b) { return seen.indexOf(b.name) < 0; });
    if (!left.length) {
      var last = seen[seen.length - 1];
      seen = [];
      left = BOXES.filter(function (b) { return b.name !== last; });
    }
    var next = left[Math.floor(Math.random() * left.length)];
    seen.push(next.name);
    try { localStorage.setItem("boxes-seen", JSON.stringify(seen)); } catch (e) { /* private browsing */ }
    return next;
  }

  function picture(i) {
    var mine = pictures;
    if (!mine[i]) {
      var src = "assets/fold/" + box.name + "/" + (small ? "small/" : "") + ("0" + i).slice(-2) + ".webp";
      mine[i] = new Promise(function (done, fail) {
        var img = new Image();
        img.onload = function () { done(img); };
        img.onerror = function () { mine[i] = undefined; fail(); }; // so the next tap tries again
        img.src = src;
      });
      mine[i].catch(function () {});
    }
    return mine[i];
  }

  function load(n) { // all pictures of one tap
    var all = [];
    if (n < box.taps.length) for (var i = n * FOLD; i <= (n + 1) * FOLD; i++) all.push(picture(i));
    return Promise.all(all);
  }

  function draw(img) {
    pen.clearRect(0, 0, canvas.width, canvas.height);
    pen.drawImage(img, 0, 0, canvas.width, canvas.height);
  }

  function say() {
    var done = tap === box.taps.length;
    title.textContent = box.title;
    text.textContent = tap ? box.taps[tap - 1][1] : box.flat;
    button.textContent = done ? "Try another box" : box.taps[tap][0];
    canvas.setAttribute("aria-label", box.title + (done ? ", folded" : tap ? ", partly folded" : ", lying flat"));
  }

  function start() {
    busy = true;
    early = false;
    box = pick();
    tap = 0;
    pictures = [];
    say();
    picture(0).then(function (img) {
      draw(img);
      busy = false;
      if (early) fold();
      else load(0).catch(function () {});
    }, function () { game.hidden = true; });
  }

  function fold() {
    if (busy) { early = true; return; }
    if (tap === box.taps.length) { start(); return; }
    busy = true;
    load(tap).then(function (imgs) {
      var begin;
      function finish() {
        draw(imgs[FOLD]);
        tap++;
        say();
        busy = false;
        load(tap).catch(function () {});
      }
      if (still.matches) { finish(); return; }
      requestAnimationFrame(function step(now) {
        if (begin === undefined) begin = now;
        var i = Math.round((now - begin) / 1100 * FOLD);
        if (i >= FOLD) { finish(); return; }
        draw(imgs[i]);
        requestAnimationFrame(step);
      });
    }, function () { busy = false; });
  }

  button.addEventListener("click", fold);
  canvas.addEventListener("click", fold);
  game.hidden = false;
  new IntersectionObserver(function (entries, watcher) { // the pictures load as the visitor gets close
    if (entries.some(function (entry) { return entry.isIntersecting; })) { watcher.disconnect(); start(); }
  }, { rootMargin: "100% 0px" }).observe(game);
})();

// The quiz: three questions at a time, picked at random. The first answer in each list is the right one.
(function () {
  "use strict";
  var quiz = document.querySelector("[data-quiz]");
  if (!quiz) return;

  var ROUND = 3;
  var QUESTIONS = [
    ["What makes corrugated board strong?", ["The wavy layer inside", "Extra glue", "A plastic film"], "The waves, called flutes, work like small arches and take the knocks."],
    ["How many wavy layers are in 5 ply board?", ["Two", "Three", "Five"], "Three flat sheets, with two wavy ones between them."],
    ["Which of these flutes is the thinnest?", ["F flute", "B flute", "E flute"], "F flute is about 0.8 mm high, thin enough for small retail boxes."],
    ["Which four inks print a full-colour photo?", ["Cyan, magenta, yellow, black", "Red, green, blue, white", "Red, yellow, green, black"], "Tiny dots of the four inks mix to make almost any colour."],
    ["How does gold foil stay on a box?", ["Heat and pressure", "Double-sided tape", "Magnets"], "A hot metal plate presses the foil onto the paper."],
    ["What does GSM tell you?", ["How heavy the paper is", "How big the box is", "How many colours are printed"], "Grams per square metre. A higher number means heavier paper."],
    ["What does an ISPM 15 stamp on a wooden pallet mean?", ["The wood was treated against pests", "The pallet is waterproof", "The load has been weighed"], "Many countries ask for it on wooden packaging from abroad."],
    ["What is moulded pulp mostly made from?", ["Recycled paper", "Foam", "Cotton"], "Paper is mixed with water, shaped in a mould and dried."]
  ];

  var step = quiz.querySelector("[data-step]");
  var title = quiz.querySelector("[data-title]");
  var list = quiz.querySelector("ul");
  var text = quiz.querySelector("[data-text]");
  var next = quiz.querySelector("[data-next]");
  var waiting = [], round, at, right;

  function shuffle(items) {
    var a = items.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1)), keep = a[i];
      a[i] = a[j];
      a[j] = keep;
    }
    return a;
  }

  function begin() {
    if (waiting.length < ROUND) { // all asked: mix them again, with the newest ones last
      var fresh = QUESTIONS.filter(function (q) { return waiting.indexOf(q) < 0 && (!round || round.indexOf(q) < 0); });
      waiting = waiting.concat(shuffle(fresh), round || []);
    }
    round = waiting.splice(0, ROUND);
    at = right = 0;
    ask();
  }

  function ask() {
    var question = round[at], answered = false;
    step.textContent = "Question " + (at + 1) + " of " + ROUND;
    title.textContent = question[0];
    text.textContent = "";
    next.hidden = true;
    list.hidden = false;
    list.textContent = "";
    shuffle(question[1]).forEach(function (answer) {
      var item = document.createElement("li"), button = document.createElement("button");
      button.type = "button";
      button.textContent = answer;
      button.addEventListener("click", function () {
        if (answered) return;
        answered = true;
        var good = answer === question[1][0];
        if (good) right++;
        list.querySelectorAll("button").forEach(function (b) {
          b.setAttribute("aria-disabled", "true");
          if (b.textContent === question[1][0]) b.className = "is-right";
        });
        if (!good) button.className = "is-wrong";
        text.textContent = (good ? "Correct. " : "Not quite. ") + question[2];
        next.textContent = at < ROUND - 1 ? "Next question" : "See your result";
        next.hidden = false;
      });
      item.appendChild(button);
      list.appendChild(item);
    });
  }

  next.addEventListener("click", function () {
    at++;
    if (at < ROUND) {
      ask();
    } else if (at === ROUND) {
      step.textContent = "Your result";
      title.textContent = right + " out of " + ROUND;
      list.hidden = true;
      text.textContent = right === ROUND ? "You know your packaging." : "Now you know a little more about packaging.";
      next.textContent = "Three more questions";
      return;
    } else {
      begin();
    }
    title.focus();
  });

  begin();
  quiz.hidden = false;
})();
