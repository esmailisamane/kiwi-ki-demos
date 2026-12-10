// Café Kiwi – Menü zum Aufklappen auf dem Handy (drei Striche oben rechts)
const burger = document.querySelector(".burger");
const menu = document.getElementById("menu");

burger.addEventListener("click", () => {
  const open = menu.classList.toggle("open");
  burger.setAttribute("aria-expanded", String(open));
  burger.setAttribute("aria-label", open ? "Menü schließen" : "Menü öffnen");
});

// Nach einem Klick auf einen Menüpunkt das Menü wieder schließen
menu.querySelectorAll("a").forEach((link) =>
  link.addEventListener("click", () => {
    menu.classList.remove("open");
    burger.setAttribute("aria-expanded", "false");
  })
);
