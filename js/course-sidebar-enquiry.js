/**
 * Course page sidebar enquiry — same payload flow as contact.html (NexpertsEnquiry).
 * Mounts Cloudflare Turnstile when NEXPERTS_ENQUIRY_CONFIG.turnstileSiteKey is set.
 */
(function (global) {
  "use strict";

  var TURNSTILE_SCRIPT =
    "https://challenges.cloudflare.com/turnstile/v0/api.js?onload=__nxTurnstileOnLoad&render=explicit";
  var TURNSTILE_ACTION = "course_enquiry";

  function teamInboxHint() {
    try {
      if (global.NexpertsEnquiry && global.NexpertsEnquiry.getTeamInbox) {
        var m = global.NexpertsEnquiry.getTeamInbox();
        if (m) return "Could not send your enquiry. Please try again or email " + m + ".";
      }
    } catch (_) {
      /* ignore */
    }
    return "Could not send your enquiry. Please try again or use the address on our Contact page.";
  }

  function getSiteKey() {
    try {
      var c = global.NEXPERTS_ENQUIRY_CONFIG || {};
      return String(c.turnstileSiteKey || c.recaptchaSiteKey || "").trim();
    } catch (_) {
      return "";
    }
  }

  function loadTurnstileApi() {
    if (global.turnstile && typeof global.turnstile.render === "function") {
      return Promise.resolve();
    }
    if (global.__nxTurnstileLoading) return global.__nxTurnstileLoading;

    global.__nxTurnstileLoading = new Promise(function (resolve, reject) {
      var settled = false;
      function done() {
        if (settled) return;
        settled = true;
        resolve();
      }
      function fail() {
        if (settled) return;
        settled = true;
        reject(
          new Error("Failed to load Cloudflare Turnstile. Check your connection and try again."),
        );
      }

      var prev = global.__nxTurnstileOnLoad;
      global.__nxTurnstileOnLoad = function () {
        try {
          if (typeof prev === "function") prev();
        } catch (_) {
          /* ignore */
        }
        done();
      };

      if (global.document.querySelector('script[data-nx-turnstile-api="1"]')) {
        var tries = 0;
        var t = global.setInterval(function () {
          tries += 1;
          if (global.turnstile && typeof global.turnstile.render === "function") {
            global.clearInterval(t);
            done();
          } else if (tries > 80) {
            global.clearInterval(t);
            fail();
          }
        }, 50);
        return;
      }

      var s = global.document.createElement("script");
      s.src = TURNSTILE_SCRIPT;
      s.async = true;
      s.defer = true;
      s.setAttribute("data-nx-turnstile-api", "1");
      s.onerror = fail;
      global.document.head.appendChild(s);
    });

    return global.__nxTurnstileLoading;
  }

  function ensureMount(form) {
    var host =
      form.querySelector("[data-nx-turnstile]") ||
      form.querySelector("[data-nx-recaptcha]");
    if (host) {
      host.className = "cef-turnstile";
      host.setAttribute("data-nx-turnstile", "");
      host.removeAttribute("data-nx-recaptcha");
      return host;
    }
    host = global.document.createElement("div");
    host.className = "cef-turnstile";
    host.setAttribute("data-nx-turnstile", "");
    var errEl = form.querySelector(".course-enquiry-err");
    var btn = form.querySelector(".cef-submit, button[type='submit']");
    if (errEl) {
      form.insertBefore(host, errEl);
    } else if (btn) {
      form.insertBefore(host, btn);
    } else {
      form.appendChild(host);
    }
    return host;
  }

  function renderWidget(form, siteKey) {
    if (form.dataset.nxTurnstileId) return Promise.resolve();
    return loadTurnstileApi().then(function () {
      return new Promise(function (resolve, reject) {
        try {
          if (form.dataset.nxTurnstileId) {
            resolve();
            return;
          }
          if (!global.turnstile || typeof global.turnstile.render !== "function") {
            reject(new Error("Turnstile API unavailable"));
            return;
          }
          var host = ensureMount(form);
          host.innerHTML = "";
          var widgetId = global.turnstile.render(host, {
            sitekey: siteKey,
            action: TURNSTILE_ACTION,
            theme: "light",
            size: "flexible",
          });
          form.dataset.nxTurnstileId = String(widgetId);
          resolve();
        } catch (err) {
          reject(err);
        }
      });
    });
  }

  function getToken(form) {
    var id = form.dataset.nxTurnstileId;
    if (id === undefined || id === "") return "";
    try {
      return String(global.turnstile.getResponse(id) || "").trim();
    } catch (_) {
      return "";
    }
  }

  function resetWidget(form) {
    var id = form.dataset.nxTurnstileId;
    if (id === undefined || id === "") return;
    try {
      global.turnstile.reset(id);
    } catch (_) {
      /* ignore */
    }
  }

  function clearFormFields(form) {
    try {
      form.reset();
    } catch (_) {
      /* ignore */
    }
    try {
      Array.prototype.forEach.call(form.elements, function (el) {
        if (!el || !el.name) return;
        if (el.type === "hidden") return;
        if (el.type === "checkbox" || el.type === "radio") {
          el.checked = !!el.defaultChecked;
          return;
        }
        if (el.tagName === "SELECT") {
          el.selectedIndex = 0;
          return;
        }
        if ("value" in el) el.value = "";
      });
    } catch (_) {
      /* ignore */
    }
    resetWidget(form);
  }

  function bindForm(form) {
    if (!form || form.dataset.nxEnquiryBound === "1") return;
    form.dataset.nxEnquiryBound = "1";

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var wrap = form.closest(".course-sidebar-enquiry");
      var errEl = wrap && wrap.querySelector(".course-enquiry-err");
      var okEl = wrap && wrap.querySelector(".course-enquiry-success");
      var siteKey = getSiteKey();

      if (!global.NexpertsEnquiry || !global.NexpertsEnquiry.submit) {
        if (errEl) {
          errEl.textContent = "Enquiry script failed to load. Refresh the page.";
          errEl.hidden = false;
        }
        return;
      }

      if (errEl) {
        errEl.hidden = true;
        errEl.textContent = "";
      }

      var prep = siteKey
        ? renderWidget(form, siteKey).then(function () {
            var token = getToken(form);
            if (!token) {
              throw new Error("Please complete the security check before sending.");
            }
            return token;
          })
        : Promise.resolve("");

      prep
        .then(function (token) {
          return global.NexpertsEnquiry.submit(form, {
            source: "course_sidebar",
            turnstileToken: token || undefined,
          });
        })
        .then(function () {
          clearFormFields(form);
          form.hidden = true;
          if (okEl) okEl.hidden = false;
          try {
            wrap.scrollIntoView({ behavior: "smooth", block: "nearest" });
          } catch (_) {
            /* ignore */
          }
        })
        .catch(function (x) {
          if (siteKey) resetWidget(form);
          if (errEl) {
            errEl.textContent = (x && x.message) ? x.message : teamInboxHint();
            errEl.hidden = false;
          }
        });
    });
  }

  function init() {
    var siteKey = getSiteKey();
    var forms = global.document.querySelectorAll(".course-enquiry-form");
    forms.forEach(function (form) {
      bindForm(form);
      if (siteKey) {
        renderWidget(form, siteKey).catch(function () {
          /* Widget may still appear on submit retry; avoid blocking page. */
        });
      }
    });
  }

  if (global.document) {
    if (global.document.readyState === "loading") {
      global.document.addEventListener("DOMContentLoaded", init);
    } else {
      init();
    }
  }
})(window);
