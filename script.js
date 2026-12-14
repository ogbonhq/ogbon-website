const CONTACT_EMAIL = "secure@ogbon.com";

// Mailto links: [data-email="Subject"] gets that subject; a bare [data-email] shows the address.
document.querySelectorAll("[data-email]").forEach((a) => {
  const subject = a.dataset.email;
  a.href = `mailto:${CONTACT_EMAIL}${subject ? `?subject=${encodeURIComponent(subject)}` : ""}`;
  if (!subject) a.textContent = CONTACT_EMAIL;
});

// The bar gets a hairline once the page scrolls.
const nav = document.getElementById("nav");
const setNav = () => nav.classList.toggle("is-scrolled", window.scrollY > 8);
setNav();
window.addEventListener("scroll", setNav, { passive: true });

// Small screens: the nav links move into a panel behind the menu button.
const menuBtn = nav.querySelector(".nav-menu");
const panel = document.createElement("div");
panel.className = "nav-panel";
panel.id = "nav-panel";
panel.hidden = true;
// Each menu's links go under the menu's name; the highlighted free report and Log in come last.
const plain = (a) => `<li>${a.outerHTML.replace(/ aria-current="page"/, "")}</li>`;
const rows = [...nav.querySelector(".nav-links").children].map((el) => {
  if (!el.classList.contains("nav-dd")) return plain(el);
  // Each column of the menu under its own heading; columns marked desktop-only stay out of the small-screen panel.
  const groups = [...el.querySelectorAll(".dd-group:not([data-desktop-only])")];
  return groups.map((g) => {
    const name = (g.querySelector(".dd-head") || el.querySelector(".nav-dd-btn")).textContent.trim();
    return `<li><p class="np-head">${name}</p><ul>${[...g.querySelectorAll("a")].map(plain).join("")}</ul></li>`;
  }).join("");
});
const login = nav.querySelector(".nav-login");
if (login) rows.push(plain(login));
panel.innerHTML = `<ul>${rows.join("")}</ul>`;
nav.appendChild(panel);
const setMenu = (open) => {
  nav.classList.toggle("is-open", open);
  panel.hidden = !open;
  menuBtn.setAttribute("aria-expanded", String(open));
  menuBtn.setAttribute("aria-label", open ? "Close menu" : "Menu");
};
menuBtn.addEventListener("click", () => setMenu(panel.hidden));
panel.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !panel.hidden) { setMenu(false); menuBtn.focus(); } });
window.matchMedia("(min-width: 961px)").addEventListener("change", (e) => { if (e.matches) setMenu(false); });

// Keyboard shortcuts from the top bar: L opens Login, S opens Sign up, each in a new tab. Not while typing or with a dialog open.
const keyLinks = [...nav.querySelectorAll(".nav-actions [data-key]")];
document.addEventListener("keydown", (e) => {
  if (e.defaultPrevented || e.repeat || e.metaKey || e.ctrlKey || e.altKey || e.shiftKey) return;
  const t = e.target;
  if (t.isContentEditable || (t.closest && t.closest("input, textarea, select")) || document.querySelector("dialog[open]")) return;
  const link = keyLinks.find((a) => a.dataset.key === e.key.toLowerCase());
  if (link) { e.preventDefault(); window.open(link.href, "_blank", "noopener"); }
});

// Ogbon Agent Protection (https://cdn.ogbon.com/protect.js):
// Auto-initializes when data-public-key is present on the CDN script tag (or via ?ogbon_key= on localhost for testing).
const initOgbonProtect = () => {
  const sdk = window.OgbonProtect;
  if (!sdk) return null;
  const existing = sdk.current && sdk.current();
  if (existing) return existing;
  const tag = document.querySelector('script[src*="cdn.ogbon.com/protect"]');
  let publicKey = tag ? (tag.getAttribute("data-public-key") || "").trim() : "";
  let endpoint = tag ? (tag.getAttribute("data-endpoint") || "").trim() : "";
  if (location.hostname === "localhost" || location.hostname === "127.0.0.1") {
    const q = new URLSearchParams(location.search);
    if (q.get("ogbon_key")) publicKey = q.get("ogbon_key").trim();
    if (q.get("ogbon_api")) endpoint = q.get("ogbon_api").trim();
  }
  if (!publicKey || !publicKey.startsWith("ogb_pub_")) return null;
  try {
    return sdk.start(endpoint ? { publicKey, endpoint } : { publicKey });
  } catch {
    return null;
  }
};

const protectClient = initOgbonProtect();
if (protectClient) {
  // Zero-config passive session check after brief dwell so real visits & bots are scored without friction.
  const runPassiveCheck = () => {
    protectClient.check().catch(() => {});
  };
  if (document.readyState === "complete") setTimeout(runPassiveCheck, 1200);
  else window.addEventListener("load", () => setTimeout(runPassiveCheck, 1200), { once: true });
}

// The domain typed into a "Start with a free security report" box carries over to the report form.
const domainField = document.querySelector("#report-form [name=domain]");
const domain = new URLSearchParams(location.search).get("domain");
if (domainField && domain) domainField.value = domain.trim().replace(/^https?:\/\//, "").replace(/\/.*$/, "");

// The report form sends to Formspree in the background and shows a thank-you in place of the form.
const reportForm = document.getElementById("report-form");
if (reportForm) {
  const error = reportForm.querySelector(".form-error");
  const button = reportForm.querySelector("button[type=submit]");
  reportForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    error.hidden = true;
    button.disabled = true;
    button.textContent = "Sending...";
    try {
      const formData = new FormData(reportForm);
      if (protectClient) {
        try {
          const domVal = (reportForm.querySelector("[name=domain]")?.value || "").trim();
          const check = await protectClient.check("report_request", { detail: domVal || location.pathname });
          if (check && check.verdict === "block") {
            throw new Error("blocked");
          }
          if (check && check.token) {
            formData.set("ogbon_token", check.token);
          }
        } catch (err) {
          if (err && err.message === "blocked") throw err;
          // Fail open on transient network errors so genuine prospects are never blocked.
        }
      }
      const res = await fetch(reportForm.action, { method: "POST", body: formData, headers: { Accept: "application/json" } });
      if (!res.ok) throw new Error(String(res.status));
      const email = reportForm.querySelector("[name=email]").value;
      const done = document.createElement("div");
      done.className = "form-card form-done";
      done.setAttribute("role", "status");
      done.tabIndex = -1;
      done.innerHTML = "<h2>Thanks, we've got your request</h2><p></p>";
      done.querySelector("p").textContent = `We'll email your report to ${email}. If you have questions, write to ${CONTACT_EMAIL}.`;
      reportForm.replaceWith(done);
      done.focus();
    } catch {
      error.hidden = false;
      button.disabled = false;
      button.textContent = "Get my report";
    }
  });
}

