document.querySelectorAll('[data-chart-picker]').forEach((picker) => {
  const select = picker.querySelector('select');
  const plots = picker.querySelectorAll('[data-plot]');

  function showSelection() {
    for (const plot of plots) {
      plot.hidden = plot.dataset.plot !== select.value;
    }
  }

  select.addEventListener('change', showSelection);
  showSelection();
  picker.querySelector('.model-chart-control').hidden = false;
});
