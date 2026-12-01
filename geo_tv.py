"""Employment entry shared by both personal CVs."""


def write_geo_tv(page):
    page.paragraph(
        'Manager IT &amp; Telecom | Geo TV Network, Lahore | Jun 2006–present',
        font='PortfolioBold', size=10.9, leading=14, after=2
    )
    points = (
        "Run 24/7 IT, network and telecom for live programmes at Geo TV's Lahore bureau and "
        "feeds to the Karachi transmission head office.",
        'Set up parallel network, system and telecom links across 3–5 Lahore sites at a time, '
        'using multiple carriers for redundancy.',
        'Coordinate the network team on Cisco router and switch deployment, configuration and '
        'troubleshooting across regions.',
        'Lead a team of 5 (previously 10+). Monitor links with SolarWinds, NetFlow Analyzer '
        'and MRTG. Support reporters across Punjab.',
        'For the 2016–2019 MoJo (mobile journalism) live streaming project, reporters encoded '
        'live video on iPhones with Quicklink. Streambox decoded the feeds in Karachi. As a core '
        'team member and Punjab lead for training and field support, I trained 100+ reporters.',
        'For the 2018 general election, I trained 500+ outstation reporters and stringers across '
        'Punjab, plus 100+ newsroom staff on applications.',
    )
    for point in points:
        page.paragraph(point, size=10.5, leading=13.1, after=2.8, bullet=True)
