"""Editable copy for the automation CV."""

TITLE = 'IT Automation Engineer (n8n)'
FILENAME = 'Rehman-Nadeem-Automation.pdf'
SECTION_SPACING = 12


def write(page):
    page.section('Profile')
    page.paragraph(
        'I turn repeated support work into small, testable workflows. I map the manual steps, '
        'define what should happen when a check fails and keep a human approval point for '
        'decisions that affect users. My work draws on nearly 25 years in IT operations.'
    )
    page.section('Selected technical work')
    page.item(
        page.link('Shopify SupportOps', 'https://github.com/rehmannadeem/armans-shopify-supportops')
        + ' | Development store',
        'Built an n8n workflow that obtains a temporary OAuth token, calls the Shopify Admin '
        'GraphQL API and reads product data. The demonstration uses read-only product access '
        'on a development store.'
    )
    page.item(
        page.link('MSP Service Desk V1', 'https://github.com/rehmannadeem/armans-msp-service-desk/blob/main/docs/ACCEPTANCE-TESTS.md')
        + ' | Working V1, synthetic data',
        'AI proposes ticket triage for dispatcher approval. A technician sees guidance from '
        'approved documents with citations, or escalates when a match is missing. Inspect the '
        'acceptance tests and audit trail.'
    )
    page.item(
        page.link('Agent-Ready Audit', 'https://github.com/rehmannadeem/agent-ready') + ' | Open source',
        'A Python tool checks public storefront data and produces HTML and CSV batch reports. '
        'The reports distinguish completed checks from unavailable evidence.'
    )
    page.section('Tools and approach')
    page.paragraph(
        'n8n, HTTP APIs, OAuth, Shopify Admin GraphQL, Python, PostgreSQL and retrieval from '
        'approved knowledge. I design input checks, retry limits, failure alerts and run logs '
        'around the task being automated.'
    )
    page.section('Operations experience')
    page.item(
        'Manager IT &amp; Telecom | Geo TV Network, Lahore | Jun 2006-present',
        'Run 24/7 IT and telecom for a live national newsroom, including incident handling, '
        'vendor coordination and shift handovers. Trained 500+ field staff for the 2018 '
        'general election and 100+ newsroom staff on applications and news systems.'
    )
    page.paragraph('<b>System Administrator</b> | Filmazia TV / Leo Communications | 2003-2006', after=2)
    page.paragraph('<b>Associate Network/System Administrator</b> | SkyCom | 2001-2003', after=2)
    page.paragraph('Founder, ' + page.link('Armans.AI', 'https://global.armans.ai/') + '.', after=1)
    page.education('M.Sc. Computer Science, Preston Institute (2006)')
