/* Gempack Enterprises website script. Every page loads this one file.
   1. Menus   2. Footer year   3. Fade-up on scroll   4. Quote form */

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
     scroll through its .stage, the later the picture. Phones load small ones. */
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
      function draw() {
        var n = Math.round(now);
        n = nearest(turns ? ((n % count) + count) % count : Math.min(count - 1, Math.max(0, n)));
        if (n < 0 || n === shown) return;
        if (!canvas.width || canvas.width !== frames[n].naturalWidth) {
          canvas.width = frames[n].naturalWidth;
          canvas.height = frames[n].naturalHeight;
        }
        pen.clearRect(0, 0, canvas.width, canvas.height);
        pen.drawImage(frames[n], 0, 0);
        shown = n;
        film.classList.add("is-ready");
      }
      function tick() {
        // Catch up smoothly, but never so fast that a fall or a bounce is skipped.
        now += Math.max(-1.3, Math.min(1.3, (goal - now) * 0.16));
        if (Math.abs(goal - now) < 0.05) now = goal;
        draw();
        running = now !== goal;
        if (running) requestAnimationFrame(tick);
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
          picture.onload = function () { frames[i] = picture; shown = -1; draw(); next(); };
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
