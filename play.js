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

  var box, tap, busy = true, moving, early, pictures; // early: tapped before the first picture arrived
  var sharp; // on sharp screens a box at rest gets an extra large picture, from the hd folder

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

  function picture(number, large) {
    var mine = pictures;
    var i = (large ? "hd/" : "") + ("0" + number).slice(-2);
    if (!mine[i]) {
      var src = "assets/fold/" + box.name + "/" + i + ".webp";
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
    if (sharp && all.length) picture((n + 1) * FOLD, true);
    return Promise.all(all);
  }

  function rest() { // swap in the extra large picture, unless the box is already moving on
    if (!sharp) return;
    var mine = pictures, at = tap;
    picture(tap * FOLD, true).then(function (img) {
      if (pictures === mine && tap === at && !moving) draw(img);
    }, function () {});
  }

  function draw(img) {
    pen.imageSmoothingQuality = "high";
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
    pictures = {};
    sharp = canvas.clientWidth * (window.devicePixelRatio || 1) > 900;
    if (sharp && canvas.width !== 1800) { canvas.width = 1800; canvas.height = 1600; }
    say();
    picture(0).then(function (img) {
      draw(img);
      rest();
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
      moving = true;
      function finish() {
        draw(imgs[FOLD]);
        moving = false;
        tap++;
        rest();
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
    // Board and paper
    ["What makes corrugated board strong?", ["The wavy layer inside", "Extra glue", "A plastic film"], "The waves, called flutes, work like small arches and take the knocks."],
    ["How many wavy layers are in 5 ply board?", ["Two", "Three", "Five"], "Three flat sheets, with two wavy ones between them."],
    ["What was corrugated paper first used for?", ["Lining tall hats", "Wrapping fish", "Building walls"], "It was patented in England in 1856. Boxes came years later."],
    ["What does the BF of paper tell you?", ["How strong it is for its weight", "How bright it is", "How thick it is"], "BF is burst factor: the pressure needed to burst the paper, compared with its weight. Higher is stronger."],
    ["What does GSM tell you?", ["How heavy the paper is", "How big the box is", "How many colours are printed"], "Grams per square metre. A higher number means heavier paper."],
    ["What does the word kraft mean in kraft paper?", ["Strength, in German", "Brown, in Dutch", "Handmade, in English"], "The kraft process keeps the wood fibres long, and long fibres make strong paper."],
    ["Where was paper invented, about 2,000 years ago?", ["China", "Egypt", "Italy"], "Egypt had papyrus, which is strips of reed pressed together. Paper is made from loose fibres."],
    ["What is moulded pulp mostly made from?", ["Recycled paper", "Foam", "Cotton"], "Paper is mixed with water, shaped in a mould and dried."],
    ["What holds the fibres in paper together?", ["They bond as they dry", "Glue", "Tiny stitches"], "Wet fibres grip each other as the water leaves. Moulded pulp holds its shape the same way."],
    ["What is the FSC about?", ["Responsible forestry", "Food safety", "Freight costs"], "It is the Forest Stewardship Council. Our paper and board come from FSC-certified suppliers."],
    // Printing
    ["Which printing method works like a rubber stamp?", ["Flexo", "Screen", "Digital"], "A soft, raised plate presses ink onto the board. It is a common way to print cartons."],
    ["In screen printing, how does the ink reach the paper?", ["Through a fine mesh", "From tiny jets", "From a hot metal plate"], "The ink is pushed through the open parts of the mesh. It gives thick, strong colour."],
    ["How does gold foil stay on a box?", ["Heat and pressure", "Double-sided tape", "Magnets"], "A hot metal plate presses the foil onto the paper."],
    ["Which four inks print a full-colour photo?", ["Cyan, magenta, yellow, black", "Red, green, blue, white", "Red, yellow, green, black"], "Tiny dots of the four inks mix to make almost any colour."],
    ["What is a dieline?", ["A flat outline of the box", "A strip of glue", "A row of test colours"], "It shows where the board is cut and where it folds. Your design is laid out on it."],
    // Export, and us
    ["What does an ISPM 15 stamp on a wooden pallet mean?", ["The wood was treated against pests", "The pallet is waterproof", "The load has been weighed"], "Many countries ask for it on wooden packaging from abroad."],
    ["With an FOB price, who pays for the sea freight?", ["The buyer", "The supplier", "The port"], "FOB covers the goods up to loading on the ship. We also quote CIF, which includes the sea freight."],
    ["With a letter of credit, who promises to pay the supplier?", ["The buyer's bank", "The shipping line", "The customs office"], "The bank pays once the shipping papers are in order. We accept an irrevocable LC at sight."],
    ["What can weaken a carton most on a long sea journey?", ["Damp air", "Darkness", "Engine noise"], "Paper soaks up moisture. In very humid air a carton can lose half its stacking strength."],
    ["How many boxes can Gempack make in a day?", ["50,000", "5,000", "500"], "Our 60,000 sq ft plant in Unnao, India, makes 4,000 shipping cartons a day too."],
    ["How long does a Gempack order take, once confirmed?", ["15 to 18 days", "6 to 8 weeks", "3 months"], "That is our lead time to make your order. Shipping time comes on top."]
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
