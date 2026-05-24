"""
Curated database of well-known global (non-India) failed startups.
Supplements the India DB for ideas that were tried internationally.
"""
from models import DeadCompany

GLOBAL_GRAVEYARD: list[dict] = [
    # --- FOOD & GROCERY DELIVERY ---
    {"name": "Munchery", "founded": "2010", "died": "2019", "funding_raised": "$125M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Cooked the books, burned the cash.",
     "summary": "Munchery raised $125M for chef-prepared meal delivery but couldn't solve unit economics. It shut down in 2019 leaving $2M in unpaid vendor bills.",
     "tags": ["food delivery", "meal delivery", "cloud kitchen", "chef meals", "restaurant"]},

    {"name": "Sprig", "founded": "2013", "died": "2017", "funding_raised": "$56.7M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "On-demand food that nobody demanded.",
     "summary": "Sprig raised $56.7M for on-demand healthy meal delivery in SF and Chicago. It shut down in 2017 after demand never scaled beyond early adopters willing to pay premium prices.",
     "tags": ["food delivery", "meal delivery", "healthy food", "on-demand food", "restaurant"]},

    {"name": "Maple", "founded": "2015", "died": "2017", "funding_raised": "$29M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "NYC lunch delivered, NYC profits not.",
     "summary": "Maple was a NYC-focused lunch delivery startup backed by David Chang. It closed in 2017 as the economics of high-quality food delivery in an expensive city proved impossible.",
     "tags": ["food delivery", "lunch delivery", "cloud kitchen", "meal delivery", "restaurant"]},

    {"name": "Homejoy", "founded": "2012", "died": "2015", "funding_raised": "$38M", "country": "USA",
     "cause_of_death": "Regulatory", "epitaph": "Sued into the ground by its own cleaners.",
     "summary": "Homejoy raised $38M for on-demand home cleaning but shut down in 2015 facing four simultaneous lawsuits from workers claiming misclassification as independent contractors.",
     "tags": ["home services", "cleaning", "on-demand services", "home cleaning", "gig economy"]},

    {"name": "Webvan", "founded": "1996", "died": "2001", "funding_raised": "$800M", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "Grocery delivery 20 years too early.",
     "summary": "Webvan raised $800M and burned through it building warehouses for same-day grocery delivery in 1999. Internet penetration and consumer habits weren't ready. It remains the dotcom era's most famous crash.",
     "tags": ["grocery delivery", "online grocery", "grocery", "ecommerce", "quick commerce"]},

    {"name": "Foodpanda", "founded": "2012", "died": "2019", "funding_raised": "$318M", "country": "Germany",
     "cause_of_death": "Competition", "epitaph": "Delivered to Delivery Hero's graveyard.",
     "summary": "Foodpanda operated across 40+ countries before being acquired by Delivery Hero and wound down in markets like Germany and Australia. Local competitors outperformed it in almost every market.",
     "tags": ["food delivery", "restaurant delivery", "food ordering", "online food", "delivery app"]},

    # --- DATING ---
    {"name": "Lulu", "founded": "2013", "died": "2015", "funding_raised": "$6M", "country": "USA",
     "cause_of_death": "Regulatory", "epitaph": "Rating men was a lawsuit waiting to happen.",
     "summary": "Lulu let women anonymously rate men on the app. Facebook forced it to change its model after privacy complaints and it was subsequently acquired and shut down.",
     "tags": ["dating app", "dating", "relationships", "social app", "romance", "women"]},

    {"name": "Coffee Meets Bagel", "founded": "2012", "died": "2024", "funding_raised": "$23M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Tinder's swipe buried the bagel.",
     "summary": "Coffee Meets Bagel raised $23M and famously turned down $30M on Shark Tank. It laid off its entire staff in 2024 as Hinge and Tinder's dominance made the curated-dating model unviable.",
     "tags": ["dating app", "dating", "relationships", "matchmaking", "romance", "social app"]},

    {"name": "HowAboutWe", "founded": "2010", "died": "2016", "funding_raised": "$22M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Date ideas, no dating revenue.",
     "summary": "HowAboutWe let users propose specific date ideas. It pivoted to couples content but was eventually absorbed by IAC/Match Group and wound down as Tinder made the space winner-take-all.",
     "tags": ["dating app", "dating", "relationships", "romance", "couples", "social app"]},

    {"name": "Friendsy", "founded": "2013", "died": "2016", "funding_raised": "$1M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "College dating beaten by Tinder U.",
     "summary": "Friendsy targeted college campuses with verified university email dating. Tinder launched Tinder U in 2018 specifically targeting college students, making standalone campus dating apps obsolete.",
     "tags": ["dating app", "dating", "college dating", "campus", "relationships", "romance"]},

    # --- RIDE HAILING / MOBILITY ---
    {"name": "Sidecar", "founded": "2012", "died": "2015", "funding_raised": "$35M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Invented ridesharing. Uber stole it.",
     "summary": "Sidecar pioneered peer-to-peer ridesharing before Uber and Lyft. Despite being first, it couldn't match their fundraising and shut down in 2015. GM bought its assets for parts.",
     "tags": ["ride hailing", "ridesharing", "taxi", "mobility", "on-demand transport"]},

    {"name": "Chariot", "founded": "2014", "died": "2019", "funding_raised": "$40M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Ford's commuter bus experiment stalled.",
     "summary": "Chariot offered crowd-sourced commuter van service and was acquired by Ford for $65M. Ford shut it down in 2019 after failing to scale beyond San Francisco despite heavy investment.",
     "tags": ["mobility", "commute", "bus", "transit", "ride hailing", "transport"]},

    {"name": "Scoot", "founded": "2012", "died": "2019", "funding_raised": "$47M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Scooted right into Bird's path.",
     "summary": "Scoot was an electric scooter sharing startup acquired by Bird in 2019. The e-scooter wars between Bird, Lime, and Spin made standalone operators financially unviable.",
     "tags": ["scooter", "e-scooter", "mobility", "micro mobility", "electric scooter", "last mile"]},

    # --- EDTECH ---
    {"name": "Quibi", "founded": "2018", "died": "2020", "funding_raised": "$1.75B", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "$1.75B for videos nobody watched.",
     "summary": "Quibi raised $1.75B for short-form mobile video content from Hollywood studios. It launched during COVID lockdowns when people were on large screens, not phones, and shut down six months after launch.",
     "tags": ["video streaming", "short video", "content", "media", "entertainment", "streaming"]},

    {"name": "Udacity (consumer)", "founded": "2011", "died": "2023", "funding_raised": "$160M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Nanodegrees couldn't compete with free.",
     "summary": "Udacity's consumer nanodegree model collapsed as Coursera and edX offered free certificates and ChatGPT disrupted the coding bootcamp market. It laid off 50% of staff and pivoted to B2B.",
     "tags": ["edtech", "online learning", "coding bootcamp", "skill learning", "online courses", "mooc"]},

    # --- SOCIAL ---
    {"name": "Vine", "founded": "2012", "died": "2017", "funding_raised": "N/A (Twitter)", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Six seconds of fame, then Twitter killed it.",
     "summary": "Vine invented the short-form video loop that TikTok later perfected. Twitter acquired and neglected it, failing to monetize creators. When top creators left, users followed.",
     "tags": ["social app", "short video", "video sharing", "social network", "creator platform", "content"]},

    {"name": "Google+", "founded": "2011", "died": "2019", "funding_raised": "N/A (Google)", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Not even Google could beat Facebook.",
     "summary": "Google+ was Google's $585M social network attempt that forced Google employees to use it but never achieved organic adoption. A security bug in 2018 accelerated its shutdown.",
     "tags": ["social network", "social app", "social media", "community", "messaging", "friends"]},

    {"name": "Yik Yak", "founded": "2013", "died": "2017", "funding_raised": "$73.5M", "country": "USA",
     "cause_of_death": "Regulatory", "epitaph": "Anonymous campus posts became a liability.",
     "summary": "Yik Yak raised $73.5M for anonymous location-based posting on college campuses. Cyberbullying and threats forced schools to ban it, destroying the network. It was sold to Square for $1M.",
     "tags": ["social app", "anonymous", "social network", "campus", "community", "messaging"]},

    # --- FINTECH ---
    {"name": "Cred (USA)", "founded": "2015", "died": "2018", "funding_raised": "$30M", "country": "USA",
     "cause_of_death": "Regulatory", "epitaph": "Lending to millennials wasn't as easy as it sounded.",
     "summary": "Cred (US) offered credit cards with rewards for millennials but shut down in 2018. Regulatory capital requirements and fraud rates made it impossible to sustain a challenger credit card in the US.",
     "tags": ["fintech", "credit card", "bnpl", "lending", "consumer credit", "financial services"]},

    {"name": "Simple Bank", "founded": "2009", "died": "2021", "funding_raised": "$13M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "BBVA acquired it, then killed it.",
     "summary": "Simple Bank was the original neobank, acquired by BBVA for $117M in 2014 and shut down in 2021. BBVA couldn't make the unit economics work against Chime, which raised $500M+ and undercut on fees.",
     "tags": ["neobank", "digital bank", "fintech", "banking", "financial services"]},

    {"name": "Clinkle", "founded": "2012", "died": "2016", "funding_raised": "$25M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "$25M raised. Nothing shipped.",
     "summary": "Clinkle raised $25M from top VCs including Peter Thiel for a mobile payments app while the founder was still in college. Mass executive departures and years of stealth mode ended in a shutdown.",
     "tags": ["payments", "mobile payments", "fintech", "digital payments", "peer to peer payments"]},

    # --- HEALTH ---
    {"name": "Theranos", "founded": "2003", "died": "2018", "funding_raised": "$945M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Faked blood tests. Got blood on everyone.",
     "summary": "Theranos raised $945M claiming to run 200+ tests from a single finger-prick. The technology never worked. Founder Elizabeth Holmes was convicted of fraud in 2022 and sentenced to 11 years.",
     "tags": ["healthtech", "diagnostics", "blood test", "medical device", "health app", "biotech"]},

    {"name": "Oscar Health (IPO crash)", "founded": "2012", "died": "2023", "funding_raised": "$1.6B", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Health insurance disruption? Same old losses.",
     "summary": "Oscar Health raised $1.6B and IPO'd at $7.9B. It lost $2.7B over its lifetime as disrupting health insurance proved nearly impossible without fundamental policy change.",
     "tags": ["healthtech", "health insurance", "insurance", "digital health", "health app"]},

    # --- E-COMMERCE ---
    {"name": "Fab.com", "founded": "2010", "died": "2015", "funding_raised": "$336M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "$336M for a flash sale site. Flash ended.",
     "summary": "Fab.com raised $336M and hit $1B valuation as a design-focused flash sale site. The CEO's pivots destroyed the brand — from gay social network to flash sales to full-price to physical stores.",
     "tags": ["e-commerce", "flash sale", "design", "marketplace", "online shopping", "d2c"]},

    {"name": "Gilt Groupe", "founded": "2007", "died": "2016", "funding_raised": "$236M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Luxury flash sales lost their flash.",
     "summary": "Gilt Groupe raised $236M and hit $1B valuation for luxury flash sales. Amazon and full-price e-commerce made the urgency of flash sales obsolete. It was sold to Hudson's Bay for $250M.",
     "tags": ["e-commerce", "flash sale", "luxury", "fashion", "online shopping", "marketplace"]},

    # --- REAL ESTATE ---
    {"name": "Opendoor (early losses)", "founded": "2014", "died": "2023", "funding_raised": "$1.5B", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "iBuying died with the housing market.",
     "summary": "Opendoor raised $1.5B+ for algorithmic home buying (iBuying). Rising interest rates in 2022 made its inventory worth less than it paid. It lost $1.35B in 2022 alone and laid off 550 staff.",
     "tags": ["real estate", "proptech", "home buying", "ibuying", "housing", "property"]},

    {"name": "Zillow Offers", "founded": "2018", "died": "2021", "funding_raised": "N/A (Zillow)", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "Zillow's algorithm couldn't predict the market.",
     "summary": "Zillow's iBuying arm lost $422M in Q3 2021 after its pricing algorithm misjudged the market. Zillow shut it down and laid off 25% of staff — a $881M write-down.",
     "tags": ["real estate", "proptech", "ibuying", "home buying", "housing", "property marketplace"]},

    # --- CRYPTO ---
    {"name": "FTX", "founded": "2019", "died": "2022", "funding_raised": "$1.8B", "country": "Bahamas",
     "cause_of_death": "Founder conflict", "epitaph": "SBF stole billions. Now in prison.",
     "summary": "FTX raised $1.8B and hit a $32B valuation before Sam Bankman-Fried's misuse of customer funds caused a bank run. FTX filed for bankruptcy in November 2022; SBF was convicted of fraud.",
     "tags": ["crypto exchange", "cryptocurrency", "bitcoin", "crypto trading", "web3", "blockchain", "defi"]},

    {"name": "Terra/Luna", "founded": "2018", "died": "2022", "funding_raised": "$207M", "country": "South Korea",
     "cause_of_death": "No PMF", "epitaph": "$40B algorithmic stablecoin. Unstable.",
     "summary": "Terra's algorithmic stablecoin UST lost its dollar peg in May 2022, triggering a death spiral that wiped $40B in value in 72 hours. It remains the largest crypto collapse in history.",
     "tags": ["crypto", "stablecoin", "defi", "blockchain", "web3", "cryptocurrency"]},

    # --- MISC ---
    {"name": "MoviePass", "founded": "2011", "died": "2019", "funding_raised": "$68M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Unlimited movies for $10 was too good.",
     "summary": "MoviePass offered unlimited movie tickets for $9.95/month — a price below their own cost per ticket. It hit 3M subscribers before hemorrhaging cash at $21M/month and shutting down.",
     "tags": ["subscription", "movies", "entertainment", "ticketing", "streaming", "consumer subscription"]},

    {"name": "WeWork", "founded": "2010", "died": "2023", "funding_raised": "$22B", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Real estate dressed as a tech company.",
     "summary": "WeWork raised $22B and hit a $47B valuation before its IPO collapsed over governance and profitability concerns. Adam Neumann's erratic behaviour and conflicts of interest triggered the crash. It filed for bankruptcy in 2023.",
     "tags": ["coworking", "real estate", "office space", "b2b", "workspace", "proptech"]},

    {"name": "Juicero", "founded": "2013", "died": "2017", "funding_raised": "$118M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "$700 juicer. Hands worked just as well.",
     "summary": "Juicero raised $118M for a $700 Wi-Fi-connected juice press. Bloomberg showed the proprietary juice packs could be squeezed by hand just as effectively. It shut down 16 months after launch.",
     "tags": ["hardware", "juicer", "food tech", "iot", "consumer hardware", "d2c", "subscription"]},

    # --- HOME SERVICES ---
    {"name": "Washio", "founded": "2013", "died": "2017", "funding_raised": "$16.8M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "On-demand laundry washed out.",
     "summary": "Washio raised $16.8M for on-demand laundry pickup. It shut down in 2017 after discovering that laundry is an infrequent, price-sensitive service that couldn't justify the logistics cost of same-day pickup and delivery.",
     "tags": ["laundry", "on-demand services", "home services", "cleaning", "dry cleaning"]},

    {"name": "Shyp", "founded": "2013", "died": "2018", "funding_raised": "$62.1M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "On-demand shipping. No-demand profits.",
     "summary": "Shyp raised $62M for on-demand package pickup and shipping. It shut down in 2018 as the service attracted mostly occasional users shipping cheap items — not frequent, high-value customers who could justify the premium.",
     "tags": ["shipping", "logistics", "on-demand services", "courier", "delivery", "ecommerce logistics"]},

    {"name": "Handy", "founded": "2012", "died": "2023", "funding_raised": "$110M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "TaskRabbit out-tasked it.",
     "summary": "Handy raised $110M and was acquired by ANGI Homeservices (Angi) in 2018 for $65M, below its $750M+ peak valuation. Integration struggles and TaskRabbit's marketplace model outcompeted it.",
     "tags": ["home services", "cleaning", "on-demand services", "home repair", "marketplace", "gig economy"]},

    # --- GAMING ---
    {"name": "Ouya", "founded": "2012", "died": "2015", "funding_raised": "$15M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "$99 Android console. Zero exclusives.",
     "summary": "Ouya raised $15M (including $8.5M on Kickstarter) for an open Android gaming console. It attracted no compelling exclusive games, and Sony and Microsoft had deeper gaming ecosystems. Acquired by Razer for parts.",
     "tags": ["gaming console", "gaming", "android gaming", "hardware", "console gaming", "video games"]},

    {"name": "OnLive", "founded": "2003", "died": "2012", "funding_raised": "$40M", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "Cloud gaming before broadband was ready.",
     "summary": "OnLive pioneered cloud gaming in 2010, streaming full PC games to thin clients. US broadband speeds and latency made lag unbearable for most players. Sony acquired its assets in 2015 for PlayStation Now.",
     "tags": ["cloud gaming", "gaming", "game streaming", "video games", "streaming"]},

    {"name": "Google Stadia", "founded": "2019", "died": "2023", "funding_raised": "N/A (Google)", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Even Google couldn't make cloud gaming work.",
     "summary": "Google Stadia launched with $10B+ in resources but shut down in January 2023. Input latency, a thin game library, and no hardware exclusives meant gamers preferred consoles. Google refunded all purchases.",
     "tags": ["cloud gaming", "gaming", "game streaming", "video games", "streaming", "subscription gaming"]},

    {"name": "Zynga (post-peak)", "founded": "2007", "died": "2022", "funding_raised": "$490M", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "FarmVille farmer became FarmVille bankrupt.",
     "summary": "Zynga hit a $10B market cap in 2012 before Facebook changed its algorithm, destroying Zynga's viral distribution. It sold to Take-Two for $3.6B in 2022 — a fraction of peak, ending its independent run.",
     "tags": ["mobile gaming", "gaming", "social gaming", "casual gaming", "video games", "facebook gaming"]},

    # --- MEDIA & ENTERTAINMENT ---
    {"name": "Vine", "founded": "2012", "died": "2017", "funding_raised": "N/A (Twitter)", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Six seconds of fame. Twitter killed the rest.",
     "summary": "Vine invented the short video loop that TikTok perfected. Twitter acquired it for $30M then neglected creator monetization. Top creators left for YouTube and Instagram, collapsing the platform.",
     "tags": ["short video", "social app", "video sharing", "content", "creator platform", "social media"]},

    {"name": "Quibi", "founded": "2018", "died": "2020", "funding_raised": "$1.75B", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "$1.75B for 10-minute videos nobody watched.",
     "summary": "Quibi raised $1.75B for Hollywood-quality short-form mobile video. It launched during COVID when people used large screens, not phones. Sold assets to Roku for $100M six months after launch.",
     "tags": ["video streaming", "short video", "content", "entertainment", "ott", "streaming", "movies"]},

    {"name": "HQ Trivia", "founded": "2017", "died": "2020", "funding_raised": "$15M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Live trivia. Dead founder drama.",
     "summary": "HQ Trivia raised $15M and hit 2.3M concurrent users in 2018. Co-founder and CEO Colin Kroll's death from an overdose in 2018 derailed the company. It shut in 2020 after failing to monetize live quiz audiences.",
     "tags": ["gaming", "trivia", "live streaming", "social app", "quiz", "entertainment", "mobile gaming"]},

    {"name": "Mixer", "founded": "2016", "died": "2020", "funding_raised": "N/A (Microsoft)", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Microsoft paid Ninja $50M. Still lost to Twitch.",
     "summary": "Microsoft paid Ninja and Shroud $50M+ to move to Mixer, its Twitch competitor. Despite exclusive deals, Mixer's user base never reached critical mass. Microsoft shut it down 2 years after acquiring it.",
     "tags": ["live streaming", "gaming", "esports", "content", "creator platform", "streaming", "video games"]},

    {"name": "Ozy Media", "founded": "2013", "died": "2021", "funding_raised": "$70M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "CEO impersonated a YouTube exec. Shutdown followed.",
     "summary": "Ozy raised $70M for digital news and entertainment but collapsed in 2021 when the CEO impersonated a YouTube executive in an investor call. The scandal revealed fabricated audience numbers and the company folded within days.",
     "tags": ["media", "digital media", "news", "content", "journalism", "entertainment"]},

    {"name": "BuzzFeed News", "founded": "2011", "died": "2023", "funding_raised": "$492M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Viral content. Terminal losses.",
     "summary": "BuzzFeed raised $492M and IPO'd via SPAC but its news division lost money every year. It shut BuzzFeed News in 2023 and sold Complex. The social-traffic-driven content model never found sustainable revenue.",
     "tags": ["media", "digital media", "news", "journalism", "content", "entertainment", "social media"]},

    {"name": "Vice Media", "founded": "2006", "died": "2023", "funding_raised": "$1.4B", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Edgy media brand. Boring insolvency.",
     "summary": "Vice raised $1.4B and was valued at $5.7B in 2017. It filed for bankruptcy in 2023 with $1B+ in debt. The shift from TV ad budgets to digital fragmented its audience and destroyed its revenue model.",
     "tags": ["media", "digital media", "content", "entertainment", "video", "news", "journalism"]},

    # --- HR TECH & RECRUITMENT ---
    {"name": "Placed", "founded": "2013", "died": "2017", "funding_raised": "$9M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Salary negotiation tool outsalary-negotiated.",
     "summary": "Placed connected job seekers with companies and provided salary data analytics. LinkedIn's Salary Insights and Glassdoor's salary data made standalone salary analytics tools redundant.",
     "tags": ["hr tech", "recruitment", "job search", "salary", "talent acquisition", "b2b"]},

    {"name": "Koru", "founded": "2013", "died": "2018", "funding_raised": "$13M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Predictive hiring. Unpredictable shutdown.",
     "summary": "Koru raised $13M for AI-based hiring assessment tools. Enterprise HR teams didn't trust algorithmic hiring predictions enough to replace human judgment in the interview process.",
     "tags": ["hr tech", "recruitment", "talent assessment", "ai recruiting", "b2b", "saas"]},

    {"name": "Zenefits", "founded": "2013", "died": "2022", "funding_raised": "$583M", "country": "USA",
     "cause_of_death": "Regulatory", "epitaph": "Sold unlicensed insurance. Paid dearly.",
     "summary": "Zenefits raised $583M and was valued at $4.5B before its CEO resigned amid a scandal for selling insurance without proper licenses. It paid $7M in fines and never recovered its growth or valuation.",
     "tags": ["hr tech", "benefits", "insurance", "saas", "b2b", "payroll", "hr software"]},

    # --- CRYPTO & WEB3 ---
    {"name": "Celsius Network", "founded": "2017", "died": "2022", "funding_raised": "$864M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Promised 18% yields. Delivered bankruptcy.",
     "summary": "Celsius raised $864M and held $12B in user assets before freezing all withdrawals in June 2022. It filed for bankruptcy owing $1.2B more than its assets. CEO Alex Mashinsky was arrested for fraud in 2023.",
     "tags": ["crypto", "defi", "cryptocurrency", "bitcoin", "crypto lending", "web3", "blockchain"]},

    {"name": "BlockFi", "founded": "2017", "died": "2022", "funding_raised": "$450M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Crypto bank run. No FDIC insurance.",
     "summary": "BlockFi raised $450M for crypto-backed lending and filed for bankruptcy in November 2022, days after FTX's collapse. Its exposure to FTX and Three Arrows Capital triggered a fatal bank run.",
     "tags": ["crypto", "defi", "crypto lending", "cryptocurrency", "bitcoin", "web3", "blockchain"]},

    {"name": "Voyager Digital", "founded": "2018", "died": "2022", "funding_raised": "$60M", "country": "Canada",
     "cause_of_death": "Ran out of money", "epitaph": "Three Arrows brought it down.",
     "summary": "Voyager Digital filed for Chapter 11 in July 2022 after Three Arrows Capital defaulted on a $650M loan. It was one of the first crypto dominoes in the 2022 market collapse.",
     "tags": ["crypto exchange", "cryptocurrency", "bitcoin", "crypto lending", "web3", "blockchain"]},

    # --- FASHION & D2C ---
    {"name": "Brandless", "founded": "2017", "died": "2020", "funding_raised": "$240M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "No brand equity for the no-brand brand.",
     "summary": "Brandless raised $240M from SoftBank for a $3-everything D2C goods brand. Amazon Basics and Target's private label undercut it on price while brand-conscious consumers chose named brands. SoftBank pulled funding.",
     "tags": ["d2c", "consumer goods", "ecommerce", "private label", "fmcg", "online shopping", "retail"]},

    {"name": "Outdoor Voices", "founded": "2013", "died": "2024", "funding_raised": "$64M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Activewear brand. CEO drama. Shutdown.",
     "summary": "Outdoor Voices raised $64M for sustainable activewear but its founder created a toxic workplace culture that led to mass executive departures. Lululemon's dominant market position left no room for an operationally struggling competitor.",
     "tags": ["fashion", "activewear", "d2c", "clothing", "sportswear", "apparel", "ecommerce"]},

    {"name": "Nasty Gal", "founded": "2006", "died": "2016", "funding_raised": "$65M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Girl boss mythology. Fashion bankruptcy reality.",
     "summary": "Nasty Gal raised $65M and was valued at $350M before filing for Chapter 11 in 2016. Founder Sophia Amoruso's management style drove out executives; the brand over-expanded into traditional retail at exactly the wrong time.",
     "tags": ["fashion", "e-commerce", "d2c", "clothing", "women fashion", "online shopping", "apparel"]},

    # --- TRAVEL ---
    {"name": "Hipmunk", "founded": "2010", "died": "2020", "funding_raised": "$55M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Cute chipmunk. Crushed by Kayak.",
     "summary": "Hipmunk raised $55M for a flight search tool with an 'agony' ranking. Google Flights, Kayak, and Skyscanner had larger traffic bases and deeper airline data integrations. SAP acquired it in 2016 and shut it down in 2020.",
     "tags": ["travel", "flight search", "travel booking", "airline tickets", "travel app", "online travel"]},

    {"name": "Pack", "founded": "2014", "died": "2018", "funding_raised": "$5M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Collaborative travel planning. Solo failure.",
     "summary": "Pack was a collaborative trip planning app for groups. Coordinating group travel planning is a solved problem via WhatsApp and spreadsheets. Users tried the app once and returned to familiar tools.",
     "tags": ["travel", "trip planning", "travel app", "group travel", "itinerary", "social travel"]},

    {"name": "Liftopia", "founded": "2005", "died": "2020", "funding_raised": "$15M", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "Ski tickets app wiped out by COVID.",
     "summary": "Liftopia raised $15M as the discount ski ticket marketplace and was approaching profitability before COVID-19 closed every ski resort in North America for the 2019-20 season, destroying the business.",
     "tags": ["travel", "ski", "tickets", "outdoor", "sports", "leisure", "marketplace"]},

    # --- CLEAN TECH ---
    {"name": "Better Place", "founded": "2007", "died": "2013", "funding_raised": "$850M", "country": "Israel",
     "cause_of_death": "No PMF", "epitaph": "$850M for EV battery swaps. The swap never happened.",
     "summary": "Better Place raised $850M for a network of EV battery-swapping stations, partnering with Renault. Automakers wouldn't redesign cars for swappable batteries, and consumers chose Tesla's charging instead. Largest cleantech failure of its era.",
     "tags": ["electric vehicle", "ev", "clean energy", "sustainability", "battery", "transport", "climate tech"]},

    {"name": "Solyndra", "founded": "2005", "died": "2011", "funding_raised": "$535M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "$535M in US government loans. Chinese panels won.",
     "summary": "Solyndra raised $535M (including $535M in US government loans) for innovative cylindrical solar panels. Chinese manufacturers flooded the market with cheap flat panels, making Solyndra's cost structure noncompetitive.",
     "tags": ["clean energy", "solar", "climate tech", "sustainability", "renewable energy", "hardware"]},

    {"name": "Katerra", "founded": "2015", "died": "2021", "funding_raised": "$1.4B", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "SoftBank's construction tech bet collapsed.",
     "summary": "Katerra raised $1.4B from SoftBank for vertically-integrated construction manufacturing. Construction's complexity, supply chain disruptions, and SoftBank's Vision Fund losses forced it to file for bankruptcy in 2021.",
     "tags": ["construction tech", "proptech", "real estate", "manufacturing", "housing", "deep tech"]},

    # --- WEARABLES & HARDWARE ---
    {"name": "Jawbone", "founded": "1999", "died": "2017", "funding_raised": "$900M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Fitness tracker. Fitbit bit back.",
     "summary": "Jawbone raised $900M for Bluetooth speakers and fitness trackers. Fitbit's device quality and Apple Watch's entry into fitness tracking squeezed Jawbone from both ends. It liquidated in 2017.",
     "tags": ["wearable", "fitness tracker", "hardware", "health tech", "consumer electronics", "iot"]},

    {"name": "Pebble", "founded": "2012", "died": "2016", "funding_raised": "$26M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Kickstarter darling. Apple Watch orphan.",
     "summary": "Pebble raised $26M and $20M on Kickstarter for its e-ink smartwatch. The Apple Watch's 2015 launch devastated Pebble's sales. It was acquired by Fitbit for $40M — far below its peak valuation.",
     "tags": ["wearable", "smartwatch", "hardware", "consumer electronics", "iot", "fitness tracker"]},

    {"name": "Google Glass (consumer)", "founded": "2012", "died": "2015", "funding_raised": "N/A (Google)", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Augmented reality. Augmented ridicule.",
     "summary": "Google Glass launched at $1,500 per unit and was discontinued in 2015 after users were called 'Glassholes' for recording in public. Privacy concerns and social awkwardness killed consumer adoption before the market was ready for AR.",
     "tags": ["augmented reality", "ar", "wearable", "hardware", "consumer electronics", "smart glasses"]},

    # --- AUTONOMOUS & DEEP TECH ---
    {"name": "Zoox", "founded": "2014", "died": "2020", "funding_raised": "$1B", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Autonomous taxis acquired by Amazon.",
     "summary": "Zoox raised $1B for purpose-built autonomous robotaxis but ran out of runway. Amazon acquired it for $1.3B in 2020 — a modest outcome given competitors' valuations. It has yet to commercially launch.",
     "tags": ["autonomous vehicle", "self driving", "robotaxi", "mobility", "deep tech", "ai", "transport"]},

    {"name": "Lilium", "founded": "2015", "died": "2023", "funding_raised": "$830M", "country": "Germany",
     "cause_of_death": "Ran out of money", "epitaph": "Electric air taxi. Grounded by debt.",
     "summary": "Lilium raised $830M for electric vertical take-off jets. It filed for insolvency in October 2023 after failing to secure a German government bailout. The air taxi market's regulatory complexity and hardware costs proved fatal.",
     "tags": ["air taxi", "evtol", "urban air mobility", "aviation", "electric vehicle", "deep tech", "transport"]},

    # --- B2B / SAAS ---
    {"name": "Domo", "founded": "2010", "died": "2023", "funding_raised": "$690M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Business intelligence. No business model.",
     "summary": "Domo raised $690M and IPO'd in 2018 but never reached profitability. Tableau (acquired by Salesforce), Power BI (Microsoft), and Looker (Google) had deeper product integrations and enterprise relationships.",
     "tags": ["saas", "business intelligence", "data analytics", "b2b", "enterprise software", "dashboard"]},

    {"name": "Fieldglass (acquired)", "founded": "1999", "died": "2014", "funding_raised": "$30M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "SAP acquired it. Independence died.",
     "summary": "Fieldglass was a workforce management SaaS platform for contingent labor. Acquired by SAP for $1B in 2014 and absorbed into SAP Ariba, effectively ending its independent product trajectory.",
     "tags": ["saas", "hr tech", "workforce management", "b2b", "enterprise software", "procurement"]},

    # --- FOOD TECH ---
    {"name": "Zume Pizza", "founded": "2015", "died": "2020", "funding_raised": "$445M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Robot pizzas. Human-sized losses.",
     "summary": "Zume raised $445M from SoftBank to make pizza using robots in delivery trucks. The hardware complexity, food safety regulations, and unit economics were impossible to solve. It pivoted to sustainable packaging and laid off 80% of staff.",
     "tags": ["food tech", "robotics", "food delivery", "restaurant", "automation", "cloud kitchen", "pizza"]},

    {"name": "Miso Robotics (Flippy)", "founded": "2016", "died": "2023", "funding_raised": "$50M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Burger-flipping robot. No profit flipped.",
     "summary": "Miso Robotics raised $50M for AI-powered kitchen robots and went public via SPAC. Restaurant chains were slow to adopt due to installation costs, maintenance complexity, and staff resistance.",
     "tags": ["robotics", "food tech", "restaurant", "automation", "cloud kitchen", "kitchen tech"]},

    # --- REAL ESTATE ---
    {"name": "Knock", "founded": "2015", "died": "2023", "funding_raised": "$600M", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "Home trade-in service. Traded down.",
     "summary": "Knock raised $600M for a 'buy before you sell' home trade-in service. Rising interest rates in 2022 froze the housing market and made its bridge-loan model untenable. It laid off 46% of staff.",
     "tags": ["real estate", "proptech", "home buying", "housing", "ibuying", "mortgage"]},

    {"name": "Compass (struggles)", "founded": "2012", "died": "2023", "funding_raised": "$1.6B", "country": "USA",
     "cause_of_death": "Bad timing", "epitaph": "Tech-forward realty. Old-fashioned losses.",
     "summary": "Compass raised $1.6B and IPO'd at $8B in 2021, then collapsed 90% as rising interest rates crushed real estate. It laid off 28% of staff across multiple rounds. Still public but far from its peak.",
     "tags": ["real estate", "proptech", "housing", "property", "real estate agent", "marketplace"]},

    # --- INSURANCE ---
    {"name": "Lemonade (losses)", "founded": "2015", "died": "2024", "funding_raised": "$480M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "AI insurance. Human-scale losses.",
     "summary": "Lemonade raised $480M and IPO'd at $4.3B valuation. Its AI-powered insurance model was innovative but loss ratios were worse than traditional insurers. By 2024 shares had dropped 90%+ from peak.",
     "tags": ["insurance", "insurtech", "fintech", "renters insurance", "home insurance", "ai"]},

    # --- SOCIAL ---
    {"name": "Path", "founded": "2010", "died": "2018", "funding_raised": "$55M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Intimate social network. No intimacy with users.",
     "summary": "Path raised $55M for a private social network limited to 50 friends. Facebook and Instagram's network effects proved impossible to overcome despite Path's superior privacy design.",
     "tags": ["social network", "social app", "social media", "messaging", "friends", "community"]},

    {"name": "Peach", "founded": "2016", "died": "2017", "funding_raised": "$2.4M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Status updates nobody wanted.",
     "summary": "Peach was a minimalist social status app by the founder of Vine. Despite media hype at launch, it failed to retain users — status posting is a behavior owned entirely by Instagram Stories and Twitter.",
     "tags": ["social app", "social network", "messaging", "social media", "status updates", "community"]},

    {"name": "Ello", "founded": "2014", "died": "2023", "funding_raised": "$5.5M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Ad-free Facebook. Nobody moved.",
     "summary": "Ello launched as an ad-free, privacy-focused alternative to Facebook. Despite viral interest from LGBTQ+ communities, it never achieved critical mass. Pivoted to a creative community and quietly shut down in 2023.",
     "tags": ["social network", "social app", "social media", "community", "privacy", "creator platform"]},

    # --- HEALTH ---
    {"name": "Pear Therapeutics", "founded": "2013", "died": "2023", "funding_raised": "$400M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "FDA-cleared apps. Payers wouldn't pay.",
     "summary": "Pear Therapeutics raised $400M and was the first company to get FDA clearance for prescription digital therapeutics. Insurance reimbursement remained elusive, meaning doctors couldn't prescribe and patients couldn't afford them.",
     "tags": ["healthtech", "digital therapeutics", "mental health", "therapy", "health app", "medical device"]},

    {"name": "Ro (struggles)", "founded": "2017", "died": "2023", "funding_raised": "$900M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Telehealth unicorn. Down bad.",
     "summary": "Ro raised $900M and was valued at $7B for direct-to-consumer telehealth and pharmacy. Amazon Pharmacy and Mark Cuban's Cost Plus Drugs undercut its pricing while rising CAC made growth unprofitable.",
     "tags": ["healthtech", "telemedicine", "telehealth", "pharmacy", "online doctor", "d2c health"]},

    # --- EDUCATION ---
    {"name": "Knewton", "founded": "2008", "died": "2019", "funding_raised": "$182M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Adaptive learning. Unadaptable model.",
     "summary": "Knewton raised $182M for adaptive learning algorithms for higher education. It struggled to prove ROI to universities and was acquired by Wiley for $25M — a 90%+ discount to peak. Wiley wound it down in 2019.",
     "tags": ["edtech", "adaptive learning", "higher education", "saas", "b2b education", "online learning"]},

    {"name": "Learnosity (losses)", "founded": "2007", "died": "2022", "funding_raised": "$125M", "country": "Ireland",
     "cause_of_death": "Competition", "epitaph": "Assessment API commoditised.",
     "summary": "Learnosity raised $125M for educational assessment APIs. Google Forms, Microsoft's education suite, and Canvas LMS absorbed assessment functionality, making standalone assessment APIs hard to justify.",
     "tags": ["edtech", "assessment", "b2b education", "saas", "online learning", "test prep"]},

    # --- AUTONOMOUS DELIVERY ---
    {"name": "Starship Technologies (funding)", "founded": "2014", "died": "2023", "funding_raised": "$200M", "country": "Estonia",
     "cause_of_death": "Ran out of money", "epitaph": "Sidewalk robots. Sidewalk survival.",
     "summary": "Starship raised $200M for autonomous sidewalk delivery robots. Despite deployments in US college campuses, scaling to cities proved expensive and regulatory approvals were slow. It paused operations in 2023.",
     "tags": ["autonomous delivery", "robotics", "delivery", "last mile", "deep tech", "food delivery", "robot"]},

    {"name": "Nuro", "founded": "2016", "died": "2024", "funding_raised": "$1.5B", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "Self-driving delivery vans. Parked permanently.",
     "summary": "Nuro raised $1.5B from SoftBank and others for autonomous grocery delivery vehicles. Real-world regulatory approvals, insurance complexity, and limited deployment zones made commercial scale impossible. Laid off 30% of staff in 2023.",
     "tags": ["autonomous vehicle", "autonomous delivery", "robotics", "delivery", "self driving", "grocery delivery"]},

    # --- MISC ---
    {"name": "Theranos (already in DB)", "founded": "2003", "died": "2018", "funding_raised": "$945M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "Faked blood tests. Real prison time.",
     "summary": "Theranos raised $945M claiming to run hundreds of blood tests from a single finger-prick. The technology never worked. Elizabeth Holmes was convicted and sentenced to 11 years.",
     "tags": ["healthtech", "diagnostics", "blood test", "biotech", "medical device", "health"]},

    {"name": "Fab.com", "founded": "2010", "died": "2015", "funding_raised": "$336M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "$336M for design flash sales. Flash faded.",
     "summary": "Fab raised $336M and hit $1B valuation as a design flash-sale site before the CEO pivoted it across four business models. Each pivot destroyed brand equity. Sold assets for $15M.",
     "tags": ["e-commerce", "flash sale", "marketplace", "design", "online shopping", "d2c"]},

    # --- REAL ESTATE / COWORKING ---
    {"name": "WeWork", "founded": "2010", "died": "2023", "funding_raised": "$12B", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "$47B valuation. Chapter 11. Adam Neumann.",
     "summary": "WeWork raised $12B from SoftBank at a $47B valuation before its IPO collapsed in 2019 after scrutiny revealed Adam Neumann's self-dealing and an unsustainable lease model. It filed for Chapter 11 bankruptcy in November 2023 with $18B in lease obligations. The defining startup implosion of the 2010s.",
     "tags": ["coworking", "real estate", "proptech", "workspace", "commercial real estate", "office space"]},

    # --- STREAMING ---
    {"name": "Quibi", "founded": "2018", "died": "2020", "funding_raised": "$1.75B", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "$1.75B. Launched. Shut. Six months.",
     "summary": "Quibi raised $1.75B for premium short-form video content designed for portrait-mode mobile screens. It launched in April 2020 during COVID lockdowns — when everyone was home watching Netflix on TVs, not phones. It shut in December 2020. Nobody wanted portrait-mode premium video at $5/month.",
     "tags": ["streaming", "video", "ott", "mobile video", "short form", "entertainment", "subscription", "mobile"]},

    # --- SUBSCRIPTIONS ---
    {"name": "MoviePass", "founded": "2011", "died": "2019", "funding_raised": "$68M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "$9.95 unlimited movies. Unlimited losses.",
     "summary": "MoviePass offered unlimited movie tickets for $9.95 a month while paying full price to cinemas for every ticket. It hit 3M subscribers but was burning $21M per month. Cinemas refused to share revenue, studios were indifferent, and the math was never close to working. It filed for bankruptcy in September 2019.",
     "tags": ["subscription", "entertainment", "cinema", "movies", "consumer", "ticketing"]},

    # --- WEARABLES ---
    {"name": "Jawbone", "founded": "1999", "died": "2017", "funding_raised": "$930M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "$930M raised. Fitbit and Apple Watch won.",
     "summary": "Jawbone raised $930M across 15+ years making Bluetooth speakers and fitness trackers. Apple Watch and Fitbit's superior ecosystems crushed its wearables division; persistent hardware quality problems alienated users. It quietly began liquidation proceedings in July 2017, never making a public announcement.",
     "tags": ["wearable", "fitness tracker", "hardware", "consumer electronics", "bluetooth", "health tech", "smartwatch"]},

    {"name": "Pebble", "founded": "2012", "died": "2016", "funding_raised": "$26M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Invented the smartwatch. Sold its IP to Fitbit.",
     "summary": "Pebble pioneered the consumer smartwatch category, raising $20M via Kickstarter — the largest crowdfunding campaign at the time. Apple Watch's 2015 launch destroyed Pebble's growth trajectory. It sold its software assets to Fitbit in December 2016 for $23M — less than its total funding raised.",
     "tags": ["wearable", "smartwatch", "hardware", "consumer electronics", "iot", "fitness tracker", "crowdfunding"]},

    # --- AR/VR ---
    {"name": "Magic Leap (consumer)", "founded": "2010", "died": "2020", "funding_raised": "$2.6B", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "$2.6B for AR glasses nobody wore.",
     "summary": "Magic Leap raised $2.6B from Google, Alibaba, and AT&T while generating enormous hype about its mixed-reality headset. Its 2018 consumer product launched at $2,295 to deep disappointment — small field of view, poor battery life, no compelling apps. It pivoted to enterprise in 2020 and abandoned consumers entirely.",
     "tags": ["ar", "augmented reality", "hardware", "deep tech", "vr", "mixed reality", "consumer electronics", "wearable"]},

    # --- MICRO MOBILITY ---
    {"name": "Bird Scooters", "founded": "2017", "died": "2023", "funding_raised": "$776M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "E-scooter pioneer. Filed Chapter 11.",
     "summary": "Bird raised $776M and pioneered the e-scooter sharing wave, sparking a global category. City regulatory crackdowns, high maintenance and rebalancing costs, vandalism, and fierce competition from Lime made unit economics permanently negative. Bird filed for Chapter 11 bankruptcy in December 2023.",
     "tags": ["e-scooter", "micro mobility", "shared mobility", "electric scooter", "last mile", "urban transport", "rental"]},

    # --- LOGISTICS ---
    {"name": "Convoy", "founded": "2015", "died": "2023", "funding_raised": "$900M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "The Uber for trucking. Trucking Ubered back.",
     "summary": "Convoy raised $900M from Jeff Bezos, Salesforce, and others to digitise the US freight brokerage market. After the 2022 freight market collapse — shipper volumes dropped 40% and spot rates cratered — Convoy could not sustain losses long enough to reach profitability and shut down in October 2023.",
     "tags": ["logistics", "freight", "trucking", "supply chain", "marketplace", "b2b", "saas"]},

    # --- FINTECH ---
    {"name": "Fast.co", "founded": "2019", "died": "2022", "funding_raised": "$124M", "country": "USA",
     "cause_of_death": "Ran out of money", "epitaph": "One-click checkout. Zero second chances.",
     "summary": "Fast raised $124M from Stripe, Index Ventures, and Kleiner Perkins to build a universal one-click checkout for e-commerce. It was spending $10M per month while generating under $600K in annual revenue. After failing to raise a Series C, it shut in February 2022 having spent its entire raise in under two years.",
     "tags": ["fintech", "checkout", "ecommerce", "payments", "saas", "b2b"]},

    {"name": "Better.com", "founded": "2016", "died": "2023", "funding_raised": "$900M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "CEO fired 900 via Zoom. Then interest rates fired him.",
     "summary": "Better.com raised $900M and was valued at $7.7B. CEO Vishal Garg infamously fired 900 employees via Zoom in December 2021. The Fed's aggressive rate hikes in 2022 destroyed mortgage volumes by 80%; it laid off 4,000 more employees and its SPAC merger produced a deeply distressed public company.",
     "tags": ["mortgage", "real estate", "proptech", "fintech", "lending", "saas", "housing"]},

    # --- SOCIAL ---
    {"name": "IRL", "founded": "2017", "died": "2023", "funding_raised": "$170M", "country": "USA",
     "cause_of_death": "Founder conflict", "epitaph": "$170M raised. 95% of users were bots.",
     "summary": "IRL (In Real Life) raised $170M as a group social and events app, claiming 20M users. The SEC charged in 2023 that 95% of its user accounts were fake or bot-generated. Founder Abraham Shafi faced fraud investigation. The company shut down immediately upon disclosure.",
     "tags": ["social app", "social network", "events", "messaging", "community", "fraud"]},

    {"name": "Path", "founded": "2010", "died": "2018", "funding_raised": "$65M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "The private social network. Facebook was free.",
     "summary": "Path raised $65M for an intimate social network limited to 150 close friends, designed as an antidote to Facebook's public feed. Despite critical acclaim and early investor enthusiasm, it could never escape Facebook's gravity. It was sold to Daum Kakao in 2015 and shut down in 2018.",
     "tags": ["social network", "social app", "messaging", "photo sharing", "privacy", "social media"]},

    {"name": "Clubhouse (decline)", "founded": "2020", "died": "2023", "funding_raised": "$310M", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Audio-only social. Twitter Spaces made it irrelevant.",
     "summary": "Clubhouse raised $310M at a $4B valuation during its COVID peak in early 2021 when drop-in audio was a novelty. Daily active users dropped over 90% within months as Twitter Spaces, Spotify Greenroom, and Discord launched free competing products. It never found a monetisation model before its audience evaporated.",
     "tags": ["social app", "audio", "social network", "live audio", "creator platform", "social media", "podcast"]},

    # --- GAMING ---
    {"name": "Google Stadia", "founded": "2019", "died": "2023", "funding_raised": "N/A (Google)", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Google's cloud gaming platform. Nobody cloud-gamed.",
     "summary": "Google launched Stadia promising console-quality gaming streamed from the cloud, no hardware required. A thin game library, latency issues, and gamers' deep preference for owned hardware made it a commercial failure. Google shut Stadia in January 2023 and refunded all hardware purchases.",
     "tags": ["gaming", "cloud gaming", "streaming gaming", "entertainment", "subscription", "deep tech", "console"]},

    {"name": "Mixer (Microsoft)", "founded": "2016", "died": "2020", "funding_raised": "N/A (Microsoft)", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Microsoft's Twitch. Twitch didn't notice.",
     "summary": "Microsoft's Mixer live-streaming platform signed exclusive deals with Ninja and Shroud reportedly for tens of millions of dollars. Despite the star power, viewers refused to migrate from Twitch and YouTube Gaming. Microsoft shut Mixer in July 2020, redirecting users to Facebook Gaming, and the exclusivity deals became expensive cautionary tales.",
     "tags": ["gaming", "live streaming", "esports", "social app", "creator platform", "entertainment", "streaming"]},

    # --- MUSIC ---
    {"name": "Rdio", "founded": "2010", "died": "2015", "funding_raised": "$125M", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Better product than Spotify. Spotify survived.",
     "summary": "Rdio was widely considered the superior music streaming product — a cleaner UI, better discovery, earlier web player. But Spotify raised far more capital, secured better label deals, and launched an aggressively promoted free US tier. Rdio filed for bankruptcy in November 2015 and sold its core assets to Pandora for $75M.",
     "tags": ["music streaming", "streaming", "subscription", "entertainment", "audio", "saas"]},

    {"name": "Grooveshark", "founded": "2006", "died": "2015", "funding_raised": "$10M", "country": "USA",
     "cause_of_death": "Regulatory", "epitaph": "User-uploaded music. Labels uploaded lawsuits.",
     "summary": "Grooveshark was a free music streaming platform that let users upload any song. Universal, Sony, and Warner sued for copyright infringement; a court awarded $736M in damages in 2015. Grooveshark shut in April 2015, deleted all content, published an apology to the music industry, and laid off all staff.",
     "tags": ["music streaming", "streaming", "entertainment", "audio", "user generated content", "copyright"]},

    # --- CLEAN ENERGY ---
    {"name": "Solyndra", "founded": "2005", "died": "2011", "funding_raised": "$1.1B", "country": "USA",
     "cause_of_death": "Competition", "epitaph": "Obama's solar darling. China made it worthless.",
     "summary": "Solyndra raised $535M in US government loan guarantees and $500M+ in private funding for innovative cylindrical solar panels. Chinese manufacturers aggressively cut silicon panel prices by 75% through 2010-11, making Solyndra's more expensive design commercially unviable. It filed for Chapter 11 in August 2011, triggering a major political scandal.",
     "tags": ["clean energy", "solar", "renewable energy", "hardware", "climate tech", "manufacturing", "government"]},

    # --- SOCIAL (EXPANDED) ---
    {"name": "Google+", "founded": "2011", "died": "2019", "funding_raised": "N/A (Google)", "country": "USA",
     "cause_of_death": "No PMF", "epitaph": "Google's fourth attempt at social. Fourth failure.",
     "summary": "Google launched Google+ in 2011 with mandatory real-name policies and forced integration with YouTube and Gmail, alienating users from the start. Despite 500M registered accounts, engagement was minimal. A data breach in 2018 exposed 500K user accounts. Google shut it down in April 2019.",
     "tags": ["social network", "social media", "social app", "google", "community", "messaging"]},
]


