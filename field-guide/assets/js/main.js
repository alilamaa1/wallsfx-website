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
    accent: (css.getPropertyValue("--accent") || "#d9b45a").trim(),
    up: (css.getPropertyValue("--up") || css.getPropertyValue("--accent") || "#d9b45a").trim(),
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

  if (!RM) setInterval(function () { tick(); updateMock(); }, 2200);

  /* ---------- Nav ---------- */
  var nav = document.querySelector(".nav");
  var sticky = document.querySelector(".sticky-cta");
  var heroEl = document.querySelector(".hero, .page-hero");
  var footerEl = document.querySelector(".footer");
  function onScroll() {
    var y = window.scrollY;
    if (nav) nav.classList.toggle("is-scrolled", y > 8);
    if (sticky) {
      var past = heroEl ? y > heroEl.offsetHeight * 0.6 : y > 300;
      var nearFoot = footerEl ? footerEl.getBoundingClientRect().top < window.innerHeight - 40 : false;
      var on = past && !nearFoot && !document.body.classList.contains("menu-open");
      if (on && !sticky.classList.contains("is-on") && window.wfxConcentric) setTimeout(window.wfxConcentric, 0);
      sticky.classList.toggle("is-on", on);
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Origin-aware side menu ---------- */
  var toggle = document.querySelector(".nav__toggle");
  var drawer = document.getElementById("drawer");
  if (toggle && drawer) {
    var panel = drawer.querySelector(".drawer__panel");
    drawer.setAttribute("inert", "");
    drawer.querySelectorAll(".drawer__links li").forEach(function (li, i) { li.style.setProperty("--n", i); });
    var lastFocus = null;
    var setDrawer = function (open) {
      if (open) {
        // Grow the panel out of the button that opened it
        var r = toggle.getBoundingClientRect();
        panel.style.setProperty("--ox", (r.left + r.width / 2) + "px");
        panel.style.setProperty("--oy", (r.top + r.height / 2) + "px");
        lastFocus = document.activeElement;
      }
      drawer.classList.toggle("is-open", open);
      open ? drawer.removeAttribute("inert") : drawer.setAttribute("inert", "");
      toggle.setAttribute("aria-expanded", String(open));
      document.body.classList.toggle("menu-open", open);
      onScroll();
      if (open) setTimeout(function () { var f = drawer.querySelector(".drawer__close"); if (f) f.focus(); if (window.wfxConcentric) window.wfxConcentric(); }, 50);
      else if (lastFocus && lastFocus.focus) lastFocus.focus();
    };
    toggle.addEventListener("click", function () { setDrawer(true); });
    drawer.addEventListener("click", function (e) {
      if (e.target.closest("[data-close]") || e.target.closest("a")) setDrawer(false);
    });
    document.addEventListener("keydown", function (e) {
      if (!drawer.classList.contains("is-open")) return;
      if (e.key === "Escape") setDrawer(false);
      if (e.key === "Tab") { // keep focus inside the menu
        var f = drawer.querySelectorAll("a, button, input"); var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* ---------- Tap pill glide ---------- */
  document.querySelectorAll("[data-glide]").forEach(function (group) {
    var pill = group.querySelector(".glide__pill");
    if (!pill) return;
    group.classList.add("has-glide");
    var items = group.querySelectorAll("a, button");
    var current = group.querySelector('[aria-current="page"], [aria-pressed="true"]');
    var moveTo = function (el) {
      if (!el) { pill.classList.remove("is-on"); return; }
      var gr = group.getBoundingClientRect(), r = el.getBoundingClientRect();
      pill.style.width = r.width + "px";
      pill.style.height = r.height + "px";
      pill.style.top = (r.top - gr.top) + "px";
      pill.style.transform = "translateX(" + (r.left - gr.left) + "px)";
      pill.classList.add("is-on");
    };
    items.forEach(function (it) {
      it.addEventListener("pointerenter", function () { moveTo(it); });
      it.addEventListener("focus", function () { moveTo(it); });
      it.addEventListener("click", function () {
        if (it.tagName === "BUTTON") {
          items.forEach(function (o) { o.setAttribute("aria-pressed", String(o === it)); });
          current = it; moveTo(it);
          group.dispatchEvent(new CustomEvent("glide:change", { detail: it.textContent.trim() }));
        }
      });
    });
    group.addEventListener("pointerleave", function () { moveTo(current); });
    group.addEventListener("focusout", function (e) { if (!group.contains(e.relatedTarget)) moveTo(current); });
    var place = function () { pill.style.transition = "none"; moveTo(current); pill.offsetWidth; pill.style.transition = ""; };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(place); else place();
    window.addEventListener("resize", place);
  });

  /* ---------- Search expand ---------- */
  var INDEX = window.WFX_INDEX || [];
  function searchFor(q) {
    q = q.trim().toLowerCase();
    if (!q) return [];
    var words = q.split(/\s+/);
    return INDEX.map(function (it) {
      var hay = (it.t + " " + it.d).toLowerCase(), score = 0;
      for (var i = 0; i < words.length; i++) {
        if (hay.indexOf(words[i]) === -1) return null;
        score += it.t.toLowerCase().indexOf(words[i]) !== -1 ? 2 : 1;
      }
      return { it: it, score: score };
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score; }).slice(0, 6).map(function (x) { return x.it; });
  }
  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  document.querySelectorAll("[data-search]").forEach(function (box) {
    var btn = box.querySelector(".search__btn"), input = box.querySelector(".search__input"), list = box.querySelector(".search__results");
    var sel = -1;
    var render = function () {
      var res = searchFor(input.value); sel = -1;
      if (!input.value.trim()) { list.classList.remove("is-open"); input.setAttribute("aria-expanded", "false"); list.innerHTML = ""; return; }
      list.innerHTML = res.length ? res.map(function (r, i) {
        return '<li role="option" id="' + list.id + "-" + i + '" aria-selected="false"><a href="' + esc(r.u) + '"><strong>' + esc(r.t) + "</strong><span>" + esc(r.d) + "</span></a></li>";
      }).join("") : '<li class="empty">No results. Try "forex", "gold" or "careers".</li>';
      list.classList.add("is-open"); input.setAttribute("aria-expanded", "true");
      if (window.wfxConcentric) window.wfxConcentric();
    };
    var open = function () {
      box.classList.add("is-open"); if (btn) btn.setAttribute("aria-expanded", "true");
      setTimeout(function () { input.focus(); }, RM ? 0 : 120);
    };
    var close = function () {
      if (box.hasAttribute("data-open")) { list.classList.remove("is-open"); return; }
      box.classList.remove("is-open"); if (btn) btn.setAttribute("aria-expanded", "false");
      list.classList.remove("is-open"); input.value = "";
    };
    if (btn) btn.addEventListener("click", open);
    input.addEventListener("input", render);
    input.addEventListener("keydown", function (e) {
      var opts = list.querySelectorAll('[role="option"]');
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault(); if (!opts.length) return;
        sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + opts.length) % opts.length;
        opts.forEach(function (o, i) { o.setAttribute("aria-selected", String(i === sel)); });
        input.setAttribute("aria-activedescendant", opts[sel].id);
      } else if (e.key === "Enter") {
        var a = (opts[sel] || opts[0]); if (a) { e.preventDefault(); location.href = a.querySelector("a").getAttribute("href"); }
      } else if (e.key === "Escape") { e.stopPropagation(); close(); if (btn) btn.focus(); }
    });
    document.addEventListener("pointerdown", function (e) { if (!box.contains(e.target)) close(); });
    box.addEventListener("focusout", function (e) { if (e.relatedTarget && !box.contains(e.relatedTarget)) close(); });
  });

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
      drawLine(lineA, "#f3dfa8", 0.22, 0.7, h * 0.7, h * 0.45);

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
        var up = c.c >= c.o, col = up ? C.up : C.down;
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
      g.addColorStop(0, "rgba(217,180,90,0.22)"); g.addColorStop(1, "rgba(217,180,90,0)");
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
        var x = i * cw + cw / 2, up = c.c >= c.o, col = up ? C.up : C.down;
        ctx.strokeStyle = col; ctx.fillStyle = col;
        ctx.beginPath(); ctx.moveTo(x, y(c.h)); ctx.lineTo(x, y(c.l)); ctx.stroke();
        var y1 = y(Math.max(c.o, c.c)), y2 = y(Math.min(c.o, c.c));
        ctx.fillRect(x - bw / 2, y1, bw, Math.max(1, y2 - y1));
      });
      var ly = y(mockData[mockData.length - 1].c);
      ctx.setLineDash([3, 4]); ctx.strokeStyle = "rgba(217,180,90,0.6)";
      ctx.beginPath(); ctx.moveTo(0, ly); ctx.lineTo(w, ly); ctx.stroke(); ctx.setLineDash([]);
      var sl = mock.querySelector("[data-sltp]");
      if (sl && sl.checked) {
        var lastPx = mockData[mockData.length - 1].c, span = (hi - lo) * 0.28;
        [[lastPx + span, C.up, "TP"], [lastPx - span * 0.6, C.down, "SL"]].forEach(function (l) {
          var yy = Math.max(9, Math.min(h - 9, y(l[0])));
          ctx.strokeStyle = l[1]; ctx.globalAlpha = 0.8; ctx.setLineDash([6, 4]);
          ctx.beginPath(); ctx.moveTo(0, yy); ctx.lineTo(w, yy); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = l[1]; ctx.fillRect(w - 26, yy - 8, 26, 16);
          ctx.fillStyle = "#1a1204"; ctx.font = "600 10px Inter, sans-serif"; ctx.fillText(l[2], w - 21, yy + 4);
          ctx.globalAlpha = 1;
        });
      }
    };
    var tf = mock.querySelector(".mock__tf");
    if (tf) tf.addEventListener("glide:change", function (e) {
      var vols = { "1m": 0.6, "15m": 2.2, "1h": 4.5, "4h": 9, "1D": 18 };
      mockData = candles(48, MARKETS[2].px - (vols[e.detail] || 2.2) * 4, vols[e.detail] || 2.2, 0.05);
      mockData[mockData.length - 1].c = MARKETS[2].px;
      if (RM) drawMock(0);
    });
    var sltp = mock.querySelector("[data-sltp]");
    if (sltp) sltp.addEventListener("change", function () { if (RM) drawMock(0); });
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
        ctx.strokeStyle = "rgba(217,180,90," + (0.35 - k * 0.08) + ")"; ctx.lineWidth = 1.4; ctx.stroke();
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
        if (window.wfxInlineErrors) window.wfxInlineErrors(form); else form.reportValidity();
        return;
      }
      var d = new FormData(form);
      var subject = "[" + topic.options[topic.selectedIndex].text + "] " + d.get("name");
      var body = "Name: " + d.get("name") + "\nEmail: " + d.get("email") + "\nPhone: " + (d.get("phone") || "-") +
        "\nCountry: " + (d.get("country") || "-") + "\nMarket insights by email: " + (d.get("insights") ? "yes" : "no") + "\n\n" + d.get("message");
      var href = "mailto:customerservice@wallsfx.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      var btn = form.querySelector(".btn--progress");
      var finish = function () {
        window.location.href = href;
        if (status) { status.textContent = "Your email app should open with your message ready to send. If it doesn't, email customerservice@wallsfx.com directly."; status.className = "form-status up"; }
        if (btn) setTimeout(function () { btn.classList.remove("is-busy", "is-done"); }, 4000);
      };
      if (!btn || RM) { finish(); return; }
      btn.classList.add("is-done"); finish();
    });
  }

  /* ---------- Toggle squash ---------- */
  document.querySelectorAll(".switch input").forEach(function (inp) {
    inp.addEventListener("change", function () {
      var sw = inp.closest(".switch");
      if (RM) return;
      sw.classList.remove("is-squash"); void sw.offsetWidth; sw.classList.add("is-squash");
    });
  });

  /* ---------- Skeleton handoff ---------- */
  document.querySelectorAll("[data-skeleton]").forEach(function (el) {
    var done = function () { el.classList.remove("is-loading"); };
    if (RM || !("IntersectionObserver" in window)) { done(); return; }
    var sio = new IntersectionObserver(function (en) {
      if (en[0].isIntersecting) { sio.disconnect(); setTimeout(done, 900); }
    }, { threshold: 0.3 });
    sio.observe(el);
  });

  /* ---------- Velocity tilt: cards lean with scroll speed, then settle ---------- */
  var tiltGrids = document.querySelectorAll(".tilt-grid");
  if (tiltGrids.length && !RM && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    var lastY = window.scrollY, vel = 0, tilt = 0, tRaf = 0;
    var tiltStep = function () {
      var y = window.scrollY; vel = y - lastY; lastY = y;
      var target = Math.max(-6, Math.min(6, vel * 0.18));
      tilt += (target - tilt) * 0.12;
      tiltGrids.forEach(function (g) {
        var r = g.getBoundingClientRect();
        if (r.bottom < 0 || r.top > window.innerHeight) return;
        Array.prototype.forEach.call(g.children, function (c, i) {
          var t = tilt * (1 + (i % 4) * 0.15);
          c.style.transform = Math.abs(t) < 0.05 ? "" : "perspective(900px) rotateX(" + (-t).toFixed(2) + "deg) translateY(" + (t * 0.6).toFixed(1) + "px)";
        });
      });
      if (Math.abs(tilt) > 0.05 || Math.abs(vel) > 0) tRaf = requestAnimationFrame(tiltStep); else tRaf = 0;
    };
    window.addEventListener("scroll", function () { if (!tRaf) { lastY = window.scrollY; tRaf = requestAnimationFrame(tiltStep); } }, { passive: true });
  }

  /* ---------- Bullish candle button (saved on this device only) ---------- */
  document.querySelectorAll("[data-candle]").forEach(function (b) {
    var key = "wfx-candle-" + b.getAttribute("data-candle");
    var lbl = b.querySelector(".candle-btn__label");
    var set = function (on) { b.setAttribute("aria-pressed", String(on)); if (lbl) lbl.textContent = on ? "Thanks, glad it helped" : "Yes, bullish"; };
    try { set(localStorage.getItem(key) === "1"); } catch (e) { set(false); }
    b.addEventListener("click", function () {
      var on = b.getAttribute("aria-pressed") !== "true"; set(on);
      try { on ? localStorage.setItem(key, "1") : localStorage.removeItem(key); } catch (e) {}
    });
  });

  /* ---------- Concentric corners ----------
     All four corners share one radius. A rounded element inside a rounded container shares the container's corner centre:
     inner radius = outer radius - gap, where gap = distance to the container's edge plus its border.
     It never drops below half the container's radius, and as the gap grows it eases back to the
     element's own radius, reaching it fully once the gap is twice the container's radius. */
  var NEST = ".card > .icon, .post__art, .sticky-cta .btn, .seg button, .seg .glide__pill, .search__results a, " +
    ".section-cta .btn, .useful .candle-btn, .mock .order div, .related__item, .job .btn, .testi .avatar, .cta .btn, .notice, .field input, .field select, .field textarea";
  function num(v) { return parseFloat(v) || 0; }
  function radiusOf(el, r) { var cs = getComputedStyle(el); return Math.min(num(cs.borderTopLeftRadius), r.width / 2, r.height / 2); }
  function ease(t) { return t * t * (3 - 2 * t); }
  function concentric() {
    document.querySelectorAll(NEST).forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (!r.width || !r.height) return;
      if (el.dataset.ownR === undefined) { el.style.borderRadius = ""; el.dataset.ownR = radiusOf(el, r); }
      var own = Math.min(+el.dataset.ownR, r.width / 2, r.height / 2);
      // nearest ancestor that draws a rounded box
      var p = el.parentElement, pr, pcs, R = 0;
      while (p && p !== document.body) {
        pcs = getComputedStyle(p); pr = p.getBoundingClientRect();
        R = Math.min(num(pcs.borderTopLeftRadius), pr.width / 2, pr.height / 2);
        if (R > 0) break;
        p = p.parentElement;
      }
      if (!p || p === document.body || R <= 0) return;
      var bw = num(pcs.borderTopWidth);
      var gT = r.top - pr.top, gB = pr.bottom - r.bottom, gL = r.left - pr.left, gR = pr.right - r.right;
      // One radius for all four corners, taken from the corner closest to the container,
      // so a button keeps even corners even when it sits beside a sibling.
      var g = Math.max(bw, Math.min(Math.max(gT, gL), Math.max(gT, gR), Math.max(gB, gR), Math.max(gB, gL)));
      var conc = Math.max(R - g, R / 2);
      var t = Math.min(1, Math.max(0, g / (2 * R)));
      var rad = Math.max(0, conc + (own - conc) * ease(t));
      var corners = [rad, rad, rad, rad];
      el.style.borderRadius = corners.map(function (v) { return v.toFixed(1) + "px"; }).join(" ");
    });
  }
  window.wfxConcentric = concentric;
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(concentric); else concentric();
  window.addEventListener("load", concentric);
  var cTimer; window.addEventListener("resize", function () { clearTimeout(cTimer); cTimer = setTimeout(concentric, 120); });

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

