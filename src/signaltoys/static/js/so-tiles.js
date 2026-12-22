/* Signal Toys — harita altlığı uyumluluğu.
   CARTO basemaps (basemaps.cartocdn.com) need an API key since August 2026; requests without one
   show an "API KEY REQUIRED" watermark. This script wraps L.tileLayer while Leaflet loads:
     - With a CARTO key in Settings: ?key=… is added to CARTO URLs (original look).
     - Without one: it switches to keyless OpenStreetMap; dark (dark_all) layers are darkened with a CSS filter.
   Page code does not change. Load it BEFORE Leaflet. */
(function (w) {
  var KEY = (w.SO_CARTO_KEY || '').trim();
  var OSM = 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png';
  var OSM_ATTR = '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors';

  function rewrite(url, opts) {
    opts = Object.assign({}, opts || {});
    if (typeof url !== 'string' || url.indexOf('basemaps.cartocdn.com') === -1) return [url, opts];
    if (KEY) {
      return [url + (url.indexOf('?') === -1 ? '?' : '&') + 'key=' + encodeURIComponent(KEY), opts];
    }
    var dark = /dark_all|dark_nolabels|dark_only_labels|dark-matter/i.test(url);
    opts.subdomains = 'abc';
    opts.attribution = OSM_ATTR;
    if (opts.maxZoom && opts.maxZoom > 19) opts.maxZoom = 19;
    if (opts.maxNativeZoom === undefined) opts.maxNativeZoom = 19;
    if (dark) opts.className = ((opts.className || '') + ' so-dark-tiles').trim();
    return [OSM, opts];
  }

  function patch(L) {
    if (!L || L.__soTilesPatched || typeof L.tileLayer !== 'function') return L;
    var orig = L.tileLayer;
    var wrapped = function (url, opts) { var r = rewrite(url, opts); return orig.call(this, r[0], r[1]); };
    for (var k in orig) { if (Object.prototype.hasOwnProperty.call(orig, k)) wrapped[k] = orig[k]; }
    L.tileLayer = wrapped;
    L.__soTilesPatched = true;
    return L;
  }

  // Koyu tema filtresi (sadece anahtarsız modda kullanılır)
  try {
    var st = document.createElement('style');
    st.textContent = '.so-dark-tiles{filter:invert(1) hue-rotate(180deg) brightness(.82) contrast(.92) saturate(.55)}';
    (document.head || document.documentElement).appendChild(st);
  } catch (e) {}

  if (w.L) { patch(w.L); return; }
  var _L;
  try {
    Object.defineProperty(w, 'L', {
      configurable: true, enumerable: true,
      get: function () { return _L; },
      set: function (v) { _L = v; patch(v); }
    });
  } catch (e) {
    // defineProperty mümkün değilse Leaflet yüklendikten sonra yamala
    document.addEventListener('DOMContentLoaded', function () { patch(w.L); });
  }
})(window);
