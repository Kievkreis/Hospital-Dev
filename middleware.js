// Password gate for the whole site. Every request passes through here before a file is served.
// The password itself lives in the Vercel environment variable SITE_PASSWORD, never in this repo.
import { next } from '@vercel/functions';

export const config = {
  // Everything except what the login screen itself needs.
  matcher: ['/((?!api/log(?:in|out)|login\\.html|favicon|apple-touch-icon|assets/fonts/|assets/logo/|assets/og-image).*)'],
};

const COOKIE = 'hospital_dev_session';
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');

async function sign(value, secret) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(value)));
}

export async function isValidSession(cookieHeader, secret) {
  if (!secret) return false;
  const match = (cookieHeader || '').match(new RegExp(`(?:^|;\\s*)${COOKIE}=([^;]+)`));
  if (!match) return false;
  const [expires, signature] = match[1].split('.');
  if (!expires || !signature || Number(expires) < Date.now()) return false;
  const expected = await sign(expires, secret);
  if (expected.length !== signature.length) return false;
  let diff = 0;
  for (let i = 0; i < expected.length; i++) diff |= expected.charCodeAt(i) ^ signature.charCodeAt(i);
  return diff === 0;
}

export default async function middleware(request) {
  if (await isValidSession(request.headers.get('cookie'), process.env.AUTH_SECRET)) {
    return next({ headers: { 'X-Robots-Tag': 'noindex, nofollow', 'Cache-Control': 'private, no-store' } });
  }
  const url = new URL(request.url);
  const login = new URL('/login.html', url);
  const wanted = url.pathname + url.search;
  if (wanted !== '/' && !url.pathname.startsWith('/assets/')) login.searchParams.set('next', wanted);
  return Response.redirect(login, 307);
}
