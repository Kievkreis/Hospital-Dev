export const config = { runtime: 'edge' };
export default function handler(request) {
  return new Response(null, { status: 303, headers: {
    Location: new URL(request.url).origin + '/login.html',
    'Set-Cookie': 'hospital_dev_session=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax',
  } });
}
