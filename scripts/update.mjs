// Hourly freshness check for Souls Gym. Runs in GitHub Actions (Node 20+, no dependencies).
// Sources, most official first:
//   1. Valve's own patch posts on Steam (ISteamNews, Deadlock app 1422450, "patchnotes" tag)
//   2. Valve's official changelog forum RSS (forums.playdeadlock.com)
//   3. The game's steam.inf (client build number + build date), mirrored from the shipped game files
//   4. Hero and item lists extracted from the current game files (deadlock-api assets)
// Writes status.json. Never wipes a value when a source is down; keeps the last good one.
import fs from 'node:fs';
import vm from 'node:vm';

const ROOT = new URL('..', import.meta.url).pathname;
const read = (f, d) => { try { return JSON.parse(fs.readFileSync(ROOT + f, 'utf8')); } catch { return d; } };
const prev = read('status.json', {});
const review = read('content-review.json', {});
const errors = [];

async function get(url, type = 'json') {
  for (let i = 0; i < 3; i++) {
    try {
      const r = await fetch(url, { headers: { 'user-agent': 'SoulsGym-updater (+https://soulsgym.github.io/soulsgym/)' } });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return type === 'json' ? await r.json() : await r.text();
    } catch (e) { if (i === 2) { errors.push(url.split('?')[0] + ': ' + e.message); return null; } await new Promise(s => setTimeout(s, 2000 * (i + 1))); }
  }
}

const clean = s => String(s || '').replace(/\[\/?[a-z*0-9=]+[^\]]*\]/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/\{STEAM_CLAN_IMAGE\}\S*/g, '').replace(/&quot;/g, '"').replace(/&#0?39;/g, "'").replace(/&amp;/g, '&').replace(/\\/g, '').replace(/\s+/g, ' ').trim();

// 1. Valve patch posts on Steam
let patches = prev.patches || [];
const news = await get('https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1422450&count=40&maxlength=0&feeds=steam_community_announcements');
if (news?.appnews?.newsitems) {
  const items = news.appnews.newsitems.filter(n => (n.tags || []).includes('patchnotes') || /update|hotfix|patch/i.test(n.title));
  if (items.length) patches = items.slice(0, 12).map(n => ({
    id: n.gid, title: n.title.replace(/^Deadlock\s*-\s*/i, ''), date: n.date * 1000,
    url: `https://store.steampowered.com/news/app/1422450/view/${n.gid}`, by: n.author || 'Valve', text: clean(n.contents)
  }));
}

// 2. Official changelog forum (backup source, and catches posts made only there)
const rss = await get('https://forums.playdeadlock.com/forums/changelog.10/index.rss', 'text');
if (rss) {
  const top = [...rss.matchAll(/<item>([\s\S]*?)<\/item>/g)].slice(0, 3).map(m => ({
    title: (m[1].match(/<title>([^<]*)<\/title>/) || [])[1],
    date: Date.parse((m[1].match(/<pubDate>([^<]*)<\/pubDate>/) || [])[1]),
    url: (m[1].match(/<link>([^<]*)<\/link>/) || [])[1]
  })).filter(x => x.title && x.date);
  for (const f of top) if (!patches.some(p => Math.abs(p.date - f.date) < 864e5 * 2)) patches.push({ id: 'forum-' + f.url, title: f.title, date: f.date, url: f.url, by: 'Valve', text: '' });
  patches.sort((a, b) => b.date - a.date);
  patches = patches.slice(0, 12);
}

// 3. Game build from steam.inf
let game = prev.game || null;
const inf = await get('https://raw.githubusercontent.com/SteamDatabase/GameTracking-Deadlock/master/game/citadel/steam.inf', 'text');
if (inf && /ClientVersion=(\d+)/.test(inf)) {
  const v = k => (inf.match(new RegExp(k + '=([^\\r\\n]+)')) || [])[1];
  game = { build: +v('ClientVersion'), built: Date.parse(v('VersionDate') + ' ' + v('VersionTime') + ' GMT-0800') || null };
} else {
  const si = await get('https://api.deadlock-api.com/v1/assets/steam-info');
  if (si?.client_version) game = { build: si.client_version, built: Date.parse(si.version_datetime) || null };
}

// 4. Compare our hand-written lessons with the heroes and items in the current game files
const D = vm.runInNewContext(fs.readFileSync(ROOT + 'data.js', 'utf8') + ';({H,IT,HCLASS})', {});
let content = prev.content || {};
const heroes = await get('https://api.deadlock-api.com/v1/assets/heroes?only_active=true');
const items = (await get('https://api.deadlock-api.com/v1/assets/items/by-type/upgrade')) || null;
if (Array.isArray(heroes) && heroes.length > 20) {
  const ours = new Set(Object.values(D.HCLASS));
  content.newHeroes = heroes.filter(h => !ours.has(h.class_name) && !h.disabled && !h.in_development).map(h => h.name);
}
if (Array.isArray(items) && items.length > 50) {
  const live = new Set(items.filter(i => i.shopable && !i.disabled).map(i => i.name));
  const ours = new Set(Object.values(D.IT).flat(2));
  content.newItems = [...live].filter(n => !ours.has(n)).sort();
  content.goneItems = [...ours].filter(n => !live.has(n)).sort();
}

// Which of Valve's patches came out after our last content review, and which heroes/items they touch
const names = [...D.H.map(h => h.name), ...Object.values(D.IT).flat(2)];
const reviewedAt = review.date || 0;
content.reviewed = review.title ? { title: review.title, date: review.date } : null;
content.pending = patches.filter(p => p.date > reviewedAt).map(p => ({
  id: p.id, title: p.title, date: p.date, url: p.url,
  touches: names.filter(n => new RegExp('\\b' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b').test(p.text))
}));

const latest = patches[0] || null;
const status = {
  checked: Date.now(),
  sources: ['Valve patch notes on Steam', 'Official Deadlock changelog forum', 'Deadlock game files'],
  game,
  patch: latest && { title: latest.title, date: latest.date, url: latest.url },
  patches: patches.slice(0, 6).map(({ text, ...p }) => p),
  content,
  errors
};
fs.writeFileSync(ROOT + 'status.json', JSON.stringify(status, null, 1) + '\n');

// Tell the workflow whether a brand-new patch appeared, so it can open an issue
const newOnes = patches.filter(p => !(prev.patches || []).some(q => q.id === p.id) && prev.patches);
if (process.env.GITHUB_OUTPUT && newOnes.length) {
  const body = newOnes.map(p => {
    const t = content.pending.find(x => x.id === p.id)?.touches || [];
    return `### [${p.title}](${p.url})\n${new Date(p.date).toUTCString()}\n\n${t.length ? 'Mentions: ' + t.join(', ') : 'No hero or item names matched.'}`;
  }).join('\n\n') + '\n\nThe lesson text needs a check against these notes. After it is updated, set content-review.json to the newest patch.';
  fs.writeFileSync(ROOT + '.patch-issue.md', body);
  fs.appendFileSync(process.env.GITHUB_OUTPUT, `new_patch=${newOnes[0].title.replace(/\n/g, ' ')}\n`);
}
console.log(JSON.stringify({ patch: status.patch?.title, game, pending: content.pending.length, newHeroes: content.newHeroes, newItems: content.newItems, goneItems: content.goneItems, errors }, null, 1));
