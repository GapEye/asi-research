(() => {
  const controls = document.querySelector("#review-speed");
  const rows = Array.from(document.querySelectorAll(".queue-row"));
  const reading = document.querySelector(".queue-reading");
  const tickets = 100;
  const minutesPerDraft = 6;
  const readings = {
    15: "At 15 seconds per review, all three pools finish at different times. With 100 workers, the reviewer gets every draft at minute 6 and clears all 100 in the next 25 minutes.",
    60: "At one minute per review, 10 and 100 workers both finish in 106 minutes. The hundred-worker pool produces its last draft at minute 6. The ten-worker pool produces its last draft at minute 60. Both keep the reviewer busy from minute 6 onward.",
    180: "At three minutes per review, even four workers can keep the reviewer busy. Every pool finishes at minute 306. Adding drafting slots only moves more tickets into the review queue."
  };

  function simulate(workers, minutesPerReview) {
    let draftReady = 0;
    let reviewFinished = 0;
    for (let ticket = 1; ticket <= tickets; ticket += 1) {
      draftReady = minutesPerDraft * Math.ceil(ticket / workers);
      reviewFinished = Math.max(draftReady, reviewFinished) + minutesPerReview;
    }
    return { draftReady, reviewFinished };
  }

  function update() {
    const seconds = Number(controls.querySelector("input:checked").value);
    const results = rows.map(row => simulate(Number(row.dataset.workers), seconds / 60));
    const longest = Math.max(...results.map(result => result.reviewFinished));
    rows.forEach((row, index) => {
      const { draftReady, reviewFinished } = results[index];
      row.querySelector(".queue-track i").style.width = (100 * draftReady / longest) + "%";
      row.querySelector(".queue-track b").style.width = (100 * (reviewFinished - draftReady) / longest) + "%";
      row.querySelector("strong").textContent = reviewFinished + " min";
    });
    reading.textContent = readings[seconds];
  }

  controls.addEventListener("change", update);
  update();
  controls.hidden = false;
})();
