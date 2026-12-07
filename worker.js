// Iscrizione newsletter: inoltra nome ed email allo script Google di Irene,
// che aggiunge il contatto con l'etichetta "newsletter" e le manda un'email.
const SCRIPT_URL = "https://script.google.com/macros/s/AKfycbyoeZjGM_-CFALcm7RhRQ5vFuDzVS7zODtgxof4Nwl0UQoPYyCBivKPqQyc3NjVevco/exec"; // URL della web app di Google Apps Script (da incollare)
const TOKEN = "8a3fe8b99fd888c58918eeb8";
const PAUSED = [];

const json = (o, s = 200) =>
  new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json" } });
const clean = s => String(s || "").replace(/[\r\n]+/g, " ").trim().slice(0, 200);

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === "/google3e86d1813cba04c0.html")
      return new Response("google-site-verification: google3e86d1813cba04c0.html", { headers: { "content-type": "text/html; charset=utf-8" } });
    const ACTIONS = { "/api/subscribe": "subscribe", "/api/unsubscribe": "unsubscribe", "/api/test": "test" };
    const action = ACTIONS[url.pathname];
    if (action) {
      // TEMPORANEO: finché su Google non è pubblicata la nuova versione dello script,
      // test e disiscrizione verrebbero trattati come iscrizioni: li sospendo.
      if (PAUSED.includes(action)) return json({ ok: false }, 503);
      if (req.method !== "POST") return json({ ok: false }, 405);
      let d;
      try { d = await req.json(); } catch { return json({ ok: false }, 400); }
      if (d.website) return json({ ok: true }); // honeypot: bot
      const email = clean(d.email).toLowerCase();
      const name = clean(d.name);
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ ok: false }, 400);
      if (!SCRIPT_URL) return json({ ok: false }, 503);
      try {
        const r = await fetch(SCRIPT_URL, {
          method: "POST",
          headers: { "content-type": "text/plain" },
          body: JSON.stringify({
            token: TOKEN, action, name, email, lang: clean(d.lang),
            score: Number(d.score) || 0, level: clean(d.level).slice(0, 4),
            answers: String(d.answers || "").slice(0, 3000), newsletter: !!d.newsletter, desc: String(d.desc || "").slice(0, 600)
          })
        });
        const t = await r.text();
        return t.includes('"ok":true') ? json({ ok: true }) : json({ ok: false }, 502);
      } catch {
        return json({ ok: false }, 502);
      }
    }
    return env.ASSETS.fetch(req);
  }
};
