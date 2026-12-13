// Wine Capital of India: small enhancements. Every page works without this file.
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Mobile navigation */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var isOpen = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(isOpen));
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }

  /* Reveal sections once as they enter the view */
  var revealItems = document.querySelectorAll(".reveal");

  if ("IntersectionObserver" in window && !reduceMotion) {
    var revealObserver = new IntersectionObserver(function (entries, observer) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });

    revealItems.forEach(function (el) {
      revealObserver.observe(el);
    });
  } else {
    revealItems.forEach(function (el) {
      el.classList.add("is-visible");
    });
  }

  /* Grape-to-glass: highlight the step currently in view */
  var steps = document.querySelectorAll(".steps li");

  if (steps.length && "IntersectionObserver" in window && !reduceMotion) {
    var stepObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          steps.forEach(function (s) {
            s.classList.remove("is-current");
          });
          entry.target.classList.add("is-current");
        }
      });
    }, { rootMargin: "-40% 0px -50% 0px" });

    steps.forEach(function (s) {
      stepObserver.observe(s);
    });
  } else {
    steps.forEach(function (s) {
      s.classList.add("is-current");
    });
  }

  /* Searchable list with chip filters (wineries directory, glossary) */
  document.querySelectorAll("[data-filter-root]").forEach(function (root) {
    var items = root.querySelectorAll("[data-filter-item]");
    var search = root.querySelector("[data-filter-search]");
    var chipGroups = root.querySelectorAll("[data-filter-group]");
    var countOut = root.querySelector("[data-filter-count]");
    var emptyOut = root.querySelector("[data-filter-empty]");
    var active = {};

    chipGroups.forEach(function (group) {
      var key = group.getAttribute("data-filter-group");
      active[key] = "all";

      group.querySelectorAll("button[data-value]").forEach(function (chip) {
        chip.addEventListener("click", function () {
          active[key] = chip.getAttribute("data-value");
          group.querySelectorAll("button[data-value]").forEach(function (other) {
            other.setAttribute("aria-pressed", String(other === chip));
          });
          apply();
        });
      });
    });

    function apply() {
      var query = search ? search.value.trim().toLowerCase() : "";
      var shown = 0;

      items.forEach(function (item) {
        var text = item.getAttribute("data-search") || item.textContent;
        var matchesText = !query || text.toLowerCase().indexOf(query) !== -1;

        var matchesChips = Object.keys(active).every(function (key) {
          var wanted = active[key];
          if (wanted === "all") {
            return true;
          }
          var values = (item.getAttribute("data-" + key) || "").split("|");
          return values.indexOf(wanted) !== -1;
        });

        var visible = matchesText && matchesChips;
        item.hidden = !visible;
        if (visible) {
          shown += 1;
        }
      });

      if (countOut) {
        countOut.textContent = shown + (shown === 1 ? " result" : " results");
      }
      if (emptyOut) {
        emptyOut.hidden = shown !== 0;
      }
    }

    if (search) {
      search.addEventListener("input", apply);
    }

    apply();
  });
})();
