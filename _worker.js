export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // 1. Permanent 301 Redirect for www -> apex (US SEO best practice)
    if (url.hostname.startsWith("www.")) {
      url.hostname = url.hostname.replace(/^www\./, "");
      return Response.redirect(url.toString(), 301);
    }

    // 1b. Permanent 301 Redirect for legacy corrupted currency slug -> canonical $25,000 slug
    if (url.pathname === "/posts/how-to-consolidate-000-in-credit-card-debt-with-a-single-low-apr-personal-loan.html") {
      url.pathname = "/posts/how-to-consolidate-25-000-in-credit-card-debt-with-a-single-low-apr-personal-loan.html";
      return Response.redirect(url.toString(), 301);
    }

    // 2. Serve static assets directly from Cloudflare Edge
    return env.ASSETS.fetch(request);
  }
};
