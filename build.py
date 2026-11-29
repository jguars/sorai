"""Builds the Sorai public pages (GitHub Pages: https://jguars.github.io/sorai/). Run: python3 build.py"""
import html, json, pathlib, datetime

CONTACT = "arslanovichg@gmail.com"
DEV = "Batyr Ovezmyradov"
UPDATED = "29 November 2026"

CSS = """
:root{--bg:#F7F5F0;--panel:#EFECE4;--ink:#1F1D1A;--ink2:#5B5750;--accent:#0F6E5C}
@media (prefers-color-scheme:dark){:root{--bg:#1E1D1B;--panel:#2A2926;--ink:#F2EFE8;--ink2:#B8B3A9;--accent:#5CC9AE}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:720px;margin:0 auto;padding:48px 22px 72px}
h1,h2{font-family:"Iowan Old Style","Source Serif 4",Georgia,serif;font-weight:400;letter-spacing:-.01em}
h1{font-size:40px;line-height:1.15;margin:0 0 8px}h2{font-size:24px;margin:36px 0 8px}
p,li{color:var(--ink)}.muted{color:var(--ink2)}a{color:var(--accent)}
nav{display:flex;gap:18px;margin-bottom:36px;font-size:15px}nav a{text-decoration:none}
.card{background:var(--panel);border-radius:18px;padding:18px 20px;margin:18px 0}
ul{padding-left:22px}footer{margin-top:56px;font-size:14px;color:var(--ink2)}
"""

