"""Editable copy for the automation CV."""

from geo_tv import write_geo_tv

TITLE = 'IT Automation Engineer (n8n)'
FILENAME = 'Rehman-Nadeem-Automation.pdf'
SECTION_SPACING = 6


def write(page):
    page.section('Profile')
    page.paragraph(
        "25 years in IT (since 2001), including 20 years at Geo TV's Lahore bureau. I automate "
        "routine support work with input checks, failure handling and a human approval step."
    )
    page.section('Selected technical work')
    page.item(
        page.link('Shopify SupportOps', 'https://github.com/rehmannadeem/armans-shopify-supportops')
        + ' | Development store',
        'Built an n8n workflow using a temporary OAuth token for a read-only Shopify Admin GraphQL product lookup.'
    )
    page.item(
        page.link('MSP Service Desk V1', 'https://github.com/rehmannadeem/armans-msp-service-desk/blob/main/docs/ACCEPTANCE-TESTS.md')
        + ' | Working V1, synthetic data',
        'AI proposes a route for dispatcher approval. A technician sees cited, approved guidance '
        'or escalates the ticket. The acceptance tests cover both paths.'
    )
    page.item(
        page.link('Agent-Ready Audit', 'https://github.com/rehmannadeem/agent-ready') + ' | Open source',
        'Python checks public storefront data. HTML and CSV batch reports flag gaps in coverage.'
    )
    page.section('Tools and approach')
    page.paragraph(
        'n8n, HTTP APIs, OAuth, Shopify Admin GraphQL, Python, PostgreSQL and retrieval from '
        'approved knowledge. I design input checks, retry limits, failure alerts and run logs.'
    )
    page.section('Operations experience')
    write_geo_tv(page)
    page.paragraph('<b>System Administrator</b> | Filmazia TV / Leo Communications | 2003-2006', after=2)
    page.paragraph(
        'Matched RAID 0, 1, 3 and 5 layouts to departmental needs on a 20 TB SCSI system. '
        'Macintosh editing suites, animation and broadcast transfer teams shared media over a gigabit network.', after=2
    )
    page.paragraph('<b>Associate Network/System Administrator</b> | SkyCom | 2001-2003', after=2)
    page.paragraph('Founder, ' + page.link('Armans.AI', 'https://global.armans.ai/') + '.', after=1)
    page.education('M.Sc. Computer Science, Preston Institute (2006)')