STOP_WORDS = {
    "app", "apps", "platform", "startup", "startups", "india", "indian",
    "online", "digital", "mobile", "service", "services", "company",
    "tech", "market", "business", "based", "tool", "software", "the",
    "for", "and", "with", "new", "my", "your", "via", "use", "using",
    "build", "make", "like", "get", "into", "from", "that", "this",
}


def search_global_db(idea: str) -> list[DeadCompany]:
    """Keyword search over the curated global startup graveyard."""
    idea_lower = idea.lower()
    keywords = [w for w in idea_lower.split() if len(w) > 2 and w not in STOP_WORDS]

    if not keywords:
        return []

    scored: list[tuple[int, dict]] = []
    for entry in GLOBAL_GRAVEYARD:
        score = 0
        tags_text = " ".join(entry.get("tags", []))
        name_lower = entry["name"].lower()

        for kw in keywords:
            if kw in tags_text:
                score += 5
            if any(kw == tag or tag.startswith(kw) for tag in entry.get("tags", [])):
                score += 3
            if kw in name_lower:
                score += 4

        if score > 0:
            scored.append((score, entry))

    scored.sort(key=lambda x: -x[0])

    results = []
    for _, entry in scored[:10]:
        results.append(DeadCompany(
            name=entry["name"],
            founded=entry.get("founded"),
            died=entry.get("died"),
            funding_raised=entry.get("funding_raised"),
            cause_of_death=entry.get("cause_of_death", "Unknown"),
            epitaph=entry.get("epitaph", ""),
            summary=entry.get("summary", ""),
            source="global_db",
            url=None,
            raw_description=entry.get("summary", ""),
        ))
    return results
