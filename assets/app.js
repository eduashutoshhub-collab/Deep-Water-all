(function () {
  const data = window.PAGE_DATA;
  if (!data) return;

  const root = document.getElementById("documentRoot");
  const pageNav = document.getElementById("pageNav");
  const searchBox = document.getElementById("searchBox");

  const cards = [];
  const navButtons = [];

  function escapeHtml(text) {
    return text
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function escapeRegExp(text) {
    return text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function renderText(text, query) {
    const safe = escapeHtml(text);
    if (!query) return safe;

    const pattern = new RegExp("(" + escapeRegExp(query) + ")", "gi");
    return safe.replace(pattern, "<mark>$1</mark>");
  }

  data.pages.forEach(function (page) {
    const card = document.createElement("article");
    card.className = "page-card";
    card.id = "page-" + page.number;
    card.dataset.text = page.text.toLowerCase();
    card.innerHTML = [
      "<p class=\"eyebrow\">Document page</p>",
      "<h3>Page " + page.number + "</h3>",
      "<pre>" + renderText(page.text, "") + "</pre>"
    ].join("");
    root.appendChild(card);
    cards.push(card);

    const button = document.createElement("button");
    button.className = "page-jump";
    button.type = "button";
    button.textContent = "Page " + page.number;
    button.addEventListener("click", function () {
      document.getElementById("page-" + page.number).scrollIntoView({ behavior: "smooth", block: "start" });
    });
    pageNav.appendChild(button);
    navButtons.push(button);
  });

  function applyFilter(query) {
    let visibleCount = 0;
    cards.forEach(function (card, index) {
      const matches = !query || card.dataset.text.includes(query.toLowerCase());
      card.hidden = !matches;
      if (matches) {
        visibleCount += 1;
        const pre = card.querySelector("pre");
        const page = data.pages[index];
        pre.innerHTML = renderText(page.text, query);
      }
      navButtons[index].classList.toggle("page-jump--active", matches && !!query);
    });

    let empty = document.getElementById("emptyState");
    if (!visibleCount) {
      if (!empty) {
        empty = document.createElement("div");
        empty.id = "emptyState";
        empty.className = "empty-state";
        empty.textContent = "No matching text found in this document.";
        root.appendChild(empty);
      }
    } else if (empty) {
      empty.remove();
    }
  }

  searchBox.addEventListener("input", function (event) {
    applyFilter(event.target.value.trim());
  });
})();