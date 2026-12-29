/* Gempack Enterprises website script. Every page loads this one file.
   1. Menus   2. Footer year   3. Fade-up on scroll   4. Moving pictures
   5. Finishes: arrows   6. Quote form   7. Fold a box   8. Quiz */

(function () {
  "use strict";

  /* 1. Menus --------------------------------------------------------------- */
  var menuButton = document.querySelector(".menu-button");
  var nav = document.querySelector(".site-nav");

  function setMenu(open) {
    menuButton.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("is-open", open);
  }

  if (menuButton && nav) {
    menuButton.addEventListener("click", function () {
      setMenu(menuButton.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setMenu(false);
        menuButton.focus();
      }
    });
    // Close the menu after choosing a link, or when tabbing past the end of it.
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenu(false);
    });
    nav.addEventListener("focusout", function (event) {
      if (event.relatedTarget && !event.relatedTarget.closest(".site-header")) setMenu(false);
    });
  }

  // The list of products under "Products": opens on click, or when a mouse is over it.
  var menuItem = document.querySelector(".has-menu");
  if (menuItem) {
    var subButton = menuItem.querySelector(".sub-button");
    var wide = window.matchMedia("(min-width: 900px)");
    var setSubMenu = function (open) {
      menuItem.classList.toggle("is-open", open);
      subButton.setAttribute("aria-expanded", String(open));
    };
    subButton.addEventListener("click", function () {
      setSubMenu(!menuItem.classList.contains("is-open"));
    });
    menuItem.addEventListener("pointerenter", function (event) {
      if (event.pointerType === "mouse" && wide.matches) setSubMenu(true);
    });
    menuItem.addEventListener("pointerleave", function (event) {
      if (event.pointerType === "mouse" && wide.matches) setSubMenu(false);
    });
    menuItem.addEventListener("click", function (event) {
      if (event.target.closest(".sub-menu a")) setSubMenu(false);
    });
    menuItem.addEventListener("focusout", function (event) {
      if (wide.matches && event.relatedTarget && !menuItem.contains(event.relatedTarget)) setSubMenu(false);
    });
    document.addEventListener("click", function (event) {
      if (wide.matches && !menuItem.contains(event.target)) setSubMenu(false);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && wide.matches && menuItem.classList.contains("is-open")) {
        if (menuItem.contains(document.activeElement)) subButton.focus();
        setSubMenu(false);
      }
    });
  }

  // "Skip to content" link for keyboard users.
  var skipLink = document.querySelector(".skip-link");
  if (skipLink) {
    skipLink.addEventListener("click", function (event) {
      event.preventDefault();
      document.getElementById("main").focus();
    });
  }

  /* 2. Footer year --------------------------------------------------------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* 3. Fade-up on scroll --------------------------------------------------- */
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if ("IntersectionObserver" in window && !reduceMotion) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px" });

    document.querySelectorAll("main .section > *, main .item, main .cta .container").forEach(function (el) {
      // Leave anything already on the first screen alone, so it never flickers.
      if (el.getBoundingClientRect().top > window.innerHeight) {
        el.classList.add("fade");
        observer.observe(el);
      }
    });
  }

  /* 4. Moving pictures -----------------------------------------------------
     Each .film has numbered pictures in assets/film/<name>/. The further you
     scroll through its .stage, the later the picture. Phones load small ones.
     With data-hd there is also an extra sharp set in hd/: when the scrolling
     stops, the one picture on the screen is swapped for its sharp version. */
  if (document.documentElement.classList.contains("motion")) {
    document.querySelectorAll(".film").forEach(function (film) {
      var stage = film.closest(".stage");
      var pin = stage.querySelector(".stage-pin");
      var captions = stage.querySelectorAll(".caption");
      var count = Number(film.dataset.frames);
      var turns = film.hasAttribute("data-turn"); // a full turn, so the last picture leads back to the first
      var folder = "assets/film/" + film.dataset.film + (window.innerWidth <= 700 ? "/small/" : "/");
      var canvas = document.createElement("canvas");
      var pen = canvas.getContext("2d");
      var frames = [];
      var shown = -1, now = 0, goal = 0, dragged = 0, running = false, started = false;
      var hd = film.hasAttribute("data-hd") ? [] : null, pause;
      canvas.setAttribute("aria-hidden", "true");

      function progress() {
        var room = stage.offsetHeight - pin.offsetHeight;
        return Math.min(1, Math.max(0, (pin.offsetTop) / Math.max(1, room)));
      }
      // The picture we want, or the nearest one that has already arrived.
      function nearest(n) {
        for (var d = 0; d < count; d++) {
          if (frames[n - d]) return n - d;
          if (frames[n + d]) return n + d;
        }
        return -1;
      }
      function wanted() {
        var n = Math.round(now);
        return turns ? ((n % count) + count) % count : Math.min(count - 1, Math.max(0, n));
      }
      function draw() {
        var n = nearest(wanted());
        if (n < 0 || n === shown) return;
        if (!canvas.width || canvas.width !== frames[n].naturalWidth) {
          canvas.width = frames[n].naturalWidth;
          canvas.height = frames[n].naturalHeight;
        }
        pen.clearRect(0, 0, canvas.width, canvas.height);
        pen.drawImage(frames[n], 0, 0);
        shown = n;
        film.classList.add("is-ready");
        rest();
      }
      // The scrolling has stopped: fetch the sharp version of the picture on the screen.
      function rest() {
        clearTimeout(pause);
        if (!hd || running || shown !== wanted() || film.clientWidth * (window.devicePixelRatio || 1) <= canvas.width) return;
        pause = setTimeout(function () {
          var n = shown;
          if (!hd[n]) {
            hd[n] = new Image();
            hd[n].src = "assets/film/" + film.dataset.film + "/hd/" + (n < 10 ? "0" : "") + n + ".webp";
          }
          hd[n].decode().then(function () {
            if (running || shown !== n) return;
            canvas.width = hd[n].naturalWidth;
            canvas.height = hd[n].naturalHeight;
            pen.drawImage(hd[n], 0, 0);
          }, function () { hd[n] = undefined; }); // so it is tried again next time
        }, 150);
      }
      function tick() {
        // Catch up smoothly, but never so fast that a fall or a bounce is skipped.
        now += Math.max(-1.3, Math.min(1.3, (goal - now) * 0.16));
        if (Math.abs(goal - now) < 0.05) now = goal;
        draw();
        running = now !== goal;
        if (running) requestAnimationFrame(tick);
        else rest();
      }
      function update() {
        var p = progress();
        captions.forEach(function (caption) {
          caption.classList.toggle("is-on", p >= Number(caption.dataset.from) && p <= Number(caption.dataset.to));
        });
        film.style.setProperty("--p", p.toFixed(3));
        stage.classList.toggle("is-moving", p > 0.06 && p < 0.94);
        goal = p * (turns ? count * 0.75 : count - 1) + dragged;
        if (!running) { running = true; requestAnimationFrame(tick); }
      }
      function load() {
        if (started) return;
        started = true;
        film.appendChild(canvas);
        // Every eighth picture first, then the ones between, so it moves early on.
        var order = [];
        [8, 4, 2, 1].forEach(function (step) {
          for (var i = 0; i < count; i += step) if (order.indexOf(i) < 0) order.push(i);
        });
        var next = function () {
          if (!order.length) return;
          var i = order.shift();
          var picture = new Image();
          picture.onload = function () { frames[i] = picture; draw(); next(); };
          picture.onerror = next;
          picture.src = folder + (i < 10 ? "0" : "") + i + ".webp";
        };
        for (var k = 0; k < 6; k++) next();
      }

      if (turns) {
        var from = null;
        canvas.addEventListener("pointerdown", function (event) { from = event.clientX; canvas.setPointerCapture(event.pointerId); });
        canvas.addEventListener("pointermove", function (event) {
          if (from === null) return;
          dragged += (event.clientX - from) / canvas.clientWidth * count;
          from = event.clientX;
          update();
        });
        ["pointerup", "pointercancel"].forEach(function (name) { canvas.addEventListener(name, function () { from = null; }); });
      }
      window.addEventListener("scroll", update, { passive: true });
      window.addEventListener("resize", update);
      update();
      // Load the pictures once the stage is about to come into view.
      new IntersectionObserver(function (entries) { if (entries[0].isIntersecting) load(); }, { rootMargin: "120% 0px" }).observe(stage);
    });
  }

  /* 5. Finishes: the two arrow buttons -------------------------------------- */
  document.querySelectorAll("[data-shelf]").forEach(function (button) {
    button.addEventListener("click", function () {
      var shelf = button.parentNode.previousElementSibling;
      shelf.scrollBy({ left: Number(button.dataset.shelf) * (shelf.firstElementChild.offsetWidth + 16), behavior: reduceMotion ? "auto" : "smooth" });
    });
  });

  /* 6. Quote form ---------------------------------------------------------- */
  var form = document.getElementById("quote-form");
  if (!form) return;

  var WHATSAPP_NUMBER = "919559993664";
  var EMAIL = "hamza.gempack@gmail.com";

  var submitButton = form.querySelector("[type=submit]");
  var problemBox = document.getElementById("form-problem");
  var thanksBox = document.getElementById("form-thanks");
  var hasTriedToSend = false;

  // Choose the product when the address ends with, for example, ?product=rigid-boxes
  var wanted = new URLSearchParams(window.location.search).get("product");
  if (wanted) {
    Array.prototype.forEach.call(form.elements.product.options, function (option) {
      if (option.dataset.product === wanted) form.elements.product.value = option.value;
    });
  }

  // The description box shows only for "Other". While hidden it is switched off, so it is not sent.
  var otherBox = document.getElementById("other-product-box");
  otherBox.querySelector("label").textContent = "What do you need?";
  function isOther() { return form.elements.product.value === "Other"; }
  function showOtherBox() {
    otherBox.hidden = !isOther();
    form.elements.other_product.disabled = !isOther();
  }
  showOtherBox();
  form.elements.product.addEventListener("change", showOtherBox);
  window.addEventListener("pageshow", showOtherBox); // The browser may refill the form after "Back".

  form.noValidate = true; // Use the messages below instead of the browser's own.

  function digitsIn(text) { return text.replace(/\D/g, ""); }

  function checkSize(value) {
    if (!value) return "";
    return /^\d+([.,]\d+)?$/.test(value) && parseFloat(value.replace(",", ".")) > 0
      ? "" : "Use numbers only, in mm.";
  }

  // One rule per field. Each returns an error message, or "" when all is well.
  var rules = {
    product: function (v) { return v ? "" : "Choose a product."; },
    other_product: function (v) { return v || !isOther() ? "" : "Tell us what you need."; },
    length_mm: checkSize,
    width_mm: checkSize,
    height_mm: checkSize,
    quantity: function (v) {
      if (!v) return "Enter the quantity you need. A rough number is fine.";
      return /^[\d\s,.]+$/.test(v) && Number(digitsIn(v)) > 0 ? "" : "Enter the quantity as a number, for example 5000.";
    },
    country: function (v) { return v ? "" : "Enter the country we would ship to."; },
    name: function (v) { return v ? "" : "Enter your name."; },
    email: function (v) {
      if (!v) return "Enter your email address so we can reply.";
      return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v) ? "" : "Check the email address. It should look like name@company.com.";
    },
    whatsapp: function (v) {
      if (!v) return "";
      var count = digitsIn(v).length;
      return /^[+\d\s().-]+$/.test(v) && count >= 8 && count <= 15
        ? "" : "Check the number. Include the country code, for example +44 7700 900123.";
    }
  };

  function validate(name) {
    var field = form.elements[name];
    var message = rules[name](field.value.trim());
    document.getElementById(field.id + "-error").textContent = message;
    if (message) field.setAttribute("aria-invalid", "true");
    else field.removeAttribute("aria-invalid");
    return !message;
  }

  Object.keys(rules).forEach(function (name) {
    // After the first attempt, messages update as the visitor corrects a field.
    form.elements[name].addEventListener("input", function () {
      if (hasTriedToSend) validate(name);
    });
  });

  // The enquiry as plain text, for the WhatsApp and email fallback.
  function enquiryText() {
    var value = function (name) { return form.elements[name].value.trim(); };
    var size = [value("length_mm"), value("width_mm"), value("height_mm")];
    var lines = [
      ["Product", value("product")],
      ["Details", isOther() ? value("other_product") : ""],
      ["Size L x W x H (mm)", size.some(Boolean) ? size.map(function (s) { return s || "?"; }).join(" x ") : ""],
      ["Ply", value("ply")],
      ["Quantity", value("quantity")],
      ["Destination country", value("country")],
      ["Shipping term", value("shipping_term")],
      ["Name", value("name")],
      ["Company", value("company")],
      ["Email", value("email")],
      ["WhatsApp", value("whatsapp")],
      ["Message", value("message")]
    ];
    return "Hello Gempack Enterprises, I would like a quote for packaging.\n\n" + lines
      .filter(function (line) { return line[1]; })
      .map(function (line) { return line[0] + ": " + line[1]; })
      .join("\n");
  }

  function showProblem() {
    var text = encodeURIComponent(enquiryText());
    document.getElementById("problem-whatsapp").href = "https://wa.me/" + WHATSAPP_NUMBER + "?text=" + text;
    document.getElementById("problem-email").href =
      "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Quote request") + "&body=" + text;
    problemBox.hidden = false;
    problemBox.focus();
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    hasTriedToSend = true;
    problemBox.hidden = true;

    var invalid = Object.keys(rules).filter(function (name) { return !validate(name); });
    if (invalid.length) {
      form.elements[invalid[0]].focus();
      return;
    }

    submitButton.disabled = true;
    submitButton.textContent = "Sending…";

    fetch(form.action, {
      method: "POST",
      body: new FormData(form),
      headers: { Accept: "application/json" }
    }).then(function (response) {
      if (!response.ok) throw new Error("Form service replied " + response.status);
      form.hidden = true;
      thanksBox.hidden = false;
      thanksBox.focus();
      thanksBox.scrollIntoView({ block: "center" });
    }).catch(showProblem).finally(function () {
      submitButton.disabled = false;
      submitButton.textContent = "Send my request";
    });
  });
})();

/* 7. Fold a box ------------------------------------------------------------ */
// Each tap plays one fold. Every visit starts with a different box.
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

/* 8. Quiz ------------------------------------------------------------------ */
// Three questions at a time, picked at random. The first answer in each list is the right one.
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
