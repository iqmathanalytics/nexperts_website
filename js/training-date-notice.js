/**
 * Injects the tentative-date disclaimer near intake / schedule surfaces.
 * Safe to load on any page; only mounts where schedule dates appear.
 */
(function (global) {
  "use strict";

  var NOTICE_TEXT =
    "Training Date is Tentative. Please refer to our Sales for confirmed schedule";

  function makeNotice(extraClass) {
    var p = global.document.createElement("p");
    p.className = "nx-training-date-notice" + (extraClass ? " " + extraClass : "");
    p.setAttribute("role", "note");
    p.textContent = NOTICE_TEXT;
    return p;
  }

  function alreadyHas(el) {
    return !!(el && el.querySelector && el.querySelector(".nx-training-date-notice"));
  }

  function insertAfter(ref, node) {
    if (!ref || !ref.parentNode || !node) return;
    if (ref.nextSibling) ref.parentNode.insertBefore(node, ref.nextSibling);
    else ref.parentNode.appendChild(node);
  }

  function textLooksLikeIntake(el) {
    var t = String((el && el.textContent) || "").toLowerCase();
    return (
      t.indexOf("next intake") !== -1 ||
      t.indexOf("intake") !== -1 ||
      t.indexOf("schedule") !== -1
    );
  }

  function mountCourseSurfaces() {
    global.document.querySelectorAll(".sidebar-meta").forEach(function (meta) {
      if (alreadyHas(meta.parentElement) || alreadyHas(meta)) return;
      if (!textLooksLikeIntake(meta)) return;
      insertAfter(meta, makeNotice());
    });

    global.document.querySelectorAll(".hero-meta").forEach(function (meta) {
      if (alreadyHas(meta.parentElement) || alreadyHas(meta)) return;
      if (!textLooksLikeIntake(meta)) return;
      insertAfter(meta, makeNotice());
    });

    global.document.querySelectorAll(".enroll-card .price-note").forEach(function (note) {
      var t = String(note.textContent || "").toLowerCase();
      if (t.indexOf("intake") === -1 && t.indexOf("promo applies") === -1) return;
      var card = note.closest(".enroll-card");
      if (!card || alreadyHas(card)) return;
      // Prefer placement under sidebar-meta; skip if that already mounted.
      if (card.querySelector(".sidebar-meta")) return;
      insertAfter(note, makeNotice());
    });
  }

  function mountScheduleSurfaces() {
    global.document.querySelectorAll(".schedule-sec, #schedule").forEach(function (sec) {
      if (alreadyHas(sec)) return;
      var filters = sec.querySelector(".schedule-filters");
      var table = sec.querySelector(".schedule-table");
      var head = sec.querySelector(".head, h2");
      var target = filters || head;
      if (target) {
        insertAfter(target, makeNotice());
      } else {
        sec.insertBefore(makeNotice(), sec.firstChild);
      }
      if (table && !sec.querySelector(".nx-training-date-notice--after")) {
        insertAfter(table, makeNotice("nx-training-date-notice--after"));
      }
    });
  }

  function init() {
    if (!global.document) return;
    mountCourseSurfaces();
    mountScheduleSurfaces();
  }

  if (global.document.readyState === "loading") {
    global.document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})(window);
