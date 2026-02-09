async function loadSettingsAndApply() {
  const res = await fetch('/api/v1/settings');
  const s = await res.json();

  document.body.classList.remove('orientation-portrait', 'orientation-landscape');
  document.body.classList.add(`orientation-${s.ui_orientation}`);

  const btn = document.getElementById('toggleOrientationBtn');
  if (btn) {
    btn.textContent = (s.ui_orientation === 'portrait')
      ? 'Switch to Landscape'
      : 'Switch to Portrait';
  }
}

async function toggleOrientation() {
  const isPortrait = document.body.classList.contains('orientation-portrait');
  const next = isPortrait ? 'landscape' : 'portrait';

  const rotateDisplay = true;

  await fetch('/api/v1/settings/orientation', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({ ui_orientation: next, rotate_display: rotateDisplay })
  });

  await loadSettingsAndApply();
}

document.addEventListener('DOMContentLoaded', () => {
  loadSettingsAndApply();
  const btn = document.getElementById('toggleOrientationBtn');
  if (btn) btn.addEventListener('click', toggleOrientation);
});