// Top-bar menus: open on hover or focus, and on click for touch screens and keyboards. One open at a time.
// While one is open the page under the bar is blurred (.nav-scrim); a short delay on leaving forgives a diagonal move.
const dds = [...document.querySelectorAll(".nav-dd")];
const scrim = document.createElement("div");
scrim.className = "nav-scrim";
scrim.setAttribute("aria-hidden", "true");
document.body.appendChild(scrim);
const setDd = (dd, open) => {
  dd.classList.toggle("is-open", open);
  dd.querySelector(".nav-dd-btn").setAttribute("aria-expanded", String(open));
  document.documentElement.classList.toggle("dd-open", dds.some((d) => d.classList.contains("is-open")));
};
const hoverable = window.matchMedia("(hover: hover) and (min-width: 961px)");
dds.forEach((dd) => {
  const btn = dd.querySelector(".nav-dd-btn");
  let leave;
  btn.addEventListener("click", () => {
    // With a mouse the menu is already open from hovering, so a click keeps it open rather than closing it.
    const open = hoverable.matches || !dd.classList.contains("is-open");
    dds.forEach((o) => setDd(o, o === dd && open));
  });
  dd.addEventListener("mouseenter", () => { clearTimeout(leave); if (hoverable.matches) dds.forEach((o) => setDd(o, o === dd)); });
  dd.addEventListener("mouseleave", () => { leave = setTimeout(() => setDd(dd, false), 120); });
  dd.addEventListener("focusout", (e) => { if (!dd.contains(e.relatedTarget)) setDd(dd, false); });
});
document.addEventListener("click", (e) => { dds.forEach((dd) => { if (!dd.contains(e.target)) setDd(dd, false); }); });
document.addEventListener("keydown", (e) => {
  if (e.key !== "Escape") return;
  const dd = dds.find((d) => d.classList.contains("is-open"));
  if (dd) { setDd(dd, false); dd.querySelector(".nav-dd-btn").focus(); }
});

// Find, prove, remediate (Home): pointing at or focusing a column lights its word in the head and dims the other columns.
document.querySelectorAll(".og-three").forEach((grid) => {
  const section = grid.closest("section");
  const tiles = [...grid.querySelectorAll(".og-tile")];
  const set = (tile) => {
    tiles.forEach((t) => t.classList.toggle("is-active", t === tile));
    if (tile) section.dataset.active = String(tiles.indexOf(tile) + 1);
    else delete section.dataset.active;
  };
  tiles.forEach((tile) => {
    tile.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") set(tile); });
    tile.addEventListener("focus", () => set(tile));
    tile.addEventListener("blur", () => set(null));
  });
  grid.addEventListener("pointerleave", () => set(null));
});

// Section links under the top bar (Home): the one for the section in view is underlined.
const subnav = document.querySelector("[data-subnav]");
if (subnav) {
  const tabs = [...subnav.querySelectorAll("a")];
  const targets = tabs.map((a) => document.querySelector(a.getAttribute("href"))).filter(Boolean);
  const spy = () => {
    const line = 160;
    let current = null;
    targets.forEach((t) => { if (t.getBoundingClientRect().top <= line) current = t; });
    tabs.forEach((a) => a.classList.toggle("is-active", Boolean(current) && a.getAttribute("href") === `#${current.id}`));
  };
  spy();
  window.addEventListener("scroll", spy, { passive: true });
}

// Amounts are set in US dollars ([data-usd]). showCurrency can show them in pounds or naira, but pickCurrency
// below keeps every visitor on US dollars.
const RATES = { USD: { sign: "$", rate: 1 }, GBP: { sign: "£", rate: 0.8 }, NGN: { sign: "₦", rate: 1500 } };
const short = (v) => {
  for (const [div, suf] of [[1e9, "bn"], [1e6, "m"], [1e3, "k"]]) {
    if (v >= div) return `${+(v / div).toFixed(2)}${suf}`;
  }
  return String(v);
};
const showCurrency = (cur) => {
  const { sign, rate } = RATES[cur] || RATES.USD;
  document.querySelectorAll(".money[data-usd]").forEach((el) => {
    // Naira amounts are set on their own (Nigerian plans have their own limits); pounds are converted.
    const v = cur === "NGN" && el.dataset.ngn ? Number(el.dataset.ngn) : Number(el.dataset.usd) * rate;
    el.textContent = sign + (el.dataset.fmt === "full" ? Math.round(v).toLocaleString("en-GB") : short(v));
  });
};
const store = {
  get: (k) => { try { return localStorage.getItem(k); } catch { return null; } },
  set: (k, v) => { try { localStorage.setItem(k, v); } catch {} },
};
// Until Cloudflare's country lookup answers (or where it isn't available, as on a local preview), the device's
// time zone is the guess: the inline script in <head> uses it too.
let timeZone = "";
try { timeZone = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch {}
const TZ_COUNTRY = { "Africa/Lagos": "NG", "Europe/London": "GB" };
// Ogbon prices in US dollars for every country, so every visitor sees dollars. Switch this back to the
// visitor's country (TZ_COUNTRY and the stored country) to show pounds or naira again.
const pickCurrency = () => "USD";
showCurrency(pickCurrency());

// Region: visitors in Africa see Casava, naira and African regulators; everyone else sees the US/UK version.
// The country comes from Cloudflare (/cdn-cgi/trace on ogbon.com), checked on every page load so a visitor whose
// IP moves (travel, VPN) gets the right version straight away, and remembered so the inline script in <head> can set
// it before the next page paints. Before the first answer, and wherever the lookup fails, the device's time zone
// decides. ?region=africa or ?region=global forces one.
const AFRICA = new Set("DZ AO BJ BW BF BI CV CM CF TD KM CG CD CI DJ EG GQ ER SZ ET GA GM GH GN GW KE LS LR LY MG MW ML MR MU YT MA MZ NA NE NG RE RW SH ST SN SC SL SO ZA SS SD TZ TG TN UG EH ZM ZW".split(" "));
// Select options can't be hidden with CSS in every browser, so Africa-only options are switched here.
const showRegionOptions = () => {
  const africa = document.documentElement.dataset.region === "africa";
  document.querySelectorAll("option.r-africa").forEach((o) => { o.hidden = !africa; o.disabled = !africa; });
};
showRegionOptions();
const setRegion = (r) => {
  document.documentElement.dataset.region = r;
  store.set("ogbon-region", r);
  showCurrency(pickCurrency());
  showRegionOptions();
};
const forced = new URLSearchParams(location.search).get("region");
if (forced === "africa" || forced === "global") {
  setRegion(forced);
} else {
  fetch("/cdn-cgi/trace", { cache: "no-store" })
    .then((res) => (res.ok ? res.text() : ""))
    .then((text) => {
      const cc = (text.match(/^loc=([A-Z]{2})$/m) || [])[1];
      if (!cc) return;
      store.set("ogbon-country", cc);
      setRegion(AFRICA.has(cc) ? "africa" : "global");
    })
    .catch(() => {});
}

// Pricing request: buttons with [data-pricing] open a three-step form in a dialog, with the products in
// [data-products] ticked. It sends to Formspree like the report form.
const pm = document.getElementById("pricing-modal");
if (pm && typeof pm.showModal === "function") {
  const form = pm.querySelector("#pricing-form");
  const done = pm.querySelector(".modal-done");
  const panes = [...form.querySelectorAll(".modal-pane")];
  const bars = [...pm.querySelectorAll(".modal-bar span")];
  const stepNum = pm.querySelector("[data-step-num]");
  const error = form.querySelector(".form-error");
  const submit = form.querySelector("button[type=submit]");
  let step = 1;
  const show = (n) => {
    step = n;
    panes.forEach((p, i) => { p.hidden = i !== n - 1; });
    bars.forEach((b, i) => b.classList.toggle("is-done", i < n));
    stepNum.textContent = String(n);
    const first = panes[n - 1].querySelector("input:not([type=checkbox]), select");
    if (first) first.focus();
  };
  const clearError = (field) => {
    const box = field.closest(".field");
    box.classList.remove("is-invalid");
    const msg = box.querySelector(".field-error");
    if (msg) msg.remove();
  };
  const valid = (pane) => {
    let firstBad = null;
    pane.querySelectorAll("input[required], select[required]").forEach((f) => {
      clearError(f);
      if (f.checkValidity()) return;
      const box = f.closest(".field");
      box.classList.add("is-invalid");
      const msg = document.createElement("p");
      msg.className = "field-error";
      msg.textContent = f.type === "email" && f.value ? "Enter a valid email address." : "Please fill this in.";
      box.appendChild(msg);
      firstBad = firstBad || f;
    });
    if (firstBad) firstBad.focus();
    return !firstBad;
  };
  form.addEventListener("input", (e) => { if (e.target.closest(".field")) clearError(e.target); });
  form.addEventListener("change", (e) => { if (e.target.closest(".field")) clearError(e.target); });
  form.querySelectorAll("[data-next]").forEach((b) => b.addEventListener("click", () => { if (valid(panes[step - 1])) show(step + 1); }));
  form.querySelectorAll("[data-back]").forEach((b) => b.addEventListener("click", () => show(step - 1)));
  // Enter in a field moves to the next step instead of sending the form early.
  form.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && step < 3 && e.target.matches("input")) {
      e.preventDefault();
      if (valid(panes[step - 1])) show(step + 1);
    }
  });
  const close = () => pm.close();
  pm.querySelectorAll("[data-close]").forEach((b) => b.addEventListener("click", close));
  pm.addEventListener("click", (e) => { if (e.target === pm) close(); });
  pm.addEventListener("close", () => document.body.classList.remove("modal-open"));
  document.querySelectorAll("[data-pricing]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!done.hidden) { done.hidden = true; form.hidden = false; form.reset(); }
      form.interest.value = btn.dataset.pricing || "";
      const picked = (btn.dataset.products || "").split(",").filter(Boolean);
      form.querySelectorAll("[name=products]").forEach((c) => { c.checked = picked.includes(c.value); });
      error.hidden = true;
      pm.showModal();
      document.body.classList.add("modal-open");
      show(1);
    });
  });
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (!valid(panes[2])) return;
    error.hidden = true;
    submit.disabled = true;
    submit.textContent = "Sending...";
    try {
      const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
      if (!res.ok) throw new Error(String(res.status));
      done.querySelector("[data-done-text]").textContent = `Our team will email your pricing to ${form.email.value}. If you have questions, write to ${CONTACT_EMAIL}.`;
      form.hidden = true;
      done.hidden = false;
      done.querySelector(".btn").focus();
    } catch {
      error.hidden = false;
    } finally {
      submit.disabled = false;
      submit.textContent = "Get pricing";
    }
  });
}

