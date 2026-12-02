import { EmailMessage } from "cloudflare:email";

const TO = "italianoconirene@gmail.com";
const FROM = "newsletter@italianoconirene.com";

const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json" } });
const clean = s => String(s || "").replace(/[\r\n]+/g, " ").trim();
const b64 = s => btoa(unescape(encodeURIComponent(s)));

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === "/api/subscribe") {
      if (req.method !== "POST") return json({ ok: false }, 405);
      let d;
      try { d = await req.json(); } catch { return json({ ok: false }, 400); }
      if (d.website) return json({ ok: true });
      const email = clean(d.email).slice(0, 200);
      const name = clean(d.name).slice(0, 100);
      const lang = d.lang === "it" ? "italiano" : "inglese";
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ ok: false }, 400);
      const body = "Nuova iscrizione alla newsletter dal sito\n\n"
        + "Nome: " + (name || "(non indicato)") + "\n"
        + "Email: " + email + "\n"
        + "Lingua del sito: " + lang + "\n"
        + "Data: " + new Date().toLocaleString("it-IT", { timeZone: "Europe/Vienna" }) + "\n";
      const raw = [
        "From: Sito Italiano con Irene <" + FROM + ">",
        "To: " + TO,
        "Reply-To: " + email,
        "Subject: =?UTF-8?B?" + b64("Nuova iscrizione newsletter: " + (name || email)) + "?=",
        "Message-ID: <" + crypto.randomUUID() + "@italianoconirene.com>",
        "Date: " + new Date().toUTCString(),
        "MIME-Version: 1.0",
        "Content-Type: text/plain; charset=utf-8",
        "Content-Transfer-Encoding: base64",
        "",
        b64(body)
      ].join("\r\n");
      try {
        await env.MAILER.send(new EmailMessage(FROM, TO, raw));
        return json({ ok: true });
      } catch (e) {
        return json({ ok: false, error: String(e) }, 500);
      }
    }
    return env.ASSETS.fetch(req);
  }
};
