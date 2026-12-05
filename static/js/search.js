(function () {
  "use strict";
  const page = document.querySelector(".search-page");
  if (!page) return;
  const input = document.getElementById("search-input");
  const status = document.getElementById("search-status");
  const results = document.getElementById("search-results");
  const normalize = value => String(value || "").normalize("NFKD").replace(/\p{Diacritic}/gu,"").toLowerCase();
  const allowed = item => item && typeof item.title === "string" && typeof item.summary === "string" &&
    typeof item.section === "string" && Array.isArray(item.tags) && typeof item.permalink === "string" &&
    /^\/work\/[a-z0-9]+(?:-[a-z0-9]+)*\/$/.test(item.permalink);
  function render(items) {
    results.replaceChildren();
    for (const item of items) {
      const li = document.createElement("li");
      const link = document.createElement("a");
      link.className = "search-result-title";
      link.href = item.permalink;
      link.textContent = item.title;
      const meta = document.createElement("p");
      meta.className = "search-result-meta";
      meta.textContent = [item.section, ...item.tags].join(" · ");
      const description = document.createElement("p");
      description.textContent = item.summary;
      li.append(link, meta, description);
      results.append(li);
    }
  }
  fetch(page.dataset.searchIndex || "/index.json")
    .then(response => { if (!response.ok) throw Error("Catalog unavailable"); return response.json(); })
    .then(items => {
      if (!Array.isArray(items) || !items.every(allowed)) throw Error("Invalid catalog");
      function search() {
        const words = normalize(input.value).trim().split(/\s+/).filter(Boolean);
        const matches = items.map(item => {
          const title = normalize(item.title);
          const tags = normalize(item.tags.join(" "));
          const body = normalize(item.summary + " " + item.section);
          const score = words.reduce((total, word) => total + (title.includes(word) ? 5 : tags.includes(word) ? 3 : body.includes(word) ? 1 : -10000), 0);
          return {item, score};
        }).filter(result => result.score >= 0).sort((a,b) => b.score-a.score || a.item.title.localeCompare(b.item.title));
        status.textContent = matches.length + " of " + items.length + " reviewed projects";
        render(matches.map(result => result.item));
      }
      input.addEventListener("input", search);
      search();
    }).catch(() => { status.textContent = "Project catalog unavailable."; results.replaceChildren(); });
})();