/* ===== Field guide pass ===== */
(function () {
  /* G051: condense the header after 80px down, restore above 40px (hysteresis stops flicker) */
  var nav = document.querySelector(".nav"), cond = false;
  function onY() {
    var y = window.scrollY;
    if (!cond && y > 80) { cond = true; nav.classList.add("is-condensed"); }
    else if (cond && y < 40) { cond = false; nav.classList.remove("is-condensed"); }
  }
  if (nav) { window.addEventListener("scroll", onY, { passive: true }); onY(); }

  /* G083: hide the sticky bar while a field has focus (phone keyboard open) */
  document.addEventListener("focusin", function (e) {
    if (e.target.matches("input, textarea, select")) document.body.classList.add("is-typing");
  });
  document.addEventListener("focusout", function () { document.body.classList.remove("is-typing"); });

  /* G036-038: inline errors, linked with aria-describedby, focus the first problem */
  function msg(el) {
    if (el.validity.valueMissing) return el.type === "checkbox" ? "Please tick this box to continue." : "Please fill in this field.";
    if (el.validity.typeMismatch && el.type === "email") return "Enter an email address like name@example.com.";
    return el.validationMessage;
  }
  function setErr(el) {
    var id = el.id + "-err", box = document.getElementById(id);
    if (el.checkValidity()) {
      el.removeAttribute("aria-invalid");
      if (box) box.remove();
      var d = (el.getAttribute("aria-describedby") || "").replace(id, "").trim();
      if (d) el.setAttribute("aria-describedby", d); else el.removeAttribute("aria-describedby");
      return true;
    }
    if (!box) {
      box = document.createElement("p"); box.className = "field__err"; box.id = id;
      (el.closest(".field, .switch") || el.parentNode).appendChild(box);
      var ds = el.getAttribute("aria-describedby");
      el.setAttribute("aria-describedby", ds ? ds + " " + id : id);
    }
    box.textContent = msg(el);
    el.setAttribute("aria-invalid", "true");
    return false;
  }
  window.wfxInlineErrors = function (form) {
    var first = null;
    form.querySelectorAll("input, select, textarea").forEach(function (el) {
      if (!el.willValidate) return;
      if (!setErr(el) && !first) first = el;
      if (!el.dataset.wfxWatch) {
        el.dataset.wfxWatch = "1";
        el.addEventListener(el.type === "checkbox" ? "change" : "input", function () { if (el.hasAttribute("aria-invalid")) setErr(el); });
        el.addEventListener("blur", function () { if (el.hasAttribute("aria-invalid")) setErr(el); });
      }
    });
    if (first) first.focus();
  };
})();