// Pricing picker: switch products on in the left rail, see each one's price and what it includes, and keep a running
// estimate on the right. Prices come from the page (PRICES in tools/pages.py); a price not set yet shows as [$__].
const pk = document.querySelector("[data-picker]");
if (pk) {
  const data = JSON.parse(pk.querySelector("#pk-data").textContent);
  const P = data.prices;
  const TBD = '<mark class="tbd">[$__]</mark>';
  const on = {};
  const $ = (sel) => pk.querySelector(sel);
  const usd = (v) => "$" + Math.round(v).toLocaleString("en-US");
  const qty = (k) => Number($(`[data-pk-qty="${k}"]`)?.value) || 1;
  const show = (key) => {
    pk.querySelectorAll("[data-pk-show]").forEach((b) => b.classList.toggle("is-active", b.dataset.pkShow === key));
    pk.querySelectorAll("[data-pk-panel]").forEach((el) => { el.hidden = el.dataset.pkPanel !== key; });
  };
  const render = () => {
    let month = 0, once = 0, monthTbd = false, onceTbd = false, quote = false, any = false;
    const rows = [], picked = [];
    for (const p of data.products) {
      const sw = pk.querySelector(`[data-pk-switch="${p.key}"]`);
      sw.classList.toggle("on", !!on[p.key]);
      sw.setAttribute("aria-checked", on[p.key] ? "true" : "false");
      const btn = pk.querySelector(`[data-pk-add="${p.key}"]`);
      btn.classList.toggle("is-added", !!on[p.key]);
      btn.querySelector("span").textContent = on[p.key] ? "Added" : "Add to selection";
      if (!on[p.key]) continue;
      any = true;
      picked.push(p.name);
      let sub, shown;
      if (p.quote) {
        quote = true;
        sub = $('[data-pk-opt="insurance"]').value;
        shown = "By quote";
      } else {
        const n = p.qty ? qty(p.key) : 1;
        const sel = $(`[data-pk-qty="${p.key}"]`);
        sub = sel ? sel.selectedOptions[0].textContent : p.unit;
        const each = P[p.price];
        if (each == null) { shown = TBD; if (p.once) onceTbd = true; else monthTbd = true; }
        else { const amt = each * n; shown = usd(amt) + (p.once ? "" : "<small>/mo</small>"); if (p.once) once += amt; else month += amt; }
        if (p.once) sub += ", one time";
      }
      rows.push(`<li><span><b>${p.name}</b><small>${sub}</small></span><span class="mono">${shown}</span></li>`);
    }
    $("[data-pk-empty]").hidden = any;
    $("[data-pk-totalbox]").hidden = !any;
    $("[data-pk-lines]").innerHTML = rows.join("");
    const hasMonthly = data.products.some((p) => on[p.key] && !p.once && !p.quote);
    const total = $("[data-pk-total]"), unit = $(".pk-total-unit");
    if (hasMonthly) { total.innerHTML = monthTbd ? TBD : usd(month); unit.textContent = "a month"; }
    else if (once || onceTbd) { total.innerHTML = onceTbd ? TBD : usd(once); unit.textContent = "one time"; }
    else { total.textContent = "By quote"; unit.textContent = ""; }
    const notes = [];
    if (hasMonthly) notes.push("Billed monthly");
    if (hasMonthly && (once || onceTbd)) notes.push(`plus ${onceTbd ? TBD : usd(once)} one time for Swarm Attack`);
    if (quote && (hasMonthly || once || onceTbd)) notes.push("plus insurance, by quote");
    $("[data-pk-note]").innerHTML = notes.join(", ");
    const cta = $("[data-pk-cta]");
    cta.dataset.products = picked.join(",");
    cta.textContent = picked.length === 1 && picked[0] === "Swarm Attack" ? "Book the pentest" : "Get started";
  };
  pk.addEventListener("click", (e) => {
    const sw = e.target.closest("[data-pk-switch]");
    const item = e.target.closest("[data-pk-show]");
    const add = e.target.closest("[data-pk-add]");
    if (sw) on[sw.dataset.pkSwitch] = !on[sw.dataset.pkSwitch];
    if (item) show(item.dataset.pkShow);
    if (add) on[add.dataset.pkAdd] = !on[add.dataset.pkAdd];
    if (sw || add) render();
  });
  pk.addEventListener("change", (e) => {
    // Changing how many, or the insurance limit, adds that product.
    const k = e.target.dataset.pkQty || (e.target.dataset.pkOpt && "insurance");
    if (k) on[k] = true;
    render();
  });
  render();
}

