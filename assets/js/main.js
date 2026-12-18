/* WallsFX site script — no dependencies.
   All prices shown on this site are ILLUSTRATIVE and randomly generated in the browser.
   To show real quotes, replace `tick()` with a feed from your price provider. */
(function () {
  "use strict";

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var RM = reduce.matches;
  var DPR = Math.min(window.devicePixelRatio || 1, 2);
  var css = getComputedStyle(document.documentElement);
  var C = {
    accent: (css.getPropertyValue("--accent") || "#1fe08f").trim(),
    down: (css.getPropertyValue("--down") || "#ff5c63").trim(),
    line: "rgba(255,255,255,0.07)",
    muted: "#7d8894"
  };

  /* ---------- Shared illustrative price model ---------- */
  var MARKETS = [
    { sym: "EUR/USD", px: 1.1724, dp: 4, vol: 0.00012 },
    { sym: "GBP/USD", px: 1.3412, dp: 4, vol: 0.00015 },
    { sym: "XAU/USD", px: 4128.5, dp: 2, vol: 0.9 },
    { sym: "US30", px: 47215, dp: 0, vol: 9 },
    { sym: "NAS100", px: 25340, dp: 0, vol: 6 },
    { sym: "OIL", px: 62.4, dp: 2, vol: 0.03 }
  ];
  MARKETS.forEach(function (m) { m.open = m.px; });
  function fmt(n, dp) {
    return n.toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp });
  }
  function tick() {
    MARKETS.forEach(function (m) {
      var drift = (m.open - m.px) * 0.02; // mean-revert so values stay plausible
      m.px = Math.max(0, m.px + drift + (Math.random() - 0.5) * 2 * m.vol);
    });
  }
  function chg(m) { var c = ((m.px - m.open) / m.open) * 100; return Math.abs(c) < 0.005 ? 0 : c; }

  /* ---------- Ticker ---------- */
  var track = document.querySelector(".ticker__track");
  function renderTicker() {
    if (!track) return;
    var html = MARKETS.map(function (m) {
      var c = chg(m), up = c >= 0;
      return '<span class="ticker__item"><span class="ticker__sym">' + m.sym + '</span>' +
        '<span class="ticker__px num">' + fmt(m.px, m.dp) + '</span>' +
        '<span class="ticker__chg num ' + (up ? "up" : "down") + '">' + (up ? "▲ +" : "▼ ") + c.toFixed(2) + '%</span></span>';
    }).join("");
    // Duplicate once for a seamless loop; the copy is hidden from screen readers.
    track.innerHTML = '<span style="display:flex">' + html + '</span><span style="display:flex" aria-hidden="true">' + html + "</span>";
  }
  renderTicker();
  if (!RM) setInterval(function () { tick(); renderTicker(); updateMock(); }, 2200);

  /* ---------- Nav ---------- */
  var nav = document.querySelector(".nav");
  var toggle = document.querySelector(".nav__toggle");
  var menu = document.getElementById("mobile-menu");
  function onScroll() { if (nav) nav.classList.toggle("is-scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  function setMenu(open) {
    if (!toggle || !menu) return;
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    menu.classList.toggle("is-open", open);
    menu.toggleAttribute("inert", !open);
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("menu-open", open);
    if (open) { var first = menu.querySelector("a"); if (first) first.focus(); }
  }
  if (toggle && menu) {
    menu.setAttribute("inert", "");
    toggle.addEventListener("click", function () { setMenu(toggle.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") { setMenu(false); toggle.focus(); }
    });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    window.addEventListener("resize", function () { if (window.innerWidth >= 960) setMenu(false); });
  }

  /* ---------- Reveal + counters ---------- */
  function countUp(el) {
    var to = parseFloat(el.getAttribute("data-count"));
    var dp = parseInt(el.getAttribute("data-dp") || "0", 10);
    if (RM) { el.textContent = fmt(to, dp); return; }
    var t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur);
      var e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(to * e, dp);
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var revealEls = document.querySelectorAll(".reveal");
  document.querySelectorAll("[data-stagger]").forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) { c.style.setProperty("--i", i); });
  });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add("is-in");
        en.target.querySelectorAll("[data-count]").forEach(countUp);
        if (en.target.hasAttribute("data-count")) countUp(en.target);
        io.unobserve(en.target);
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
    document.querySelectorAll("[data-count]").forEach(function (el) { if (!el.closest(".reveal")) io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ---------- Card glow follows pointer ---------- */
  document.querySelectorAll(".card--glow").forEach(function (card) {
    card.addEventListener("pointermove", function (e) {
      var r = card.getBoundingClientRect();
      card.style.setProperty("--mx", (e.clientX - r.left) + "px");
      card.style.setProperty("--my", (e.clientY - r.top) + "px");
    });
  });

  /* ---------- Magnetic primary buttons (fine pointers only) ---------- */
  if (!RM && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.querySelectorAll("[data-magnetic]").forEach(function (btn) {
      btn.addEventListener("pointermove", function (e) {
        var r = btn.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) * 0.25;
        var y = (e.clientY - r.top - r.height / 2) * 0.35;
        btn.style.transform = "translate(" + x + "px," + y + "px)";
      });
      btn.addEventListener("pointerleave", function () { btn.style.transform = ""; });
    });
  }

  /* ---------- Canvas helpers ---------- */
  function fitCanvas(cv) {
    var r = cv.getBoundingClientRect();
    var w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height));
    if (cv.width !== w * DPR || cv.height !== h * DPR) { cv.width = w * DPR; cv.height = h * DPR; }
    var ctx = cv.getContext("2d");
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    return { ctx: ctx, w: w, h: h };
  }
  function walk(n, start, vol, bias) {
    var a = [start];
    for (var i = 1; i < n; i++) a.push(a[i - 1] + (Math.random() - 0.5 + (bias || 0)) * vol);
    return a;
  }
  function candles(n, start, vol, bias) {
    var out = [], last = start;
    for (var i = 0; i < n; i++) out.push(last = nextCandle(last, vol, bias));
    return out.map(function (c) { return c; });
  }
  function nextCandle(prev, vol, bias) {
    var o = typeof prev === "number" ? prev : prev.c;
    var c = o + (Math.random() - 0.5 + (bias || 0)) * vol;
    var h = Math.max(o, c) + Math.random() * vol * 0.6;
    var l = Math.min(o, c) - Math.random() * vol * 0.6;
    return { o: o, c: c, h: h, l: l };
  }
  // Run a draw loop only while the element is on screen and the tab is visible.
  function loopWhenVisible(el, frame) {
    var visible = false, raf = 0;
    function run(t) { frame(t); raf = requestAnimationFrame(run); }
    function start() { if (!raf && visible && !document.hidden) raf = requestAnimationFrame(run); }
    function stop() { cancelAnimationFrame(raf); raf = 0; }
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; visible ? start() : stop(); }).observe(el);
    } else { visible = true; start(); }
    document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });
  }

  /* ---------- Hero chart: candles + glowing price lines, with parallax ---------- */
  var hero = document.getElementById("hero-canvas");
  if (hero) {
    var hc = candles(70, 100, 2.4, 0.04);
    var lineA = walk(120, 60, 1.6, 0.03), lineB = walk(120, 40, 1.2, 0.02);
    var scrollY = 0, px = 0, py = 0, tx = 0, ty = 0, last = 0, shift = 0;
    window.addEventListener("scroll", function () { scrollY = window.scrollY; }, { passive: true });
    if (!RM) window.addEventListener("pointermove", function (e) {
      tx = (e.clientX / window.innerWidth - 0.5) * 2; ty = (e.clientY / window.innerHeight - 0.5) * 2;
    }, { passive: true });

    var drawHero = function (t) {
      var f = fitCanvas(hero), ctx = f.ctx, w = f.w, h = f.h;
      px += (tx - px) * 0.04; py += (ty - py) * 0.04;
      if (!RM && t - last > 900) { // new candle roughly every second
        last = t;
        hc.push(nextCandle(hc[hc.length - 1], 2.4, 0.04)); hc.shift();
        lineA.push(lineA[lineA.length - 1] + (Math.random() - 0.47) * 1.6); lineA.shift();
        lineB.push(lineB[lineB.length - 1] + (Math.random() - 0.48) * 1.2); lineB.shift();
        shift = 1;
      }
      shift *= 0.9;
      ctx.clearRect(0, 0, w, h);
      var mobile = w < 760;

      // Layer 1 (far): faint price lines, slowest parallax
      function drawLine(arr, color, alpha, depth, yBase, amp) {
        var min = Math.min.apply(null, arr), max = Math.max.apply(null, arr), rng = max - min || 1;
        var ox = px * 14 * depth, oy = py * 10 * depth - scrollY * 0.12 * depth;
        ctx.save();
        ctx.globalAlpha = alpha; ctx.strokeStyle = color; ctx.lineWidth = 1.5;
        ctx.shadowColor = color; ctx.shadowBlur = 14;
        ctx.beginPath();
        for (var i = 0; i < arr.length; i++) {
          var x = (i / (arr.length - 1)) * (w + 80) - 40 + ox;
          var y = yBase - ((arr[i] - min) / rng) * amp + oy;
          i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
        }
        ctx.stroke(); ctx.restore();
      }
      drawLine(lineB, C.accent, 0.18, 0.4, h * 0.78, h * 0.35);
      drawLine(lineA, "#8ff5c6", 0.22, 0.7, h * 0.7, h * 0.45);

      // Layer 2 (near): candlesticks on the right side
      var areaX = mobile ? 0 : w * 0.5, areaW = w - areaX;
      var n = mobile ? 34 : hc.length;
      var data = hc.slice(-n);
      var hi = -Infinity, lo = Infinity;
      data.forEach(function (c) { if (c.h > hi) hi = c.h; if (c.l < lo) lo = c.l; });
      var rng = hi - lo || 1, top = h * (mobile ? 0.52 : 0.2), bot = h * (mobile ? 0.94 : 0.82);
      var cw = areaW / n, bw = Math.max(2, cw * 0.55);
      var depth = 1.2, ox = px * 22 * depth + shift * cw, oy = py * 14 * depth - scrollY * 0.22;
      ctx.save();
      ctx.globalAlpha = mobile ? 0.35 : 0.85;
      data.forEach(function (c, i) {
        var x = areaX + i * cw + cw / 2 + ox;
        var y = function (v) { return bot - ((v - lo) / rng) * (bot - top) + oy; };
        var up = c.c >= c.o, col = up ? C.accent : C.down;
        var fade = Math.min(1, (i + 1) / (n * 0.35));
        ctx.globalAlpha = (mobile ? 0.35 : 0.85) * fade;
        ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(x, y(c.h)); ctx.lineTo(x, y(c.l)); ctx.stroke();
        var y1 = y(Math.max(c.o, c.c)), y2 = y(Math.min(c.o, c.c));
        ctx.fillRect(x - bw / 2, y1, bw, Math.max(1, y2 - y1));
      });
      // Last price marker
      var lastC = data[data.length - 1];
      var ly = bot - ((lastC.c - lo) / rng) * (bot - top) + oy;
      ctx.globalAlpha = mobile ? 0.25 : 0.6; ctx.setLineDash([4, 6]); ctx.strokeStyle = C.accent;
      ctx.beginPath(); ctx.moveTo(areaX + ox, ly); ctx.lineTo(w, ly); ctx.stroke();
      ctx.setLineDash([]); ctx.globalAlpha = 1;
      ctx.fillStyle = C.accent; ctx.shadowColor = C.accent; ctx.shadowBlur = 18;
      ctx.beginPath(); ctx.arc(areaX + (n - 0.5) * cw + ox, ly, 3.5, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    };
    if (RM) { drawHero(0); window.addEventListener("resize", function () { drawHero(0); }); }
    else loopWhenVisible(hero, drawHero);
  }

  /* ---------- Market card sparklines ---------- */
  document.querySelectorAll(".market__spark canvas").forEach(function (cv, idx) {
    var data = walk(48, 50, 3, 0.06 + idx * 0.01);
    var prog = RM ? 1 : 0, last = 0;
    var draw = function (t) {
      var f = fitCanvas(cv), ctx = f.ctx, w = f.w, h = f.h;
      if (!RM) {
        prog = Math.min(1, prog + 0.02);
        if (t - last > 1400) { last = t; data.push(data[data.length - 1] + (Math.random() - 0.45) * 3); data.shift(); }
      }
      var min = Math.min.apply(null, data), max = Math.max.apply(null, data), rng = max - min || 1;
      var pts = data.map(function (v, i) { return [(i / (data.length - 1)) * w, h - 6 - ((v - min) / rng) * (h - 12)]; });
      var cut = Math.max(2, Math.round(pts.length * prog));
      ctx.clearRect(0, 0, w, h);
      var g = ctx.createLinearGradient(0, 0, 0, h);
      g.addColorStop(0, "rgba(31,224,143,0.22)"); g.addColorStop(1, "rgba(31,224,143,0)");
      ctx.beginPath(); ctx.moveTo(pts[0][0], h);
      for (var i = 0; i < cut; i++) ctx.lineTo(pts[i][0], pts[i][1]);
      ctx.lineTo(pts[cut - 1][0], h); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
      ctx.beginPath();
      for (i = 0; i < cut; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]);
      ctx.strokeStyle = C.accent; ctx.lineWidth = 1.6; ctx.shadowColor = C.accent; ctx.shadowBlur = 8; ctx.stroke();
      ctx.shadowBlur = 0;
    };
    if (RM) { draw(0); window.addEventListener("resize", function () { draw(0); }); }
    else loopWhenVisible(cv, draw);
  });

  /* ---------- Platform mockup ---------- */
  var mock = document.querySelector(".mock");
  var mockCanvas = document.getElementById("mock-canvas");
  var mockData = candles(48, 4128.5, 2.2, 0.02);
  function updateMock() {
    if (!mock) return;
    var gold = MARKETS[2];
    var pxEl = mock.querySelector("[data-mock-px]");
    if (pxEl) pxEl.textContent = fmt(gold.px, 2);
    var chEl = mock.querySelector("[data-mock-chg]");
    if (chEl) { var c = chg(gold); chEl.textContent = (c >= 0 ? "+" : "") + c.toFixed(2) + "%"; chEl.className = "num " + (c >= 0 ? "up" : "down"); }
    mock.querySelectorAll("[data-wl]").forEach(function (row) {
      var m = MARKETS[+row.getAttribute("data-wl")], c2 = chg(m);
      row.querySelector(".v").textContent = fmt(m.px, m.dp);
      row.querySelector(".v").className = "v " + (c2 >= 0 ? "up" : "down");
    });
    var sell = mock.querySelector("[data-sell]"), buy = mock.querySelector("[data-buy]");
    if (sell) sell.textContent = fmt(gold.px - 0.15, 2);
    if (buy) buy.textContent = fmt(gold.px + 0.15, 2);
    var lastC = mockData[mockData.length - 1];
    lastC.c = gold.px; lastC.h = Math.max(lastC.h, gold.px); lastC.l = Math.min(lastC.l, gold.px);
  }
  if (mock) {
    updateMock();
    var mlast = 0;
    var drawMock = function (t) {
      if (!mockCanvas) return;
      var f = fitCanvas(mockCanvas), ctx = f.ctx, w = f.w, h = f.h;
      if (!RM && t - mlast > 4400) { mlast = t; mockData.push(nextCandle(mockData[mockData.length - 1], 2.2, 0)); mockData.shift(); }
      var hi = -Infinity, lo = Infinity;
      mockData.forEach(function (c) { if (c.h > hi) hi = c.h; if (c.l < lo) lo = c.l; });
      var pad = (hi - lo) * 0.1; hi += pad; lo -= pad;
      var rng = hi - lo || 1, y = function (v) { return h - ((v - lo) / rng) * h; };
      ctx.clearRect(0, 0, w, h);
      ctx.strokeStyle = C.line; ctx.lineWidth = 1;
      for (var g = 1; g < 4; g++) { ctx.beginPath(); ctx.moveTo(0, (h / 4) * g + 0.5); ctx.lineTo(w, (h / 4) * g + 0.5); ctx.stroke(); }
      var cw = w / mockData.length, bw = Math.max(2, cw * 0.6);
      // Moving average
      ctx.beginPath();
      mockData.forEach(function (c, i) {
        var s = mockData.slice(Math.max(0, i - 8), i + 1), avg = s.reduce(function (a, b) { return a + b.c; }, 0) / s.length;
        var x = i * cw + cw / 2; i ? ctx.lineTo(x, y(avg)) : ctx.moveTo(x, y(avg));
      });
      ctx.strokeStyle = "rgba(143,245,198,0.55)"; ctx.lineWidth = 1.4; ctx.stroke();
      mockData.forEach(function (c, i) {
        var x = i * cw + cw / 2, up = c.c >= c.o, col = up ? C.accent : C.down;
        ctx.strokeStyle = col; ctx.fillStyle = col;
        ctx.beginPath(); ctx.moveTo(x, y(c.h)); ctx.lineTo(x, y(c.l)); ctx.stroke();
        var y1 = y(Math.max(c.o, c.c)), y2 = y(Math.min(c.o, c.c));
        ctx.fillRect(x - bw / 2, y1, bw, Math.max(1, y2 - y1));
      });
      var ly = y(mockData[mockData.length - 1].c);
      ctx.setLineDash([3, 4]); ctx.strokeStyle = "rgba(31,224,143,0.6)";
      ctx.beginPath(); ctx.moveTo(0, ly); ctx.lineTo(w, ly); ctx.stroke(); ctx.setLineDash([]);
    };
    if (RM) { drawMock(0); window.addEventListener("resize", function () { drawMock(0); }); }
    else loopWhenVisible(mockCanvas, drawMock);

    if (!RM && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
      mock.addEventListener("pointermove", function (e) {
        var r = mock.getBoundingClientRect();
        mock.style.setProperty("--ry", ((e.clientX - r.left) / r.width - 0.5) * 6 + "deg");
        mock.style.setProperty("--rx", -((e.clientY - r.top) / r.height - 0.5) * 6 + "deg");
      });
      mock.addEventListener("pointerleave", function () { mock.style.setProperty("--rx", "0deg"); mock.style.setProperty("--ry", "0deg"); });
    }
  }

  /* ---------- CTA background lines ---------- */
  var ctaCv = document.getElementById("cta-canvas");
  if (ctaCv) {
    var lines = [walk(60, 0, 1, 0.02), walk(60, 0, 1, 0.01), walk(60, 0, 1, 0.03)];
    var off = 0;
    var drawCta = function () {
      var f = fitCanvas(ctaCv), ctx = f.ctx, w = f.w, h = f.h;
      off += RM ? 0 : 0.15;
      ctx.clearRect(0, 0, w, h);
      lines.forEach(function (arr, k) {
        var min = Math.min.apply(null, arr), max = Math.max.apply(null, arr), rng = max - min || 1;
        ctx.beginPath();
        for (var i = 0; i < arr.length; i++) {
          var x = (i / (arr.length - 1)) * w;
          var y = h * (0.85 - k * 0.08) - ((arr[i] - min) / rng) * h * 0.45 + Math.sin(i * 0.3 + off * 0.05 + k) * 4;
          i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
        }
        ctx.strokeStyle = "rgba(31,224,143," + (0.35 - k * 0.08) + ")"; ctx.lineWidth = 1.4; ctx.stroke();
      });
    };
    if (RM) { drawCta(); window.addEventListener("resize", drawCta); }
    else loopWhenVisible(ctaCv, drawCta);
  }

  /* ---------- Legal TOC highlight ---------- */
  var tocLinks = document.querySelectorAll(".toc a");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var tio = new IntersectionObserver(function (en) {
      en.forEach(function (e) {
        if (e.isIntersecting && map[e.target.id]) {
          tocLinks.forEach(function (a) { a.classList.remove("is-active"); });
          map[e.target.id].classList.add("is-active");
        }
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) tio.observe(s); });
  }

  /* ---------- Contact form: opens the visitor's email app with the message filled in ---------- */
  var form = document.getElementById("contact-form");
  if (form) {
    var topic = form.querySelector("#topic");
    var params = new URLSearchParams(location.search);
    var want = params.get("topic") || (location.hash === "#open-account" ? "open-account" : "");
    if (want && topic && topic.querySelector('option[value="' + want + '"]')) topic.value = want;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var status = form.querySelector(".form-status");
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      var d = new FormData(form);
      var subject = "[" + topic.options[topic.selectedIndex].text + "] " + d.get("name");
      var body = "Name: " + d.get("name") + "\nEmail: " + d.get("email") + "\nPhone: " + (d.get("phone") || "-") +
        "\nCountry: " + (d.get("country") || "-") + "\n\n" + d.get("message");
      window.location.href = "mailto:customerservice@wallsfx.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      if (status) { status.textContent = "Your email app should open with your message ready to send. If it doesn't, email customerservice@wallsfx.com directly."; status.className = "form-status up"; }
    });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
