/* Curriculum interaction layer: filtering, verification progress, active TOC, next lesson. */
(function () {
  function ready(fn) {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn);
    else fn();
  }

  function progressKey(path) {
    return `bwd-verify:${path.replace(/\/index\.html$/, "/")}`;
  }

  ready(function () {
    const filter = document.querySelector("#gfilter");
    const rows = [...document.querySelectorAll(".row[data-search]")];
    const chips = [...document.querySelectorAll(".stage-chip")];
    const empty = document.querySelector("#filter-empty");
    let stage = "all";

    function applyFilter() {
      const q = (filter?.value || "").trim().toLowerCase();
      let visible = 0;
      rows.forEach(row => {
        const stageMatch = stage === "all" || row.dataset.stage === stage;
        const textMatch = !q || row.dataset.search.includes(q);
        const show = stageMatch && textMatch;
        row.hidden = !show;
        if (show) visible += 1;
      });

      document.querySelectorAll(".catalog-block .rows").forEach(group => {
        const hasVisible = [...group.querySelectorAll(".row")].some(row => !row.hidden);
        group.hidden = !hasVisible;
        let node = group.previousElementSibling;
        if (node?.classList.contains("stage-blurb")) {
          node.hidden = !hasVisible;
          node = node.previousElementSibling;
        }
        if (node?.classList.contains("stage-h")) node.hidden = !hasVisible;
      });
      if (empty) empty.hidden = visible !== 0;
    }

    chips.forEach(chip => chip.addEventListener("click", () => {
      stage = chip.dataset.stageFilter;
      chips.forEach(item => item.classList.toggle("on", item === chip));
      applyFilter();
    }));
    document.querySelectorAll('.stage-cell[href^="#stage-"]').forEach(cell => {
      cell.addEventListener("click", event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button !== 0) return;
        const targetChip = chips.find(chip => chip.dataset.stageFilter === cell.getAttribute("href").slice(1));
        if (!targetChip) return;
        event.preventDefault();
        targetChip.click();
        document.querySelector(".catalog-block")?.scrollIntoView({ block: "start" });
        const target = rows.find(row => !row.hidden) || filter;
        target?.focus({ preventScroll: true });
      });
    });
    filter?.addEventListener("input", applyFilter);
    document.addEventListener("keydown", event => {
      if (event.key === "/" && filter && !/input|textarea/i.test(document.activeElement.tagName)) {
        event.preventDefault();
        filter.focus();
      }
    });

    rows.forEach(row => {
      try {
        const path = new URL(row.getAttribute("href"), location.href).pathname;
        const saved = JSON.parse(localStorage.getItem(progressKey(path)) || "null");
        if ((saved && saved.complete === true) || (Array.isArray(saved) && saved.length && saved.every(Boolean))) row.classList.add("done");
      } catch (_) {}
    });

    const guide = document.querySelector("article.guide");
    if (guide && !document.querySelector(".curriculum-index")) {
      const firstStrong = guide.querySelector("p strong");
      if (firstStrong && /^(goal|目标|目標|objetivo)[:：]/i.test(firstStrong.textContent.trim())) {
        firstStrong.closest("p").classList.add("lesson-goal");
      }

      const checks = [...guide.querySelectorAll('input[type="checkbox"]')];
      if (checks.length) {
        const key = progressKey(location.pathname);
        let saved = [];
        try {
          const raw = JSON.parse(localStorage.getItem(key) || "[]");
          saved = Array.isArray(raw) ? raw : (Array.isArray(raw?.state) ? raw.state : []);
        } catch (_) {}
        checks.forEach((input, index) => { input.checked = saved[index] === true; });

        const counter = document.createElement("span");
        counter.className = "check-progress";
        const firstList = checks[0].closest("ul,ol");
        firstList?.before(counter);
        const update = () => {
          const state = checks.map(input => input.checked);
          const required = checks.filter(input => input.dataset.optional !== "true");
          const requiredState = required.map(input => input.checked);
          counter.textContent = `${requiredState.filter(Boolean).length}/${requiredState.length}`;
          const complete = requiredState.length > 0 && requiredState.every(Boolean);
          try { localStorage.setItem(key, JSON.stringify({ state, complete })); } catch (_) {}
          if (complete) document.body.classList.add("lesson-complete");
          else document.body.classList.remove("lesson-complete");
        };
        checks.forEach(input => input.addEventListener("change", update));
        update();
      }

      const tocDetails = guide.querySelector(".toc");
      const tocRail = guide.querySelector(".toc-rail");
      const guideMain = guide.querySelector(".guide-main");
      const guideLayout = guide.querySelector(".guide-layout");
      const wideToc = matchMedia("(min-width: 1000px)");
      const syncTocMode = () => {
        if (tocDetails) tocDetails.open = wideToc.matches;
        if (!tocRail || !guideMain || !guideLayout) return;
        if (wideToc.matches) {
          if (tocRail.parentElement !== guideLayout) guideLayout.appendChild(tocRail);
        } else {
          const firstH2 = guideMain.querySelector("h2");
          if (firstH2 && tocRail.parentElement !== guideMain) guideMain.insertBefore(tocRail, firstH2);
        }
      };
      syncTocMode();
      wideToc.addEventListener("change", syncTocMode);

      const next = guide.querySelector(".guide-pager .pg-next");
      if (next) {
        const bar = document.createElement("aside");
        bar.className = "lessonbar";
        const title = next.querySelector(".pg-t")?.textContent || next.textContent;
        const label = next.querySelector(".pg-dir")?.textContent || "Next";
        const continueLabel = { en: "Continue", zh: "继续", ja: "続ける", pt: "Continuar" }[document.documentElement.lang] || "Continue";
        bar.innerHTML = `<div class="lessonbar-inner"><span>${label.replace(/→/g, "").trim()} · ${title}</span><a href="${next.getAttribute("href")}">${continueLabel}</a></div>`;
        document.body.appendChild(bar);
        document.body.classList.add("has-lessonbar");

        let ticking = false;
        const syncLessonbar = () => {
          ticking = false;
          const rect = guide.getBoundingClientRect();
          const readThrough = (innerHeight - rect.top) / Math.max(1, rect.height);
          const visible = readThrough > 0.62;
          bar.classList.toggle("is-visible", visible);
          bar.inert = !visible;
          bar.setAttribute("aria-hidden", String(!visible));
        };
        const requestSync = () => {
          if (ticking) return;
          ticking = true;
          requestAnimationFrame(syncLessonbar);
        };
        addEventListener("scroll", requestSync, { passive: true });
        addEventListener("resize", requestSync);
        syncLessonbar();
      }

      const tocLinks = [...guide.querySelectorAll(".toc a")];
      if (tocLinks.length) {
        const targets = tocLinks
          .map(link => [link, document.getElementById(decodeURIComponent(link.hash.slice(1)))])
          .filter(([, target]) => target);
        let tocTicking = false;
        const syncActiveToc = () => {
          tocTicking = false;
          const scrollMargin = Math.max(0, ...targets.map(([, target]) => parseFloat(getComputedStyle(target).scrollMarginTop) || 0));
          const readingLine = Math.max(innerHeight * 0.2, scrollMargin + 8);
          let active = null;
          targets.forEach(([link, target]) => {
            if (target.getBoundingClientRect().top <= readingLine) active = link;
          });
          tocLinks.forEach(link => {
            const on = link === active;
            link.classList.toggle("active", on);
            if (on) link.setAttribute("aria-current", "location");
            else link.removeAttribute("aria-current");
          });
        };
        const requestTocSync = () => {
          if (tocTicking) return;
          tocTicking = true;
          requestAnimationFrame(syncActiveToc);
        };
        addEventListener("scroll", requestTocSync, { passive: true });
        addEventListener("resize", requestTocSync);
        syncActiveToc();
      }
    }
  });
})();
