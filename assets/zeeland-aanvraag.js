(() => {
  const form = document.getElementById("zeeland-aanvraag");
  if (!form) return;
  const field = (name) => document.getElementById("zeeland-" + name).value.trim();
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    if (!field("plaats") || !field("huisnummer")) {
      const missing = field("plaats") ? "huisnummer" : "plaats";
      const input = document.getElementById("zeeland-" + missing);
      input.value = "";
      input.reportValidity();
      return;
    }
    const message = [
      "Goedendag Deba Schouwkracht, via uw Zeeland-pagina wil ik graag een prijs aanvragen voor schoorsteenvegen.",
      "Plaats: " + field("plaats"),
      "Postcode en huisnummer: " + field("postcode").toUpperCase() + " " + field("huisnummer"),
      "Type kachel of haard: " + field("toestel"),
      "Aantal rookkanalen: " + field("kanalen"),
    ].join("\n");
    window.location.assign("https://wa.me/31659012504?text=" + encodeURIComponent(message));
  });
  form.hidden = false;
})();
