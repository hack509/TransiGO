// Copies pinned JS libraries from node_modules into static/js/vendor/, so
// pages never depend on a CDN (matches the project's CSP/perf/offline goals).

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const OUT_DIR = path.join(ROOT, 'static', 'js', 'vendor');

// Each entry lists candidate source paths (first one that exists wins) —
// dist filenames occasionally change between minor versions of a package.
const FILES = [
  {
    out: 'htmx.min.js',
    candidates: ['node_modules/htmx.org/dist/htmx.min.js'],
  },
  {
    out: 'alpine.min.js',
    candidates: ['node_modules/alpinejs/dist/cdn.min.js'],
  },
  {
    out: 'chart.umd.js',
    candidates: [
      'node_modules/chart.js/dist/chart.umd.min.js',
      'node_modules/chart.js/dist/chart.umd.js',
    ],
  },
];

fs.mkdirSync(OUT_DIR, { recursive: true });

for (const file of FILES) {
  const source = file.candidates
    .map((candidate) => path.join(ROOT, candidate))
    .find((candidate) => fs.existsSync(candidate));

  if (!source) {
    console.error(`Could not find a source file for ${file.out}. Looked in:\n  ${file.candidates.join('\n  ')}`);
    process.exitCode = 1;
    continue;
  }

  // Les bundles minifiés référencent une source map que l'on ne vendorise pas.
  // Laissée en place, la référence fait échouer collectstatic (ManifestStatic-
  // FilesStorage résout chaque URL référencée), on la retire donc à la copie.
  const code = fs
    .readFileSync(source, 'utf8')
    .replace(/^\/\/# sourceMappingURL=.*$/gm, '')
    .replace(/\/\*# sourceMappingURL=.*?\*\//g, '');

  fs.writeFileSync(path.join(OUT_DIR, file.out), code);
  console.log(`vendored ${file.out}`);
}
