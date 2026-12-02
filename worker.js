// Iscrizione newsletter: inoltra nome ed email allo script Google di Irene,
// che aggiunge il contatto con l'etichetta "newsletter" e le manda un'email.
const SCRIPT_URL = "https://script.google.com/macros/s/AKfycbyoeZjGM_-CFALcm7RhRQ5vFuDzVS7zODtgxof4Nwl0UQoPYyCBivKPqQyc3NjVevco/exec"; // URL della web app di Google Apps Script (da incollare)
const TOKEN = "8a3fe8b99fd888c58918eeb8";

const json = (o, s = 200) =>
  new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json" } });
const clean = s => String(s || "").replace(/[\r\n]+/g, " ").trim().slice(0, 200);

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === "/api/subscribe" || url.pathname === "/api/unsubscribe") {
      const action = url.pathname === "/api/subscribe" ? "subscribe" : "unsubscribe";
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
          body: JSON.stringify({ token: TOKEN, action, name, email, lang: clean(d.lang) })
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
