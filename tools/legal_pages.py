"""Website notices. Update the dates and review operational practices with each revision."""
from html import escape

EFFECTIVE = '<time datetime="2026-12-17">December 17, 2026</time>'

PRIVACY_EFFECTIVE = '<time datetime="2026-12-18">December 18, 2026</time>'

# Each section has a stable anchor, a heading and one or more paragraphs.
PRIVACY = [
    ('scope', 'Who this policy covers',
     'Ludver Packaging LLC (“Ludver,” “we” or “us”) operates ludver.com. This policy covers visitors and the people who contact us on behalf of a business, including buyers, designers, co-packers and delivery contacts. A business email or a name on a shipping label can identify a person even when the project belongs to a company.',
     'You can browse the catalogue without an account. If you send us a question, we receive the details in your message. The website does not take payment or accept file uploads.'),

    ('visiting', 'Hosting and online tracking',
     'GitHub Pages hosts this site. Your browser sends requests for pages and assets to GitHub. GitHub logs IP addresses for security, including for visitors who are signed out. See <a href="https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection">GitHub’s hosting notice</a> for details.',
     'Our site puts some search terms, catalogue filters and product references in page addresses. They can appear in browser history, shared links and requests to the host. Keep private details out of catalogue searches.',
     'We do not sell visitor data, share it for cross-site targeted advertising or use automated profiling to decide whether you qualify for a quote. We use Google Search Console to see which searches bring visitors to our pages. This does not install a tracking tag on your device.'),

    ('analytics', 'Optional Google Analytics cookies',
     'If you select “Allow analytics,” we load the Google tag and use Google Analytics 4 to understand how people find our site, which pages they visit and where the quote process could be easier. You can decline and still use the catalogue and all quote features. We keep analytics off if your browser sends Global Privacy Control or Do Not Track.',
     'Google receives a browser identifier, device and browser information, page titles and clean page addresses, the referring site when available and selected campaign codes. Google uses your IP address to estimate your general location. Analytics cookies such as _ga and the related cookie for this site help distinguish visits. We set a 180-day cookie lifetime and disable advertising personalization and Google signals.',
     'We set <a href="https://support.google.com/analytics/answer/7667196?hl=en">Google Analytics retention</a> to two months for user and event data, with no extension for return visits. Aggregate reports, such as the number of visitors to a page, can remain available longer.',
     'We count adding a format, starting to edit a brief, copying it and requesting an email draft. We may record the quote mode and choice of email app. We exclude the contents of the brief, contact fields, search text and email draft links from these events. Requesting a draft does not tell us whether you sent it.',
     'Use “Cookie settings” in the footer to change your mind. Selecting “Decline” stops future measurement and clears our Analytics cookies in this browser. It does not undo earlier processing. We use local storage to remember either choice for 180 days. If you block storage or clear site data, you may be asked again.',
     'Google may process analytics data in the United States and other countries. Read <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from sites that use its services</a>. Contact us at {contact} with questions about past data or to exercise your privacy rights.'),

    ('drafts', 'Saving and clearing a quote draft',
     'The site uses browser session storage to remember selected formats, quantities, specifications and form entries while you browse in the same tab. These entries can include your company, destination, delivery timing, preferred currency, annual usage and packaging requirements. Typing in the quote form does not submit your brief to Ludver.',
     'On the <a href="/quote/">quote page</a>, open “Review or copy the full brief” and choose “Clear saved form fields.” Then choose “Remove” for each format you want to clear. Closing the tab normally clears its session storage, but some browsers restore sessions. These controls do not erase copies you saved elsewhere.'),

    ('email', 'Gmail, email apps and attachments',
     'If you choose “Open Gmail draft,” your browser passes the brief to Google in a compose link. The other email option passes it to your configured email app. The link may appear in browser history, and your email provider may save a draft before you send it. Your provider’s privacy terms apply. If you copy the brief instead, the text goes to your clipboard.',
     'You choose whether to add files and send the message. Ludver receives your message only if you send it. To keep a sensitive brief out of a compose link, start a blank message in your email app and enter only the necessary details. Remove unrelated names, addresses, barcodes and shipping labels from reference photos.'),

    ('inquiries', 'Information we receive and use',
     '<strong>Contact details.</strong> You or a colleague may provide a name, work email, phone number, title, business name or address. We use these details to identify the right contact, answer questions and follow up about the project.',
     '<strong>Project materials.</strong> We may receive drawings, photos, artwork, packaging specifications, order estimates, target costs and correspondence. We use them to assess feasibility, prepare prices, match components, review proofs and arrange samples.',
     '<strong>Order and service records.</strong> If a project proceeds, your organization or a delivery provider may give us billing and delivery contacts, purchase references, shipping instructions, tracking information and records of issues. We use these to coordinate production, invoicing and delivery, investigate problems and meet recordkeeping obligations.',
     'Where a legal basis is required, the basis depends on the activity and local law. It may include your consent, steps you ask us to take before entering a contract with you, performance of that contract, legal obligations, or legitimate interests in managing business relationships and protecting the site where permitted.'),

    ('sharing', 'Who may receive information',
     'The people handling your inquiry and providers supporting our email, hosting, analytics or business records may process relevant information. A manufacturer may need a drawing to check a closure. A freight provider may need a delivery contact and address to arrange a sample shipment.',
     'We may also provide relevant records to professional advisers, insurers or authorities when needed to meet legal obligations, investigate fraud, protect safety or resolve a claim. If a project requires special restrictions on who can see a file, discuss them with us before sharing it.'),

    ('international', 'International processing',
     'Ludver has offices in the United States, Canada and China. Your project may involve staff, production facilities or service providers in these or other countries. Local privacy protections may differ, and courts or public authorities may have lawful access to records processed there.',
     'Contact us before sending restricted information if your organization has data location requirements. You can ask which locations and providers are relevant to your project and what safeguards apply.'),

    ('retention', 'Retention and security',
     'Browser drafts, analytics preferences, hosting logs and provider-held email drafts follow the storage practices described above. For information we receive, retention depends on the purpose of the record. For example, a proof may still be needed for repeat orders after a pricing inquiry has closed. Invoices may be subject to mandatory tax retention periods.',
     'We consider whether the project is still active, whether a record is needed for a reorder, warranty issue or dispute, and applicable legal requirements. You can ask us to review whether we still need a particular file or message.',
     'The site uses HTTPS. Email and online storage carry risks. Please do not send passwords, full payment card details, identity documents or unrelated sensitive information. If a message reaches the wrong person or you suspect misuse, contact us promptly with the project reference.'),

    ('requests', 'Privacy rights and requests',
     'Depending on the law that applies, you may request access to your information, a copy in a portable format, correction or deletion. You may also be able to object to or restrict certain uses, withdraw consent for future processing, or challenge how we handled a request.',
     '<strong>California.</strong> Where applicable, rights may include knowing the categories, sources, purposes and recipients of personal information, opting out of sale or sharing, limiting certain uses of sensitive information and exercising rights without discrimination.',
     '<strong>Canada.</strong> You can ask how we used or disclosed your information, challenge its accuracy and raise a concern with the person responsible for privacy at Ludver. You may also contact the relevant federal or provincial privacy commissioner.',
     'To make a request, email <a href="#contact">our privacy contact</a> from the address used for the project if possible. Describe the request and include a reference that helps us find the record. We may ask for reasonable verification of identity or an agent’s authority. Please do not send identification documents in your initial request.',
     'Some records may need to be retained by law or to protect another person’s rights. If you disagree with a response, reply to request a review or an appeal where available. You can also contact your local data protection authority.'),

    ('children', 'Children’s privacy',
     'This site is for business purchasing and is not directed to children. If you believe a child has sent us personal information, contact us so we can locate the message and address the concern.'),

    ('contact', 'Updates and privacy contact',
     'We will post revisions here and update the effective date. We will identify material changes on this page and provide any further notice or request any additional consent required by applicable law.',
     'For a privacy question, request or complaint, email Ludver Packaging at {contact}. Use “Privacy request” in the subject line so we can route it to the person responsible for privacy. For project and website terms, see our <a href="/terms-and-conditions/">Terms &amp; Conditions</a>.')
]