// How Ogbon works: four steps around a loop. They advance on their own until someone picks one; the line around
// the loop and the example card follow the active step.
const loop = document.querySelector("[data-loop]");
if (loop) {
  const CARDS = [
    { src: "Attack surface", where: "staging-api.acme.com", tag: "Public", tone: "info", text: "No login on /v2/orders" },
    { src: "Swarm Attack", where: "Orders API", tag: "Critical", tone: "crit", text: "48,210 customer orders readable" },
    { src: "ogbon-1", where: "Pull request #482", tag: "Fix ready", tone: "info", text: "Checks the order belongs to the customer" },
    { src: "Retest", where: "Orders API", tag: "Passed", tone: "ok", text: "Security score up from 76 to 84" },
  ];
  // Distance along the loop to each node, from the path in tools/partials/loop.html.
  const AT = [0, 242, 556, 798];
  const TOTAL = 1149;
  const MS = 6000;
  const items = [...loop.querySelectorAll(".loop-steps li")];
  const card = loop.querySelector("[data-card]");
  const progress = loop.querySelector(".lp-progress");
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let current = 0, timer = null;
  const set = (i) => {
    current = i;
    items.forEach((li, k) => {
      const on = k === i;
      li.classList.toggle("is-active", on);
      li.querySelector("button").toggleAttribute("aria-current", on);
      if (on) li.querySelector("button").setAttribute("aria-current", "step");
    });
    loop.querySelectorAll("[data-node]").forEach((n) => n.classList.toggle("on", Number(n.dataset.node) <= i));
    loop.querySelectorAll("[data-name]").forEach((n) => n.classList.toggle("on", Number(n.dataset.name) === i));
    progress.style.strokeDasharray = `${AT[i]} ${TOTAL * 2}`;
    const c = CARDS[i];
    card.classList.add("is-swapping");
    setTimeout(() => {
      card.querySelector("[data-card-src]").textContent = c.src;
      card.querySelector("[data-card-where]").textContent = c.where;
      const tag = card.querySelector("[data-card-tag]");
      tag.textContent = c.tag;
      tag.dataset.tone = c.tone;
      card.querySelector("[data-card-text]").textContent = c.text;
      card.classList.remove("is-swapping");
    }, reduce ? 0 : 180);
    // Restart the bar animation on the active step.
    const li = items[i];
    li.style.animation = "none"; void li.offsetWidth; li.style.animation = "";
  };
  const stop = () => { clearInterval(timer); timer = null; loop.classList.remove("is-auto"); };
  items.forEach((li, k) => li.querySelector("button").addEventListener("click", () => { stop(); set(k); }));
  loop.style.setProperty("--loop-ms", `${MS}ms`);
  if (!reduce) {
    loop.classList.add("is-auto");
    timer = setInterval(() => set((current + 1) % items.length), MS);
  }
  set(0);
}

// Hero dashboard: each asset is retested in turn, mapping finds the odd new asset, and the line at the bottom shows
// the latest thing ogbon-1 or a retest did. Everything starts in its finished state, and nothing moves for visitors
// who prefer less motion.
// Home hero clip: visitors who ask for less motion see its first frame (the poster) instead.
if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
  document.querySelectorAll(".hv-video").forEach((v) => { v.removeAttribute("autoplay"); v.pause(); });
}

// Home hero: ogbon-1's message and the pixel score bar step through three fixes in turn, one from a product,
// one from the network and one from the cloud: the finding, the fix, then the retest that turns protection on.
const hv = document.querySelector("[data-hv]");
if (hv && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const scoreEl = hv.querySelector("[data-hv-score]");
  const left = hv.querySelector("[data-hv-left]");
  const cells = [...hv.querySelectorAll("[data-hv-cells] i")];
  const text = hv.querySelector("[data-hv-text]");
  const tags = hv.querySelector("[data-hv-tags]");
  const btn = hv.querySelector("[data-hv-btn]");
  const tag = (cls, t) => `<span class="sw-tag ${cls}">${t}</span>`;
  const PROTECTED = tag("money", "Protected") + tag("info", "Insured up to $1,000,000");
  const SCENES = [
    [
      ["Anyone can replay an approved transfer and withdraw the same money twice. It works on every\u00a0account.",
        tag("crit", "Critical") + tag("money", "$2,400,000 at risk"), "Open pull request"],
      ["I opened pull request #482. Every transfer now carries a one-time key, so a replay is\u00a0rejected.",
        tag("info", "Fixing") + tag("data", "Pull request #482"), "View pull request"],
      ["Retest passed. Replayed transfers are rejected, and your refund guarantee and insurance are\u00a0on.",
        PROTECTED, "See your protection"],
    ],
    [
      ["Your VPN gateway has a public exploit. An attacker can use it to reach your core banking\u00a0servers.",
        tag("crit", "Critical") + tag("money", "$5,800,000 at risk"), "Review the fix"],
      ["I wrote the patch plan and a firewall rule that blocks the exploit until it's patched. Ready to\u00a0approve.",
        tag("info", "Fixing") + tag("data", "Network change"), "Approve the change"],
      ["Retest passed. The exploit no longer works on your VPN gateway, and your protection is\u00a0on.",
        PROTECTED, "See your protection"],
    ],
    [
      ["A cloud admin key is inside your Android app. Anyone can use it to read 2.1 million customer\u00a0records.",
        tag("crit", "Critical") + tag("med", "Data breach and fines"), "Open pull request"],
      ["I opened pull request #517. The app now gets short-lived keys, and the old key is ready to\u00a0revoke.",
        tag("info", "Fixing") + tag("data", "Pull request #517"), "View pull request"],
      ["Retest passed. The old key is revoked and your customer records are private\u00a0again.",
        PROTECTED, "See your protection"],
    ],
  ];
  const STEP = [{ tone: "bad", score: 72, left: "8 to go" }, { tone: "fix", score: 78, left: "2 to go" }, { tone: "ok", score: 84, left: "Protected" }];
  const STATES = SCENES.flatMap((scene) => scene.map(([t, g, b], n) => ({ ...STEP[n], text: t, tags: g, btn: b })));
  const swaps = [text, tags, btn, left];
  swaps.forEach((el) => el.classList.add("hv-swap"));
  let shown = STATES[0].score;
  const paint = (v) => {
    scoreEl.textContent = String(v);
    cells.forEach((c, n) => c.classList.toggle("on", n < Math.round(v / 5)));
  };
  const countTo = (to) => {
    const from = shown, start = performance.now();
    const step = (now) => {
      const t = Math.min(1, (now - start) / 900);
      paint(Math.round(from + (to - from) * (1 - (1 - t) ** 3)));
      if (t < 1) requestAnimationFrame(step); else shown = to;
    };
    requestAnimationFrame(step);
  };
  let i = 0;
  setInterval(() => {
    if (document.hidden) return;
    i = (i + 1) % STATES.length;
    const st = STATES[i];
    swaps.forEach((el) => el.classList.add("is-out"));
    setTimeout(() => {
      text.textContent = st.text;
      tags.innerHTML = st.tags;
      btn.textContent = st.btn;
      left.textContent = st.left;
      hv.dataset.tone = st.tone;
      countTo(st.score);
      requestAnimationFrame(() => swaps.forEach((el) => el.classList.remove("is-out")));
    }, 300);
  }, 4200);
}

