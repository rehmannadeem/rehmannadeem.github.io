"""Editable copy for the IT operations CV."""

from geo_tv import write_geo_tv

TITLE = 'Remote IT Operations / Support Lead'
FILENAME = 'Rehman-Nadeem-IT-Operations.pdf'
SECTION_SPACING = 3


def write(page):
    page.section('Profile')
    page.paragraph(
        "25 years in IT (since 2001), including 20 years running 24/7 IT and telecom for "
        "Geo TV's Lahore bureau. I handle incidents, coordinate recovery and write handovers "
        "the next shift can use."
    )
    page.section('Experience')
    write_geo_tv(page)
    page.paragraph('<b>Co-founder, </b>' + page.link('Armans.AI', 'https://global.armans.ai/')
                   + ' | 2025–present. Support founder Sania Yousuf with workflow design, access controls, acceptance tests and documented handover.', after=4)
    page.item(
        'System Administrator | Filmazia TV / Leo Communications | 2003-2006',
        'Managed Windows Server and 20 TB SCSI storage for Macintosh editing '
        'suites, animation and uplink/download teams on a gigabit network. Configured '
        'RAID 0 (striping), RAID 1 (mirroring), RAID 3 (dedicated parity) and RAID 5 (distributed '
        'parity) for throughput, usable capacity and fault tolerance.'
    )
    page.item(
        'Associate Network/System Administrator | SkyCom | 2001-2003',
        '24/7 ISP support with the Cisco team. Configured Windows 2000 Advanced Server, DNS and DHCP. Joined 30+ PCs to Active Directory and applied departmental settings.'
    )
    page.section('Core skills')
    page.paragraph(
        'Cisco routing and switching, LAN/WAN, VLANs, multi-carrier connectivity, Windows Server, '
        'Active Directory, DNS, DHCP, SolarWinds and MRTG monitoring, latency troubleshooting, live video (Quicklink, '
        'Streambox), incident management, team leadership, vendor management, SOPs, user training. Development: Python, n8n, HTML, CSS and JavaScript.'
    )
    page.section('Selected work')
    page.item(
        page.link('IT operations casebook', 'https://github.com/rehmannadeem/rehmannadeem/tree/main/it-support-labs')
        + ' | Fictional records',
        'Investigate sign-in errors, compare switch configurations and verify file restores.'
    )
    page.item(
        page.link('MSP Service Desk V1', 'https://github.com/rehmannadeem/armans-msp-service-desk/blob/main/docs/ACCEPTANCE-TESTS.md')
        + ' | Working V1, synthetic data',
        'Trace dispatcher approval, cited guidance and escalation when approved evidence is missing.'
    )
    page.education('M.Sc. Computer Science, Preston Institute (2006)')
