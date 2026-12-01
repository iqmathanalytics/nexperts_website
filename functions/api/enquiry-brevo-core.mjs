/**
 * Website enquiry → Brevo + Google Sheet + Zoho CRM (shared logic for Netlify + Cloudflare Pages).
 * Zoho upsert lives in `./zoho-crm.mjs`. Sheet / Zoho run in parallel with email (sheet retries
 * transient failures). Sheet / Zoho failures do not fail the HTTP 200 when email succeeds.
 */

import { isZohoConfigured, upsertEnquiryLead } from "./zoho-crm.mjs";

const BREVO_URL = "https://api.brevo.com/v3/smtp/email";

/** All public links inside Brevo HTML/text emails use this host (never preview / Netlify). */
const PRODUCTION_PUBLIC_SITE = "https://www.nexpertsacademy.com";

const DEFAULT_SHEET_URL =
  "https://docs.google.com/spreadsheets/d/1vuZbvwAkuwIFU1F-CLjz8xMOKRXpJp0vqKCGbiZt0PE/edit?usp=sharing";

/** Keep in sync with webAppUrl in js/enquiry-config.js — used when hosting env omits APPS_SCRIPT_ENQUIRY_URL. */
const DEFAULT_APPS_SCRIPT_ENQUIRY_URL =
  "https://script.google.com/macros/s/AKfycbyNSKTV_CkeClhp0_dNkDRmWZR67iAvzvZe4e_uSjNV1djhswzm1W6SE1_D1Ky2d47ULQ/exec";

function corsHeaders() {
  const allow = String(process.env.BREVO_ALLOWED_ORIGINS || "*").trim() || "*";
  return {
    "Access-Control-Allow-Origin": allow,
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Content-Type": "application/json; charset=utf-8",
  };
}

function clientIpFromHeaders(headers) {
  const h = headers || {};
  const cf = String(h["cf-connecting-ip"] || "").trim();
  if (cf) return cf;
  const xff = String(h["x-forwarded-for"] || "")
    .split(",")[0]
    .trim();
  if (xff) return xff;
  return String(h["x-real-ip"] || "").trim();
}

const TURNSTILE_ACTION_COURSE = "course_enquiry";

function turnstileExpectedHostnames() {
  const fromEnv = String(process.env.TURNSTILE_HOSTNAMES || "")
    .split(",")
    .map((h) => h.trim().toLowerCase())
    .filter(Boolean);
  if (fromEnv.length) return new Set(fromEnv);
  // Production defaults when env is unset (do not include localhost here).
  return new Set(["www.nexpertsacademy.com", "nexpertsacademy.com"]);
}

/**
 * Cloudflare Turnstile siteverify. When TURNSTILE_SECRET is unset, returns skipped.
 * @returns {Promise<{ ok: boolean, skipped?: boolean, error?: string }>}
 */
async function verifyTurnstile(token, remoteip, secret) {
  const sec = String(secret || "").trim();
  if (!sec) return { ok: true, skipped: true };
  const response = String(token || "").trim();
  if (!response || response.length > 2048) {
    return { ok: false, error: "turnstile_required" };
  }
  const expectedHostnames = turnstileExpectedHostnames();
  try {
    const body = new URLSearchParams();
    body.set("secret", sec);
    body.set("response", response);
    if (remoteip) body.set("remoteip", remoteip);
    const res = await fetch(
      "https://challenges.cloudflare.com/turnstile/v0/siteverify",
      {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body,
      },
    );
    if (!res.ok) {
      return { ok: false, error: "turnstile_unavailable" };
    }
    const json = await res.json().catch(() => null);
    if (
      !json ||
      json.success !== true ||
      String(json.action || "") !== TURNSTILE_ACTION_COURSE
    ) {
      return { ok: false, error: "turnstile_failed" };
    }
    const hostname = String(json.hostname || "")
      .trim()
      .toLowerCase();
    if (!hostname || !expectedHostnames.has(hostname)) {
      return { ok: false, error: "turnstile_failed" };
    }
    return { ok: true };
  } catch {
    return { ok: false, error: "turnstile_unavailable" };
  }
}