// Pixel scan behind the heroes and the calls to action: square pixels, mostly on the right where they stay clear of
// the text, and a scan that sweeps down (no drawn line), lights each pixel as it passes and leaves a few marked amber, like a
// finding. data-scan="centre" (the home hero, whose text is centred) mirrors the pixels to both sides instead, and
// data-scan="even" (the product heroes, whose right half is a card) spreads them across the width as on phones.
// Drawn once, without motion, for visitors who prefer less motion; paused while off screen or hidden.
document.querySelectorAll("[data-scan]").forEach((host) => {
  const canvas = document.createElement("canvas");
  canvas.className = "scan";
  canvas.setAttribute("aria-hidden", "true");
  host.prepend(canvas);
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const centred = host.dataset.scan === "centre";
  const even = host.dataset.scan === "even";
  const PITCH = 14, SIZE = 4, PERIOD = 7000;
  let w = 0, h = 0, cells = [], visible = true, raf = 0, last = 0;
  const hash = (x, y) => { const v = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return v - Math.floor(v); };
  const draw = (t) => {
    ctx.clearRect(0, 0, w, h);
    const p = (t % PERIOD) / PERIOD;
    const line = p * (h + 160) - 80;
    for (const c of cells) {
      const d = c.y - line;
      let a = c.base, amber = false;
      if (d > -14 && d < 14) a += 0.7 * (1 - Math.abs(d) / 14);
      else if (d < 0) {
        a += 0.28 * Math.exp(d / 110);
        if (c.find) { amber = true; a = 0.35 + 0.55 * Math.exp(d / 420); }
      }
      ctx.globalAlpha = Math.min(1, a);
      ctx.fillStyle = amber ? "#F0B54A" : "#4489FF";
      ctx.fillRect(c.x, c.y, SIZE, SIZE);
    }
    ctx.globalAlpha = 1;
  };
  const resize = () => {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = host.clientWidth;
    h = host.clientHeight;
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cells = [];
    const narrow = w < 720;
    for (let gy = 0; gy * PITCH < h; gy++) {
      for (let gx = 0; gx * PITCH < w; gx++) {
        const fx = (gx * PITCH) / w;
        const edge = centred ? (Math.abs(fx - 0.5) - 0.05) / 0.25 : (fx - 0.3) / 0.5;
        const side = narrow || even ? 0.55 : Math.max(0, Math.min(1, edge));
        const blob = 0.5 + 0.25 * Math.sin(gx * 0.23 + 1.7) * Math.sin(gy * 0.31 + 0.4) + 0.25 * Math.sin((gx + gy) * 0.11);
        if (hash(gx, gy) > 0.04 + 0.5 * side * blob) continue;
        cells.push({ x: gx * PITCH, y: gy * PITCH, base: 0.08 + 0.1 * hash(gy, gx), find: hash(gx + 7, gy + 3) < 0.025 });
      }
    }
    draw(still ? PERIOD * 0.62 : performance.now());
  };
  const tick = (t) => {
    raf = 0;
    if (!visible || document.hidden) return;
    if (t - last > 33) { draw(t); last = t; }
    raf = requestAnimationFrame(tick);
  };
  const start = () => { if (!still && !raf) raf = requestAnimationFrame(tick); };
  resize();
  new ResizeObserver(() => resize()).observe(host);
  if (still) return;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) start(); }).observe(host);
  document.addEventListener("visibilitychange", start);
  start();
});

// Home figures that fill in when they scroll into view: the findings waffle, the tested endpoints and the attack
// path, each square or step after the one before (CSS staggers them with --d). Visitors who prefer less motion,
// and browsers without IntersectionObserver, see the finished figure.
if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
  document.querySelectorAll("[data-reveal]").forEach((el) => {
    el.classList.add("is-pending");
    const io = new IntersectionObserver(([e]) => {
      // A figure already scrolled past (a jump link) shows finished, not empty.
      if (!e.isIntersecting && e.boundingClientRect.top > 0) return;
      io.disconnect();
      requestAnimationFrame(() => el.classList.remove("is-pending"));
    }, { threshold: 0.35 });
    io.observe(el);
  });
}

// Pricing calculator: two sliders over fixed stops. It prices each paid plan in data-plans ("name:monthly fee:sessions
// included:price per extra session", comma-separated), with the same extra-asset rate, and recommends the cheapest. Usage that fits
// the Free plan shows Free, and very large usage points to Enterprise.
document.querySelectorAll("[data-calc]").forEach((calc) => {
  const d = calc.dataset;
  const plans = d.plans.split(",").map((p) => p.split(":").map((v, i) => (i ? +v : v))), perAsset = +d.asset, freeSessions = +d.free;
  const usd = (v) => "$" + v.toLocaleString("en-US", { maximumFractionDigits: 0 });
  const [assetR, sesR] = calc.querySelectorAll('input[type="range"]');
  const stop = (r) => JSON.parse(r.dataset.stops)[+r.value];
  const atMax = (r) => +r.value === +r.max;
  const out = (k) => calc.querySelector(`[data-out="${k}"]`);
  const label = (r) => {
    const v = stop(r), plus = atMax(r) ? "+" : "";
    return r.dataset.unit === "asset"
      ? `${v}${plus} asset${v === 1 && !plus ? "" : "s"}`
      : `${v.toLocaleString("en-US")}${plus} user sessions`;
  };
  const update = () => {
    [assetR, sesR].forEach((r) => {
      r.style.setProperty("--p", `${(r.value / r.max) * 100}%`);
      r.setAttribute("aria-valuetext", label(r));
      document.getElementById(`${r.id}-out`).textContent = label(r);
    });
    const assets = stop(assetR), sessions = stop(sesR);
    const free = assets === 1 && sessions <= freeSessions;
    const extraAssets = Math.max(0, assets - 1);
    const priced = plans.map(([name, fee, included, perSession]) => {
      const extraSessions = Math.max(0, sessions - included);
      return { name, fee, sessionCost: extraSessions * perSession, total: fee + extraAssets * perAsset + extraSessions * perSession };
    });
    // Cheapest first; on a tie the bigger plan wins, since it leaves room to grow.
    const best = priced.reduce((a, b) => (b.total <= a.total ? b : a));
    const base = best.fee;
    const total = free ? 0 : best.total;
    out("plan").textContent = free ? "Free" : best.name;
    out("base").textContent = usd(free ? 0 : base);
    out("assets").textContent = usd(free ? 0 : extraAssets * perAsset);
    out("sessions").textContent = usd(free ? 0 : best.sessionCost);
    out("total").textContent = usd(total);
    const note = out("note");
    if (free) {
      note.textContent = "The Free plan covers this. Move to Startup or Pro when you want every finding proven by our security team.";
    } else if (atMax(assetR) || atMax(sesR) || total >= 5000) {
      note.innerHTML = 'At this size, Enterprise pricing usually works out lower. <a href="#contact" data-sales>Talk to sales</a>.';
      note.querySelector("[data-sales]").href = `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent("Sales: Enterprise pricing")}`;
    } else {
      note.textContent = "";
    }
    note.hidden = !note.textContent;
  };
  assetR.addEventListener("input", update);
  sesR.addEventListener("input", update);
  update();
});

