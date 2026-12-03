import { createReadStream } from "node:fs";
import { stat } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

import { server as wisp } from "@mercuryworkshop/wisp-js/server";

const ROOT = fileURLToPath(new URL("./public/", import.meta.url)).replace(/[\\/]+$/, "");
const PORT = Number.parseInt(process.env.PORT || "3000", 10);

wisp.options.hostname_whitelist = [
  /^auth\.itunes\.apple\.com$/,
  /^buy\.itunes\.apple\.com$/,
  /^init\.itunes\.apple\.com$/,
  /^p\d+-buy\.itunes\.apple\.com$/,
  /^gsa\.apple\.com$/,
  /^developerservices2\.apple\.com$/,
];
wisp.options.port_whitelist = [443];
wisp.options.allow_direct_ip = false;
wisp.options.allow_private_ips = false;
wisp.options.allow_loopback_ips = false;
wisp.options.allow_udp_streams = false;
wisp.options.allow_tcp_streams = true;
wisp.options.wisp_version = 1;

const MIME = new Map([
  [".css", "text/css; charset=utf-8"],
  [".html", "text/html; charset=utf-8"],
  [".ico", "image/x-icon"],
  [".js", "text/javascript; charset=utf-8"],
  [".json", "application/json; charset=utf-8"],
  [".map", "application/json; charset=utf-8"],
  [".png", "image/png"],
  [".svg", "image/svg+xml"],
  [".txt", "text/plain; charset=utf-8"],
  [".wasm", "application/wasm"],
  [".webmanifest", "application/manifest+json"],
  [".woff", "font/woff"],
  [".woff2", "font/woff2"],
]);

function securityHeaders(response) {
  response.setHeader("X-Content-Type-Options", "nosniff");
  response.setHeader("X-Frame-Options", "DENY");
  response.setHeader("Referrer-Policy", "strict-origin-when-cross-origin");
  response.setHeader("Cross-Origin-Opener-Policy", "same-origin");
  response.setHeader("Cross-Origin-Embedder-Policy", "require-corp");
  response.setHeader("Cross-Origin-Resource-Policy", "same-origin");
}

function json(response, status, body) {
  const payload = Buffer.from(JSON.stringify(body));
  securityHeaders(response);
  response.writeHead(status, {
    "Content-Type": "application/json; charset=utf-8",
    "Content-Length": payload.length,
    "Cache-Control": "no-store",
  });
  response.end(payload);
}

function resolveRequestPath(pathname) {
  let decoded;
  try {
    decoded = decodeURIComponent(pathname);
  } catch {
    return null;
  }
  const candidate = resolve(ROOT, decoded.replace(/^\/+/, ""));
  if (candidate !== ROOT && !candidate.startsWith(ROOT + sep)) {
    return null;
  }
  return candidate;
}

async function sendFile(request, response, filePath, cacheControl) {
  const info = await stat(filePath);
  if (!info.isFile()) {
    return false;
  }
  securityHeaders(response);
  response.writeHead(200, {
    "Content-Type": MIME.get(extname(filePath).toLowerCase()) || "application/octet-stream",
    "Content-Length": info.size,
    "Cache-Control": cacheControl,
  });
  if (request.method === "HEAD") {
    response.end();
    return true;
  }
  await new Promise((resolveStream, rejectStream) => {
    const stream = createReadStream(filePath);
    stream.on("error", rejectStream);
    stream.on("end", resolveStream);
    stream.pipe(response);
  });
  return true;
}

async function handleRequest(request, response) {
  if (request.method !== "GET" && request.method !== "HEAD") {
    response.writeHead(405, { Allow: "GET, HEAD" });
    response.end();
    return;
  }

  const url = new URL(request.url || "/", "http://localhost");
  if (url.pathname === "/healthz") {
    json(response, 200, { ok: true, service: "sideimpactor" });
    return;
  }

  const filePath = resolveRequestPath(url.pathname === "/" ? "/index.html" : url.pathname);
  if (!filePath) {
    response.writeHead(403);
    response.end();
    return;
  }

  const immutable = url.pathname.startsWith("/assets/");
  const cacheControl = immutable ? "public, max-age=31536000, immutable" : "no-cache";

  try {
    if (await sendFile(request, response, filePath, cacheControl)) {
      return;
    }
  } catch {
  }

  if (immutable) {
    response.writeHead(404);
    response.end();
    return;
  }

  try {
    if (await sendFile(request, response, resolve(ROOT, "index.html"), "no-cache")) {
      return;
    }
  } catch {
  }

  response.writeHead(404);
  response.end();
}

const server = createServer((request, response) => {
  handleRequest(request, response).catch(() => {
    if (!response.headersSent) {
      response.writeHead(500);
    }
    response.end();
  });
});

const sockets = new Set();

server.on("connection", (socket) => {
  sockets.add(socket);
  socket.on("close", () => sockets.delete(socket));
});

server.on("upgrade", (request, socket, head) => {
  sockets.add(socket);
  socket.on("close", () => sockets.delete(socket));

  let pathname;
  try {
    pathname = new URL(request.url || "/", "http://localhost").pathname;
  } catch {
    socket.destroy();
    return;
  }

  if (pathname !== "/wisp" && pathname !== "/wisp/") {
    socket.end("HTTP/1.1 404 Not Found\r\nConnection: close\r\n\r\n");
    return;
  }

  try {
    wisp.routeRequest(request, socket, head);
  } catch {
    socket.destroy();
  }
});

server.listen(PORT, "0.0.0.0", () => {
  console.log(`Side Impactor listening on 0.0.0.0:${PORT}`);
});

for (const signal of ["SIGINT", "SIGTERM"]) {
  process.on(signal, () => {
    server.closeAllConnections?.();
    for (const socket of sockets) {
      socket.destroy();
    }
    server.close(() => process.exit(0));
    setTimeout(() => process.exit(0), 2000).unref();
  });
}
