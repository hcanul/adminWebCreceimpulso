/** A print-only tab, opened during the click so browser popup policies do not lose the gesture. */
export function openDocumentPrintWindow(): Window {
  const target = window.open('about:blank', '_blank');
  if (!target)
    throw new Error(
      'Chrome bloqueó la pestaña de impresión. Permite ventanas emergentes para este sitio y vuelve a intentarlo.',
    );
  target.opener = null;
  target.document.title = 'Preparando impresión · Crece Impulso';
  target.document.body.textContent = 'Preparando documento para impresión…';
  return target;
}

/** Keep stored document text intact. Only the isolated print copy gets a non-printing toolbar. */
export async function renderDocumentPrintWindow(
  target: Window,
  html: string,
  beforePrint?: (document: Document) => void,
): Promise<void> {
  if (target.closed)
    throw new Error('La pestaña de impresión se cerró. Vuelve a pulsar Imprimir para abrirla.');
  const parsed = new DOMParser().parseFromString(html, 'text/html');
  // Server templates are escaped HTML; keep the print tab inert even if a future template adds active markup.
  parsed
    .querySelectorAll('script, iframe, object, embed, base, form, meta[http-equiv]')
    .forEach((node) => node.remove());
  parsed.querySelectorAll('*').forEach((node) => {
    for (const attr of [...node.attributes]) {
      if (/^on/i.test(attr.name) || /^(?:javascript|vbscript):/i.test(attr.value.trim()))
        node.removeAttribute(attr.name);
    }
  });
  const policy = parsed.createElement('meta');
  policy.httpEquiv = 'Content-Security-Policy';
  policy.content =
    "default-src 'none'; script-src 'none'; style-src 'unsafe-inline'; img-src data: blob: https: http:; font-src data: https: http:; base-uri 'none'; form-action 'none'";
  parsed.head.prepend(policy);
  const css = parsed.createElement('style');
  css.textContent =
    '.crece-print-tools{position:sticky;top:0;z-index:2147483647;display:flex;flex-wrap:wrap;align-items:center;gap:12px;background:#fff;border-bottom:2px solid #811335;padding:12px;font:14px Arial,sans-serif;color:#252936}.crece-print-tools button{border:0;border-radius:6px;background:#811335;color:white;padding:10px 16px;font:inherit;cursor:pointer}@media print{.crece-print-tools{display:none!important}}';
  parsed.head.append(css);
  target.document.open();
  target.document.write('<!doctype html>\n' + parsed.documentElement.outerHTML);
  target.document.close();
  const tools = target.document.createElement('div');
  tools.className = 'crece-print-tools';
  tools.setAttribute('role', 'toolbar');
  tools.setAttribute('aria-label', 'Opciones de impresión');
  const button = target.document.createElement('button');
  button.type = 'button';
  button.textContent = 'Imprimir o guardar PDF';
  button.addEventListener('click', () => {
    target.focus();
    target.print();
  });
  const hint = target.document.createElement('span');
  hint.textContent =
    'Selecciona tu impresora o «Guardar como PDF». También puedes usar ⌘P en Mac o Ctrl+P en Windows.';
  tools.append(button, hint);
  target.document.body.prepend(tools);
  const images = [...target.document.images].map((img) =>
    img.complete
      ? Promise.resolve()
      : new Promise<void>((resolve) => {
          img.addEventListener('load', () => resolve(), { once: true });
          img.addEventListener('error', () => resolve(), { once: true });
        }),
  );
  let timer: ReturnType<typeof setTimeout> | undefined;
  try {
    await Promise.race([
      Promise.all([...images, target.document.fonts.ready]),
      new Promise<void>((resolve) => {
        timer = setTimeout(resolve, 5000);
      }),
    ]);
  } finally {
    if (timer !== undefined) clearTimeout(timer);
  }
  if (!target.closed) {
    beforePrint?.(target.document);
    target.focus();
    target.print();
  }
}

export async function printDocumentFrame(
  frame: HTMLIFrameElement | null | undefined,
): Promise<void> {
  const html = frame?.contentDocument?.documentElement?.outerHTML;
  if (!html)
    throw new Error(
      'El documento todavía no está listo. Espera a que termine de cargar e inténtalo de nuevo.',
    );
  if (/Electron\//.test(navigator.userAgent)) {
    const view = frame.contentWindow;
    if (!view) throw new Error('La vista de impresión no está disponible.');
    view.focus();
    view.print();
    return;
  }
  const target = openDocumentPrintWindow();
  try {
    await renderDocumentPrintWindow(target, html);
  } catch (error) {
    target.close();
    throw error;
  }
}
