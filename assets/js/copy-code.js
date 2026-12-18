/*
This file has been taken from following blogpost with some modifications:
https://koki-nakamura22.github.io/blog/2019/10/03/hugo-adding-copy-button/
Many thanks to Koki Nakamura!
*/

document.addEventListener("DOMContentLoaded", function(event) {
  'use strict';

  if (!(navigator.clipboard && window.isSecureContext) &&
      !(document.queryCommandSupported && document.queryCommandSupported('copy'))) {
    return;
  }

  let svgCopyCode = '<svg  xmlns="http://www.w3.org/2000/svg"  width="16"  height="16"  viewBox="0 0 24 24"  fill="none"  stroke="currentColor"  stroke-width="2"  stroke-linecap="round"  stroke-linejoin="round"  class="icon icon-tabler icons-tabler-outline icon-tabler-clipboard"><path stroke="none" d="M0 0h24v24H0z" fill="none"/><path d="M9 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2 -2v-12a2 2 0 0 0 -2 -2h-2" /><path d="M9 3m0 2a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v0a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2z" /></svg>';
  let svgSuccessCode = '<svg  xmlns="http://www.w3.org/2000/svg"  width="16"  height="16"  viewBox="0 0 24 24"  fill="none"  stroke="currentColor"  stroke-width="2"  stroke-linecap="round"  stroke-linejoin="round"  class="icon icon-tabler icons-tabler-outline icon-tabler-clipboard-check"><path stroke="none" d="M0 0h24v24H0z" fill="none"/><path d="M9 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2 -2v-12a2 2 0 0 0 -2 -2h-2" /><path d="M9 3m0 2a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v0a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2z" /><path d="M9 14l2 2l4 -4" /></svg>';
  let svgFailCode = '<svg  xmlns="http://www.w3.org/2000/svg"  width="16"  height="16"  viewBox="0 0 24 24"  fill="none"  stroke="currentColor"  stroke-width="2"  stroke-linecap="round"  stroke-linejoin="round"  class="icon icon-tabler icons-tabler-outline icon-tabler-clipboard-x"><path stroke="none" d="M0 0h24v24H0z" fill="none"/><path d="M9 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2 -2v-12a2 2 0 0 0 -2 -2h-2" /><path d="M9 3m0 2a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v0a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2z" /><path d="M10 12l4 4m0 -4l-4 4" /></svg>';

  // Localized labels are emitted by head.html as JSON (resources are shared
  // across languages, so they cannot be templated into this file).
  let labels = { copy: 'Copy code', copied: 'Copied to clipboard', failed: 'Copy failed' };
  try {
    let i18nEl = document.getElementById('anubis2-copy-code-i18n');
    if (i18nEl) {
      let parsed = JSON.parse(i18nEl.textContent);
      Object.keys(labels).forEach(function (k) {
        if (parsed[k]) labels[k] = parsed[k];
      });
    }
  } catch (e) {}

  // One shared polite live region announces the result to screen readers.
  let liveRegion = document.createElement('div');
  liveRegion.className = 'highlight-copy-status';
  liveRegion.setAttribute('role', 'status');
  liveRegion.setAttribute('aria-live', 'polite');
  document.body.appendChild(liveRegion);

  function announce(message) {
    liveRegion.textContent = '';
    // Re-set after a tick so repeated identical messages are announced again.
    setTimeout(function () { liveRegion.textContent = message; }, 50);
  }

  function changeIcon(el, innerHtml) {
    el.innerHTML = innerHtml;
    clearTimeout(el._resetTimer);
    el._resetTimer = setTimeout(() => {
      el.innerHTML = svgCopyCode;
    }, 2000);
  }

  function getCodeText(containerEl) {
    let codeEl = containerEl.querySelector('td:last-child pre code') ||
      containerEl.querySelector('pre code') ||
      containerEl.querySelector('pre') ||
      containerEl.firstElementChild;
    let clone = codeEl.cloneNode(true);
    // Drop inline line numbers (markup.highlight.lineNos = "inline").
    Array.prototype.forEach.call(clone.querySelectorAll('.ln, .lnt'), function (n) {
      n.parentNode.removeChild(n);
    });
    return clone.textContent;
  }

  function legacyCopy(text, focusBack) {
    let ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '0';
    ta.style.left = '-9999px';
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try {
      ok = document.execCommand('copy');
    } finally {
      document.body.removeChild(ta);
      if (focusBack) focusBack.focus();
    }
    return ok;
  }

  function copyText(text, btn) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).catch(function () {
        if (!legacyCopy(text, btn)) throw new Error('copy failed');
      });
    }
    return new Promise(function (resolve, reject) {
      legacyCopy(text, btn) ? resolve() : reject(new Error('copy failed'));
    });
  }

  function addCopyButton(containerEl) {
    let copyBtn = document.createElement("button");
    copyBtn.type = "button";
    copyBtn.className = "highlight-copy-btn";
    copyBtn.setAttribute('aria-label', labels.copy);
    copyBtn.title = labels.copy;
    copyBtn.innerHTML = svgCopyCode;

    // Match the button colors to the code block's (chroma) colors.
    let pre = containerEl.querySelector('pre');
    if (pre) {
      let cs = getComputedStyle(pre);
      containerEl.style.setProperty('--copy-btn-color', cs.color);
      containerEl.style.setProperty('--copy-btn-bg', cs.backgroundColor);
    }

    copyBtn.addEventListener('click', () => {
      let text;
      try {
        text = getCodeText(containerEl);
      } catch (e) {
        console && console.log(e);
        changeIcon(copyBtn, svgFailCode);
        announce(labels.failed);
        return;
      }
      copyText(text, copyBtn).then(function () {
        changeIcon(copyBtn, svgSuccessCode);
        announce(labels.copied);
      }, function (e) {
        console && console.log(e);
        changeIcon(copyBtn, svgFailCode);
        announce(labels.failed);
      });
    });

    containerEl.classList.add('has-copy-btn');
    containerEl.appendChild(copyBtn);
  }

  // Add copy button to code blocks
  const highlightBlocks = document.getElementsByClassName('highlight');
  Array.prototype.forEach.call(highlightBlocks, addCopyButton);
}, false);