TERMS = [
    ('scope', 'Scope and project agreements',
     'These terms cover your use of ludver.com, the Ludver Packaging catalogue, planning tools and inquiry process. Use the site only for lawful purposes. If you act for a company, make sure you have authority to share its materials and give any instructions you send.',
     'For a purchase, the applicable agreement and accepted order documents govern. Those documents identify the contracting parties, specifications, price, delivery obligations and remedies. If a website description conflicts with the agreed order, the agreement controls to the extent permitted by law.'),

    ('quotes', 'Requests, quotes and orders',
     'You can request a new design or ask us to match existing packaging. Selecting a format, copying a brief or sending an inquiry does not place an order, reserve materials or authorize production. Follow the acceptance steps in the written quote or project agreement.',
     'Catalogue dimensions, minimum quantities, calculator results, illustrations and timing estimates are planning references. Confirm the quote version, validity period, currency, quantity per design, delivery location and any assumptions before accepting. If you spot an error or a discrepancy between documents, ask us to resolve it in writing.'),

    ('pricing', 'Prices, payment and tooling',
     'Check which charges the quote includes. Artwork preparation, samples, molds, cutting dies, printing plates, tests, freight, duties and taxes can affect the total cost. A change to the specification, quantity or delivery route may require a new quote.',
     'The agreed documents set payment milestones, any deposit, balance due dates and the conditions for releasing work or shipping goods. The website does not take payments. Verify any unexpected change in payment instructions through a contact method you already trust.',
     'For custom tooling, agree on ownership, storage, useful life, maintenance, replacement and transfer rights in writing. A tooling charge alone does not describe those arrangements.'),

    ('materials', 'Artwork and confidentiality',
     'Send only designs, logos, photographs and reference samples that you are authorized to share for the intended purpose. A matching request helps us understand fit, function and appearance. It does not authorize copying another party’s protected branding or design.',
     'You retain your existing rights in materials you supply. By providing them for a project, you authorize Ludver and the providers involved to review and use them as needed to prepare a response and carry out work you authorize. Ownership and reuse rights for new design files, dielines and production artwork depend on the project agreement.',
     'If your project requires a nondisclosure agreement, restricted access or a particular transfer method, arrange it before sending sensitive files. Existing confidentiality agreements continue to apply. See our <a href="/privacy-policy/">Privacy Policy</a> for how we handle personal information.'),

    ('proofs', 'Samples, proofs and approvals',
     'Confirm which sample or proof controls each feature. A digital proof can show copy, layout and placement. A plain structural sample can demonstrate fit. Neither alone establishes how an ink, coating or finish will appear on the production material.',
     'Before approving a version, check dimensions, dielines, orientation, spelling, translations, ingredient and legal text, barcodes and artwork placement. Identify each design and revision in writing. If color is critical, specify an agreed physical reference, material and acceptance range.',
     'Tell us who can approve changes and which proof or sample supersedes earlier versions. Approval of artwork does not by itself change the agreed construction or quality requirements.'),

    ('specifications', 'Product fit and compliance',
     'Describe the contents, filling and sealing process, storage conditions, distribution route and markets of sale. For an existing line, identify equipment limits and the interfaces that matter, such as a jar’s neck finish, closure liner or label unwind direction.',
     'Agree on any required declarations, tests, certificates and responsibilities before ordering. Confirm compatibility and performance for your application, including any required food-contact, safety or labeling checks. A product image, industry category or general material description does not certify suitability for a particular use.'),

    ('production', 'Production and tolerances',
     'Set measurable acceptance criteria before a production run. Depending on the product, these may cover dimensions, capacity, color, registration, material thickness, seal strength and inspection methods. Agree on any allowed quantity variation and how actual quantities will be invoiced.',
     'Confirm when the lead time starts and whether it includes samples, approvals, tooling and transit. Missing files, proof revisions, unavailable materials and changes to the specification can affect timing. A requested arrival date in an inquiry is not a confirmed delivery commitment.'),

    ('changes', 'Changes and cancellations',
     'To request a change, pause or cancellation, contact the project team promptly in writing. Include the quote or order number, the affected designs and the exact change. Request confirmation of what can still be changed and any effect on price or delivery.',
     'Custom work may already be underway or materials may have been committed. Sending a request does not itself stop production. The order agreement and applicable law determine any charges, credits or refunds.'),

    ('shipping', 'Freight and delivery',
     'Confirm the ship-to address, receiving contact, dock requirements and delivery window. Check who books freight, arranges insurance, handles customs and pays duties and taxes. Where an Incoterms® rule is used, confirm the rule, named place and edition in the order.',
     'Risk of loss, title and delivery obligations follow the agreed documents and applicable law. Production completion, carrier pickup and arrival at your facility are separate milestones. If disruption affects a shipment, contact the project team to review the schedule, available alternatives and any agreed provisions for delays outside the parties’ control.'),

    ('claims', 'Damage, returns and remedies',
     'Inspect shipments promptly. For visible damage or shortages, note the issue on the delivery record where possible. Keep the affected goods, cartons, shipping labels and representative samples. Separate any units that may be unsafe to use.',
     'Report concerns to your project contact within any applicable order or carrier deadlines. Include the order and lot numbers, affected quantities, photographs and the relevant approved specification. Report hidden defects when discovered.',
     'Ask for return instructions before shipping goods back. The order agreement and applicable law determine available remedies, which may include rework, replacement, credit or refund. These website terms do not set a blanket return window or waive claims for defects.'),

    ('content', 'Site content and permitted use',
     'You may share page links and use catalogue details internally to evaluate a project. Ludver and the respective rights holders retain their rights in site copy, images, trademarks and designs. Obtain permission for commercial reproduction unless the law permits your use. A portfolio image does not grant a license to use the brand shown.',
     'Do not interfere with the site, bypass access controls, impersonate another person, send malicious files or use the inquiry process for spam. We may restrict misuse to protect the site and its users.'),

    ('limits', 'Website limitations',
     'We may correct errors, update product information or suspend a feature for maintenance. We cannot guarantee that every page will always be accurate, available or free of interruptions. Verify critical details with us before relying on them for a production decision.',
     'External websites and email services operate under their own terms. To the extent permitted by law, Ludver disclaims implied warranties about the website’s availability and fitness for a particular purpose. This provision concerns the website only. It does not alter product warranties in an order agreement or exclude rights or liability that the law does not allow the parties to limit.'),

    ('contact', 'Questions, disputes and updates',
     'For a website concern or project dispute, email Ludver Packaging at {contact}. Describe the issue, include any relevant project reference and tell us what resolution you seek. If a project agreement specifies a notice address, deadline or dispute process, follow it. An informal email may not satisfy those requirements.',
     'Any governing law, venue or dispute procedure for an order depends on the applicable agreement and law. We will post changes to these website terms with a new effective date. Updates do not amend an existing project agreement.')
]

