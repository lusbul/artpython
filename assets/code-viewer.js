(() => {
  const trigger = document.querySelector('[data-ap-open-code]');
  const originalDownload = document.getElementById('download');
  if (!trigger || !originalDownload) return;

  const dialog = document.createElement('dialog');
  dialog.className = 'ap-code-dialog';
  dialog.setAttribute('aria-labelledby', 'ap-code-title');
  dialog.innerHTML = '<header class="ap-code-header"><h2 class="ap-code-title" id="ap-code-title">Код Python</h2><div class="ap-code-actions"><button type="button" class="ap-code-button" data-copy>Копіювати</button><a class="ap-code-button" download>.py</a><button type="button" class="ap-code-button" data-close autofocus>Закрити</button></div></header><p class="ap-code-status" role="status"></p><pre class="ap-code-content" tabindex="0" aria-label="Повна програма Python"></pre>';
  document.body.append(dialog);

  const close = dialog.querySelector('[data-close]');
  const copy = dialog.querySelector('[data-copy]');
  const status = dialog.querySelector('[role="status"]');
  const code = dialog.querySelector('pre');
  const download = dialog.querySelector('a');
  let source = '', request;

  async function open() {
    if (dialog.open || !originalDownload.getAttribute('href')) return;
    const controller = new AbortController();
    request = controller;
    download.href = originalDownload.href;
    download.download = originalDownload.download || 'turtle.py';
    download.setAttribute('aria-label', 'Завантажити Python-файл');
    source = '';
    copy.disabled = true;
    status.textContent = '';
    code.textContent = 'Завантажуємо код…';
    dialog.showModal();
    code.scrollTop = 0;
    try {
      const response = await fetch(download.href, {signal: controller.signal, cache: 'no-cache'});
      if (!response.ok) throw Error('HTTP ' + response.status);
      const value = await response.text();
      if (request !== controller) return;
      source = value;
      code.textContent = source;
      copy.disabled = false;
    } catch {
      if (request !== controller || controller.signal.aborted) return;
      code.textContent = 'Не вдалося завантажити код. Спробуйте відкрити вікно ще раз або завантажити файл .py.';
    }
  }

  trigger.addEventListener('click', open);
  close.addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => {
    request?.abort();
    request = undefined;
    if (trigger.isConnected && trigger.getClientRects().length) trigger.focus({preventScroll: true});
  });
  copy.addEventListener('click', async () => {
    if (!source) return;
    try {
      await navigator.clipboard.writeText(source);
      status.textContent = 'Код скопійовано.';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'Код виділено. Скористайтеся командою «Копіювати».';
    }
  });
})();
