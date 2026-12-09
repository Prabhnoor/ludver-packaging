# Ludver Packaging

The global company website at [ludver.com](https://ludver.com/). One site serves all markets, with offices in San Francisco, Vancouver, and Linyi, Shandong. It covers containers, closures, pouches, cartons, labels, protective packaging and warehouse supplies. Equipment projects have a secondary enquiry path.

## Hosting and development

GitHub Pages publishes the `main` branch from the repository root. Preserve `CNAME` (`ludver.com`) and `.nojekyll`. No build step or external frontend dependencies are required.

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/`. Page content is in `index.html`, styles in `assets/styles.css`, and interactions in `assets/site.js`. Bump the asset query versions in `index.html` when updating CSS or JavaScript.

## Enquiries

The guided project brief opens a Gmail draft or the visitor's email app. It **does not send a message**, upload attachments, or submit/store form content on a server. Visitors review, attach references, and send the email themselves. No browser storage or analytics are used by this site.

The recipient and subject are configured in `site-config.js`; the blank Gmail link in `index.html` provides a matching fallback when JavaScript is unavailable. Keep that fallback current if the configuration changes. No phone number or email address is displayed in the page copy.

## Brand and content

The logo is the existing Ludver Packaging logo. The hero and social-preview image are an AI-generated photorealistic packaging concept, with the heading and product callouts embedded directly in the image. The small industry illustrations also show example formats, not customer work. Neither represents a photograph of a customer order. No competitor assets are used.

Do not imply owned factories, local inventory, warehousing services, certifications, or customer endorsements without verification. Office locations do not imply a warehouse or manufacturing site. Quotation, material qualification, order quantities and delivery terms are project-specific.

The client machinery proposal is maintained separately in `Prabhnoor/ludver-machinery` at `machinery.ludver.com`. Never copy private proposal source, internal strategy, customer details or prospect lists into this public repository.
