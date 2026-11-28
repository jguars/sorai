# Sorai public pages

GitHub Pages for the Sorai app: support (`index.html`), `privacy.html`, `terms.html`, built by `build.py` from the
drafts in the Sorai-App repo (`docs/app-store/`). `server.json` holds the current address of the Sorai server's tunnel:
the server's `tunnel.ps1 -Publish` updates it, and the App Store build of the app reads it at startup.