def build_legal_pages(layout, crumbs, email):
    contact = f'<a href="mailto:{escape(email)}">{escape(email)}</a>'
    for slug, title, intro, sections in [
        ('privacy-policy', 'Privacy Policy',
         'Learn how Ludver Packaging handles optional Google Analytics cookies, quote drafts and information you share when you contact us.', PRIVACY),
        ('terms-and-conditions', 'Terms & Conditions',
         'These terms cover website use and quote requests. Your project agreement sets the terms for pricing, production, delivery and remedies.', TERMS),
    ]:
        links = ''.join(f'<a href="#{key}">{escape(heading)}</a>' for key, heading, *_ in sections)
        content = []
        for key, heading, *paragraphs in sections:
            copy = ''.join(f'<p>{text.format(contact=contact)}</p>' for text in paragraphs)
            content.append(f'<section id="{key}"><h2>{escape(heading)}</h2>{copy}</section>')
        body = crumbs([(title, None)]) + f"""
        <article class="wrap policy">
          <p class="eyebrow">Effective {PRIVACY_EFFECTIVE if slug == 'privacy-policy' else EFFECTIVE}</p>
          <h1>{escape(title)}</h1>
          <p class="page-lede">{escape(intro)}</p>
          <div class="policy-layout rule">
            <nav aria-label="On this page">
              <details class="policy-index" open><summary>On this page</summary>{links}</details>
            </nav>
            <div>{"".join(content)}<a href="#top">Back to top ↑</a></div>
          </div>
        </article>"""
        layout(f'/{slug}/', title, intro, body, 'legal')
