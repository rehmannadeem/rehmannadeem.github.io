"""Editable copy for the IT operations CV."""

from geo_tv import write_geo_tv

TITLE = 'Remote IT Operations / Support Lead'
FILENAME = 'Rehman-Nadeem-IT-Operations.pdf'
SECTION_SPACING = 6


def write(page):
    page.section('Profile')
    page.paragraph(
        "25 years in IT (since 2001), including 20 years running 24/7 IT and telecom for "
        "Geo TV's Lahore bureau. I handle incidents, coordinate recovery and write handovers "
        "the next shift can use."
    )
    page.section('Experience')
    write_geo_tv(page)
    page.item(
        'System Administrator | Filmazia TV / Leo Communications | 2003-2006',
        'Administered Windows Server and a 20 TB SCSI storage system shared by Macintosh editing '
        'suites, animation and broadcast uplink/download teams over a gigabit network. Configured '
        'RAID 0 (striping), RAID 1 (mirroring), RAID 3 (dedicated parity) and RAID 5 (distributed '
        'parity) to match each department’s throughput, usable capacity and disk-failure tolerance.'
    )
    page.item(
        'Associate Network/System Administrator | SkyCom | 2001-2003',
        'Supported Windows Server, Active Directory, routers and switches. Diagnosed LAN and workstation faults.'
    )
    page.paragraph('Founder, ' + page.link('Armans.AI', 'https://global.armans.ai/') + '.', after=1)
    page.section('Core skills')
    page.paragraph(
        'Cisco routing and switching, LAN/WAN, VLANs, multi-carrier connectivity, Windows Server, '
        'Active Directory, DNS, DHCP, latency troubleshooting, live video contribution (Quicklink, '
        'Streambox), incident management, vendor management, SOPs, user training.'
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
