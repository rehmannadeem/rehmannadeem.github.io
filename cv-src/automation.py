"""Editable copy for the automation CV."""

from geo_tv import write_geo_tv

TITLE = 'IT Automation Engineer (n8n)'
FILENAME = 'Rehman-Nadeem-Automation.pdf'
SECTION_SPACING = 3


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
        'Built a read-only Shopify Admin GraphQL product lookup in n8n using a temporary OAuth token.'
    )
    page.item(
        page.link('MSP Service Desk V1', 'https://github.com/rehmannadeem/armans-msp-service-desk/blob/main/docs/ACCEPTANCE-TESTS.md')
        + ' | Working V1, synthetic data',
        'OpenAI triage with dispatcher approval. PostgreSQL row-level security isolates tenant data. '
        'Supabase and pgvector return approved guidance or flag a ticket for escalation.'
    )
    page.item(
        page.link('Agent-Ready Audit', 'https://github.com/rehmannadeem/agent-ready') + ' | Open source',
        'Python checks public storefront data. HTML and CSV batch reports flag gaps in coverage.'
    )
    page.section('Development and AI tools')
    page.paragraph(
        'Web: HTML, CSS, JavaScript, React, Next.js and TypeScript. AI-assisted development: Codex, VS Code, '
        'Google Antigravity, ChatGPT and Claude. Research and learning: Gemini and NotebookLM.'
    )
    page.section('Professional experience')
    write_geo_tv(page)
    page.item('Technical Co-founder, ' + page.link('Armans.AI', 'https://armans.ai/') + ' | 2025–present',
              'Co-founded with Sania Yousuf; lead the technology: AI solution architecture, spec-driven delivery and one-to-one AI mentorship for business owners and professionals.')
    page.paragraph('<b>System Administrator</b> | Filmazia TV / Leo Communications | 2003-2006', after=2)
    page.paragraph(
        'Matched RAID 0, 1, 3 and 5 layouts to departmental needs on a 20 TB SCSI system. '
        'Macintosh editing suites, animation and broadcast transfer teams shared media over a gigabit network.', after=2
    )
    page.paragraph('<b>Associate Network/System Administrator</b> | SkyCom | 2001-2003', after=2)
    page.paragraph('24/7 ISP support. Configured Windows 2000 Active Directory for 30+ PCs, with DNS and DHCP.', after=1)
    page.education('M.Sc. Computer Science, Preston Institute (2006)')
