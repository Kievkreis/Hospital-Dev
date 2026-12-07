// Checks the password and sets a signed, HttpOnly session cookie for 30 days.
export const config = { runtime: 'edge' };

const COOKIE = 'hospital_dev_session';
const DAYS = 30;
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
const sha = async (text) => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));

async function sign(value, secret) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(value)));
}

const safeNext = (value) => (typeof value === 'string' && /^\/(?!\/)[\w\-./?=&%#]*$/.test(value) ? value : '/');

export default async function handler(request) {
  const origin = new URL(request.url).origin;
  const back = (params) => Response.redirect(`${origin}/login.html?${new URLSearchParams(params)}`, 303);
  if (request.method !== 'POST') return Response.redirect(`${origin}/login.html`, 303);

  const { SITE_PASSWORD: password, AUTH_SECRET: secret } = process.env;
  const form = await request.formData();
  const given = String(form.get('password') || '');
  const nextPath = safeNext(form.get('next'));
  if (!password || !secret) return back({ error: 'setup' });

  // compare digests so the check takes the same time whatever was typed
  const [a, b] = await Promise.all([sha(given), sha(password)]);
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  if (diff !== 0) {
    await new Promise((resolve) => setTimeout(resolve, 900)); // slows down guessing
    return back(nextPath === '/' ? { error: 'wrong' } : { error: 'wrong', next: nextPath });
  }

  const expires = String(Date.now() + DAYS * 864e5);
  const token = `${expires}.${await sign(expires, secret)}`;
  return new Response(null, {
    status: 303,
    headers: {
      Location: origin + nextPath,
      'Set-Cookie': `${COOKIE}=${token}; Path=/; Max-Age=${DAYS * 86400}; HttpOnly; Secure; SameSite=Lax`,
      'Cache-Control': 'no-store',
    },
  });
}
