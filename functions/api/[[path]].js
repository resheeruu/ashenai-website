const UPSTREAM = "https://ashenai-dashboard-api-proxy.master-russel159.workers.dev";

export async function onRequest({ request }) {
  const incoming = new URL(request.url);
  const target = new URL(incoming.pathname + incoming.search, UPSTREAM);
  if (!["GET", "POST", "PUT", "DELETE", "OPTIONS"].includes(request.method)) {
    return new Response("Method not allowed", { status: 405, headers: { Allow: "GET, POST, PUT, DELETE, OPTIONS" } });
  }
  try {
    const upstream = await fetch(new Request(target.toString(), request));
    const headers = new Headers(upstream.headers);
    const cookies = typeof upstream.headers.getSetCookie === "function"
      ? upstream.headers.getSetCookie()
      : [];
    if (cookies.length) {
      headers.delete("Set-Cookie");
      for (const cookie of cookies) headers.append("Set-Cookie", cookie);
    }
    headers.set("Cache-Control", "no-store");
    headers.set("X-Content-Type-Options", "nosniff");
    headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
    return new Response(upstream.body, {
      status: upstream.status,
      statusText: upstream.statusText,
      headers
    });
  } catch {
    return new Response(JSON.stringify({ error: "dashboard_api_unavailable" }), {
      status: 502,
      headers: {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "no-store",
        "X-Content-Type-Options": "nosniff"
      }
    });
  }
}
