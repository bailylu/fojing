// 仅供本地预览，部署时不需要。
const http = require("http"), fs = require("fs"), path = require("path");
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".png": "image/png", ".svg": "image/svg+xml" };
http.createServer((req, res) => {
  const name = path.posix.normalize(req.url.split("?")[0]).slice(1) || "index.html";
  const file = path.join(__dirname, "public", name), type = types[path.extname(name)];
  if (!type || !fs.existsSync(file)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": type + (type.startsWith("image") ? "" : "; charset=utf-8"), "Cache-Control": "no-store" });
  res.end(fs.readFileSync(file));
}).listen(8877, "127.0.0.1");
