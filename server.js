const http = require("http");
const fs = require("fs");
const path = require("path");
const MIME = {
  ".html": "text/html; charset=utf-8",
  ".json": "application/manifest+json",
  ".js": "application/javascript",
  ".png": "image/png",
  ".svg": "image/svg+xml"
};
http.createServer((req, res) => {
  const cleanUrl = (req.url || "/").split("?")[0];
  const file = cleanUrl === "/" ? "index.html" : cleanUrl.replace(/^\/+/, "");
  const filePath = path.join(__dirname, file);
  if (!filePath.startsWith(__dirname + path.sep)) {
    res.writeHead(403);
    return res.end("Forbidden");
  }
  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404);
      return res.end("Not found");
    }
    const ext = path.extname(filePath);
    res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream" });
    res.end(data);
  });
}).listen(8080, "127.0.0.1", () => {
  console.log("MyTube running at http://localhost:8080");
});
