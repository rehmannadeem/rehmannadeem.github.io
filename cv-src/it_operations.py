"""Editable copy for the IT operations CV."""

TITLE = 'Remote IT Operations / Support Lead'
FILENAME = 'Rehman-Nadeem-IT-Operations.pdf'
SECTION_SPACING = 9


def write(page):
    page.section('Profile')
    page.paragraph(
        'Nearly 25 years in systems and networks, including 20 years running round-the-clock IT '
        'and telecom for a live national newsroom. I take ownership of incidents, coordinate '
        'recovery with the people on shift and write handovers that the next technician can use.'
    )
    page.section('Experience')
    page.item(
        'Manager IT &amp; Telecom | Geo TV Network, Lahore | Jun 2006-present',
        'Run 24/7 IT and telecom for live broadcasts, breaking news and election coverage. '
        'Monitor network and system health, coordinate field support and vendors, and plan '
        'maintenance, connectivity changes and equipment upgrades.'
    )
    page.paragraph(
        'Trained 500+ field staff for the 2018 general election and 100+ newsroom staff on '
        'applications and news systems.', after=7
    )
    page.item(
        'System Administrator | Filmazia TV / Leo Communications | 2003-2006',
        'Managed Windows Server and shared RAID storage. Supported connectivity and file access '
        'for Windows and Mac workstations.'
    )
    page.item(
        'Associate Network/System Administrator | SkyCom | 2001-2003',
        'Supported Windows Server, Active Directory, LAN connectivity, routers and switches. '
        'Troubleshot workstation and network faults.'
    )
    page.paragraph('Founder, ' + page.link('Armans.AI', 'https://global.armans.ai/') + '.', after=1)
    page.section('Technical skills')
    page.paragraph(
        'Incident handling and escalation, root-cause investigation, shift handover, Windows '
        'Server, Active Directory, DNS, DHCP, routing, switching, user training and IT '
        'project coordination.'
    )
    page.section('Selected work')
    page.item(
        page.link('IT operations casebook', 'https://github.com/rehmannadeem/rehmannadeem/tree/main/it-support-labs')
        + ' | Fictional records',
        'Investigate sign-in errors, compare switch configurations and verify file recovery. '
        'Each example records what another technician should check before closing the ticket.'
    )
    page.item(
        page.link('MSP Service Desk V1', 'https://github.com/rehmannadeem/armans-msp-service-desk/blob/main/docs/ACCEPTANCE-TESTS.md')
        + ' | Working V1, synthetic data',
        'Inspect dispatcher approval, cited troubleshooting guidance and escalation when the '
        'approved knowledge base has no suitable answer.'
    )
    page.education('M.Sc. Computer Science, Preston Institute (2006)')