function escapeHtml(s) {
  return String(s || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function dash(v) {
  const s = String(v ?? "").trim();
  return s ? s : "—";
}

const INTERNAL_INBOX_ENV_KEYS = [
  "BREVO_INTERNAL_TO",
  "BREVO_ENQUIRY_TO",
  "NEXPERTS_ENQUIRY_EMAIL",
  "ENQUIRY_EMAIL",
];

const FALLBACK_INTERNAL_INBOX = "vaheed.2000@gmail.com";

/** First non-empty env among common names (avoids typos / wrong var on Netlify). */
function resolveInternalInboxRaw(env) {
  const e = env || process.env || {};
  for (const k of INTERNAL_INBOX_ENV_KEYS) {
    const v = String(e[k] || "").trim();
    if (v) return v;
  }
  return "";
}

function isLikelyEmail(s) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(s || "").trim());
}

/** Brevo `to` list: supports comma/semicolon-separated addresses in env. */
function internalRecipientsList(env) {
  const raw = resolveInternalInboxRaw(env);
  if (!raw) {
    return [{ email: FALLBACK_INTERNAL_INBOX, name: "Nexperts Enquiries" }];
  }
  const parts = raw
    .split(/[,;]+/)
    .map((x) => x.trim())
    .filter(isLikelyEmail);
  if (!parts.length) {
    return [{ email: FALLBACK_INTERNAL_INBOX, name: "Nexperts Enquiries" }];
  }
  return parts.map((email) => ({ email, name: "Nexperts Enquiries" }));
}

function primaryInternalInbox(env) {
  return internalRecipientsList(env)[0].email;
}