// Live demo (/demo). "Your visit" is read from this browser: automation flags, graphics, screen, time zone, and how
// the pointer, scroll and keys move. Network and cross-account signals need Ogbon's servers, so they show as checked
// there until the page calls POST /v1/protect/verdicts. The other tabs are fixed examples of other kinds of visits.
document.querySelectorAll("[data-demo]").forEach((root) => {
  const $ = (k) => root.ownerDocument.querySelector(`[data-k="${k}"]`);
  const CLASSES = ["person", "ai_agent", "verified_agent", "bot"];
  const NAMES = { person: "Person", ai_agent: "AI agent", verified_agent: "Verified AI agent", bot: "Bot" };
  const TONE = { allow: "ok", challenge: "warn", block: "bad" };
  const rand = (n) => Array.from(crypto.getRandomValues(new Uint8Array(n)), (b) => "abcdefghijklmnopqrstuvwxyz0123456789"[b % 36]).join("");
  const session = `ses_${rand(12)}`;
  let device = "";
  try { device = localStorage.getItem("ogbon-demo-device") || `dev_${rand(12)}`; localStorage.setItem("ogbon-demo-device", device); } catch (e) { device = `dev_${rand(12)}`; }
  let visits = 1;
  try { visits = Number(localStorage.getItem("ogbon-demo-visits") || 0) + 1; localStorage.setItem("ogbon-demo-visits", visits); } catch (e) {}

  // Device and browser, read once.
  const t0 = performance.now();
  const ua = navigator.userAgent;
  const headless = /HeadlessChrome|PhantomJS|Electron/.test(ua);
  const webdriver = navigator.webdriver === true;
  let gpu = "";
  try {
    const gl = document.createElement("canvas").getContext("webgl");
    const ext = gl && gl.getExtension("WEBGL_debug_renderer_info");
    gpu = ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : gl ? gl.getParameter(gl.RENDERER) : "";
  } catch (e) {}
  const softGpu = /SwiftShader|llvmpipe|softpipe|Mesa OffScreen/i.test(gpu);
  const browser = (() => {
    const os = /Android/.test(ua) ? "Android" : /iPhone|iPad/.test(ua) ? "iOS" : /Mac OS X/.test(ua) ? "macOS" : /Windows/.test(ua) ? "Windows" : /Linux/.test(ua) ? "Linux" : "";
    const m = ua.match(/(HeadlessChrome|Edg|OPR|Firefox|Chrome|Version)\/(\d+)/);
    const name = !m ? "Unknown browser" : m[1] === "Edg" ? "Edge" : m[1] === "OPR" ? "Opera" : m[1] === "Version" ? "Safari" : m[1];
    return `${name}${m ? " " + m[2] : ""}${os ? " on " + os : ""}`;
  })();
  // "ANGLE (Apple, ANGLE Metal Renderer: Apple M2, Unspecified Version)" -> "Apple M2";
  // "ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 (0x00002504) Direct3D11 vs_5_0 ps_5_0, D3D11)" -> "NVIDIA GeForce RTX 3060".
  const gpuShort = (() => {
    if (!gpu) return "Not available";
    const angle = gpu.match(/^ANGLE \([^,]*, ([^,]*)/);
    const name = (angle ? angle[1] : gpu).replace(/^.*Renderer: /, "").replace(/ \(0x[0-9A-F]+\)/gi, "").replace(/ (Direct3D|OpenGL|Metal|vs_).*$/i, "").trim();
    return name.length > 30 ? name.slice(0, 29) + "…" : name;
  })();
  const tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || "Unknown").replace(/_/g, " ");
  const checkMs = Math.max(1, Math.round(performance.now() - t0));

  // Behaviour, live.
  const b = { moves: 0, jumps: 0, path: 0, touch: 0, scrolls: 0, keys: 0, gaps: [], lastKey: 0, untrusted: 0, first: 0, last: null };
  const start = performance.now();
  const touchOnly = matchMedia("(pointer: coarse)").matches;
  const nudge = touchOnly ? "Scroll the page" : "Move your mouse or scroll the page";
  const seen = () => { if (!b.first) b.first = performance.now() - start; };
  addEventListener("pointermove", (e) => {
    if (!e.isTrusted) { b.untrusted++; return; }
    seen();
    if (e.pointerType === "touch") b.touch++;
    if (b.last) {
      const d = Math.hypot(e.clientX - b.last[0], e.clientY - b.last[1]);
      b.path += d;
      if (d > 150) b.jumps++;
    }
    b.last = [e.clientX, e.clientY];
    b.moves++;
    soon();
  }, { passive: true });
  addEventListener("scroll", () => { seen(); b.scrolls++; soon(); }, { passive: true });
  addEventListener("keydown", (e) => {
    if (!e.isTrusted) { b.untrusted++; return; }
    seen();
    const now = performance.now();
    if (b.lastKey) b.gaps.push(now - b.lastKey);
    b.lastKey = now; b.keys++; soon();
  });
  addEventListener("click", (e) => { if (!e.isTrusted) b.untrusted++; }, true);

  const you = () => {
    // A window with no size alone is only unusual (embedded and in-app browsers report it too).
    const noWindow = window.outerWidth === 0 && window.outerHeight === 0;
    const automated = webdriver || headless;
    const human = b.moves - b.jumps > 25 || b.touch > 5 || b.scrolls > 6;
    const jumpy = b.moves > 0 && b.moves < 6 && b.jumps > 0;
    const sd = (() => {
      if (b.gaps.length < 4) return null;
      const m = b.gaps.reduce((a, x) => a + x, 0) / b.gaps.length;
      return Math.sqrt(b.gaps.reduce((a, x) => a + (x - m) ** 2, 0) / b.gaps.length);
    })();
    let scores, why;
    if (automated || b.untrusted > 3) {
      const reasons = [webdriver && "the automation flag is set", headless && "the browser is headless", b.untrusted > 3 && "events are coming from a script"].filter(Boolean);
      scores = { bot: 0.81, ai_agent: 0.16, person: 0.02, verified_agent: 0.01 };
      why = `This browser is driven by software: ${reasons.join(", ")}.`;
    } else if (jumpy || (softGpu && !human)) {
      scores = { ai_agent: 0.71, person: 0.2, bot: 0.06, verified_agent: 0.03 };
      why = jumpy ? "The cursor jumps straight to where it is going, the way AI agents move it." : "A software graphics card and no movement yet, which is how cloud browsers used by AI agents look.";
    } else if (human) {
      const p = Math.min(0.99, 0.9 + (b.moves + b.touch * 4 + b.scrolls * 3) / 4000);
      scores = { person: p, ai_agent: (1 - p) * 0.6, bot: (1 - p) * 0.3, verified_agent: (1 - p) * 0.1 };
      why = "A real browser with nothing automated in it, moved by a hand, not a script.";
    } else {
      scores = { person: 0.78, ai_agent: 0.15, bot: 0.05, verified_agent: 0.02 };
      why = `A real browser with nothing automated in it. ${nudge} and the confidence goes up.`;
    }
    const who = CLASSES.reduce((a, k) => (scores[k] > scores[a] ? k : a), "person");
    const verdict = who === "bot" ? "block" : who === "ai_agent" ? "challenge" : "allow";
    const ptr = b.touch ? `Touch · ${b.touch} moves` : b.moves ? `${b.moves} move${b.moves === 1 ? "" : "s"}${b.jumps > b.moves / 3 ? " · jumps" : " · smooth"}` : "None yet";
    return {
      label: "Your visit", live: true, who, verdict, why, scores, ms: `${checkMs} ms`, session, device,
      hint: `${nudge}. The behaviour signals update as you do.`,
      rule: null,
      signals: {
        device: [
          ["automation_flag", "Automation flag", webdriver ? "Set" : "Not set", webdriver ? "bad" : "ok"],
          ["browser", "Browser", headless ? "Headless Chrome" : browser, headless ? "bad" : "ok"],
          ["graphics", "Graphics", softGpu ? "Software renderer" : gpuShort, softGpu ? "warn" : "ok"],
          ["screen", "Screen", noWindow ? "No window" : `${screen.width} × ${screen.height}`, noWindow ? "warn" : "ok"],
          ["time_zone", "Time zone", tz, "ok"],
        ],
        seen: [
          ["visits", "This browser", visits === 1 ? "First visit" : `Visit ${visits}`, "ok"],
          ["device_accounts", "Other accounts", "On our servers", "api"],
          ["network", "Network", "On our servers", "api"],
          ["agent_signature", "Agent signature", "On our servers", "api"],
        ],
        behaviour: [
          ["pointer", "Pointer", ptr, b.moves || b.touch ? (b.jumps > b.moves / 3 ? "warn" : "ok") : "warn"],
          ["scroll", "Scrolling", b.scrolls ? `${b.scrolls} scroll${b.scrolls === 1 ? "" : "s"}` : "None yet", b.scrolls ? "ok" : "warn"],
          ["typing", "Typing", b.keys ? (sd === null ? `${b.keys} keys` : `${b.keys} keys · ${sd > 25 ? "uneven, like a person" : "even, like a script"}`) : "None yet", b.keys ? (sd !== null && sd <= 25 ? "warn" : "ok") : "warn"],
          ["first_move", "First movement", b.first ? `${(b.first / 1000).toFixed(1)} s` : "Waiting", b.first ? "ok" : "warn"],
        ],
      },
    };
  };

  const EXAMPLES = {
    ai_agent: {
      label: "Example: AI agent", who: "ai_agent", verdict: "challenge", ms: "41 ms", session: "ses_4kq81bz0wm2c", device: "dev_9w2hd7q1lx0e",
      why: "A real Chrome browser, but the cursor jumps straight to each button and the form was filled in 1.8 seconds.",
      scores: { ai_agent: 0.88, person: 0.06, verified_agent: 0.03, bot: 0.03 },
      rule: { id: "rule_unknown_agents", name: "Challenge unknown AI agents" },
      signals: {
        device: [["automation_flag", "Automation flag", "Not set", "ok"], ["browser", "Browser", "Chrome 131 on Linux", "ok"], ["graphics", "Graphics", "Software renderer", "warn"], ["screen", "Screen", "1280 × 720", "warn"], ["time_zone", "Time zone", "UTC", "warn"]],
        seen: [["visits", "This browser", "First visit", "ok"], ["device_accounts", "Other accounts", "12 today", "bad"], ["network", "Network", "Datacenter · AWS", "warn"], ["agent_signature", "Agent signature", "None", "warn"]],
        behaviour: [["pointer", "Pointer", "9 moves · jumps", "bad"], ["scroll", "Scrolling", "None", "warn"], ["typing", "Typing", "Pasted, no keys", "warn"], ["first_move", "First movement", "0.3 s", "warn"]],
      },
    },
    bot: {
      label: "Example: bot", who: "bot", verdict: "block", ms: "18 ms", session: "ses_p0x7c2n5aq9r", device: "dev_3mz8k1v6tt2y",
      why: "Headless Chrome with the automation flag set, from a datacenter network that opened 40 accounts in the last hour.",
      scores: { bot: 0.96, ai_agent: 0.03, person: 0.01, verified_agent: 0 },
      rule: { id: "rule_bots", name: "Block bots" },
      signals: {
        device: [["automation_flag", "Automation flag", "Set", "bad"], ["browser", "Browser", "Headless Chrome", "bad"], ["graphics", "Graphics", "SwiftShader", "bad"], ["screen", "Screen", "No window", "bad"], ["time_zone", "Time zone", "UTC", "warn"]],
        seen: [["visits", "This browser", "Visit 214", "bad"], ["device_accounts", "Other accounts", "40 in 1 hour", "bad"], ["network", "Network", "Datacenter · Hetzner", "bad"], ["agent_signature", "Agent signature", "None", "warn"]],
        behaviour: [["pointer", "Pointer", "None", "bad"], ["scroll", "Scrolling", "None", "bad"], ["typing", "Typing", "Form filled in 0.4 s", "bad"], ["first_move", "First movement", "Never", "bad"]],
      },
    },
    verified_agent: {
      label: "Example: verified AI agent", who: "verified_agent", verdict: "allow", ms: "36 ms", session: "ses_v7n2q8d4ke1s", device: "dev_6hc0r3p9wb5u",
      why: "An AI agent that signs its requests, acting for a customer who has used this account for two years.",
      scores: { verified_agent: 0.94, ai_agent: 0.04, person: 0.02, bot: 0 },
      rule: { id: "rule_verified_agents", name: "Allow verified AI agents" },
      signals: {
        device: [["automation_flag", "Automation flag", "Not set", "ok"], ["browser", "Browser", "Chrome 131 on Linux", "ok"], ["graphics", "Graphics", "Software renderer", "warn"], ["screen", "Screen", "1280 × 800", "ok"], ["time_zone", "Time zone", "Africa/Lagos", "ok"]],
        seen: [["visits", "This browser", "Visit 3", "ok"], ["device_accounts", "Other accounts", "1, for 2 years", "ok"], ["network", "Network", "Agent's published range", "ok"], ["agent_signature", "Agent signature", "Valid", "ok"]],
        behaviour: [["pointer", "Pointer", "14 moves · jumps", "warn"], ["scroll", "Scrolling", "4 scrolls", "ok"], ["typing", "Typing", "Even, like a script", "warn"], ["first_move", "First movement", "0.6 s", "ok"]],
      },
    },
  };
  Object.values(EXAMPLES).forEach((x) => { x.hint = "An example of what Ogbon returns for this kind of visit. Pick Your visit to see your own."; });

  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const json = (v) => {
    const levels = Object.values(v.signals).flat().filter((r) => r[3] !== "api").map((r) => `    { <span class="k">"key"</span>: <span class="s">"${r[0]}"</span>, <span class="k">"level"</span>: <span class="${r[3]}">"${r[3]}"</span> }`);
    const rule = v.rule ? `{ <span class="k">"id"</span>: <span class="s">"${v.rule.id}"</span>, <span class="k">"name"</span>: <span class="s">"${esc(v.rule.name)}"</span> }` : "null";
    return `{
  <span class="k">"verdict"</span>: <span class="${TONE[v.verdict]}">"${v.verdict}"</span>,
  <span class="k">"who"</span>: <span class="s">"${v.who}"</span>,
  <span class="k">"session_id"</span>: <span class="s">"${v.session}"</span>,
  <span class="k">"device_id"</span>: <span class="s">"${v.device}"</span>,
  <span class="k">"rule"</span>: ${rule},
  <span class="k">"signals"</span>: [
${levels.join(",\n")}
  ]
}`;
  };

  let tab = "you";
  const render = () => {
    const v = tab === "you" ? you() : EXAMPLES[tab];
    const tone = TONE[v.verdict];
    $("label").textContent = v.label;
    root.querySelector(".dm-live").classList.toggle("off", !v.live);
    const who = $("who");
    who.textContent = NAMES[v.who];
    who.className = `dm-who ${tone === "ok" ? "" : tone}`;
    $("why").textContent = v.why;
    const vd = $("verdict");
    vd.textContent = v.verdict[0].toUpperCase() + v.verdict.slice(1);
    vd.className = `fx-tag ${tone}`;
    $("confidence").textContent = `${Math.round(v.scores[v.who] * 100)}%`;
    $("ms").textContent = v.ms;
    $("session").textContent = v.session;
    $("hint").textContent = v.hint;
    root.querySelectorAll(".dm-bars li").forEach((li) => {
      const k = li.dataset.cls, p = Math.round((v.scores[k] || 0) * 100);
      li.querySelector("b").style.width = `${p}%`;
      li.querySelector("output").textContent = `${p}%`;
      li.className = k === v.who ? `top ${tone}` : "";
    });
    root.querySelectorAll("[data-group]").forEach((g) => {
      g.querySelector("ul").innerHTML = v.signals[g.dataset.group].map(([, name, value, level]) => `<li class="${level}"><i class="sr-only">${{ ok: "Normal", warn: "Unusual", bad: "Suspicious", api: "Checked by Ogbon" }[level]}: </i>${esc(name)}<span>${esc(value)}</span></li>`).join("");
    });
    const pre = $("json");
    if (pre) pre.innerHTML = json(v);
  };
  let timer = 0;
  function soon() { if (tab === "you" && !timer) timer = setTimeout(() => { timer = 0; render(); }, 250); }
  root.querySelectorAll("[data-demo-tab]").forEach((btn) => btn.addEventListener("click", () => {
    tab = btn.dataset.demoTab;
    root.querySelectorAll("[data-demo-tab]").forEach((x) => x.setAttribute("aria-selected", String(x === btn)));
    render();
  }));
  render();
});

