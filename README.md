# AetherFlow

Static site for [aetherflow.tech](https://aetherflow.tech). The site uses HTML, CSS, two small browser scripts and Netlify Forms. The HTML is committed, so a deploy needs no package install, credentials or build service.

## Local development

Use Python 3.10+ and Node 18+ to rebuild and check the site.

```sh
python build.py
python verify.py
node --check public/assets/site.js
node verify.cjs
python -m http.server 8000 --bind 127.0.0.1 --directory public
```

Open http://127.0.0.1:8000/ to review. The local static server does not process Netlify form submissions.

- Edit home.html for the homepage content, pages.py for page metadata and other pages, and build.py for the shared layout, navigation, schema and enquiry form.
- Edit CSS, JS and images in public/assets directly. The Inter Latin subset is self-hosted under the SIL Open Font License. See [the license](public/assets/inter-license.txt) and [Inter](https://github.com/rsms/inter).
- Run the build and checks, then commit both source and generated HTML and XML. Remove old generated folders if retiring a route and configure redirects to appropriate replacements. The verifier rejects stale pages and broken links.
- The build adds content-based query strings to stylesheets and scripts. Regenerate HTML whenever changing CSS or JavaScript.
- Canonical URLs use HTTPS, the apex domain and trailing slashes. Preserve the four original home fragments. Only the publish directory should be served.

## Release checks

1. Confirm the correct Netlify site, domain, production branch and last working deploy. The project publishes **public** as configured in netlify.toml. For a manual deploy, choose the contents of public.
2. Check a non-production preview and its noindex header. Verify the navigation, all three demo states, mobile menu, calculator and contact details. The production root must not carry a noindex header.
3. In Netlify, check form detection and the existing contact form notifications. Verify a controlled test in the form dashboard before relying on it for leads. A browser landing on /thanks/ is insufficient evidence of delivery.
4. After releasing, verify that HTTP and www still resolve to the HTTPS apex. Confirm real 200 responses for /robots.txt, /sitemap.xml, /favicon.ico and the sitemap URLs. Confirm that a missing path returns a 404. Then submit the canonical sitemap in Search Console.
5. If the site or form regresses, republish the prior working Netlify deploy and revert the release commit before the next build.

## Attribution

The native form posts to Netlify. Optional JavaScript adds a session entry path and referring hostname to the submitted fields. The calculator and workflow example run locally. There is no client-side success event on submit, no third-party analytics script, and no request for a visitor’s query string.
