// Cloudflare Pages advanced-mode worker.
// 1) The retired address handofflabs.pages.dev (exact host only) permanently redirects to kugiai.pages.dev.
// 2) Everything else is served from the static files, with basic security headers.
const OLD_HOST = "handofflabs.pages.dev";
const NEW_ORIGIN = "https://kugiai.pages.dev";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === OLD_HOST) {
      return Response.redirect(NEW_ORIGIN + url.pathname + url.search, 301);
    }
    const res = await env.ASSETS.fetch(request);
    const out = new Response(res.body, res);
    out.headers.set("X-Content-Type-Options", "nosniff");
    out.headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
    out.headers.set("X-Frame-Options", "SAMEORIGIN");
    out.headers.set("Permissions-Policy", "camera=(), microphone=(), geolocation=()");
    return out;
  },
};
