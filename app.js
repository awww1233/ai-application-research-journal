(function () {
  "use strict";

  const header = document.querySelector(".site-header");
  const progress = document.getElementById("readProgress");
  const nav = document.getElementById("chapterNav");
  const navLinks = nav ? Array.from(nav.querySelectorAll("a")) : [];
  const sections = navLinks
    .map((link) => document.querySelector(link.getAttribute("href")))
    .filter(Boolean);
  const topNav = document.querySelector(".top-nav");
  const menuButton = document.getElementById("menuButton");
  const promptButton = document.getElementById("copyPrompt");
  const promptTemplate = document.getElementById("promptTemplate");
  const toast = document.getElementById("toast");
  let toastTimer = 0;

  function showToast(message) {
    window.clearTimeout(toastTimer);
    toast.textContent = message;
    toast.classList.add("visible");
    toastTimer = window.setTimeout(() => toast.classList.remove("visible"), 1800);
  }

  function updateReadingState() {
    const scrollTop = window.scrollY;
    header.classList.toggle("is-scrolled", scrollTop > 8);
    const height = document.documentElement.scrollHeight - window.innerHeight;
    progress.style.width = `${height > 0 ? Math.min(100, (scrollTop / height) * 100) : 0}%`;

    let activeId = sections[0] ? sections[0].id : "";
    const threshold = window.innerHeight * 0.34;
    for (const section of sections) {
      if (section.getBoundingClientRect().top <= threshold) activeId = section.id;
    }
    navLinks.forEach((link) => {
      link.classList.toggle("active", link.getAttribute("href") === `#${activeId}`);
    });
  }

  if (menuButton && topNav) {
    menuButton.addEventListener("click", () => {
      const open = topNav.classList.toggle("open");
      menuButton.setAttribute("aria-expanded", String(open));
    });
    topNav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        topNav.classList.remove("open");
        menuButton.setAttribute("aria-expanded", "false");
      });
    });
  }

  promptButton.addEventListener("click", async () => {
    const text = promptTemplate.innerText;
    try {
      await navigator.clipboard.writeText(text);
      showToast("提示词模板已复制");
    } catch {
      const range = document.createRange();
      range.selectNodeContents(promptTemplate);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      showToast("已选中模板，请按 Ctrl+C 复制");
    }
  });

  window.addEventListener("scroll", updateReadingState, { passive: true });
  window.addEventListener("resize", updateReadingState);
  updateReadingState();
})();
