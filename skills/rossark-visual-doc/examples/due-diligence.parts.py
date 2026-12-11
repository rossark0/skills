# Example PARTS file: fills the __PLACEHOLDERS__ in due-diligence.body.html.
# Build: python3 scripts/vx.py build examples/due-diligence.body.html out.html "Title" examples/due-diligence.parts.py
from vx import line_chart, bars, range_bars, funnel

chart = line_chart(
    [(0,1.5,'$1.5k','above'),(11,14,'$14k','above'),(13,17,'$17k','right'),(14.8,20,'$20k','left'),(15.8,70,'$70k','left'),
     (16.0,75.8,'',''),(18,114,'$114k','left'),(19.25,150,'$150k','right'),(20,170.5,'$170.5k','left'),
     (22.5,275,'$275k','right'),(22.7,300,'$300k','left'),(23.65,446.7,'$446.7k','left'),(24.2,520.5,'$520.5k','left')],
    [(0,'Dec 24'),(6,'Jun 25'),(12,'Dec 25'),(18,'Jun 26'),(24,'Dec 26')],
    x_max=24.6, y_max=550, y_step=100, aria='Postiz MRR over time',
    notes=[(5.5,120,'plateau at $3k to $6k, then automation'),(14.3,165,'OpenClaw, Larry')])

rev = bars([('Postiz <span class="small">· Dec 2026</span>',520.5,'$520.5k',True),('Fastlane <span class="small">· mid-2026</span>',69,'$69k',False),
            ('Post Bridge <span class="small">· Dec 2026</span>',50.4,'$50.4k',True),('ReelFarm <span class="small">· Jul 2026</span>',30,'~$30k',False),
            ('Larry, all-in <span class="small">· Mar 2026</span>',7,'$7k+',False)], sqrt=True) + \
      '<div class="legend" style="margin-top:4px"><div><span class="mb" style="width:18px"></span>Stripe-verified</div><div><span class="mb" style="width:18px;background:var(--mid)"></span>founder claim</div></div>'

prices = range_bars([('Postiz',29,99,'',False),('Fastlane',29,199,'+ accounts',True),('ReelFarm',19,349,'',False),('Genviral',29,199,'+ accounts',True),
                     ('Handler',39,149,'',False),('Distribewt',9,149,'pivoted',True),('Spreadcast',29,79,'free tier',False),('Appsurge',30,160,'',False),
                     ('SlideStorm',19,99,'',False),('CineRads',25,199,'',False),('Superscale',49,399,'',False),('TokPortal',49,49,'credits',True)], 400)

pfun = funnel('Postiz funnel',
    [('Google search','40% of visits, 1st','search'),('AI assistants','ChatGPT, Claude, Grok…','chat'),('Agent skills','MCP, CLI, ClawHub','cpu'),('Creator X articles','outcome titles, reposts','quote'),
     ('Shorts, HeyGen','"Comment BOT" magnet','play'),('Google Ads','$1.47 a trial, Jun','target'),('Influencers','$1k/mo + $50 each','mega'),('GitHub','41.0K stars, AGPL','book')],
    ['postiz.com and agent × platform pages','524.2K visits in Oct 2026, up 14% · 30% from the US','2:14 average visit · 3.06 pages'],
    [('7-day trial, $0','A human or an agent signs up',['1,433 to 1,664','active trials, Oct']),
     ('Connect channels or an agent','30+ channels · MCP with OAuth · CLI · API on every plan',None),
     ('Pay $29 to $99 a month','Yearly from $23 · refund up to 1 month within 120 days',['15,272 active','subscriptions']),
     ('Agent posts every day','The agent is the interface; the app sits behind it',None)],
    [('Churn: 11.2%','Oct 15; was 23% in Nov 2025'),('Self-host instead','free AGPL copy, no revenue'),('Proof loop','outcome posts → new articles')],
    'proof feeds new articles')

ffun = funnel('Fastlane funnel',
    [('Founder X','0 to ~700, then launch','chat'),('Product Hunt','#3 of the day, 432','trophy'),('Starter Story','~200k video views','play'),('Own short videos','product posts itself','repeat'),
     ('Google search','2nd source, branded','search'),('Reddit, lead magnets','threads crawled','link'),('Affiliates','Affonso, least used','share'),('API and MCP','api.usefastlane.ai','cpu')],
    ['fastlane.ai (was usefastlane.ai)','237.1K visits in Oct 2026, down 21% · 50% from the US','51% direct · 3:18 a visit · 5.15 pages'],
    [('Free trial, paste your website','Senna learns the product, tone and niche',['3,000+ signups','launch week']),
     ('Blitz mode: swipe to approve','Batches of UGC videos, slideshows, memes, remixes',None),
     ('Rainbow button: book a call','7 extra days of access for a call · ~2,000 calls',None),
     ('Pay $29, $79 or $199 a month','Credits · warmed accounts $100/mo · done-for-you',['1,000+ paid','mid-2026']),
     ('Schedule and post natively','TikTok, Reels, Shorts, LinkedIn · per-post analytics',None)],
    [('Churn: not public','no number found'),('Up-market','Meta ads, Enterprise pilot'),('Build in public','wins → X, LinkedIn, media')],
    'calls and wins feed content')

PARTS = {'__CHART__': chart, '__REVBARS__': rev, '__PRICEBARS__': prices, '__FUNNEL__': pfun, '__FFUNNEL__': ffun}
