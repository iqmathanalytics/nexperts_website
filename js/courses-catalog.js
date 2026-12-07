/**
 * Course catalog: nav mega-menu deep links + homepage search.
 *
 * Search matches course titles only. Multi-word queries use AND token
 * matching, so every typed word must appear in the title. Aliases,
 * descriptions, vendors and topic keywords are ignored so a query like
 * "ccna" returns CCNA courses rather than unrelated networking cards.
 */
(function () {
  var STOPWORDS = {
    a: 1,
    an: 1,
    and: 1,
    for: 1,
    in: 1,
    of: 1,
    on: 1,
    or: 1,
    the: 1,
    to: 1,
    with: 1,
    course: 1,
    courses: 1,
    class: 1,
    classes: 1,
    training: 1,
    program: 1,
    programs: 1,
    programme: 1,
    programmes: 1,
    certification: 1,
    certifications: 1,
    cert: 1,
    certs: 1,
    malaysia: 1,
    nexperts: 1,
    academy: 1,
  };

  function cardCats(card) {
    var raw = card.getAttribute("data-cats");
    if (raw && raw.trim()) {
      return raw.trim().split(/\s+/);
    }
    var single = card.getAttribute("data-cat") || "";
    return single ? [single] : [];
  }

  function cardMatchesFilter(card, filterCat) {
    if (!filterCat || filterCat === "all") return true;
    if (filterCat === "ai" && card.getAttribute("data-ai") === "1") return true;
    return cardCats(card).indexOf(filterCat) !== -1;
  }

  /** Match sparse-vendor layout: 1→n1, 2→n2, else full 3-col grid. */
  function syncBrandBlockSize(block, visible) {
    block.classList.remove("brand-block--n1", "brand-block--n2");
    if (visible === 1) block.classList.add("brand-block--n1");
    else if (visible === 2) block.classList.add("brand-block--n2");
    var label = block.querySelector(".bh-count");
    if (label && visible > 0) {
      label.innerHTML =
        "<span>" + visible + "</span> course" + (visible === 1 ? "" : "s");
    }
  }

  function applyCatalogFilter(cat, brand) {
    var section = document.getElementById("courses");
    if (!section) return;

    var filterCat = cat && cat !== "all" ? cat : "all";
    document.querySelectorAll(".ftab").forEach(function (btn) {
      btn.classList.toggle("on", btn.dataset.cat === filterCat);
    });
    document.querySelectorAll(".brand-block").forEach(function (block) {
      var visible = 0;
      block.querySelectorAll(".cc").forEach(function (c) {
        var match = cardMatchesFilter(c, filterCat);
        if (brand && block.dataset.brand !== brand) match = false;
        if (match) {
          c.classList.add("show");
          visible++;
        } else {
          c.classList.remove("show");
        }
      });
      block.classList.toggle("b-hide", visible === 0);
      if (visible > 0) syncBrandBlockSize(block, visible);
    });

    if (brand) {
      var target = document.querySelector(
        '.brand-block[data-brand="' + brand.replace(/"/g, '\\"') + '"]'
      );
      if (target) {
        setTimeout(function () {
          target.scrollIntoView({ behavior: "smooth", block: "start" });
        }, 80);
      }
    }

    if (section) {
      setTimeout(function () {
        section.scrollIntoView({ behavior: "smooth", block: "start" });
      }, 40);
    }
  }

  function normalizeText(s) {
    return String(s || "")
      .toLowerCase()
      .replace(/&amp;/g, " and ")
      .replace(/[^a-z0-9+]+/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  function tokenize(s) {
    return normalizeText(s)
      .split(" ")
      .filter(function (tok) {
        return tok && !STOPWORDS[tok];
      });
  }

  function titleWords(title) {
    return normalizeText(title)
      .split(" ")
      .filter(Boolean);
  }

  function titleHasPhrase(words, phrase) {
    if (!phrase) return false;
    var joined = " " + words.join(" ") + " ";
    return joined.indexOf(" " + phrase + " ") !== -1;
  }

  function wordMatchesToken(word, tok) {
    if (!word || !tok) return false;
    if (word === tok) return true;
    // Typeahead only: "ccn" can match "ccna", but "ccna" must not match "ccnp".
    if (tok.length >= 2 && word.indexOf(tok) === 0) return true;
    return false;
  }

  function compactTitleMatch(tok, words) {
    if (!tok || tok.length < 3) return false;
    for (var i = 0; i < words.length; i++) {
      var acc = "";
      for (var j = i; j < words.length; j++) {
        acc += words[j];
        if (j > i && (acc === tok || acc.indexOf(tok) === 0)) return true;
      }
    }
    return false;
  }

  function tokenInTitle(tok, words) {
    for (var i = 0; i < words.length; i++) {
      if (wordMatchesToken(words[i], tok)) return true;
    }
    // Join split title words so "sdwan" still finds "SD-WAN".
    return compactTitleMatch(tok, words);
  }

  function cardTitle(card) {
    var name = card.querySelector(".cname2");
    return name ? name.textContent : "";
  }

  function cardMatchesQuery(card, q) {
    q = (q || "").trim();
    if (!q) return true;

    var title = normalizeText(cardTitle(card));
    var phrase = normalizeText(q);
    var words = titleWords(title);
    if (phrase && titleHasPhrase(words, phrase)) return true;

    var tokens = tokenize(q);
    if (!tokens.length) return titleHasPhrase(words, phrase);

    for (var i = 0; i < tokens.length; i++) {
      if (!tokenInTitle(tokens[i], words)) return false;
    }
    return true;
  }

  function syncSearchInputs(q) {
    var value = q || "";
    var catalog = document.getElementById("catalogSearch");
    if (catalog) catalog.value = value;
    document
      .querySelectorAll("form[data-nx-course-search] input[name='q']")
      .forEach(function (el) {
        el.value = value;
      });
  }

  function runCatalogSearch(q) {
    var input = document.getElementById("catalogSearch");
    var meta = document.getElementById("catalogSearchMeta");
    var clearBtn = document.querySelector(".catalog-search-clear");
    if (!document.getElementById("courses")) return;

    q = (q || "").trim();
    if (clearBtn) clearBtn.hidden = !q;

    var visibleCards = 0;
    var visibleBrands = 0;

    document.querySelectorAll(".brand-block").forEach(function (block) {
      var blockVisible = 0;
      block.querySelectorAll(".cc").forEach(function (card) {
        var match = cardMatchesQuery(card, q);
        if (match) {
          card.classList.add("show");
          blockVisible++;
          visibleCards++;
        } else {
          card.classList.remove("show");
        }
      });
      if (blockVisible === 0) {
        block.classList.add("b-hide");
      } else {
        block.classList.remove("b-hide");
        syncBrandBlockSize(block, blockVisible);
        visibleBrands++;
      }
    });

    if (meta) {
      if (!q) {
        meta.textContent = "";
      } else if (visibleCards === 0) {
        meta.textContent =
          "No courses match your search. Try another course title.";
      } else {
        meta.textContent =
          visibleCards +
          (visibleCards === 1 ? " course" : " courses") +
          " in " +
          visibleBrands +
          (visibleBrands === 1 ? " vendor" : " vendors");
      }
    }

    if (input && input.value.trim() !== q) {
      input.value = q;
    }
  }

  function goToCatalogSearch(q) {
    q = (q || "").trim();
    syncSearchInputs(q);

    if (!document.getElementById("courses")) {
      if (q) sessionStorage.setItem("nxCatalogQ", q);
      else sessionStorage.removeItem("nxCatalogQ");
      var url = q
        ? "/?q=" + encodeURIComponent(q) + "#courses"
        : "/#courses";
      window.location.href = url;
      return;
    }

    document.querySelectorAll(".ftab").forEach(function (btn) {
      btn.classList.toggle("on", btn.dataset.cat === "all");
    });
    runCatalogSearch(q);
    var section = document.getElementById("courses");
    if (section) {
      setTimeout(function () {
        section.scrollIntoView({ behavior: "smooth", block: "start" });
      }, 40);
    }
  }

  function readNavIntent() {
    var params = new URLSearchParams(window.location.search);
    var q = params.get("q") || sessionStorage.getItem("nxCatalogQ") || "";
    if (q) {
      sessionStorage.removeItem("nxCatalogQ");
      goToCatalogSearch(q);
      return;
    }

    var cat = params.get("cat") || sessionStorage.getItem("nxCatalogCat") || "";
    var brand =
      params.get("brand") || sessionStorage.getItem("nxCatalogBrand") || "";
    if (!cat && !brand) return;
    sessionStorage.removeItem("nxCatalogCat");
    sessionStorage.removeItem("nxCatalogBrand");
    applyCatalogFilter(cat || "all", brand || "");
  }

  document.addEventListener("click", function (e) {
    var link = e.target.closest(
      ".nav-courses-vendor, .nav-courses-section-link"
    );
    if (!link || !link.closest(".nav-courses-panel")) return;
    var cat = link.getAttribute("data-nav-cat") || "";
    var brand = link.getAttribute("data-nav-brand") || "";
    if (!document.getElementById("courses")) {
      sessionStorage.setItem("nxCatalogCat", cat);
      sessionStorage.setItem("nxCatalogBrand", brand);
      return;
    }
    e.preventDefault();
    applyCatalogFilter(cat, brand);
  });

  function initSearch() {
    var input = document.getElementById("catalogSearch");
    var clearBtn = document.querySelector(".catalog-search-clear");

    if (input) {
      input.addEventListener("input", function () {
        syncSearchInputs(input.value);
        runCatalogSearch(input.value);
      });
    }

    if (clearBtn) {
      clearBtn.addEventListener("click", function () {
        syncSearchInputs("");
        if (input) input.focus();
        document.querySelectorAll(".ftab").forEach(function (btn) {
          btn.classList.toggle("on", btn.dataset.cat === "all");
        });
        document.querySelectorAll(".brand-block").forEach(function (block) {
          block.classList.remove("b-hide");
          var n = 0;
          block.querySelectorAll(".cc").forEach(function (c) {
            c.classList.add("show");
            n++;
          });
          syncBrandBlockSize(block, n);
        });
        runCatalogSearch("");
      });
    }

    document
      .querySelectorAll("form[data-nx-course-search]")
      .forEach(function (form) {
        form.addEventListener("submit", function (e) {
          e.preventDefault();
          var field = form.querySelector("input[name='q']");
          goToCatalogSearch(field ? field.value : "");
        });
      });

    document
      .querySelectorAll("[data-nx-search-hint]")
      .forEach(function (btn) {
        btn.addEventListener("click", function () {
          goToCatalogSearch(btn.getAttribute("data-nx-search-hint") || "");
        });
      });
  }

  function init() {
    document.querySelectorAll(".brand-block").forEach(function (block) {
      var n = block.querySelectorAll(".cc.show").length;
      if (!n) n = block.querySelectorAll(".cc").length;
      if (n) syncBrandBlockSize(block, n);
    });
    initSearch();
    readNavIntent();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