// Home product pillars: hovering, focusing or tapping a tile opens it and folds the others. A short wait
// on hover keeps a mouse passing over a pillar from opening it.
document.querySelectorAll(".fx-tiles-3").forEach((row) => {
  const tiles = [...row.querySelectorAll(".fx-tile")];
  const open = (t) => tiles.forEach((x) => x.classList.toggle("is-open", x === t));
  tiles.forEach((t) => {
    let wait = 0;
    t.addEventListener("mouseenter", () => { wait = setTimeout(() => open(t), 70); });
    t.addEventListener("mouseleave", () => clearTimeout(wait));
    t.addEventListener("focusin", () => open(t));
    t.addEventListener("click", () => open(t));
  });
});

// Cookie consent, bottom left until the visitor chooses. Google Analytics (through Tag Manager) only stores cookies
// after Accept: the page head starts Google consent mode with analytics denied and replays a saved Accept. The choice
// is kept as ogbon-consent ("granted" or "denied"); Cookie settings in the footer opens the banner again.
(() => {
  const KEY = "ogbon-consent";
  const saved = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  let box = null;
  const close = () => { box?.remove(); box = null; document.body.classList.remove("cookie-open"); };
  const choose = (value) => {
    try { localStorage.setItem(KEY, value); } catch (e) { /* private mode: ask again next visit */ }
    if (typeof window.gtag === "function") window.gtag("consent", "update", { analytics_storage: value });
    close();
  };
  const open = () => {
    if (box) return;
    box = document.createElement("section");
    box.className = "cookie";
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", "Cookie consent");
    box.innerHTML =
      '<h2>Cookie consent</h2>' +
      '<p>We use essential cookies to run this site. With your permission, we also use analytics cookies to see how people use it. ' +
      'You can decline them, or change your choice anytime in Cookie settings. See our <a href="/privacy">Privacy policy</a>.</p>' +
      '<div class="cookie-actions"><button type="button" class="cookie-btn cookie-accept">Accept</button>' +
      '<button type="button" class="cookie-btn cookie-decline">Decline</button></div>';
    box.querySelector(".cookie-accept").addEventListener("click", () => choose("granted"));
    box.querySelector(".cookie-decline").addEventListener("click", () => choose("denied"));
    document.body.appendChild(box);
    document.body.classList.add("cookie-open");
  };
  document.querySelectorAll('a[href="#cookies"]').forEach((a) => a.addEventListener("click", (e) => {
    e.preventDefault();
    open();
    box?.querySelector(".cookie-accept")?.focus();
  }));
  if (!saved()) open();
})();

