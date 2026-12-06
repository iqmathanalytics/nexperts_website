/**
 * Course catalog: nav mega-menu deep links + homepage search.
 *
 * Search matches keywords (not only exact course titles). Multi-word queries
 * use AND token matching, so "ai automation" finds "AI-Powered Workflow
 * Automation" and similar courses even when words are not adjacent.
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

  // Student language → related terms found in titles/slugs/descriptions.
  var ALIAS_GROUPS = [
    [
      "ai",
      "artificial",
      "intelligence",
      "genai",
      "generative",
      "llm",
      "llms",
      "copilot",
      "chatgpt",
      "claude",
    ],
    [
      "automation",
      "automate",
      "automated",
      "automations",
      "workflow",
      "workflows",
      "rpa",
      "nocode",
      "zapier",
      "n8n",
    ],
    ["ethical", "hacking", "hacker", "ceh", "pentest", "penetration"],
    ["cyber", "cybersecurity", "security", "infosec"],
    ["cloud", "aws", "azure", "gcp", "google"],
    ["data", "analytics", "analyst", "science", "sql", "bi", "powerbi"],
    ["network", "networking", "ccna", "ccnp", "routing", "switching"],
    ["devops", "docker", "kubernetes", "cka", "cicd", "terraform"],
    ["project", "pmp", "capm", "agile", "scrum", "prince2", "itil"],
    ["python", "django", "pandas", "coding", "programming", "scripting"],
    ["agentic", "agents", "multiagent", "langgraph", "langchain", "rag"],
  ];

  // Curated extras for courses students ask for by topic, not formal title.
  var EXTRA_BY_SLUG = {
    "ai-workflow-automation-no-code":
      "ai automation no code nocode zapier make n8n power automate workflow ai-powered workflow automation intelligent workflows rpa",
    "generative-ai-workplace-productivity":
      "ai automation business automation workplace productivity gen ai chatgpt",
    "ai-powered-data-analytics": "ai analytics data analysis automation",
    "python-for-it-automation": "python automation scripting devops it automation",
    "salesforce-admin": "salesforce automation flow admin crm",
    "microsoft-copilot": "ai copilot microsoft 365 automation productivity",
    "prompt-engineering-certification": "ai prompt engineering chatgpt prompts",
    "agentic-ai": "ai agents agentic automation multi agent langgraph",
    "agentic-ai-engineering-5-day":
      "agentic ai engineering intensive 5 day langgraph langchain rag fastapi docker langsmith hrd corp",
    "chatgpt-masterclass": "ai chatgpt automation workplace",
    "claude-ai-productivity-90-minutes": "ai claude automation workplace",
    "comptia-ai-for-marketing-essentials":
      "ai marketing generative ai content campaigns audience research brand marketing essentials",
    "comptia-ai-essentials":
      "comptia ai essentials workplace generative ai prompting drafting responsible use every employee",
    "comptia-ai-for-sales-essentials":
      "comptia ai for sales essentials selling prospect research outreach discovery pipeline crm",
    "comptia-ai-fundamentals":
      "comptia ai fundamentals literacy prompting evaluation responsible ai education workplace",
    "comptia-secai-plus":
      "comptia secai+ secai cy0-001 ai security llm cybersecurity governance threat detection automation",
    "comptia-securityx":
      "comptia securityx cas-005 casp+ enterprise security architecture engineering hybrid cloud governance",
    "comptia-dataai":
      "comptia dataai datax dy0-001 data science machine learning modeling statistics mlops",
    coasp:
      "offensive ai security coasp prompt injection llm agentic adversarial ec-council 312-52",
    caiga:
      "caiga certified ai governance auditor ec-council 612-40 audit grc compliance assurance",
    caipm:
      "caipm certified ai program manager ec-council 312-41 adoption roadmap transformation value",
    "cc-certified-in-cybersecurity":
      "isc2 cc certified in cybersecurity entry level beginner foundation pearson hrd corp",
    ctia:
      "threat intelligence ctia osint threat hunting mitre att&ck diamond model soc intel analyst",
    ceh: "ethical hacking ceh cybersecurity penetration",
    "ceh-v13-ai": "ethical hacking ceh cybersecurity penetration",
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

  function variantsFor(tok) {
    for (var i = 0; i < ALIAS_GROUPS.length; i++) {
      if (ALIAS_GROUPS[i].indexOf(tok) !== -1) return ALIAS_GROUPS[i];
    }
    return [tok];
  }

  function wordMatchesVariant(word, variant) {
    if (!word || !variant) return false;
    if (word === variant) return true;
    // Prefix: "auto" → "automation"
    if (word.indexOf(variant) === 0) return true;
    // Longer keywords may match inside compound tokens ("workflow" in "workflows")
    if (variant.length >= 3 && word.indexOf(variant) !== -1) return true;
    if (word.length >= 3 && variant.indexOf(word) === 0) return true;
    return false;
  }

  function tokenInWords(tok, words) {
    var variants = variantsFor(tok);
    for (var i = 0; i < variants.length; i++) {
      for (var j = 0; j < words.length; j++) {
        if (wordMatchesVariant(words[j], variants[i])) return true;
      }
    }
    return false;
  }

  function cardSearchBlob(card) {
    var name = card.querySelector(".cname2");
    var desc = card.querySelector(".cdesc2");
    var slug = card.dataset.slug || "";
    var extras = EXTRA_BY_SLUG[slug] || "";
    var cats = cardCats(card).join(" ");
    var aiTag = card.getAttribute("data-ai") === "1" ? " ai artificial intelligence" : "";
    return (
      (name ? name.textContent : "") +
      " " +
      (desc ? desc.textContent : "") +
      " " +
      (card.dataset.vendor || "") +
      " " +
      (card.dataset.brand || "") +
      " " +
      (card.dataset.level || "") +
      " " +
      slug.replace(/-/g, " ") +
      " " +
      cats +
      aiTag +
      " " +
      extras
    );
  }

  function cardMatchesQuery(card, q) {
    q = (q || "").trim();
    if (!q) return true;

    var blob = normalizeText(cardSearchBlob(card));
    var phrase = normalizeText(q);
    if (phrase && blob.indexOf(phrase) !== -1) return true;

    var tokens = tokenize(q);
    if (!tokens.length) return blob.indexOf(phrase) !== -1;

    var words = blob.split(" ").filter(Boolean);
    for (var i = 0; i < tokens.length; i++) {
      if (!tokenInWords(tokens[i], words)) return false;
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
          "No courses match your search. Try another keyword or vendor.";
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