def page(title, body, path):
    nav = '<nav><a href="./">Sorai</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></nav>'
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}</style></head><body><main>{nav}{body}
<footer>© 2026 {DEV} · <a href="mailto:{CONTACT}">{CONTACT}</a></footer></main></body></html>"""
    pathlib.Path(path).write_text(doc, encoding="utf-8")

SUPPORT = f"""
<h1>Sorai</h1><p class="muted">A voice assistant for Turkmen speakers.</p>
<p>Hold the microphone, ask in Turkmen, and Sorai answers in a Turkmen voice. You can also type in Turkmen, Russian or
English, show it a photo, or ask it to draw a picture. Sorai is free, with no ads and no purchases.</p>
<h2>Help and contact</h2>
<div class="card">Write to <a href="mailto:{CONTACT}">{CONTACT}</a>. We answer in Turkmen, Russian or English.</div>
<h2>Common questions</h2>
<p><b>Sorai doesn't answer.</b> Sorai runs on our own server. If it is busy or being updated, the app says it can't
reach Sorai; please try again a little later.</p>
<p><b>How do I delete my conversations?</b> Open the side panel (top-left button), tap your avatar to open Settings,
then “Söhbetleriň taryhyny poz”. They are deleted on your phone and on our server.</p>
<p><b>How do I delete my account?</b> Settings › “Hasaby poz”. Your account and your conversations are deleted.</p>
<p><b>Which languages?</b> You can speak Turkmen (and, in Settings, choose Russian, English or Turkish speech) and type
in Turkmen, Russian or English. The app itself is in Turkmen, Russian, English and Turkish.</p>
<p><a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Use</a></p>
"""

PRIVACY = f"""
<h1>Privacy Policy</h1><p class="muted">Last updated: {UPDATED}</p>
<p>Sorai is a voice assistant for Turkmen speakers, provided by {DEV} (“we”). This policy explains what Sorai collects,
why, where it is kept, and how you can delete it.</p>
<h2>What we collect</h2>
<p><b>Your account.</b> To use Sorai you sign in with Apple or with your phone number. We keep your name if you give it
(or if Apple shares it), your phone number or the e-mail address Apple gives us (this can be a private relay address),
an account ID, and Apple's user identifier for your account.</p>
<p><b>Your conversations.</b> To answer you, the app sends your question to the Sorai server: the text you type, or a
recording of your voice, and a photo if you attach one. We keep the text of each conversation: what you typed or what
we heard you say, Sorai's answer, the description of any picture Sorai drew, and the answer language.</p>
<ul><li><b>Voice recordings</b> are turned into text on our server and are <b>not stored</b>.</li>
<li><b>Photos you attach</b> are used to answer that question and are <b>not stored</b>; we only note that a photo was
attached and its file type.</li></ul>
<p><b>Your ratings and reports.</b> If you rate an answer (thumbs up or down), report it, or add a comment, we keep the
rating, the report and the comment, and our team reads reports.</p>
<p><b>Technical information.</b> A random ID created when you install the app (not your phone's hardware ID), the app
version, how long each step of an answer took, and error messages.</p>
<p>We do <b>not</b> collect your contacts, location, browsing history or advertising identifiers. Sorai has no ads and
does not track you across other apps or websites.</p>
<h2>Why we use it</h2>
<ul><li>To run your account and sign you in.</li><li>To answer you, in text and in Sorai's voice.</li>
<li>To keep Sorai working and fair: usage limits, error checks, speed.</li>
<li>To keep Sorai safe: answers and pictures follow safety rules, and reports are read by our team.</li>
<li>To improve Sorai, including its Turkmen speech recognition, voice and answers. People on our team may read
conversations and ratings for this, and conversations may be used to improve our models.</li></ul>
<p>We do not sell your information and do not use it for advertising.</p>
<h2>Where it is kept and who helps us</h2>
<ul><li><b>The Sorai server</b>, our own software, runs on <b>Modal</b> (a cloud computing provider in the United
States). Voice recordings are turned into text there, Sorai's voice and pictures are made there.</li>
<li><b>Google (the Gemini API, Google AI Studio)</b> writes Sorai's answers. To answer you, the text of your question
(what you typed, or what we heard you say), the earlier messages of that conversation and any photo you attach are
sent to Google. On the service tier we use, Google may use this to improve its products, and people at Google may
review it; don't share sensitive information. The app asks for your permission before your first question goes to
Google. Google's terms: <a href="https://ai.google.dev/gemini-api/terms">ai.google.dev/gemini-api/terms</a>.</li>
<li><b>Supabase</b>, our database provider, stores conversation text, ratings and technical information.</li>
<li><b>Apple</b>, if you sign in with Apple.</li></ul>
<p>Information may be processed outside your country. It is protected in transit with encryption (HTTPS).</p>
<h2>How long we keep it</h2><p>Until you delete it. Sign-ins last until you sign out or delete your account.</p>
<h2>Deleting your information</h2>
<ul><li><b>Conversations:</b> Settings › “Söhbetleriň taryhyny poz” deletes them on your phone and in our database.</li>
<li><b>Account:</b> Settings › “Hasaby poz” deletes your account, your conversations on the phone and this phone's
conversations and ratings in our database.</li>
<li>Or write to <a href="mailto:{CONTACT}">{CONTACT}</a> and we will delete your information within 30 days.</li></ul>
<h2>Children</h2><p>Sorai is not meant for children under 13. We do not knowingly collect information from them. If you
think a child has given us information, contact us and we will delete it.</p>
<h2>Changes</h2><p>If we change this policy we will update the date above and, for important changes, tell you in the app.</p>
<h2>Contact</h2><p>{DEV} · <a href="mailto:{CONTACT}">{CONTACT}</a></p>
"""

TERMS = f"""
<h1>Terms of Use</h1><p class="muted">Last updated: {UPDATED}</p>
<p>These terms are an agreement between you and {DEV} (“we”) about using Sorai. Apple's standard licence agreement for
apps from the App Store also applies.</p>
<ol>
<li><b>What Sorai is.</b> Sorai is an AI voice assistant. It answers in Turkmen, Russian or English and can draw
pictures. Sorai may be unavailable at times and its features may change.</li>
<li><b>Answers can be wrong.</b> Answers are generated by AI and can be inaccurate, incomplete or out of date. Do not
rely on Sorai for medical, legal, financial or safety decisions; check important information with a reliable source.</li>
<li><b>Your account.</b> You need an account to use Sorai. Keep your phone and Apple account secure. You can delete
your account at any time in Settings.</li>
<li><b>Acceptable use.</b> Do not use Sorai to break the law, to harm or harass others, to create sexual content
involving minors, to try to get around its limits or security, or to overload the service.</li>
<li><b>Your content.</b> You keep the rights to what you send. You allow us to process it to answer you and to improve
Sorai, as described in the <a href="privacy.html">Privacy Policy</a>. You may use pictures Sorai draws for you for
personal purposes.</li>
<li><b>Fair use.</b> To keep Sorai working for everyone, we may limit how many replies and pictures one account gets
in a day.</li>
<li><b>Changes and ending.</b> We may change or stop Sorai, or end access for accounts that break these terms.</li>
<li><b>No warranty, limited liability.</b> Sorai is provided “as is”. To the extent the law allows, we are not liable for
indirect damages arising from its use.</li>
<li><b>Contact.</b> <a href="mailto:{CONTACT}">{CONTACT}</a></li></ol>
"""

page("Sorai – support", SUPPORT, "index.html")
page("Sorai – Privacy Policy", PRIVACY, "privacy.html")
page("Sorai – Terms of Use", TERMS, "terms.html")
p = pathlib.Path("server.json")
if not p.exists():
    p.write_text(json.dumps({"server": "", "updated": None}, indent=1) + "\n")
pathlib.Path(".nojekyll").write_text("")
print("built")
