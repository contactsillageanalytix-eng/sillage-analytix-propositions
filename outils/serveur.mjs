// Serveur statique local proche de Netlify : compression brotli/gzip, requêtes partielles (vidéo), types MIME.
// Usage : node outils/serveur.mjs [racine] [port]
// VENDOR=<node_modules> sert /vendor/three/... et /vendor/lenis/... (copie locale des bibliothèques, pour les tests).
import { createServer } from 'node:http';
import { createReadStream, statSync, existsSync, readFileSync } from 'node:fs';
import { join, extname, normalize } from 'node:path';
import { brotliCompressSync, gzipSync } from 'node:zlib';

const root = process.argv[2] || '.';
const port = +(process.argv[3] || 8080);
const vendor = process.env.VENDOR || '';
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.avif': 'image/avif', '.mp4': 'video/mp4', '.webm': 'video/webm',
  '.woff2': 'font/woff2', '.ico': 'image/x-icon', '.txt': 'text/plain; charset=utf-8' };
const COMPRESS = /^(text\/|application\/json|image\/svg)/;

createServer((req, res) => {
  let path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  let file;
  if (vendor && path.startsWith('/vendor/')) file = join(vendor, normalize(path.slice(8)));
  else { if (path.endsWith('/')) path += 'index.html'; file = join(root, normalize(path)); }
  if (!existsSync(file) || statSync(file).isDirectory()) { res.writeHead(404); return res.end('404'); }
  const type = TYPES[extname(file)] || 'application/octet-stream';
  const size = statSync(file).size;
  const headers = { 'content-type': type, 'cache-control': 'no-cache', 'access-control-allow-origin': '*' };
  if (COMPRESS.test(type)) {
    const ae = req.headers['accept-encoding'] || '';
    let body = readFileSync(file);
    if (ae.includes('br')) { body = brotliCompressSync(body); headers['content-encoding'] = 'br'; }
    else if (ae.includes('gzip')) { body = gzipSync(body); headers['content-encoding'] = 'gzip'; }
    headers['content-length'] = body.length; headers['vary'] = 'accept-encoding';
    res.writeHead(200, headers); return res.end(req.method === 'HEAD' ? undefined : body);
  }
  headers['accept-ranges'] = 'bytes';
  const m = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
  if (m) {
    const start = m[1] ? +m[1] : size - +m[2], end = m[1] && m[2] ? +m[2] : size - 1;
    res.writeHead(206, { ...headers, 'content-range': `bytes ${start}-${end}/${size}`, 'content-length': end - start + 1 });
    return req.method === 'HEAD' ? res.end() : createReadStream(file, { start, end }).pipe(res);
  }
  res.writeHead(200, { ...headers, 'content-length': size });
  req.method === 'HEAD' ? res.end() : createReadStream(file).pipe(res);
}).listen(port, '127.0.0.1', () => console.log(`http://127.0.0.1:${port}/ (racine ${root})`));
