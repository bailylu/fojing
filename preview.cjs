// 仅供本地预览，部署时不需要。
const http = require("http"), fs = require("fs"), path = require("path");
const files = { "/": ["index.html", "text/html"], "/index.html": ["index.html", "text/html"], "/series.js": ["series.js", "text/javascript"] };
http.createServer((req, res) => {
  const f = files[req.url.split("?")[0]];
  if (!f) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": f[1] + "; charset=utf-8", "Cache-Control": "no-store" });
  res.end(fs.readFileSync(path.join(__dirname, "public", f[0])));
}).listen(8877, "127.0.0.1");
