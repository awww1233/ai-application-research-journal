(function () {
  "use strict";
  var filter = document.querySelector(".table-filter");
  var rows = Array.prototype.slice.call(document.querySelectorAll(".rm-article tbody tr"));
  rows.forEach(function (tr) { tr.dataset.text = tr.textContent.toLowerCase(); });
  if (filter) {
    filter.addEventListener("input", function () {
      var q = filter.value.trim().toLowerCase();
      rows.forEach(function (tr) {
        var hit = !q || tr.dataset.text.indexOf(q) !== -1;
        tr.classList.toggle("is-hidden", !hit);
      });
    });
  }
  var lightbox = document.getElementById("lightbox");
  var closeBtn = lightbox ? lightbox.querySelector(".lightbox-close") : null;
  var big = lightbox ? lightbox.querySelector("img") : null;
  document.querySelectorAll(".rm-article img").forEach(function (img) {
    img.addEventListener("click", function () {
      big.src = img.src; big.alt = img.alt || "图表";
      lightbox.classList.add("open");
    });
    img.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); img.click(); }
    });
  });
  function close() { if (lightbox) lightbox.classList.remove("open"); }
  if (closeBtn) closeBtn.addEventListener("click", close);
  if (lightbox) lightbox.addEventListener("click", function (e) { if (e.target === lightbox) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
})();
