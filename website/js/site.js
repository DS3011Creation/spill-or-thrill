// Spill or Thrill website: the "Try a card" demo on the home page and small nav helpers.
(function () {
  // Close the phone menu after a link in it is tapped (same-page anchors keep it open otherwise).
  document.querySelectorAll(".menu").forEach(function (menu) {
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) menu.removeAttribute("open");
    });
    document.addEventListener("click", function (e) {
      if (!menu.contains(e.target)) menu.removeAttribute("open");
    });
  });

  // "Coming soon" buttons do nothing until there is a store link.
  document.querySelectorAll('[aria-disabled="true"]').forEach(function (a) {
    a.addEventListener("click", function (e) { if (!a.dataset.follow) e.preventDefault(); });
  });

  var card = document.getElementById("card");
  if (!card) return;

  // Real cards from the English deck (core/src/main/resources/cards_en.json).
  var deck = {
    truth: {
      chill: [
        "{name}, what is the funniest thing you have said in your sleep, or been told you said?",
        "What is the funniest autocorrect fail you have ever sent?",
        "{name}, what is a food you refuse to share?",
        "What is a trend you followed and now regret?",
        "{name}, what is the silliest thing you have ever been afraid of?"
      ],
      bold: [
        "{name}, what is something you pretended to be good at just to impress people?",
        "{name}, what would your search history title be if it were a movie?",
        "{name}, who in this room do you think would be the worst roommate, and why?",
        "What is the biggest lie you told as a kid and got away with?",
        "{name}, what is the most awkward first impression someone has had of you?"
      ],
      wild: [
        "{name}, what is the funniest way you have embarrassed yourself in front of a crush's friends?",
        "{name}, what is your most controversial opinion that you rarely share?",
        "{name}, what is the wildest rumour you have heard about this group?",
        "Who here has the most chaotic energy, and what is the best story to prove it?",
        "What is the biggest dramatic exit you have made from a party or hangout?"
      ]
    },
    dare: {
      chill: [
        "{name}, do your best impression of {other} until your next turn.",
        "Whisper everything you say for the next two rounds.",
        "Speak in a dramatic movie-trailer voice for the next two turns.",
        "Show the group the last photo in your gallery, or skip if you prefer.",
        "{name}, say something nice about every player in the room."
      ],
      bold: [
        "{name} and {other}, swap an item of clothing, such as a jacket or hat, for two rounds.",
        "Narrate the next minute of the game like a nature documentary.",
        "Do a slow dramatic reading of the back of a shampoo bottle.",
        "{name}, be everyone's personal assistant for one round and fetch whatever they ask, within reason.",
        "Teach the group a made-up handshake and make everyone do it."
      ],
      wild: [
        "Make up a rap about everyone in the room, one line each.",
        "{name}, pretend to be {other} until someone guesses who you are.",
        "Perform a one-person musical about the last thing you ate.",
        "Give a wedding-style toast for two random objects in the room.",
        "Perform a dramatic interpretive dance about your morning routine."
      ]
    }
  };
  var names = ["Asha", "Rohan", "Kabir", "Riya", "Arjun", "Meera"];
  var pts = { chill: 1, bold: 2, wild: 3 };
  var state = { kind: "truth", heat: "bold", last: "" };
  var $ = function (id) { return document.getElementById(id); };
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function draw() {
    var pool = deck[state.kind][state.heat], text;
    do { text = pick(pool); } while (pool.length > 1 && text === state.last);
    state.last = text;
    var name = pick(names), other;
    do { other = pick(names); } while (other === name);
    $("who").textContent = name;
    var el = $("card-text");
    el.textContent = text.split("{name}").join(name).split("{other}").join(other);
    el.classList.remove("swap"); void el.offsetWidth; el.classList.add("swap");
    card.dataset.kind = state.kind;
    $("chip-kind").textContent = state.kind === "truth" ? "Truth" : "Dare";
    $("chip-heat").textContent = state.heat.charAt(0).toUpperCase() + state.heat.slice(1);
    $("pts").textContent = "Done +" + pts[state.heat];
  }
  function setKind(k) {
    state.kind = k;
    $("pick-spill").setAttribute("aria-pressed", String(k === "truth"));
    $("pick-thrill").setAttribute("aria-pressed", String(k === "dare"));
    draw();
  }
  $("pick-spill").addEventListener("click", function () { setKind("truth"); });
  $("pick-thrill").addEventListener("click", function () { setKind("dare"); });
  document.querySelectorAll(".heat button").forEach(function (b) {
    b.addEventListener("click", function () {
      state.heat = b.dataset.heat;
      document.querySelectorAll(".heat button").forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      draw();
    });
  });
  $("draw").addEventListener("click", draw);
})();