// The Ogbon film: a card bottom right (left of the chat button) with the film's cover and Play film. It opens the
// film with sound in a dialog; closing it, by the button, Escape or a click outside, stops the film.
(() => {
  const SRC = "/assets/film/ogbon-film.mp4";
  const card = document.createElement("button");
  card.type = "button";
  card.className = "film-card";
  card.setAttribute("aria-label", "Play the Ogbon film, 38 seconds");
  card.innerHTML =
    '<img src="/assets/film/ogbon-film-card.jpg" alt="" width="560" height="315" loading="lazy" decoding="async">' +
    '<span class="film-play" aria-hidden="true"><svg viewBox="0 0 10 12" width="10" height="12" shape-rendering="crispEdges"><path fill="currentColor" d="M0 0h2v12H0zM2 1h2v10H2zM4 2h2v8H4zM6 3h2v6H6zM8 4h2v4H8z"/></svg>Play film</span>';
  const dialog = document.createElement("dialog");
  dialog.className = "film-dialog";
  dialog.setAttribute("aria-label", "Ogbon film");
  dialog.innerHTML =
    '<button type="button" class="film-close" aria-label="Close the film"><svg viewBox="0 0 14 14" width="14" height="14"><path d="M1 1l12 12M13 1L1 13" stroke="currentColor" stroke-width="2"/></svg></button>' +
    '<video controls playsinline preload="none" poster="/assets/film/ogbon-film-poster.jpg"></video>';
  const video = dialog.querySelector("video");
  const shut = () => { video.pause(); if (dialog.open) dialog.close(); };
  card.addEventListener("click", () => {
    if (!video.getAttribute("src")) video.src = SRC;
    dialog.showModal();
    video.currentTime = 0;
    video.play().catch(() => { /* the controls are there if autoplay with sound is refused */ });
  });
  dialog.querySelector(".film-close").addEventListener("click", shut);
  dialog.addEventListener("click", (e) => { if (e.target === dialog) shut(); });
  dialog.addEventListener("close", () => { video.pause(); card.focus(); });
  document.body.append(card, dialog);
})();

// Theme switcher in the footer: System, Light or Dark, saved as ogbon-theme. The head script applies the
// saved choice before first paint; with no choice the site is light. System follows the OS live.
(() => {
  const KEY = "ogbon-theme";
  const root = document.documentElement;
  const media = window.matchMedia("(prefers-color-scheme: light)");
  const metas = document.querySelectorAll('meta[name="theme-color"]');
  const read = () => { try { return localStorage.getItem(KEY) || "light"; } catch (e) { return "light"; } };
  const apply = (choice) => {
    const light = choice === "light" || (choice === "system" && media.matches);
    if (light) root.dataset.theme = "light"; else delete root.dataset.theme;
    metas.forEach((m) => m.setAttribute("content", light ? "#FFFFFF" : "#141414"));
    document.querySelectorAll("[data-theme-set]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.themeSet === choice)));
  };
  document.querySelectorAll("[data-theme-set]").forEach((b) => b.addEventListener("click", () => {
    try { localStorage.setItem(KEY, b.dataset.themeSet); } catch (e) { /* private mode: this page only */ }
    apply(b.dataset.themeSet);
  }));
  media.addEventListener("change", () => { if (read() === "system") apply("system"); });
  apply(read());
})();

// Home hero pill: a light runs round the border at a steady speed (the attio.com effect). The conic gradient's centre
// slides along the pill's middle line and turns at each round end, so the lit arc follows the edge. Still with reduced motion.
document.querySelectorAll(".fx-news-glow").forEach((glow) => {
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const SPEED = 150; // px a second along the middle line
  let seen = true;
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(glow);
  const tick = (now) => {
    if (seen) {
      const w = glow.offsetWidth, h = glow.offsetHeight, r = h / 2, run = Math.max(w - h, 0);
      const cap = Math.PI * r, loop = 2 * run + 2 * cap;
      let d = ((now / 1000) * SPEED) % loop, x, a;
      if (d < run) { x = r + d; a = -80; } // top, left to right
      else if ((d -= run) < cap) { x = r + run; a = -80 + (d / cap) * 180; } // right end
      else if ((d -= cap) < run) { x = r + run - d; a = 100; } // bottom, right to left
      else { d -= run; x = r; a = 100 + (d / cap) * 180; } // left end
      glow.style.setProperty("--x", `${x}px`);
      glow.style.setProperty("--a", `${a}deg`);
    }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
});
