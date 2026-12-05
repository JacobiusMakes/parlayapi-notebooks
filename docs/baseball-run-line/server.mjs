import { createServer } from "node:http";
import { readFile } from "node:fs/promises";

const port = Number(process.env.PORT || 3000);
const assets = new Map([
  ["/", ["index.html", "text/html; charset=utf-8"]],
  ["/index.html", ["index.html", "text/html; charset=utf-8"]],
  ["/styles.css", ["styles.css", "text/css; charset=utf-8"]],
  ["/reader.js", ["reader.js", "text/javascript; charset=utf-8"]],
  ["/markets.js", ["markets.js", "text/javascript; charset=utf-8"]],
  ["/parlay-api-0.5.0.js", ["parlay-api-0.5.0.js", "text/javascript; charset=utf-8"]]
]);
const server = createServer(async (request, response) => {
  const asset = assets.get(request.url.split("?")[0]);
  if (!["GET", "HEAD"].includes(request.method)) {
    response.writeHead(405, { Allow: "GET, HEAD" }).end();
    return;
  }
  if (!asset) {
    response.writeHead(404).end();
    return;
  }
  try {
    let body = await readFile(new URL(asset[0], import.meta.url), "utf8");
    if (asset[0] === "index.html") body = body.replace(/^---\n[\s\S]*?\n---\n/, "");
    response.writeHead(200, { "Content-Type": asset[1], "Content-Length": Buffer.byteLength(body) });
    response.end(request.method === "HEAD" ? undefined : body);
  } catch {
    response.writeHead(500).end();
  }
});
server.listen(port, "127.0.0.1", () => {
  console.log("Open http://127.0.0.1:" + server.address().port);
});
