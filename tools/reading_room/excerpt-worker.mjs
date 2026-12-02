// The deployer supplies the validated URL-to-object map alongside this module.
export function serveExcerpts(files) {
  return {
    async fetch(request, env) {
      if (request.method !== "GET" && request.method !== "HEAD") {
        return new Response(null, { status: 405, headers: { Allow: "GET, HEAD" } });
      }
      const path = new URL(request.url).pathname;
      const key = files.get(path === "/" ? "/index.html" : path);
      if (!key) return new Response(null, { status: 404 });
      const headOnly = request.method === "HEAD";
      const object = headOnly ? await env.EXCERPTS.head(key) : await env.EXCERPTS.get(key);
      if (!object) return new Response(null, { status: 404 });
      const headers = new Headers();
      object.writeHttpMetadata(headers);
      headers.set("Cache-Control", "public, max-age=0, must-revalidate");
      headers.set("ETag", object.httpEtag);
      headers.set("Content-Length", String(object.size));
      headers.set("X-Content-Type-Options", "nosniff");
      return new Response(headOnly ? null : object.body, { headers });
    },
  };
}