function getEmailSiteBase(env) {
  const e = env || process.env || {};
  const override = String(e.NEXPERTS_EMAIL_SITE_URL || "").trim().replace(/\/$/, "");
  if (override && /^https:\/\//i.test(override)) return override;
  return PRODUCTION_PUBLIC_SITE;
}

function getCtx(data, env) {
  const e = env || process.env || {};
  const site = String(e.NEXPERTS_PUBLIC_SITE_URL || PRODUCTION_PUBLIC_SITE).replace(/\/$/, "");
  const emailSite = getEmailSiteBase(e);
  const sheet = String(e.NEXPERTS_LEADS_SHEET_URL || DEFAULT_SHEET_URL).trim();
  const internal = primaryInternalInbox(e);
  const first = String(data.first || "").trim();
  const last = String(data.last || "").trim();
  const fullName = `${first} ${last}`.trim() || "there";
  return { site, emailSite, sheet, internal, first, last, fullName };
}

const RESERVED_ROOT_SLUGS = new Set([
  "courses",
  "about",
  "contact",
  "contact-us",
  "privacy-policy",
  "api",
  "admin",
  "index",
  "404",
  "functions",
]);

/** Public course page URL for the "View curriculum" button in the student email. */
function resolveCurriculumPageUrl(data, emailSite) {
  const base = String(emailSite || "").replace(/\/$/, "");
  const rel = String((data && data.curriculumPage) || "").trim();
  if (rel && /^courses\/[a-z0-9._-]+\.html$/i.test(rel)) {
    return `${base}/${rel}`;
  }
  if (rel && /^courses\/[a-z0-9._-]+$/i.test(rel)) {
    return `${base}/${rel}`;
  }
  if (rel && /^\/courses\/[a-z0-9._-]+$/i.test(rel)) {
    return `${base}${rel}`;
  }
  if (rel && /^\/[a-z0-9._-]+$/i.test(rel)) {
    const slug = rel.slice(1);
    if (slug && !RESERVED_ROOT_SLUGS.has(slug.toLowerCase())) {
      return `${base}${rel}`;
    }
  }
  if (rel && /^[a-z0-9._-]+$/i.test(rel) && !RESERVED_ROOT_SLUGS.has(rel.toLowerCase())) {
    return `${base}/${rel}`;
  }
  const pageUrl = String((data && data.pageUrl) || "").trim();
  if (pageUrl) {
    try {
      const u = new URL(pageUrl);
      const p = u.pathname || "";
      if (/\/courses\/[^/]+\.html$/i.test(p)) {
        return `${base}${p.startsWith("/") ? p : "/" + p}`;
      }
      if (/\/courses\/[^/]+$/i.test(p)) {
        return `${base}${p.startsWith("/") ? p : "/" + p}`;
      }
      if (/^\/[a-z0-9._-]+\.html$/i.test(p) && !/^\/courses\//i.test(p)) {
        const stem = p.replace(/\.html$/i, "");
        const slug = stem.replace(/^\//, "");
        if (slug && !RESERVED_ROOT_SLUGS.has(slug.toLowerCase())) {
          return `${base}${stem}`;
        }
      }
      if (/^\/[a-z0-9._-]+\/?$/i.test(p) && p !== "/") {
        const clean = p.replace(/\/$/, "");
        const slug = clean.slice(1);
        if (slug && !RESERVED_ROOT_SLUGS.has(slug.toLowerCase())) {
          return `${base}${clean}`;
        }
      }
    } catch (_) {
      /* ignore */
    }
  }
  return "";
}

/** Table row: label | value (email-safe layout) */
function trRow(label, value) {
  const v = escapeHtml(dash(value));
  return `<tr>
  <td style="padding:12px 16px;border-bottom:1px solid #e2e8f0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#64748b;width:34%;vertical-align:top;font-weight:600;">${escapeHtml(label)}</td>
  <td style="padding:12px 16px;border-bottom:1px solid #e2e8f0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#0f172a;vertical-align:top;">${v.replace(/\n/g, "<br/>")}</td>
</tr>`;
}

function ctaButton(href, label, bg = "#1d4ed8") {
  const u = escapeHtml(href);
  const t = escapeHtml(label);
  return `<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 8px 12px 0;display:inline-table;">
  <tr><td style="border-radius:10px;background:${bg};">
    <a href="${u}" target="_blank" rel="noopener" style="display:inline-block;padding:14px 22px;font-family:Arial,Helvetica,sans-serif;font-size:14px;font-weight:700;color:#ffffff;text-decoration:none;">${t}</a>
  </td></tr></table>`;
}

function emailWrapper(inner, footerLines) {
  const foot = footerLines || [
    "Nexperts Academy · IT certifications &amp; training Malaysia",
    "You received this because you submitted an enquiry on our website.",
  ];
  const footHtml = foot.map((l) => `${l}<br/>`).join("");
  return `<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="X-UA-Compatible" content="IE=edge"></head>
<body style="margin:0;padding:0;background:#f1f5f9;-webkit-text-size-adjust:100%;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#f1f5f9;padding:24px 12px;">
<tr><td align="center">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;background:#ffffff;border-radius:16px;overflow:hidden;box-shadow:0 4px 24px rgba(15,23,42,.08);border:1px solid #e2e8f0;">
  ${inner}
  </table>
  <p style="font-family:Arial,Helvetica,sans-serif;font-size:11px;color:#94a3b8;max-width:560px;margin:16px auto 0;line-height:1.5;">
    ${footHtml}
  </p>
</td></tr></table>
</body></html>`;
}

function buildStudentEmailHtml(data, ctx) {
  const { emailSite, internal, fullName } = ctx;
  const curriculumUrl = resolveCurriculumPageUrl(data, emailSite);
  const inner = `
<tr><td style="background:linear-gradient(135deg,#1e40af 0%,#2563eb 55%,#3b82f6 100%);padding:28px 28px 24px;">
  <p style="margin:0 0 6px;font-family:Georgia,'Times New Roman',serif;font-size:22px;font-weight:400;color:#ffffff;line-height:1.25;">Thank you, ${escapeHtml(fullName)}</p>
  <p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#dbeafe;line-height:1.55;opacity:.95;">Your enquiry is in good hands. A member of our team will respond within <strong style="color:#fff;">4 business hours</strong> (Kuala Lumpur time).</p>
</td></tr>
<tr><td style="padding:26px 24px 8px;">
  <p style="margin:0 0 14px;font-family:Arial,Helvetica,sans-serif;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#1d4ed8;">What you sent us</p>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;">
    ${trRow("Full name", `${data.first || ""} ${data.last || ""}`.trim())}
    ${trRow("Email", data.email)}
    ${trRow("Phone / WhatsApp", data.phone)}
    ${trRow("Preferred office", data.office)}
    ${trRow("Course interest", data.course)}
    ${trRow("Enquiry type", data.type)}
    ${trRow("Your message", data.message)}
    ${trRow("Submitted", data.submittedAt)}
  </table>
</td></tr>
${
  curriculumUrl
    ? `<tr><td style="padding:0 24px 18px;">
  <p style="margin:0 0 10px;font-family:Arial,Helvetica,sans-serif;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#1d4ed8;">Your course</p>
  ${ctaButton(curriculumUrl, "View curriculum")}
  <p style="margin:10px 0 0;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#64748b;line-height:1.55;">Full programme outline, schedule options, and pricing for the course you enquired about.</p>
</td></tr>`
    : ""
}
<tr><td style="padding:8px 24px 20px;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:12px;">
    <tr><td style="padding:18px 20px;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#1e3a8a;line-height:1.6;">
      <strong style="display:block;margin-bottom:8px;color:#1d4ed8;">What happens next</strong>
      · We review your goals and match you to the right intake.<br/>
      · If you asked about <strong>corporate training</strong> or <strong>HRD Corp</strong>, we may include a tailored outline.<br/>
      · Need something sooner? Reply to this email or write to <a href="mailto:${escapeHtml(internal)}" style="color:#1d4ed8;font-weight:600;">${escapeHtml(internal)}</a>
    </td></tr>
  </table>
</td></tr>
<tr><td style="padding:4px 24px 28px;">
  <p style="margin:0 0 14px;font-family:Arial,Helvetica,sans-serif;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#64748b;">Explore more</p>
  ${ctaButton(`${emailSite}/#courses`, "Browse certification courses")}
  ${ctaButton(`${emailSite}/contact`, "Contact & offices", "#0f172a")}
  <p style="margin:16px 0 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#475569;">
    <a href="https://nexpertsai.com" target="_blank" rel="noopener" style="color:#1d4ed8;font-weight:700;text-decoration:none;">Nexperts AI →</a>
    <span style="color:#94a3b8;"> &nbsp;·&nbsp; </span>
    <a href="${escapeHtml(emailSite)}/#roadmap" target="_blank" rel="noopener" style="color:#1d4ed8;font-weight:600;text-decoration:none;">Career roadmaps</a>
  </p>
</td></tr>`;
  return emailWrapper(inner);
}

function buildInternalEmailHtml(data, ctx) {
  const { emailSite, sheet, fullName } = ctx;
  const inner = `
<tr><td style="background:linear-gradient(135deg,#0f172a 0%,#1e293b 100%);padding:24px 26px;">
  <p style="margin:0 0 4px;font-family:Arial,Helvetica,sans-serif;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#fbbf24;">New website lead</p>
  <p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:21px;color:#ffffff;line-height:1.3;">${escapeHtml(fullName)}</p>
  <p style="margin:8px 0 0;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#94a3b8;">${escapeHtml(dash(data.course))}</p>
</td></tr>
<tr><td style="padding:24px;">
  <p style="margin:0 0 14px;font-family:Arial,Helvetica,sans-serif;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#1d4ed8;">Submission details</p>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;">
    ${trRow("First name", data.first)}
    ${trRow("Last name", data.last)}
    ${trRow("Email", data.email)}
    ${trRow("Phone / WhatsApp", data.phone)}
    ${trRow("Preferred office", data.office)}
    ${trRow("Course", data.course)}
    ${trRow("Enquiry type", data.type)}
    ${trRow("Message", data.message)}
    ${trRow("Source", data.source)}
    ${trRow("Page URL", data.pageUrl)}
    ${trRow("Submitted (ISO)", data.submittedAt)}
    ${trRow("User-Agent", (data.userAgent || "").slice(0, 280) + ((data.userAgent || "").length > 280 ? "…" : ""))}
  </table>
</td></tr>
<tr><td style="padding:0 24px 12px;" align="center">
  <table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:8px auto 0;">
    <tr><td style="border-radius:10px;background:#16a34a;">
      <a href="${escapeHtml(sheet)}" target="_blank" rel="noopener" style="display:inline-block;padding:16px 28px;font-family:Arial,Helvetica,sans-serif;font-size:15px;font-weight:700;color:#ffffff;text-decoration:none;">Open leads spreadsheet</a>
    </td></tr>
  </table>
  <p style="margin:14px 0 0;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#64748b;line-height:1.5;">
    Work this lead in <strong style="color:#0f172a;">Zoho CRM</strong> (Leads). Google Sheets remains a backup log.<br/>
    <a href="${escapeHtml(sheet)}" target="_blank" rel="noopener" style="color:#1d4ed8;word-break:break-all;">${escapeHtml(sheet)}</a>
  </p>
</td></tr>
<tr><td style="padding:8px 24px 26px;">
  <p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:12px;color:#94a3b8;">Quick links: <a href="${escapeHtml(emailSite)}/admin/" style="color:#64748b;">Admin</a> · <a href="${escapeHtml(emailSite)}/contact" style="color:#64748b;">Contact page</a></p>
</td></tr>`;
  return emailWrapper(inner, [
    "Internal lead notification · Nexperts Academy",
    "Do not forward this email to untrusted recipients (contains lead data).",
  ]);
}

function buildStudentEmailText(data, ctx) {
  const { internal, fullName, emailSite } = ctx;
  const curriculumUrl = resolveCurriculumPageUrl(data, emailSite);
  const curriculumLine = curriculumUrl
    ? `View curriculum (course page): ${curriculumUrl}\n`
    : "";
  return (
    `Hi ${fullName},\n\n` +
    `Thank you for contacting Nexperts Academy. We will reply within 4 business hours (KL time).\n\n` +
    curriculumLine +
    `WHAT YOU SENT\n` +
    `-------------\n` +
    `Name: ${dash(`${data.first || ""} ${data.last || ""}`.trim())}\n` +
    `Email: ${dash(data.email)}\n` +
    `Phone: ${dash(data.phone)}\n` +
    `Office: ${dash(data.office)}\n` +
    `Course: ${dash(data.course)}\n` +
    `Type: ${dash(data.type)}\n` +
    `Message:\n${dash(data.message)}\n` +
    `Submitted: ${dash(data.submittedAt)}\n\n` +
    `Urgent? Email us: ${internal}\n\n` +
    `Explore: ${emailSite}/#courses\n` +
    `Contact: ${emailSite}/contact\n` +
    `Nexperts AI: https://nexpertsai.com\n\n` +
    `— Nexperts Academy\n`
  );
}

function buildInternalEmailText(data, ctx) {
  const { sheet } = ctx;
  return (
    `NEW WEBSITE LEAD\n` +
    `================\n\n` +
    `Name: ${data.first || ""} ${data.last || ""}\n` +
    `Email: ${data.email || ""}\n` +
    `Phone: ${data.phone || ""}\n` +
    `Office: ${data.office || ""}\n` +
    `Course: ${data.course || ""}\n` +
    `Type: ${data.type || ""}\n` +
    `Message:\n${data.message || ""}\n\n` +
    `Source: ${data.source || ""}\n` +
    `Page: ${data.pageUrl || ""}\n` +
    `Submitted: ${data.submittedAt || ""}\n` +
    `User-Agent: ${data.userAgent || ""}\n\n` +
    `ZOHO CRM: open Leads and search this email.\n` +
    `GOOGLE SHEET (backup log):\n${sheet}\n`
  );
}

async function brevoSend(apiKey, body) {
  const res = await fetch(BREVO_URL, {
    method: "POST",
    headers: {
      accept: "application/json",
      "content-type": "application/json",
      "api-key": apiKey,
    },
    body: JSON.stringify(body),
  });
  const text = await res.text();
  let json = null;
  try {
    json = text ? JSON.parse(text) : null;
  } catch {
    json = { message: text };
  }
  if (!res.ok) {
    const msg = json?.message || json?.error || res.statusText || "brevo_error";
    throw new Error(String(msg).slice(0, 200));
  }
  return json;
}

const APPS_SCRIPT_URL_ENV_KEYS = [
  "APPS_SCRIPT_ENQUIRY_URL",
  "NEXPERTS_APPS_SCRIPT_WEBAPP_URL",
  "GOOGLE_APPS_SCRIPT_ENQUIRY_URL",
];

function resolveAppsScriptEnquiryUrl(env) {
  const e = env || process.env || {};
  const disabled = String(e.APPS_SCRIPT_ENQUIRY_DISABLED || "")
    .trim()
    .toLowerCase();
  if (disabled === "1" || disabled === "true" || disabled === "yes") {
    return { url: "", fromEnv: true, disabled: true };
  }
  for (const k of APPS_SCRIPT_URL_ENV_KEYS) {
    const v = String(e[k] || "").trim();
    if (v === "-" || v.toLowerCase() === "off" || v.toLowerCase() === "disabled") {
      return { url: "", fromEnv: true, disabled: true };
    }
    if (v && /^https:\/\/script\.google\.com\/macros\//i.test(v)) {
      return { url: normalizeAppsScriptUrl(v), fromEnv: true };
    }
  }
  const fallback = normalizeAppsScriptUrl(DEFAULT_APPS_SCRIPT_ENQUIRY_URL);
  return fallback ? { url: fallback, fromEnv: false } : { url: "", fromEnv: false };
}

/** Strip query/hash so POST targets the web app endpoint cleanly. */
function normalizeAppsScriptUrl(raw) {
  let u = String(raw || "").trim();
  if (!u) return "";
  const h = u.indexOf("#");
  if (h >= 0) u = u.slice(0, h);
  const q = u.indexOf("?");
  if (q >= 0) u = u.slice(0, q);
  return u;
}

function parseJsonSafe(text) {
  try {
    return text ? JSON.parse(text) : null;
  } catch {
    return null;
  }
}

/**
 * Sheet POST must use the secret Google Apps Script expects (Script properties ENQUIRY_SECRET).
 * Prefer server env so Netlify can match Google even if the browser payload is stale.
 */
function buildPayloadForSheet(data, env) {
  const e = env || process.env || {};
  const out = { ...data };
  const s = String(e.APPS_SCRIPT_ENQUIRY_SECRET || e.BREVO_ENQUIRY_SECRET || "").trim();
  if (s) out.secret = s;
  return out;
}

/**
 * Web app returns 302 to googleusercontent.com — Node fetch with redirect:"follow"
 * keeps POST and returns JSON (manual POST to the Location URL returns 405).
 */
async function fetchAppsScriptOnce(url, bodyString, contentType) {
  const u = normalizeAppsScriptUrl(url);
  if (!u) throw new Error("apps_script_bad_url");
  const res = await fetch(u, {
    method: "POST",
    headers: {
      "Content-Type": contentType,
      Accept: "application/json, text/plain, */*",
    },
    body: bodyString,
    redirect: "follow",
  });
  const text = await res.text();
  return { res, text };
}

function describeAppsScriptFailure(res, json, text) {
  const t = String(text || "").trim();
  const looksHtml = t.startsWith("<") || t.includes("<!DOCTYPE");
  const err = (json && json.error) || (looksHtml ? "non_json_html" : null) || res.statusText || `http_${res.status}`;
  let hint = looksHtml
    ? " (Apps Script returned HTML — redeploy Web app as Execute as Me / Anyone, or wrong URL)"
    : "";
  if (json && json.error === "forbidden") {
    hint +=
      " | Set Apps Script Project Settings → Script properties ENQUIRY_SECRET to the same value as BREVO_ENQUIRY_SECRET / secret in enquiry-config.js, or remove ENQUIRY_SECRET.";
  }
  return `${String(err).slice(0, 120)}${hint} · ${t.slice(0, 100)}`;
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

/** Do not retry auth/validation failures — only transient network / Google flakiness. */
function isRetryableSheetError(message) {
  const m = String(message || "").toLowerCase();
  if (!m) return true;
  if (m.includes("forbidden")) return false;
  if (m.includes("missing_name_or_email")) return false;
  if (m.includes("invalid_json")) return false;
  if (m.includes("empty_payload")) return false;
  if (m.includes("apps_script_bad_url")) return false;
  return true;
}

/**
 * Append row in bound Sheet (same contract as browser → Apps Script).
 * Tries x-www-form-urlencoded payload=, then JSON body on the resolved URL.
 */
async function forwardEnquiryToAppsScript(webAppUrl, data) {
  const base = normalizeAppsScriptUrl(webAppUrl);
  if (!base) return { skipped: true };

  const sheetPayload = buildPayloadForSheet(data, process.env);
  const jsonStr = JSON.stringify(sheetPayload);
  const formBody = new URLSearchParams();
  formBody.set("payload", jsonStr);

  let r = await fetchAppsScriptOnce(
    base,
    formBody.toString(),
    "application/x-www-form-urlencoded;charset=UTF-8",
  );
  let parsed = parseJsonSafe(r.text);
  if (r.res.ok && parsed && parsed.ok === true) {
    return { skipped: false, ok: true, row: parsed.row || null };
  }

  const firstErr = describeAppsScriptFailure(r.res, parsed, r.text);

  let r2 = await fetchAppsScriptOnce(base, jsonStr, "application/json;charset=UTF-8");
  let p2 = parseJsonSafe(r2.text);
  if (r2.res.ok && p2 && p2.ok === true) {
    return { skipped: false, ok: true, row: p2.row || null };
  }

  throw new Error(
    `${describeAppsScriptFailure(r2.res, p2, r2.text)} | form_try: ${firstErr}`.slice(0, 380),
  );
}

/** Up to 3 attempts so Cloudflare→Google flakes do not drop the sheet row after email succeeds. */
async function forwardEnquiryToAppsScriptWithRetry(webAppUrl, data, attempts = 3) {
  let lastErr = null;
  for (let i = 0; i < attempts; i++) {
    try {
      return await forwardEnquiryToAppsScript(webAppUrl, data);
    } catch (e) {
      lastErr = e;
      const msg = String(e && e.message ? e.message : e);
      if (!isRetryableSheetError(msg) || i === attempts - 1) break;
      await sleep(400 * (i + 1));
    }
  }
  throw lastErr || new Error("sheet_forward_failed");
}

export async function handler(event) {
  const h = corsHeaders();

  if (event.httpMethod === "OPTIONS") {
    return { statusCode: 204, headers: h, body: "" };
  }

  if (event.httpMethod !== "POST") {
    return {
      statusCode: 405,
      headers: h,
      body: JSON.stringify({ ok: false, error: "method_not_allowed" }),
    };
  }

  const apiKey = process.env.BREVO_API_KEY || "";
  const senderEmail = process.env.BREVO_SENDER_EMAIL || "";
  const senderName = process.env.BREVO_SENDER_NAME || "Nexperts Academy";
  const internalRecipients = internalRecipientsList(process.env);
  const internalTo = internalRecipients[0].email;
  const expectedSecret = String(process.env.BREVO_ENQUIRY_SECRET || "").trim();

  if (!apiKey || !senderEmail) {
    return {
      statusCode: 503,
      headers: h,
      body: JSON.stringify({
        ok: false,
        error: "server_misconfigured",
        hint: "Set BREVO_API_KEY and BREVO_SENDER_EMAIL in the hosting environment (Cloudflare Pages / Netlify).",
      }),
    };
  }

  let data;
  try {
    const ct = (event.headers["content-type"] || "").toLowerCase();
    if (ct.includes("application/json")) {
      data = JSON.parse(event.body || "{}");
    } else if (ct.includes("application/x-www-form-urlencoded")) {
      const params = new URLSearchParams(event.body || "");
      const raw = params.get("payload");
      data = raw ? JSON.parse(raw) : {};
    } else {
      data = JSON.parse(event.body || "{}");
    }
  } catch {
    return {
      statusCode: 400,
      headers: h,
      body: JSON.stringify({ ok: false, error: "invalid_json" }),
    };
  }

  if (
    expectedSecret &&
    String(data.secret || "").trim() !== expectedSecret
  ) {
    return {
      statusCode: 403,
      headers: h,
      body: JSON.stringify({
        ok: false,
        error: "forbidden",
        hint:
          "BREVO_ENQUIRY_SECRET is set on the server but the form did not send the same secret. Remove BREVO_ENQUIRY_SECRET in hosting env, or set the same value as secret in js/enquiry-config.js and redeploy.",
      }),
    };
  }

  const source = String(data.source || "").trim();
  const turnstileSecret = String(
    process.env.TURNSTILE_SECRET || process.env.TURNSTILE_SECRET_KEY || "",
  ).trim();
  // Course sidebar forms: require Cloudflare Turnstile when secret is configured.
  if (turnstileSecret && source === "course_sidebar") {
    const token = String(
      data.turnstileToken ||
        data["cf-turnstile-response"] ||
        data.recaptchaToken ||
        data["g-recaptcha-response"] ||
        "",
    ).trim();
    const verified = await verifyTurnstile(
      token,
      clientIpFromHeaders(event.headers),
      turnstileSecret,
    );
    if (!verified.ok) {
      const err = verified.error || "turnstile_failed";
      return {
        statusCode: 400,
        headers: h,
        body: JSON.stringify({
          ok: false,
          error: err,
          hint:
            err === "turnstile_unavailable"
              ? "Security verification is temporarily unavailable. Please try again shortly."
              : "Please complete the security check and try again.",
        }),
      };
    }
  }
  // Never forward captcha tokens to email / sheet / Zoho.
  delete data.turnstileToken;
  delete data["cf-turnstile-response"];
  delete data.recaptchaToken;
  delete data["g-recaptcha-response"];

  const first = String(data.first || "").trim();
  const last = String(data.last || "").trim();
  const email = String(data.email || "").trim();
  if (!first || !last || !email) {
    return {
      statusCode: 400,
      headers: h,
      body: JSON.stringify({ ok: false, error: "missing_fields" }),
    };
  }

  // Normalize fields used by sheet + Zoho before any side effects.
  data.first = first;
  data.last = last;
  data.email = email;
  if (!String(data.submittedAt || "").trim()) {
    data.submittedAt = new Date().toISOString();
  }

  const studentName = `${first} ${last}`.trim();
  const internalSubject = `[Website enquiry] ${studentName} — ${String(data.course || "Course not selected").slice(0, 80)}`;
  const ctx = getCtx(data, process.env);

  const studentHtml = buildStudentEmailHtml(data, ctx);
  const studentText = buildStudentEmailText(data, ctx);
  const internalHtml = buildInternalEmailHtml(data, ctx);
  const internalText = buildInternalEmailText(data, ctx);

  /*
   * Run sheet + Zoho in parallel with Brevo. Previously sheet ran only AFTER both
   * emails finished — Cloudflare CPU/wall time could cut off the sheet step while
   * emails had already been delivered (lead email without Enquiries row).
   */
  const appsScript = resolveAppsScriptEnquiryUrl(process.env);
  const appsScriptUrl = appsScript.url;
  let sheetLogged = false;
  let sheetError = null;
  let sheetRow = null;
  const sheetPromise = appsScriptUrl
    ? forwardEnquiryToAppsScriptWithRetry(appsScriptUrl, data)
        .then((r) => {
          sheetLogged = true;
          if (r && r.row) sheetRow = r.row;
        })
        .catch((e) => {
          sheetError = String(e.message || e).slice(0, 220);
        })
    : Promise.resolve();

  let zohoLogged = false;
  let zohoSkipped = false;
  let zohoError = null;
  let zohoLeadId = null;
  let zohoAction = null;
  const zohoPromise = upsertEnquiryLead(data, process.env)
    .then((z) => {
      if (z && z.skipped) {
        zohoSkipped = true;
        return;
      }
      if (z && z.ok) {
        zohoLogged = true;
        zohoLeadId = z.id || null;
        zohoAction = z.action || null;
        return;
      }
      zohoError = String((z && z.error) || "zoho_failed").slice(0, 220);
    })
    .catch((e) => {
      zohoError = String(e.message || e).slice(0, 220);
    });

  let emailError = null;
  const emailPromise = (async () => {
    await brevoSend(apiKey, {
      sender: { name: senderName, email: senderEmail },
      to: [{ email, name: studentName }],
      replyTo: { email: internalTo, name: senderName },
      subject: "We received your enquiry — Nexperts Academy",
      textContent: studentText,
      htmlContent: studentHtml,
    });

    await brevoSend(apiKey, {
      sender: { name: senderName, email: senderEmail },
      to: internalRecipients,
      replyTo: { email, name: studentName },
      subject: internalSubject,
      textContent: internalText,
      htmlContent: internalHtml,
    });
  })().catch((e) => {
    emailError = String(e.message || e).slice(0, 200);
  });

  await Promise.all([sheetPromise, zohoPromise, emailPromise]);

  if (emailError) {
    return {
      statusCode: 502,
      headers: h,
      body: JSON.stringify({
        ok: false,
        error: "email_send_failed",
        detail: emailError,
        sheetLogged,
        zohoLogged,
        ...(sheetError ? { sheetError } : {}),
        ...(zohoError ? { zohoError } : {}),
      }),
    };
  }

  const bodyOut = {
    ok: true,
    sheetLogged,
    zohoLogged,
    ...(sheetRow ? { sheetRow } : {}),
    ...(sheetError ? { sheetError } : {}),
    ...(zohoError ? { zohoError } : {}),
    ...(zohoLeadId ? { zohoLeadId } : {}),
    ...(zohoAction ? { zohoAction } : {}),
  };
  if (!appsScriptUrl) {
    if (appsScript.disabled) {
      bodyOut.sheetHint =
        "Google Sheet logging is disabled (APPS_SCRIPT_ENQUIRY_DISABLED or APPS_SCRIPT_ENQUIRY_URL=off).";
    } else {
      bodyOut.sheetHint =
        "Apps Script web app URL is missing — set APPS_SCRIPT_ENQUIRY_URL in hosting env (same as webAppUrl in js/enquiry-config.js), then redeploy.";
    }
  } else if (!appsScript.fromEnv) {
    bodyOut.sheetHint =
      "Using built-in Apps Script URL (APPS_SCRIPT_ENQUIRY_URL not set in hosting env). Set the env var to override.";
  }
  if (zohoSkipped && !isZohoConfigured(process.env)) {
    bodyOut.zohoHint =
      "Zoho CRM skipped — set ZOHO_CLIENT_ID, ZOHO_CLIENT_SECRET, and ZOHO_REFRESH_TOKEN (see docs/zoho/PHASE_0_SETUP.md), then redeploy.";
  }

  return {
    statusCode: 200,
    headers: h,
    body: JSON.stringify(bodyOut),
  };
}
