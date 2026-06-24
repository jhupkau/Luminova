const welcomeButton = document.querySelector("#welcome-button");
const catCard = document.querySelector("#cat-card");

welcomeButton.addEventListener("click", () => {
  const isVisible = catCard.classList.toggle("is-visible");

  catCard.setAttribute("aria-hidden", String(!isVisible));
  welcomeButton.textContent = isVisible ? "Welcome back" : "Welcome";
});
