// Vendors a curated subset of Lucide icons (as raw SVG) into
// static/icons/lucide/, read at render time by apps/common/templatetags/lucide.py.
// Add a name here whenever a template needs a new {% lucide "..." %} icon.

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const SOURCE_DIR = path.join(ROOT, 'node_modules', 'lucide-static', 'icons');
const OUT_DIR = path.join(ROOT, 'static', 'icons', 'lucide');

const ICONS = [
  'car', 'map-pin', 'clock', 'users', 'shield-check', 'star', 'phone', 'mail',
  'menu', 'x', 'chevron-down', 'chevron-right', 'circle-check', 'credit-card',
  'play', 'arrow-right',
  'wallet', 'navigation', 'send', 'smartphone', 'download', 'zap', 'award',
  'headphones', 'route', 'banknote', 'calendar-check', 'message-circle',
  'thumbs-up', 'truck', 'user-check',
];

fs.mkdirSync(OUT_DIR, { recursive: true });

let missing = 0;
for (const name of ICONS) {
  const source = path.join(SOURCE_DIR, `${name}.svg`);
  if (!fs.existsSync(source)) {
    console.error(`Missing lucide icon: ${name}`);
    missing += 1;
    continue;
  }
  fs.copyFileSync(source, path.join(OUT_DIR, `${name}.svg`));
}

console.log(`vendored ${ICONS.length - missing}/${ICONS.length} lucide icons`);
if (missing > 0) process.exitCode = 1;
