/** Compare the deployed entry module without downloading code or changing the current session. */
export async function deployedAppChanged(fetcher: typeof fetch = fetch): Promise<boolean> {
  if (!/^https?:$/.test(location.protocol)) return false;
  const selector = 'script[type="module"][src]';
  const current = document.querySelector<HTMLScriptElement>(selector)?.src;
  if (!current) return false;
  const url = new URL(import.meta.env.BASE_URL, location.origin);
  url.searchParams.set('check_version', String(Date.now()));
  const response = await fetcher(url.href, { cache: 'no-store', credentials: 'same-origin' });
  if (!response.ok || !response.headers.get('content-type')?.includes('text/html')) return false;
  const html = new DOMParser().parseFromString(await response.text(), 'text/html');
  const next = html.querySelector(selector)?.getAttribute('src');
  return !!next && new URL(next, response.url || url.href).href !== current;
}
