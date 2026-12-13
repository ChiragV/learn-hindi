(function () {
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem("readhindi." + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem("readhindi." + k, JSON.stringify(v)); } catch (e) {} }
  };

  // Display toggles: one shared setting for every lesson, remembered between visits.
  document.querySelectorAll("[data-toggle]").forEach(function (btn) {
    var key = btn.getAttribute("data-toggle");
    var apply = function (on) {
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      document.body.classList.toggle("hide-" + key, !on);
    };
    apply(store.get("show-" + key, true));
    btn.addEventListener("click", function () {
      var on = btn.getAttribute("aria-pressed") !== "true";
      store.set("show-" + key, on);
      apply(on);
    });
  });

  // Tap Hindi text to hear it, when the browser has a Hindi voice.
  var synth = window.speechSynthesis;
  var voice = null;
  function pickVoice() {
    if (!synth) return;
    voice = synth.getVoices().filter(function (v) { return /^hi/i.test(v.lang); })[0] || null;
  }
  if (synth) { pickVoice(); synth.onvoiceschanged = pickVoice; }
  document.addEventListener("click", function (e) {
    var el = e.target.closest("[data-say]");
    if (!el || !synth) return;
    var u = new SpeechSynthesisUtterance(el.getAttribute("data-say"));
    u.lang = "hi-IN"; u.rate = 0.8;
    if (voice) u.voice = voice;
    synth.cancel();
    el.classList.add("speaking");
    u.onend = u.onerror = function () { el.classList.remove("speaking"); };
    synth.speak(u);
  });

  // Progress: mark chapters as read, show ticks in the contents, continue where you left off.
  var done = store.get("done", {});
  var chapter = document.body.getAttribute("data-chapter");
  var box = document.querySelector("[data-done]");
  if (chapter) store.set("last", location.pathname.split("/").pop());
  if (box && chapter) {
    box.checked = !!done[chapter];
    box.addEventListener("change", function () {
      done[chapter] = box.checked; store.set("done", done);
    });
  }
  document.querySelectorAll("[data-chapter-link]").forEach(function (a) {
    if (done[a.getAttribute("data-chapter-link")]) a.classList.add("is-done");
  });
  var cont = document.querySelector("[data-continue]");
  var last = store.get("last", null);
  if (cont && last) { cont.href = "lessons/" + last; cont.textContent = "Continue reading"; }
})();
