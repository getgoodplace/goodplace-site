// Larkmoor's website form. It does what a builder's own form tool does: it emails the inquiry to
// the sales inbox, in the plain "Name: / Email:" shape those tools write. Someone on the sales
// team then forwards it to the builder's Goodplace address, as a real team would.
//
// Settings (Vercel, this project only): RESEND_API_KEY, LEAD_INBOX (where inquiries go) and,
// if it is not the default, LEAD_FROM.
const one = (v, max = 200) => String(v == null ? '' : v).replace(/[\r\n\t]+/g, ' ').trim().slice(0, max);

module.exports = async (req, res) => {
  if (req.method !== 'POST') { res.statusCode = 405; res.setHeader('Allow', 'POST'); return res.end('POST only'); }
  const b = req.body && typeof req.body === 'object' ? req.body : {};
  const viaPage = String(req.headers['content-type'] || '').includes('application/json');
  const done = (code, body) => {
    if (!viaPage && code < 400) { res.statusCode = 303; res.setHeader('Location', '/thank-you/'); return res.end(); }
    res.statusCode = code; res.setHeader('Content-Type', 'application/json'); return res.end(JSON.stringify(body));
  };
  const email = one(b.email, 254);
  const name = [one(b.first_name, 60), one(b.last_name, 60)].filter(Boolean).join(' ');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || !name) return done(400, { ok: false, why: 'A name and an email are needed.' });
  // A field people never see. Only a script fills it in.
  if (one(b.website)) return done(200, { ok: true, emailed: false });

  const lines = [
    'New inquiry from the Larkmoor Homes website', '',
    `Form: ${one(b.form) || 'Contact'}`, `Name: ${name}`, `Email: ${email}`, `Phone: ${one(b.phone, 40) || 'Not given'}`,
    `Community: ${one(b.community) || 'Not sure yet'}`,
    b.home ? `Home: ${one(b.home)}` : null, b.plan ? `Floor plan: ${one(b.plan)}` : null,
    b.visit_day ? `Would like to visit: ${one(b.visit_day)}` : null,
    `Working with an agent: ${b.has_agent ? 'Yes' : 'No'}`, '',
    'Message:', String(b.message == null ? '' : b.message).trim().slice(0, 2000) || '(none)', '',
    `Page: ${one(b.page, 300) || 'unknown'}`, `Sent: ${new Date().toUTCString()}`,
  ].filter((l) => l !== null);

  const key = process.env.RESEND_API_KEY, to = process.env.LEAD_INBOX;
  if (!key || !to) { console.error('visit form: RESEND_API_KEY or LEAD_INBOX is not set, so nothing was emailed'); return done(200, { ok: true, emailed: false }); }
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      from: process.env.LEAD_FROM || 'Larkmoor Homes website <website@trypeople.getgoodplace.com>',
      to: [to], reply_to: email, subject: `Website inquiry: ${name}${b.community ? ', ' + one(b.community) : ''}`, text: lines.join('\n'),
    }),
  });
  if (!r.ok) { console.error('visit form: the email service answered', r.status); return done(502, { ok: false, why: 'We could not send that. Please call us.' }); }
  return done(200, { ok: true, emailed: true });
};
