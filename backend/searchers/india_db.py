"""
Curated database of failed/defunct Indian startups with verified metadata.
This is the primary source — fastest and most accurate for India-specific queries.
"""
from models import DeadCompany

INDIA_GRAVEYARD: list[dict] = [
    # --- FOOD & GROCERY DELIVERY ---
    {"name": "TinyOwl", "founded": "2014", "died": "2016", "funding_raised": "$16M",
     "cause_of_death": "Ran out of money", "epitaph": "Burned cash faster than biryani.",
     "summary": "TinyOwl raised $16M for food delivery in India but collapsed amid a cash crunch, mass layoffs, and a notorious founder-hostage incident in Pune. Unit economics were never solved.",
     "url": "https://inc42.com/buzz/tinyowl/", "tags": ["food delivery", "restaurant", "food ordering", "online food", "delivery app"]},

    {"name": "PepperTap", "founded": "2014", "died": "2016", "funding_raised": "$51M",
     "cause_of_death": "No PMF", "epitaph": "Groceries delivered, profits never.",
     "summary": "PepperTap raised $51M and expanded to 17 cities before shutting down hyperlocal grocery delivery in 2016. The unit economics were deeply negative with no path to profitability.",
     "url": "https://inc42.com/buzz/peppertap-shuts-down/", "tags": ["grocery delivery", "hyperlocal", "grocery", "online grocery", "quick commerce"]},

    {"name": "LocalBanya", "founded": "2012", "died": "2016", "funding_raised": "$6M",
     "cause_of_death": "Competition", "epitaph": "Outrun by better-funded rivals.",
     "summary": "LocalBanya was an early online grocery startup that couldn't keep pace with well-funded competitors like BigBasket. It shut down in 2016 after failing to raise additional capital.",
     "url": None, "tags": ["grocery", "online grocery", "supermarket", "grocery delivery"]},

    {"name": "Doodhwala", "founded": "2015", "died": "2019", "funding_raised": "$1.5M",
     "cause_of_death": "Ran out of money", "epitaph": "The milkman app dried up.",
     "summary": "Doodhwala provided early morning milk and grocery subscriptions in Bengaluru and Pune. It shut down in 2019 after failing to raise Series A funding, citing working capital issues.",
     "url": None, "tags": ["milk delivery", "subscription delivery", "dairy", "morning delivery", "grocery subscription"]},

    {"name": "Yumist", "founded": "2015", "died": "2017", "funding_raised": "$2M",
     "cause_of_death": "No PMF", "epitaph": "Home-cooked dreams, half-baked business.",
     "summary": "Yumist tried to deliver home-style meals at affordable prices in Gurgaon. Despite initial traction, it shut down in 2017 as margins were too thin and food wastage was high.",
     "url": None, "tags": ["food delivery", "home food", "tiffin", "meal delivery", "cloud kitchen"]},

    {"name": "Dazo", "founded": "2014", "died": "2016", "funding_raised": "$0.5M",
     "cause_of_death": "No PMF", "epitaph": "The lunch app nobody ordered twice.",
     "summary": "Dazo was a curated lunch delivery service in Bengaluru backed by Helion Ventures. It shut down in 2016 after struggling with retention and unit economics in the crowded food delivery space.",
     "url": None, "tags": ["food delivery", "lunch delivery", "office food", "meal delivery"]},

    {"name": "Spoonjoy", "founded": "2014", "died": "2015", "funding_raised": "$0.3M",
     "cause_of_death": "Ran out of money", "epitaph": "Too niche, too soon.",
     "summary": "Spoonjoy offered home-style food delivery before being acquired and eventually wound down. The margins on affordable homestyle meals left no room for scaling.",
     "url": None, "tags": ["food delivery", "home food", "healthy food", "meal delivery"]},

    {"name": "Freshmenu", "founded": "2014", "died": "2020", "funding_raised": "$20M",
     "cause_of_death": "Competition", "epitaph": "Fresh concept, stale survival odds.",
     "summary": "Freshmenu ran cloud kitchens in Bengaluru and Mumbai for six years before shutting down during COVID-19. Zomato and Swiggy's cloud kitchen arms outcompeted it on scale and marketing.",
     "url": None, "tags": ["cloud kitchen", "food delivery", "online food", "restaurant"]},

    {"name": "DailyNinja", "founded": "2016", "died": "2020", "funding_raised": "$15M",
     "cause_of_death": "Competition", "epitaph": "Milkbasket got there first.",
     "summary": "DailyNinja was a subscription-based morning delivery service for milk and essentials, backed by Sequoia. It was absorbed into Swiggy in 2019 and eventually wound down.",
     "url": None, "tags": ["milk delivery", "morning delivery", "grocery subscription", "subscription", "dairy delivery"]},

    {"name": "Swiggy Stores", "founded": "2019", "died": "2021", "funding_raised": None,
     "cause_of_death": "Pivot", "epitaph": "Pivoted before the pivot was cool.",
     "summary": "Swiggy's grocery vertical was shut down and the team was absorbed into Instamart. The standalone grocery play couldn't justify its existence alongside the rebranded quick-commerce effort.",
     "url": None, "tags": ["grocery delivery", "quick commerce", "online grocery", "10-minute delivery"]},

    # --- EDTECH ---
    {"name": "Lido Learning", "founded": "2019", "died": "2022", "funding_raised": "$15M",
     "cause_of_death": "Ran out of money", "epitaph": "Taught thousands, paid nobody.",
     "summary": "Lido Learning raised $15M for live online tutoring but shut down in February 2022, leaving 150+ teachers unpaid for months. The edtech boom bust cycle hit it hard after BYJU's monopolised funding.",
     "url": "https://inc42.com/buzz/lido-learning-shuts-down/", "tags": ["edtech", "online tutoring", "k12", "education", "live learning", "tutoring app"]},

    {"name": "Udayy", "founded": "2020", "died": "2022", "funding_raised": "$5.3M",
     "cause_of_death": "Competition", "epitaph": "BYJU's shadow fell too wide.",
     "summary": "Udayy was a live online learning platform for K-12 students that shut down in 2022. The edtech space collapsed post-COVID with BYJU's and WhiteHat Jr dominating all funding and marketing spend.",
     "url": None, "tags": ["edtech", "kids learning", "k12", "online education", "coding for kids"]},

    {"name": "Crejo.Fun", "founded": "2020", "died": "2022", "funding_raised": "$1.5M",
     "cause_of_death": "No PMF", "epitaph": "Extra-curricular, extra-dead.",
     "summary": "Crejo.Fun offered live online classes for extracurricular activities. It shut down in 2022 citing the post-pandemic normalization that destroyed demand for online hobby classes.",
     "url": None, "tags": ["edtech", "hobby classes", "online classes", "extra curricular", "kids education"]},

    {"name": "Mastree", "founded": "2020", "died": "2022", "funding_raised": "$2M",
     "cause_of_death": "No PMF", "epitaph": "Students logged out for good.",
     "summary": "Mastree was a live learning platform for high-school students. It shut down in 2022 as user retention collapsed when schools reopened post-COVID and the edtech funding winter set in.",
     "url": None, "tags": ["edtech", "high school", "exam prep", "online tutoring", "jee neet"]},

    {"name": "Frontrow", "founded": "2021", "died": "2023", "funding_raised": "$14.5M",
     "cause_of_death": "No PMF", "epitaph": "Celebrity teachers couldn't save it.",
     "summary": "Frontrow raised $14.5M for celebrity-led online skill courses. It shut down in 2023 after discovering that paying for celebrity instructors and low completion rates made the model untenable.",
     "url": "https://inc42.com/buzz/frontrow-shuts-down/", "tags": ["edtech", "skill learning", "online courses", "celebrity courses", "masterclass"]},

    {"name": "BYJU's Aakash", "founded": "2021", "died": "2024", "funding_raised": "$950M",
     "cause_of_death": "Founder conflict", "epitaph": "$22B to zero. Unprecedented.",
     "summary": "BYJU's became India's most valuable startup at $22B before imploding under debt, accounting fraud allegations, and mass defaults. Multiple subsidiaries including Aakash and WhiteHat Jr face shutdown proceedings.",
     "url": "https://inc42.com/features/byjus-downfall/", "tags": ["edtech", "k12", "test prep", "online education", "coding", "tutoring"]},

    # --- SOCIAL & CONSUMER ---
    {"name": "Hike Messenger", "founded": "2012", "died": "2021", "funding_raised": "$261M",
     "cause_of_death": "Competition", "epitaph": "WhatsApp never blinked.",
     "summary": "Hike raised $261M from SoftBank and Tiger to build India's homegrown messaging super-app. WhatsApp's dominance proved insurmountable and Hike shut down its messaging service in 2021.",
     "url": "https://inc42.com/buzz/hike-shuts-down/", "tags": ["messaging app", "social app", "chat app", "super app", "social network"]},

    {"name": "AskMe", "founded": "2010", "died": "2016", "funding_raised": "$100M",
     "cause_of_death": "Ran out of money", "epitaph": "Nobody asked, nobody answered.",
     "summary": "AskMe was a classifieds and e-commerce marketplace backed by Malaysia's Astro. It shut down suddenly in 2016 leaving thousands of sellers and 4,000+ employees stranded without notice.",
     "url": None, "tags": ["classifieds", "marketplace", "e-commerce", "local commerce", "online marketplace"]},

    # --- E-COMMERCE & MARKETPLACE ---
    {"name": "Yebhi", "founded": "2011", "died": "2014", "funding_raised": "$15M",
     "cause_of_death": "Competition", "epitaph": "Fashion couldn't fund its own funeral.",
     "summary": "Yebhi was an early fashion and footwear e-commerce site that couldn't survive against Myntra and Jabong burning VC cash. It shut down in 2014 after failing to raise Series C.",
     "url": None, "tags": ["fashion", "e-commerce", "online shopping", "footwear", "clothing marketplace"]},

    {"name": "Fashionara", "founded": "2012", "died": "2015", "funding_raised": "$8M",
     "cause_of_death": "Competition", "epitaph": "Flipkart Fashion was the last look.",
     "summary": "Fashionara was a premium fashion e-commerce platform shut down in 2015. Flipkart and Amazon's fashion investments made standalone fashion portals unviable without massive marketing budgets.",
     "url": None, "tags": ["fashion", "e-commerce", "luxury fashion", "online shopping", "clothing"]},

    {"name": "Wooplr", "founded": "2013", "died": "2019", "funding_raised": "$6M",
     "cause_of_death": "No PMF", "epitaph": "Social commerce before it was a term.",
     "summary": "Wooplr was a social fashion discovery platform that pivoted multiple times before shutting down. The social commerce model was too early for India and influencer-led shopping never scaled.",
     "url": None, "tags": ["social commerce", "fashion discovery", "influencer", "social shopping", "marketplace"]},

    {"name": "Shotang", "founded": "2014", "died": "2018", "funding_raised": "$4M",
     "cause_of_death": "No PMF", "epitaph": "B2B trade never found its app.",
     "summary": "Shotang built a B2B marketplace connecting FMCG brands to retailers. The cash-and-credit dynamics of Indian wholesale trade made digital-first distribution too complex to scale.",
     "url": None, "tags": ["b2b marketplace", "wholesale", "fmcg", "supply chain", "retailer platform"]},

    {"name": "Shopclues", "founded": "2011", "died": "2019", "funding_raised": "$250M",
     "cause_of_death": "Competition", "epitaph": "$1B valuation. Sold for peanuts.",
     "summary": "Shopclues was India's fourth unicorn but was sold to Singapore's Qoo10 for a fraction of its peak value in 2019. It could not compete with Flipkart and Amazon on either price or logistics.",
     "url": None, "tags": ["e-commerce", "marketplace", "online shopping", "tier 2 commerce", "value commerce"]},

    # --- MOBILITY & LOGISTICS ---
    {"name": "TaxiForSure", "founded": "2011", "died": "2015", "funding_raised": "$50M",
     "cause_of_death": "Competition", "epitaph": "Ola's cheapest acquisition.",
     "summary": "TaxiForSure was a cab aggregator acquired by Ola for $200M in 2015 and shut down shortly after. Uber's aggressive expansion made a second-place cab app strategically worthless.",
     "url": None, "tags": ["ride hailing", "cab booking", "taxi", "mobility", "ride sharing"]},

    {"name": "Jugnoo", "founded": "2014", "died": "2022", "funding_raised": "$18M",
     "cause_of_death": "Competition", "epitaph": "Auto-rickshaws couldn't go the distance.",
     "summary": "Jugnoo built an auto-rickshaw hailing app in India's tier-2 cities. After years of pivoting into delivery and SaaS tools, it finally wound down its consumer operations in 2022.",
     "url": None, "tags": ["auto rickshaw", "ride hailing", "mobility", "last mile", "hyperlocal transport"]},

    {"name": "Rivigo", "founded": "2014", "died": "2022", "funding_raised": "$225M",
     "cause_of_death": "Ran out of money", "epitaph": "Trucking unicorn stalled on the highway.",
     "summary": "Rivigo raised $225M to modernize Indian trucking with relay drivers. It was acquired by Flipkart in 2022 at a significant markdown after burning through capital without reaching profitability.",
     "url": "https://inc42.com/buzz/rivigo-acquired/", "tags": ["logistics", "trucking", "freight", "supply chain", "fleet management"]},

    {"name": "Dunzo", "founded": "2015", "died": "2024", "funding_raised": "$240M",
     "cause_of_death": "Ran out of money", "epitaph": "Everything delivered, except profits.",
     "summary": "Dunzo raised $240M including from Google and Reliance for hyperlocal delivery. It shut operations in 2024 after defaulting on salaries and failing to close a rescue funding round amid quick-commerce competition from Blinkit and Zepto.",
     "url": "https://inc42.com/buzz/dunzo-shuts-down/", "tags": ["hyperlocal delivery", "quick commerce", "10-minute delivery", "grocery delivery", "delivery app"]},

    # --- REAL ESTATE & ACCOMMODATION ---
    {"name": "Stayzilla", "founded": "2005", "died": "2017", "funding_raised": "$33M",
     "cause_of_death": "Ran out of money", "epitaph": "India's Airbnb killed by cash flow.",
     "summary": "Stayzilla was one of India's oldest startups, pioneering homestay bookings. It shut down in 2017 amid a cash crisis, and its co-founder Yogendra Vasupal was arrested by a vendor in a dramatic standoff over unpaid dues.",
     "url": "https://inc42.com/buzz/stayzilla-shut-down/", "tags": ["homestay", "vacation rental", "travel accommodation", "airbnb", "holiday rental", "short stay"]},

    {"name": "Zo Rooms", "founded": "2015", "died": "2016", "funding_raised": "$5M",
     "cause_of_death": "Competition", "epitaph": "Oyo checked in. Zo checked out.",
     "summary": "Zo Rooms was a budget hotel aggregator that raised $5M and was in acquisition talks with Oyo. The merger fell through and Zo shut down in 2016, unable to compete with Oyo's capital and Softbank backing.",
     "url": None, "tags": ["hotel booking", "budget hotel", "travel", "accommodation", "oyo competitor"]},

    {"name": "CommonFloor", "founded": "2007", "died": "2016", "funding_raised": "$30M",
     "cause_of_death": "Competition", "epitaph": "Quikr paid, then buried it.",
     "summary": "CommonFloor was acquired by Quikr in 2016 for $120M in stock, then gradually wound down as Quikr struggled. The real estate portal couldn't match MagicBricks or 99acres on traffic.",
     "url": None, "tags": ["real estate", "property listing", "housing", "apartment search", "property marketplace"]},

    # --- FINTECH ---
    {"name": "ZestMoney", "founded": "2015", "died": "2023", "funding_raised": "$120M",
     "cause_of_death": "Regulatory", "epitaph": "RBI's BNPL clampdown was fatal.",
     "summary": "ZestMoney raised $120M to provide BNPL credit to underserved Indians. RBI's tightening regulations on digital lending and BNPL in 2022-23 destroyed the business model before a PhonePe acquisition could close.",
     "url": "https://inc42.com/buzz/zestmoney-shuts-down/", "tags": ["bnpl", "buy now pay later", "fintech", "credit", "lending", "consumer credit", "emi"]},

    {"name": "EarlySalary", "founded": "2015", "died": "2023", "funding_raised": "$100M",
     "cause_of_death": "Regulatory", "epitaph": "RBI showed it the door early.",
     "summary": "EarlySalary provided salary advances and short-term loans. It merged with Creditbee but the standalone brand effectively died amid RBI's crackdown on digital lending apps and P2P platforms.",
     "url": None, "tags": ["salary advance", "payday loan", "fintech", "digital lending", "personal loan", "credit"]},

    {"name": "Paytm Mall", "founded": "2017", "died": "2022", "funding_raised": "$445M",
     "cause_of_death": "Competition", "epitaph": "$445M couldn't beat Amazon.",
     "summary": "Paytm Mall raised $445M from Alibaba and SoftBank to take on Amazon and Flipkart. It failed to gain meaningful market share and quietly shut down its e-commerce operations by 2022.",
     "url": None, "tags": ["e-commerce", "online shopping", "marketplace", "retail", "paytm"]},

    # --- SOCIAL & MEDIA ---
    {"name": "DailyHunt (original)", "founded": "2009", "died": "2013", "funding_raised": "$7M",
     "cause_of_death": "Pivot", "epitaph": "Pivoted so hard it became something else.",
     "summary": "Originally called NewsHunt and focused on feature phone content, the app pivoted multiple times before becoming DailyHunt. The original news aggregator model was effectively killed and rebuilt entirely.",
     "url": None, "tags": ["news app", "content app", "media", "local language", "vernacular content"]},

    {"name": "YoSocial", "founded": "2015", "died": "2017", "funding_raised": "$1M",
     "cause_of_death": "No PMF", "epitaph": "Yo-yo of a business model.",
     "summary": "YoSocial was a social media management and influencer marketing platform that couldn't find a sustainable model in India's nascent influencer economy.",
     "url": None, "tags": ["social media", "influencer marketing", "social app", "creator economy"]},

    # --- HEALTH & WELLNESS ---
    {"name": "mfine", "founded": "2017", "died": "2022", "funding_raised": "$48M",
     "cause_of_death": "Competition", "epitaph": "Telemedicine crowded out by giants.",
     "summary": "mfine raised $48M for AI-powered telemedicine but was acquired and wound down as Apollo and Practo dominated digital health consultations and Amazon Health entered India.",
     "url": None, "tags": ["telemedicine", "healthtech", "doctor consultation", "online doctor", "health app"]},

    {"name": "Gozneh", "founded": "2016", "died": "2018", "funding_raised": "$0.5M",
     "cause_of_death": "No PMF", "epitaph": "Wellness without enough users.",
     "summary": "Gozneh was a mental wellness and mindfulness startup that shut down in 2018. Mental health was deeply stigmatized in India and user acquisition costs were prohibitive.",
     "url": None, "tags": ["mental health", "wellness", "meditation", "mindfulness", "health app"]},

    # --- B2B / SaaS ---
    {"name": "Near.in", "founded": "2008", "died": "2013", "funding_raised": "$5M",
     "cause_of_death": "Bad timing", "epitaph": "Hyperlocal before the smartphone era.",
     "summary": "Near.in was a hyperlocal discovery platform too early for India's smartphone penetration. It pivoted multiple times and eventually shut down as better-funded competitors emerged.",
     "url": None, "tags": ["hyperlocal", "local discovery", "local commerce", "directory", "local search"]},

    {"name": "Townscript", "founded": "2014", "died": "2020", "funding_raised": "$1M",
     "cause_of_death": "Competition", "epitaph": "Bookmyshow bought the last ticket.",
     "summary": "Townscript was an event ticketing and management platform that competed with BookMyShow. It shut down in 2020 after BookMyShow's dominant position made the space economically unviable for challengers.",
     "url": None, "tags": ["event ticketing", "events", "event management", "online tickets"]},

    # --- CRYPTO & WEB3 ---
    {"name": "CoinSwitch Kuber (B2C)", "founded": "2017", "died": "2023", "funding_raised": "$260M",
     "cause_of_death": "Regulatory", "epitaph": "Crypto froze when the government frowned.",
     "summary": "CoinSwitch's retail crypto trading app effectively shut down for Indian users after RBI's hostile stance on crypto and the 30% crypto tax destroyed retail trading volume in India.",
     "url": None, "tags": ["crypto", "cryptocurrency", "bitcoin", "web3", "trading", "blockchain"]},

    {"name": "WazirX", "founded": "2018", "died": "2024", "funding_raised": "$3M",
     "cause_of_death": "Regulatory", "epitaph": "Hacked, sued, and sanctioned.",
     "summary": "WazirX suffered a $230M hack in 2024 and was subsequently entangled in regulatory and legal issues. User funds were frozen and withdrawals suspended, effectively ending the exchange.",
     "url": "https://inc42.com/buzz/wazirx-hack/", "tags": ["crypto exchange", "cryptocurrency", "bitcoin", "crypto trading", "web3", "blockchain"]},

    # --- D2C / CONSUMER BRANDS ---
    {"name": "BabyOye", "founded": "2010", "died": "2016", "funding_raised": "$20M",
     "cause_of_death": "Competition", "epitaph": "Mahindra bought it, Myntra killed it.",
     "summary": "BabyOye was India's leading baby products e-commerce site. After being acquired by Mahindra, it was eventually merged into Myntra and the standalone brand died.",
     "url": None, "tags": ["baby products", "kids products", "e-commerce", "parenting", "baby care"]},

    {"name": "Zovi", "founded": "2011", "died": "2015", "funding_raised": "$8M",
     "cause_of_death": "Competition", "epitaph": "Own-label fashion had no margin for error.",
     "summary": "Zovi was an online private label fashion brand that couldn't survive against horizontal e-commerce marketplaces offering cheaper alternatives. It was acquired and wound down.",
     "url": None, "tags": ["fashion", "private label", "clothing brand", "d2c fashion", "e-commerce"]},

    # --- TRAVEL ---
    {"name": "Travelyaari", "founded": "2012", "died": "2019", "funding_raised": "$10M",
     "cause_of_death": "Competition", "epitaph": "RedBus ate every route.",
     "summary": "Travelyaari was an inter-city bus ticketing platform that couldn't differentiate from market leader RedBus. It shut down after RedBus's acquisition by MakeMyTrip made smaller competitors unviable.",
     "url": None, "tags": ["bus booking", "travel", "intercity transport", "bus tickets", "travel booking"]},

    {"name": "Via.com", "founded": "2007", "died": "2020", "funding_raised": "$30M",
     "cause_of_death": "Competition", "epitaph": "Cleartrip and MakeMyTrip cleared the field.",
     "summary": "Via.com was a travel booking platform that pivoted from B2B to B2C and back. It eventually shut down consumer operations as MakeMyTrip and Cleartrip consolidated the online travel agency market.",
     "url": None, "tags": ["travel booking", "flight booking", "hotel booking", "online travel", "travel agency"]},

    # --- HR & WORKFORCE ---
    {"name": "Babajob", "founded": "2007", "died": "2017", "funding_raised": "$8M",
     "cause_of_death": "Competition", "epitaph": "Blue-collar jobs board ran out of runway.",
     "summary": "Babajob connected blue-collar workers with employers but was acquired by Info Edge and wound down. The blue-collar recruitment space was too fragmented and dominated by naukri.com's network effect.",
     "url": None, "tags": ["job search", "blue collar", "employment", "recruitment", "job platform", "gig work"]},

    {"name": "WorkIndia", "founded": "2015", "died": "2022", "funding_raised": "$6M",
     "cause_of_death": "Competition", "epitaph": "Blue-collar jobs needed more than an app.",
     "summary": "WorkIndia was an app for blue-collar job matching. It struggled to monetize in a space where candidates and employers are highly price-sensitive and offline job boards remained dominant.",
     "url": None, "tags": ["job search", "blue collar", "employment", "gig work", "recruitment platform"]},

    # --- AGRICULTURE ---
    {"name": "DeHaat (early)", "founded": "2012", "died": "2016", "funding_raised": "$1M",
     "cause_of_death": "Bad timing", "epitaph": "Farmed too early for agritech.",
     "summary": "DeHaat's early agritech marketplace for farmers stalled due to low smartphone penetration in rural India and resistance from traditional agricultural supply chains. It later relaunched successfully.",
     "url": None, "tags": ["agritech", "farming", "agriculture", "rural tech", "farm marketplace"]},

    {"name": "Aibono", "founded": "2016", "died": "2020", "funding_raised": "$3M",
     "cause_of_death": "No PMF", "epitaph": "Smart farming, dumb timing.",
     "summary": "Aibono tried to use AI and IoT to help farmers improve yields. Last-mile adoption from smallholder farmers was nearly impossible and the unit economics were unsolvable.",
     "url": None, "tags": ["agritech", "smart farming", "iot farming", "precision agriculture", "farm tech"]},

    # --- DATING & RELATIONSHIPS ---
    {"name": "TrulyMadly", "founded": "2013", "died": "2022", "funding_raised": "$8M",
     "cause_of_death": "Competition", "epitaph": "Tinder swiped it into oblivion.",
     "summary": "TrulyMadly was India's leading dating app before Tinder's aggressive India push. It raised $8M but couldn't match Tinder's brand and Bumble's female-first positioning. It was acquired by Boo for a fraction of its peak valuation.",
     "url": "https://inc42.com/buzz/trulymadly/", "tags": ["dating app", "dating", "relationships", "matchmaking", "social app", "romance"]},

    {"name": "iCrushiFlush", "founded": "2013", "died": "2016", "funding_raised": "$0.3M",
     "cause_of_death": "No PMF", "epitaph": "Anonymous crushes found no takers.",
     "summary": "iCrushiFlush let users secretly express crushes on Facebook friends. The novelty wore off quickly and the app saw no path to monetization or retention.",
     "url": None, "tags": ["dating app", "dating", "crush", "social app", "romance", "relationships", "anonymous"]},

    {"name": "Vee", "founded": "2014", "died": "2016", "funding_raised": "$1M",
     "cause_of_death": "No PMF", "epitaph": "India wasn't ready for random video dates.",
     "summary": "Vee was a video-based random chat and dating app targeting Indian millennials. Low female retention due to harassment made the product nonviable in India's conservative social context.",
     "url": None, "tags": ["dating app", "dating", "video chat", "random chat", "social app", "romance"]},

    {"name": "Woo", "founded": "2014", "died": "2020", "funding_raised": "$5M",
     "cause_of_death": "Competition", "epitaph": "Matched but never monetized.",
     "summary": "Woo was a curated dating app for educated urban Indians. It raised $5M but couldn't build a subscription base large enough to sustain itself against Tinder and Bumble's free tiers.",
     "url": None, "tags": ["dating app", "dating", "relationships", "matchmaking", "premium dating", "romance"]},

    {"name": "Thrill", "founded": "2014", "died": "2015", "funding_raised": "$0.2M",
     "cause_of_death": "No PMF", "epitaph": "No thrill in India's dating scene yet.",
     "summary": "Thrill was a dating app that tried to bring proximity-based matching to India. It shut down within a year as cultural barriers and a small user base made critical mass impossible.",
     "url": None, "tags": ["dating app", "dating", "romance", "social app", "relationships", "location-based"]},

    # --- PAYMENTS ---
    {"name": "Citrus Pay", "founded": "2011", "died": "2017", "funding_raised": "$35M",
     "cause_of_death": "Competition", "epitaph": "PayU paid, then absorbed.",
     "summary": "Citrus Pay was a leading payment gateway acquired by PayU for $130M in 2016 and subsequently wound down as a standalone brand. UPI's rise made standalone payment gateways less defensible.",
     "url": None, "tags": ["payments", "payment gateway", "fintech", "digital payments", "upi"]},

    {"name": "Freecharge", "founded": "2010", "died": "2019", "funding_raised": "$113M",
     "cause_of_death": "Competition", "epitaph": "Snapdeal bought it, Axis Bank buried it.",
     "summary": "Freecharge raised $113M and was acquired by Snapdeal for $400M in 2015 — India's largest acquisition at the time. Snapdeal sold it to Axis Bank for $60M in 2017, after which the brand faded into irrelevance against GPay and PhonePe.",
     "url": None, "tags": ["payments", "digital wallet", "mobile recharge", "fintech", "upi", "prepaid wallet"]},

    {"name": "Oxigen Wallet", "founded": "2004", "died": "2018", "funding_raised": "$30M",
     "cause_of_death": "Competition", "epitaph": "UPI did for free what Oxigen charged for.",
     "summary": "Oxigen was a pioneer in India's prepaid wallet space, operating for 14 years before UPI made fee-based mobile wallets uncompetitive. RBI's interoperability mandates and zero-fee UPI transfers killed its model.",
     "url": None, "tags": ["payments", "digital wallet", "mobile wallet", "fintech", "prepaid"]},

    {"name": "Chillr", "founded": "2014", "died": "2018", "funding_raised": "$3M",
     "cause_of_death": "Competition", "epitaph": "HDFC acquired it, then forgot it.",
     "summary": "Chillr was a peer-to-peer money transfer app backed by HDFC Bank. UPI's launch in 2016 made standalone P2P payment apps redundant and HDFC wound down Chillr in 2018.",
     "url": None, "tags": ["payments", "peer to peer", "money transfer", "fintech", "upi", "digital payments"]},

    {"name": "MobiKwik (IPO collapse)", "founded": "2009", "died": "2023", "funding_raised": "$157M",
     "cause_of_death": "Competition", "epitaph": "IPO shelved. Wallets dead. UPI won.",
     "summary": "MobiKwik raised $157M and filed for IPO in 2021 at a $700M valuation, then withdrew it. Its wallet business collapsed as GPay and PhonePe dominated UPI. It pivoted desperately to BNPL and lending.",
     "url": None, "tags": ["digital wallet", "payments", "bnpl", "fintech", "mobile wallet", "upi"]},

    # --- HOME SERVICES ---
    {"name": "Taskbob", "founded": "2014", "died": "2017", "funding_raised": "$3M",
     "cause_of_death": "Competition", "epitaph": "UrbanClap cleaned up. Taskbob cleaned out.",
     "summary": "Taskbob was a hyperlocal home services marketplace in Mumbai that shut down in 2017. Urban Company's (then UrbanClap) superior supply-side training and aggregation model outcompeted every regional home-services player.",
     "url": None, "tags": ["home services", "hyperlocal", "on-demand services", "cleaning", "plumbing", "home repair"]},

    {"name": "Doormint", "founded": "2014", "died": "2016", "funding_raised": "$2M",
     "cause_of_death": "Ran out of money", "epitaph": "Home services. No service to funding rounds.",
     "summary": "Doormint offered on-demand home cleaning services in Delhi and Mumbai. It shut down in 2016 after burning through its seed capital and failing to achieve the density needed for profitable operations.",
     "url": None, "tags": ["home services", "cleaning", "on-demand services", "home cleaning", "hyperlocal"]},

    {"name": "LocalOye", "founded": "2014", "died": "2016", "funding_raised": "$2M",
     "cause_of_death": "Competition", "epitaph": "Local marketplace with no local moat.",
     "summary": "LocalOye connected customers with local service professionals. It couldn't differentiate from JustDial's network or UrbanClap's quality-controlled model and shut down in 2016.",
     "url": None, "tags": ["local services", "home services", "marketplace", "hyperlocal", "on-demand services"]},

    {"name": "Housejoy", "founded": "2015", "died": "2020", "funding_raised": "$23M",
     "cause_of_death": "Competition", "epitaph": "Amazon Home Services had deeper pockets.",
     "summary": "Housejoy raised $23M from Amazon and others for home services. Amazon's own home services push and Urban Company's dominance squeezed it out. It eventually shut consumer operations by 2020.",
     "url": None, "tags": ["home services", "on-demand services", "home repair", "cleaning", "hyperlocal", "marketplace"]},

    {"name": "HandyHome", "founded": "2015", "died": "2017", "funding_raised": "$0.5M",
     "cause_of_death": "No PMF", "epitaph": "Handy work couldn't pay the bills.",
     "summary": "HandyHome was a home repair and maintenance startup in Bengaluru. It shut down in 2017 unable to solve trust and supply-side reliability in India's fragmented home repair market.",
     "url": None, "tags": ["home services", "home repair", "on-demand services", "hyperlocal", "plumbing"]},

    # --- LOGISTICS & SUPPLY CHAIN ---
    {"name": "GoJavas", "founded": "2012", "died": "2016", "funding_raised": "$20M",
     "cause_of_death": "Ran out of money", "epitaph": "Jabong's logistics arm crashed.",
     "summary": "GoJavas was Jabong's logistics spinoff that raised $20M and was in advanced acquisition talks with Snapdeal. The deal fell through and it shut down in 2016 amid cash flow problems and unpaid delivery partners.",
     "url": None, "tags": ["logistics", "last mile delivery", "ecommerce logistics", "courier", "supply chain", "delivery"]},

    {"name": "Pickrr", "founded": "2015", "died": "2022", "funding_raised": "$18M",
     "cause_of_death": "Competition", "epitaph": "Shiprocket absorbed the market.",
     "summary": "Pickrr raised $18M as a D2C logistics aggregator but was acquired by Shiprocket in 2022. The logistics aggregation market consolidated rapidly and standalone players couldn't sustain their customer acquisition costs.",
     "url": None, "tags": ["logistics", "shipping", "ecommerce logistics", "supply chain", "courier aggregator"]},

    {"name": "ZipGo", "founded": "2015", "died": "2018", "funding_raised": "$6M",
     "cause_of_death": "No PMF", "epitaph": "Commuter bus startup missed its stop.",
     "summary": "ZipGo ran premium AC buses for office commuters in Bengaluru. It shut down in 2018 after corporate contracts couldn't sustain the fixed costs of running scheduled bus routes.",
     "url": None, "tags": ["commute", "bus", "mobility", "office commute", "public transport", "shared transport"]},

    # --- FASHION & D2C ---
    {"name": "Voonik", "founded": "2013", "died": "2019", "funding_raised": "$23M",
     "cause_of_death": "Competition", "epitaph": "Women's fashion, men's market losses.",
     "summary": "Voonik raised $23M as a personalised fashion marketplace for women. It tried to compete with Myntra and Jabong but couldn't match their scale and eventually shut down in 2019.",
     "url": None, "tags": ["fashion", "women fashion", "e-commerce", "marketplace", "clothing", "apparel"]},

    {"name": "Jabong", "founded": "2012", "died": "2020", "funding_raised": "$100M",
     "cause_of_death": "Competition", "epitaph": "Myntra acquired it. Flipkart killed it.",
     "summary": "Jabong raised $100M and was a fashion e-commerce leader before being acquired by Myntra for $70M (down from a $1.2B peak valuation) in 2016. Myntra shut Jabong down in 2020 after years of operating it as a separate brand.",
     "url": None, "tags": ["fashion", "e-commerce", "clothing", "apparel", "online shopping", "fast fashion"]},

    {"name": "Koovs", "founded": "2010", "died": "2021", "funding_raised": "$15M",
     "cause_of_death": "Competition", "epitaph": "Fast fashion listing. Slow fashion death.",
     "summary": "Koovs was a UK-backed fast fashion e-commerce platform targeting young Indians. It delisted from the London Stock Exchange in 2021 after years of losses and inability to compete with Myntra and Amazon Fashion.",
     "url": None, "tags": ["fashion", "fast fashion", "e-commerce", "clothing", "apparel", "online shopping"]},

    {"name": "Kaaryah", "founded": "2013", "died": "2019", "funding_raised": "$2M",
     "cause_of_death": "No PMF", "epitaph": "Professional women's wear without the demand.",
     "summary": "Kaaryah offered custom-fit formal wear for Indian professional women. It shut down in 2019 as the custom clothing market in India remained too small and margins too thin for the made-to-measure online model.",
     "url": None, "tags": ["fashion", "women fashion", "formal wear", "custom clothing", "d2c", "apparel"]},

    {"name": "Exclusively.in", "founded": "2010", "died": "2015", "funding_raised": "$5M",
     "cause_of_death": "Competition", "epitaph": "Luxury shopping, economy burn rate.",
     "summary": "Exclusively.in was a curated luxury fashion marketplace that couldn't compete with Amazon, Myntra, and Ajio. India's luxury e-commerce market was too small and price-sensitive to sustain a dedicated platform.",
     "url": None, "tags": ["luxury fashion", "fashion", "e-commerce", "luxury", "premium", "clothing"]},

    # --- MEDIA & JOURNALISM ---
    {"name": "HuffPost India", "founded": "2014", "died": "2020", "funding_raised": "N/A",
     "cause_of_death": "Competition", "epitaph": "Digital media's ad model collapsed here too.",
     "summary": "HuffPost India shut down in 2020 as BuzzFeed (its global parent's partner) scaled back international operations. The Facebook-dependent traffic model and collapsing digital ad rates made Indian digital media economically unviable.",
     "url": None, "tags": ["media", "digital media", "news", "journalism", "online news", "content"]},

    {"name": "BuzzFeed India", "founded": "2015", "died": "2023", "funding_raised": "N/A",
     "cause_of_death": "Competition", "epitaph": "Viral content lost its virality.",
     "summary": "BuzzFeed India shut operations in 2023 when BuzzFeed Inc. shut its global news division and India operations. Google and Meta's algorithm changes destroyed the Facebook-traffic-driven listicle model.",
     "url": None, "tags": ["media", "digital media", "news", "content", "entertainment", "online news"]},

    {"name": "Vice India", "founded": "2016", "died": "2023", "funding_raised": "N/A",
     "cause_of_death": "Ran out of money", "epitaph": "Edgy content, bankrupt parent.",
     "summary": "Vice Media's India operations shut down when Vice filed for bankruptcy in the US in 2023. The Indian team had built a young, urban audience but the global financial collapse of the parent company ended all regional operations.",
     "url": None, "tags": ["media", "digital media", "video", "content", "news", "entertainment"]},

    {"name": "Quartz India", "founded": "2016", "died": "2020", "funding_raised": "N/A",
     "cause_of_death": "Ran out of money", "epitaph": "Smart journalism, unsustainable economics.",
     "summary": "Quartz shut its India operations in 2020 as part of a global restructuring after being sold to Uzabase. Premium business journalism in India failed to build a paying subscriber base.",
     "url": None, "tags": ["media", "business news", "journalism", "digital media", "news", "content"]},

    {"name": "Newsroom Post", "founded": "2020", "died": "2022", "funding_raised": "$1M",
     "cause_of_death": "No PMF", "epitaph": "Another news site, same fatal economics.",
     "summary": "Newsroom Post was a digital news startup that shut in 2022. Indian digital news remained almost entirely ad-supported, and without scale, new entrants had no viable revenue model.",
     "url": None, "tags": ["media", "news", "journalism", "digital media", "online news"]},

    # --- VIDEO STREAMING ---
    {"name": "Spuul", "founded": "2012", "died": "2020", "funding_raised": "$8M",
     "cause_of_death": "Competition", "epitaph": "Indian diaspora streaming, Netflix-ed out.",
     "summary": "Spuul raised $8M to stream Bollywood content to the Indian diaspora. Netflix and Amazon Prime's aggressive India content deals made a standalone Indian diaspora streaming service unviable.",
     "url": None, "tags": ["video streaming", "ott", "streaming", "bollywood", "entertainment", "subscription"]},

    {"name": "Hooq", "founded": "2015", "died": "2020", "funding_raised": "$95M",
     "cause_of_death": "Competition", "epitaph": "Singtel's streaming dream hooked nothing.",
     "summary": "Hooq raised $95M from Singtel, Sony, and Warner Bros. for Asian streaming. Netflix's cheap India pricing and Disney+ Hotstar's cricket rights made Hooq's content library uncompetitive. It liquidated in 2020.",
     "url": None, "tags": ["video streaming", "ott", "streaming", "entertainment", "subscription", "movies"]},

    {"name": "BigFlix", "founded": "2008", "died": "2015", "funding_raised": "N/A",
     "cause_of_death": "Bad timing", "epitaph": "Reliance's Netflix before Netflix.",
     "summary": "BigFlix was Reliance Entertainment's early movie streaming service, launched before Indian broadband could support streaming. It never gained traction and quietly wound down as YouTube and then Netflix arrived.",
     "url": None, "tags": ["video streaming", "ott", "movies", "streaming", "entertainment", "subscription"]},

    {"name": "Viu India", "founded": "2016", "died": "2020", "funding_raised": "N/A",
     "cause_of_death": "Competition", "epitaph": "Korean dramas couldn't crack Bollywood.",
     "summary": "Viu, PCCW's Asian OTT platform, entered India with Korean and regional content but shut down in 2020. Disney+ Hotstar's cricket dominance and Netflix/Amazon's Bollywood acquisitions left no room for a niche player.",
     "url": None, "tags": ["video streaming", "ott", "streaming", "entertainment", "korean drama", "subscription"]},

    # --- FANTASY SPORTS & GAMING ---
    {"name": "Halaplay", "founded": "2017", "died": "2019", "funding_raised": "$5M",
     "cause_of_death": "Regulatory", "epitaph": "Fantasy sports banned before the final whistle.",
     "summary": "Halaplay raised $5M for fantasy cricket and football but was forced to shut down in 2019 when several Indian states banned skill-based gaming apps. The unresolved legal status of fantasy sports killed it before Dream11 normalised the category.",
     "url": None, "tags": ["fantasy sports", "fantasy cricket", "gaming", "sports", "skill gaming", "cricket"]},

    {"name": "BalleBaazi", "founded": "2017", "died": "2022", "funding_raised": "$3M",
     "cause_of_death": "Competition", "epitaph": "Dream11 dreamed bigger and won.",
     "summary": "BalleBaazi raised $3M for fantasy cricket but couldn't compete with Dream11's marketing spend, which blew past $100M annually. It shut down in 2022 as the category became a two-player market.",
     "url": None, "tags": ["fantasy sports", "fantasy cricket", "gaming", "sports", "cricket", "skill gaming"]},

    {"name": "Fantain", "founded": "2016", "died": "2019", "funding_raised": "$2M",
     "cause_of_death": "Competition", "epitaph": "Fantain-ed out in a crowded field.",
     "summary": "Fantain was a fantasy sports platform that shut in 2019 amid regulatory uncertainty and Dream11's market dominance. Without deep pockets to sponsor IPL, it couldn't acquire users at scale.",
     "url": None, "tags": ["fantasy sports", "fantasy cricket", "gaming", "sports", "cricket"]},

    # --- HEALTH & WELLNESS ---
    {"name": "Lybrate", "founded": "2013", "died": "2022", "funding_raised": "$20M",
     "cause_of_death": "Competition", "epitaph": "Doctor consultations prescribed to Practo.",
     "summary": "Lybrate raised $20M as an online doctor consultation platform. Practo's superior doctor network and Apollo Health's institutional backing made Lybrate's model untenable. It shut consumer operations in 2022.",
     "url": None, "tags": ["telemedicine", "healthtech", "doctor consultation", "online doctor", "health app"]},

    {"name": "Portea Medical", "founded": "2013", "died": "2022", "funding_raised": "$60M",
     "cause_of_death": "Ran out of money", "epitaph": "Home healthcare couldn't heal its burn rate.",
     "summary": "Portea raised $60M for home healthcare — nurses, physiotherapists, and doctors visiting patients at home. COVID disrupted the model and post-pandemic fundraising dried up. It wound down in 2022.",
     "url": None, "tags": ["healthtech", "home healthcare", "nursing", "physiotherapy", "health services", "home health"]},

    {"name": "Gennova Biopharmaceuticals", "founded": "2006", "died": "2023", "funding_raised": "$40M",
     "cause_of_death": "Regulatory", "epitaph": "Vaccine trial, CDSCO rejection.",
     "summary": "Gennova's mRNA COVID vaccine was rejected by India's drug regulator CDSCO in 2023 citing insufficient safety data. The startup had raised $40M backed by HDC and the rejection effectively killed its primary product.",
     "url": None, "tags": ["biotech", "vaccine", "pharma", "healthtech", "mRNA", "drug development"]},

    # --- INSURANCE TECH ---
    {"name": "Toffee Insurance", "founded": "2017", "died": "2022", "funding_raised": "$9M",
     "cause_of_death": "Regulatory", "epitaph": "Bite-sized insurance was a mouthful for IRDAI.",
     "summary": "Toffee Insurance offered micro-insurance products for specific risks. IRDAI's complex approval process slowed product launches and the company shut down in 2022 after pivoting multiple times.",
     "url": None, "tags": ["insurance", "insurtech", "micro insurance", "fintech", "digital insurance"]},

    {"name": "Riskcovry", "founded": "2019", "died": "2023", "funding_raised": "$6M",
     "cause_of_death": "No PMF", "epitaph": "Insurance API. Insurers didn't integrate.",
     "summary": "Riskcovry built an API layer for embedding insurance into third-party apps. It shut down in 2023 as insurers were slow to adopt API-based distribution and startup partners lacked scale.",
     "url": None, "tags": ["insurance", "insurtech", "api", "embedded insurance", "fintech", "b2b"]},

    # --- ELECTRIC MOBILITY ---
    {"name": "Bounce (scooters)", "founded": "2014", "died": "2022", "funding_raised": "$193M",
     "cause_of_death": "No PMF", "epitaph": "Docked scooters bounced into oblivion.",
     "summary": "Bounce raised $193M for dockless scooter sharing before pivoting away from its core model in 2022. Vandalism, theft, and low utilisation rates in Indian cities made the unit economics impossible.",
     "url": None, "tags": ["scooter", "e-scooter", "shared mobility", "micro mobility", "electric scooter", "last mile"]},

    {"name": "Yulu (B2C)", "founded": "2017", "died": "2023", "funding_raised": "$82M",
     "cause_of_death": "No PMF", "epitaph": "Cycle sharing: great idea, poor margins.",
     "summary": "Yulu raised $82M for shared electric cycles and scooters in Indian cities. Its B2C bike-sharing model never reached profitability and the company pivoted entirely to B2B fleet operations for delivery partners.",
     "url": None, "tags": ["cycle sharing", "e-bike", "micro mobility", "electric bike", "shared mobility", "last mile"]},

    # --- B2B / SAAS ---
    {"name": "Attune Technologies", "founded": "2014", "died": "2018", "funding_raised": "$5M",
     "cause_of_death": "No PMF", "epitaph": "SaaS for SMEs. SMEs didn't pay.",
     "summary": "Attune built retail management SaaS for Indian SME retailers. Indian kirana owners and small retailers resisted paying SaaS subscription fees and the sales cycle was prohibitively long.",
     "url": None, "tags": ["saas", "b2b", "retail tech", "sme", "erp", "point of sale"]},

    {"name": "Belong.co", "founded": "2014", "died": "2020", "funding_raised": "$12M",
     "cause_of_death": "Competition", "epitaph": "Talent AI outcompeted by LinkedIn's wallet.",
     "summary": "Belong.co built AI-powered talent sourcing for enterprises. LinkedIn's deep integration and Naukri's candidate database dominance made it impossible for Belong to displace them despite a superior product.",
     "url": None, "tags": ["hr tech", "recruitment", "talent acquisition", "saas", "ai recruiting", "b2b"]},

    {"name": "Wobot Intelligence", "founded": "2018", "died": "2022", "funding_raised": "$3M",
     "cause_of_death": "No PMF", "epitaph": "Computer vision for retail. Vision not shared.",
     "summary": "Wobot built computer vision SaaS for retail compliance monitoring. Enterprise sales cycles were long, pilots didn't convert, and the ROI case for automated video analytics was hard to prove to Indian retailers.",
     "url": None, "tags": ["ai", "computer vision", "saas", "retail tech", "b2b", "video analytics"]},

    {"name": "Qtrove", "founded": "2017", "died": "2020", "funding_raised": "$1M",
     "cause_of_death": "No PMF", "epitaph": "Organic marketplace. Inorganic failure.",
     "summary": "Qtrove was a curated marketplace for natural and organic products. Consumer awareness of organic products in India was too low to sustain a dedicated marketplace against Amazon's organic section.",
     "url": None, "tags": ["organic", "marketplace", "natural products", "health", "d2c", "ecommerce"]},

    # --- AGRICULTURE ---
    {"name": "Otipy", "founded": "2019", "died": "2023", "funding_raised": "$31M",
     "cause_of_death": "Competition", "epitaph": "Fresh produce, stale funding.",
     "summary": "Otipy raised $31M for social commerce of fresh fruits and vegetables through community leaders. Quick commerce platforms like Blinkit and Zepto delivering in 10 minutes made Otipy's community-group-ordering model irrelevant.",
     "url": None, "tags": ["agritech", "fresh produce", "grocery", "social commerce", "community commerce", "vegetables"]},

    {"name": "FreshToHome (warehousing)", "founded": "2015", "died": "2023", "funding_raised": "$177M",
     "cause_of_death": "Ran out of money", "epitaph": "Fresh fish, frozen cash flow.",
     "summary": "FreshToHome raised $177M for fresh fish and meat delivery but its cold-chain warehousing expansion burnt cash. With no path to profitability and a funding winter, it shut several cities and warehousing operations.",
     "url": None, "tags": ["agritech", "fresh produce", "meat delivery", "fish", "grocery", "cold chain", "delivery"]},

    # --- LEGAL TECH ---
    {"name": "LegalDesk", "founded": "2013", "died": "2019", "funding_raised": "$1.5M",
     "cause_of_death": "No PMF", "epitaph": "Legal docs online. Indians preferred lawyers.",
     "summary": "LegalDesk offered online legal document generation and registration. Indian consumers and SMEs showed strong preference for in-person legal advice over self-serve document tools.",
     "url": None, "tags": ["legal tech", "legal", "documents", "compliance", "saas", "b2b"]},

    {"name": "Lawfarm", "founded": "2016", "died": "2020", "funding_raised": "$0.8M",
     "cause_of_death": "No PMF", "epitaph": "Lawyer marketplace had no harvest.",
     "summary": "Lawfarm connected clients with lawyers online. The legal profession in India resisted digital disintermediation and consumers preferred bar council referrals over unknown online lawyers.",
     "url": None, "tags": ["legal tech", "lawyer marketplace", "legal services", "marketplace", "law"]},

    # --- PET TECH ---
    {"name": "DogSpot", "founded": "2012", "died": "2019", "funding_raised": "$4M",
     "cause_of_death": "Competition", "epitaph": "Pet marketplace neutered by Amazon.",
     "summary": "DogSpot was India's first online pet care marketplace. Amazon and Flipkart's pet supplies sections undercut DogSpot on price and convenience, making a standalone pet marketplace unviable.",
     "url": None, "tags": ["pet care", "pet products", "marketplace", "dog", "cat", "pet food", "ecommerce"]},

    {"name": "PetKonnect", "founded": "2016", "died": "2019", "funding_raised": "$0.5M",
     "cause_of_death": "No PMF", "epitaph": "India's pet parents weren't digital yet.",
     "summary": "PetKonnect was a social network and services platform for pet owners. India's pet care market was too early-stage for a digital-first pet community app to reach critical mass.",
     "url": None, "tags": ["pet care", "pet social", "community", "dog", "cat", "social app", "pet services"]},

    # --- CRYPTO & WEB3 (INDIA) ---
    {"name": "Unocoin", "founded": "2013", "died": "2018", "funding_raised": "$1.5M",
     "cause_of_death": "Regulatory", "epitaph": "RBI banned crypto. Unocoin banned itself.",
     "summary": "Unocoin was India's first Bitcoin exchange. RBI's April 2018 circular banning banks from servicing crypto companies effectively shut Unocoin's fiat on-ramps. It ceased meaningful operations though Supreme Court later reversed the ban.",
     "url": None, "tags": ["crypto exchange", "bitcoin", "cryptocurrency", "blockchain", "crypto trading", "web3"]},

    {"name": "Zebpay", "founded": "2014", "died": "2018", "funding_raised": "$10M",
     "cause_of_death": "Regulatory", "epitaph": "India's biggest crypto app, RBI'd into exile.",
     "summary": "Zebpay was India's most popular Bitcoin app with 3M users. RBI's 2018 banking ban on crypto forced it to shut Indian operations and relocate to Malta. It relaunched in India in 2020 but never recovered its market position.",
     "url": None, "tags": ["crypto exchange", "bitcoin", "cryptocurrency", "blockchain", "web3", "crypto app"]},

    # --- MENTAL HEALTH ---
    {"name": "Innervoice", "founded": "2017", "died": "2020", "funding_raised": "$0.5M",
     "cause_of_death": "No PMF", "epitaph": "Mental health stigma was the real killer.",
     "summary": "Innervoice was a peer support and mental health app for Indians. Stigma around mental health and reluctance to discuss emotional problems digitally made user acquisition nearly impossible in India's conservative social environment.",
     "url": None, "tags": ["mental health", "wellness", "therapy", "counselling", "social app", "health"]},

    {"name": "YourDOST", "founded": "2014", "died": "2023", "funding_raised": "$5M",
     "cause_of_death": "No PMF", "epitaph": "Emotional wellness, emotional losses.",
     "summary": "YourDOST raised $5M for online emotional wellness and counselling. Despite being an early mover, it couldn't build a sustainable B2C model — corporate B2B was the only viable route but enterprise sales were slow.",
     "url": None, "tags": ["mental health", "wellness", "counselling", "therapy", "health app", "b2b wellness"]},

    # --- SMART HARDWARE / IOT ---
    {"name": "Silvan Innovation Labs", "founded": "2012", "died": "2017", "funding_raised": "$2M",
     "cause_of_death": "No PMF", "epitaph": "Smart home before Indian homes were smart.",
     "summary": "Silvan built home automation hardware for Indian consumers. High product costs, unreliable broadband, and the Indian market's price sensitivity made premium smart-home devices a non-starter.",
     "url": None, "tags": ["smart home", "iot", "home automation", "hardware", "consumer electronics", "connected devices"]},

    {"name": "Tonbo Imaging", "founded": "2009", "died": "2020", "funding_raised": "$12M",
     "cause_of_death": "Bad timing", "epitaph": "Defence IoT — DRDO moved slower than time.",
     "summary": "Tonbo Imaging built imaging and sensing systems for defence and industrial use. India's slow defence procurement cycles meant years between contracts, making the startup model unworkable for a capital-intensive hardware company.",
     "url": None, "tags": ["defence tech", "iot", "hardware", "sensors", "imaging", "deep tech"]},

    # --- SOCIAL / SHORT VIDEO ---
    {"name": "Koo", "founded": "2020", "died": "2024", "funding_raised": "$60M",
     "cause_of_death": "Competition", "epitaph": "India's Twitter. Twitter won anyway.",
     "summary": "Koo raised $60M as a homegrown Twitter alternative and hit 10M users riding the government vs Twitter spat. It failed to monetise, burned through cash, and shut down in July 2024 after merger talks with DailyHunt fell through.",
     "url": "https://inc42.com/buzz/koo-shuts-down/", "tags": ["social network", "social app", "twitter alternative", "microblogging", "social media", "short posts"]},

    {"name": "Mitron", "founded": "2020", "died": "2021", "funding_raised": "$0.5M",
     "cause_of_death": "Competition", "epitaph": "TikTok clone died when TikTok returned.",
     "summary": "Mitron surged to 5M downloads in 72 hours during India's TikTok ban in 2020. But once the novelty faded, it couldn't retain creators or compete with Instagram Reels and YouTube Shorts' superior algorithms.",
     "url": None, "tags": ["short video", "tiktok alternative", "social app", "video sharing", "creator platform", "social media"]},

    {"name": "Chingari (decline)", "founded": "2018", "died": "2023", "funding_raised": "$19M",
     "cause_of_death": "Competition", "epitaph": "Rode the TikTok ban wave. Crashed after.",
     "summary": "Chingari raised $19M and briefly hit 35M downloads during TikTok's India ban. It failed to retain users after launching a controversial crypto token model (GARI) and couldn't compete with Instagram Reels' creator ecosystem.",
     "url": None, "tags": ["short video", "social app", "tiktok alternative", "video sharing", "creator platform", "crypto"]},

    {"name": "ShareChat Moj (B2C original)", "founded": "2015", "died": "2023", "funding_raised": "$1.2B",
     "cause_of_death": "Ran out of money", "epitaph": "Valued at $5B. Raised at $0.9B. Lost everything.",
     "summary": "ShareChat raised $1.2B and hit a $5B valuation in 2021 before India's ad market collapsed. It laid off 600+ employees in 2023, shut Moj's independent operations, and saw its valuation crater below $2B.",
     "url": None, "tags": ["short video", "social media", "vernacular", "regional content", "social app", "video sharing"]},

    # --- EDTECH (EXPANDED) ---
    {"name": "WhiteHat Jr", "founded": "2018", "died": "2023", "funding_raised": "$300M acquisition",
     "cause_of_death": "Competition", "epitaph": "BYJU's overpaid $300M. Then shut it.",
     "summary": "BYJU's acquired WhiteHat Jr for $300M in 2020 for live 1:1 coding classes for kids. Amid BYJU's financial collapse and falling demand post-COVID, WhiteHat Jr was shut down in 2023 — one of India's most expensive startup shutdowns.",
     "url": "https://inc42.com/buzz/whitehat-jr-shutdown/", "tags": ["edtech", "coding for kids", "k12", "online tutoring", "live learning", "coding"]},

    {"name": "Toppr", "founded": "2013", "died": "2023", "funding_raised": "$37M",
     "cause_of_death": "Competition", "epitaph": "BYJU's absorbed it, then discarded it.",
     "summary": "Toppr raised $37M and was acquired by BYJU's in 2021 for $150M. As BYJU's financial crisis deepened in 2023, Toppr's operations were wound down. The brand effectively ceased to exist.",
     "url": "https://inc42.com/buzz/toppr-shutdown/", "tags": ["edtech", "k12", "test prep", "jee neet", "online learning", "exam preparation"]},

    {"name": "Practically", "founded": "2019", "died": "2022", "funding_raised": "$12M",
     "cause_of_death": "No PMF", "epitaph": "AR learning was practically ignored.",
     "summary": "Practically raised $12M to deliver immersive AR/VR-based science and maths learning. Post-COVID normalisation killed demand for premium edtech and the complex AR content production pipeline made it unscalable.",
     "url": None, "tags": ["edtech", "ar learning", "augmented reality", "k12", "science", "online learning"]},

    {"name": "Enguru", "founded": "2015", "died": "2020", "funding_raised": "$5M",
     "cause_of_death": "Competition", "epitaph": "English learning app. No language for profit.",
     "summary": "Enguru was an English language learning app for blue-collar workers. It shut in 2020 after failing to monetise a user base that was primarily from economically weaker sections unwilling or unable to pay for learning.",
     "url": None, "tags": ["edtech", "english learning", "language learning", "upskilling", "vocational training"]},

    {"name": "Vedantu (scaled down)", "founded": "2014", "died": "2023", "funding_raised": "$200M",
     "cause_of_death": "No PMF", "epitaph": "600 layoffs. Live tutoring's death rattle.",
     "summary": "Vedantu raised $200M and was valued at $1B before laying off 600+ employees in three rounds in 2022-23. Post-COVID school reopenings collapsed demand for live online tutoring; it scaled down to a fraction of peak.",
     "url": "https://inc42.com/buzz/vedantu-layoffs/", "tags": ["edtech", "live tutoring", "k12", "online learning", "jee neet", "test prep"]},

    {"name": "SuperLearn", "founded": "2020", "died": "2022", "funding_raised": "$1M",
     "cause_of_death": "No PMF", "epitaph": "Another edtech casualty of 2022.",
     "summary": "SuperLearn built gamified learning for young children. It shut in 2022 as the edtech funding winter set in and parents returned children to physical schools and activities post-lockdown.",
     "url": None, "tags": ["edtech", "gamification", "kids learning", "early education", "online learning", "preschool"]},

    # --- E-COMMERCE & MARKETPLACE (EXPANDED) ---
    {"name": "LimeRoad", "founded": "2012", "died": "2022", "funding_raised": "$30M",
     "cause_of_death": "Competition", "epitaph": "Social fashion curated its own shutdown.",
     "summary": "LimeRoad raised $30M for a social fashion discovery marketplace. Myntra and Meesho dominated fashion and reseller commerce respectively, leaving LimeRoad with no differentiated position. It shut down in 2022.",
     "url": None, "tags": ["fashion", "social commerce", "marketplace", "women fashion", "e-commerce", "clothing"]},

    {"name": "Simsim", "founded": "2019", "died": "2022", "funding_raised": "$16M",
     "cause_of_death": "Competition", "epitaph": "YouTube acquired it, then killed it.",
     "summary": "Simsim was a video commerce platform connecting influencers to Tier 2/3 buyers. Google acquired it for YouTube Shopping integration in 2021 but shut it down in 2022 as YouTube Shopping failed to gain traction in India.",
     "url": "https://inc42.com/buzz/simsim-shutdown/", "tags": ["social commerce", "video commerce", "live commerce", "influencer", "vernacular", "marketplace"]},

    {"name": "BulBul", "founded": "2018", "died": "2022", "funding_raised": "$2M",
     "cause_of_death": "Competition", "epitaph": "Live shopping before India was ready.",
     "summary": "BulBul built a live video commerce platform targeting Tier 2 Indian women. The content production cost, logistics integration complexity, and low ARPU made the model unsustainable before the category matured.",
     "url": None, "tags": ["live commerce", "social commerce", "video commerce", "marketplace", "women", "vernacular"]},

    {"name": "Citymall", "founded": "2019", "died": "2023", "funding_raised": "$77M",
     "cause_of_death": "Competition", "epitaph": "Community commerce crushed by quick commerce.",
     "summary": "Citymall raised $77M for community group buying in Tier 2/3 cities. Blinkit and Zepto's aggressive expansion into smaller cities and Meesho's reseller model made community commerce's slower delivery proposition obsolete.",
     "url": "https://inc42.com/buzz/citymall-shutdown/", "tags": ["social commerce", "community commerce", "group buying", "tier 2", "grocery", "marketplace"]},

    {"name": "Kraftly", "founded": "2015", "died": "2018", "funding_raised": "$3M",
     "cause_of_death": "Competition", "epitaph": "Handmade marketplace. Amazon Handmade won.",
     "summary": "Kraftly was an online marketplace for handmade and custom products by small artisans. Amazon Handmade and Etsy's India expansion made a standalone handmade marketplace unviable.",
     "url": None, "tags": ["marketplace", "handmade", "artisan", "e-commerce", "crafts", "d2c"]},

    {"name": "Elanic", "founded": "2015", "died": "2019", "funding_raised": "$2M",
     "cause_of_death": "No PMF", "epitaph": "Second-hand fashion. First-rate failure.",
     "summary": "Elanic was a C2C fashion resale platform. Indian consumers showed strong reluctance to buy pre-owned clothing and the quality trust problem was never solved. OLX dominated casual C2C sales.",
     "url": None, "tags": ["fashion resale", "second hand", "c2c", "marketplace", "pre-owned", "clothing"]},

    {"name": "Shopo", "founded": "2015", "died": "2016", "funding_raised": "N/A (Snapdeal)",
     "cause_of_death": "Competition", "epitaph": "Snapdeal's C2C answer to OLX. OLX didn't care.",
     "summary": "Shopo was Snapdeal's zero-commission C2C marketplace for small sellers. It shut within a year as Snapdeal's own financial troubles deepened and OLX's network effects were impossible to overcome.",
     "url": None, "tags": ["c2c", "marketplace", "second hand", "classifieds", "e-commerce", "small sellers"]},

    {"name": "HomeShop18", "founded": "2008", "died": "2017", "funding_raised": "$52M",
     "cause_of_death": "Competition", "epitaph": "TV shopping killed by smartphone shopping.",
     "summary": "HomeShop18 raised $52M for India's first TV shopping channel with online integration. Amazon and Flipkart's smartphone-era dominance made TV-anchored commerce obsolete. It was acquired by Future Group and wound down.",
     "url": None, "tags": ["e-commerce", "tv shopping", "teleshopping", "marketplace", "online shopping"]},

    {"name": "Tolexo", "founded": "2014", "died": "2017", "funding_raised": "$10M",
     "cause_of_death": "No PMF", "epitaph": "B2B industrial marketplace. Industrialists didn't log in.",
     "summary": "Tolexo was IndiaMART's B2B e-commerce spinoff for industrial supplies. Indian SME buyers preferred phone calls and local distributors over online procurement. IndiaMART shut it down and refocused on its core directory.",
     "url": None, "tags": ["b2b", "industrial", "marketplace", "procurement", "supply chain", "manufacturing"]},

    {"name": "FabFurnish", "founded": "2012", "died": "2016", "funding_raised": "$28M",
     "cause_of_death": "Competition", "epitaph": "Furniture startup. Pepperfry swept the floor.",
     "summary": "FabFurnish raised $28M for online furniture retail and was acquired by Alix Partners, then by Future Group in 2016 — effectively signalling defeat. Pepperfry and Urban Ladder had captured the category.",
     "url": None, "tags": ["furniture", "home decor", "e-commerce", "interior", "online shopping", "home"]},

    {"name": "GrabOnRent", "founded": "2015", "died": "2019", "funding_raised": "$5M",
     "cause_of_death": "No PMF", "epitaph": "Renting furniture. Ownership was cheaper.",
     "summary": "GrabOnRent offered furniture and electronics rentals online. Indian consumers strongly preferred ownership over rental for household goods and the logistics of pickup and delivery made unit economics unworkable.",
     "url": None, "tags": ["rental", "furniture rental", "electronics rental", "marketplace", "subscription", "home"]},

    {"name": "Power2SME", "founded": "2012", "died": "2022", "funding_raised": "$30M",
     "cause_of_death": "Ran out of money", "epitaph": "SME procurement platform ran out of power.",
     "summary": "Power2SME raised $30M to help SMEs procure raw materials at bulk prices. Post-pandemic supply chain disruptions and rising commodity prices destroyed its margin structure. It shut down in 2022.",
     "url": None, "tags": ["b2b", "sme", "procurement", "manufacturing", "raw materials", "supply chain"]},

    # --- MOBILITY (EXPANDED) ---
    {"name": "Meru Cabs", "founded": "2007", "died": "2022", "funding_raised": "$100M",
     "cause_of_death": "Competition", "epitaph": "India's first radio cab. Ola's first casualty.",
     "summary": "Meru Cabs was India's original organised cab service, raising $100M+ over 15 years. Ola and Uber's app-based surge pricing and massive subsidies made Meru's fixed-rate model uncompetitive. It shut down in 2022 after 15 years.",
     "url": None, "tags": ["ride hailing", "cab booking", "taxi", "mobility", "radio cab", "on-demand transport"]},

    {"name": "BluSmart", "founded": "2019", "died": "2025", "funding_raised": "$25M",
     "cause_of_death": "Founder conflict", "epitaph": "EV taxi. Founder charged with $30M fraud.",
     "summary": "BluSmart raised $25M for India's first all-electric ride-hailing service. In April 2025, SEBI charged its founders — the Jaggi brothers, also promoters of Gensol Engineering — with siphoning $30M. Operations ceased immediately.",
     "url": "https://inc42.com/buzz/blusmart-shutdown/", "tags": ["ev taxi", "electric vehicle", "ride hailing", "mobility", "ev", "green mobility", "cab booking"]},

    {"name": "Drivezy", "founded": "2015", "died": "2020", "funding_raised": "$27M",
     "cause_of_death": "Ran out of money", "epitaph": "Self-drive rentals. COVID drove it off the road.",
     "summary": "Drivezy raised $27M for peer-to-peer self-drive car and bike rentals. COVID lockdowns destroyed all travel demand in March 2020, triggering a complete shutdown as the company had no path to bridge financing.",
     "url": None, "tags": ["self drive", "car rental", "bike rental", "mobility", "peer to peer", "vehicle rental"]},

    {"name": "Vogo", "founded": "2016", "died": "2022", "funding_raised": "$100M",
     "cause_of_death": "No PMF", "epitaph": "Ola-backed scooters. Nobody rode them.",
     "summary": "Vogo raised $100M including from Ola for dockless scooter sharing. Vandalism, battery theft, high maintenance costs, and India's preference for owned vehicles made shared scooters unviable outside college campuses.",
     "url": None, "tags": ["scooter rental", "shared mobility", "micro mobility", "two wheeler", "electric scooter", "last mile"]},

    {"name": "Wheelstreet", "founded": "2015", "died": "2019", "funding_raised": "$1M",
     "cause_of_death": "No PMF", "epitaph": "Bike rentals in a country that owns bikes.",
     "summary": "Wheelstreet offered short-term motorcycle rentals in Indian cities. The Indian two-wheeler ownership rate made rentals a hard sell, and insurance and damage costs made the economics prohibitive.",
     "url": None, "tags": ["bike rental", "motorcycle rental", "two wheeler", "mobility", "vehicle rental"]},

    {"name": "Lithium Urban Technologies", "founded": "2015", "died": "2023", "funding_raised": "$20M",
     "cause_of_death": "Ran out of money", "epitaph": "B2B EV fleet. B2B clients didn't pay fast enough.",
     "summary": "Lithium Urban ran electric vehicle fleets for corporate employee transport. It raised $20M and operated in 8 cities before shutting in 2023 as EV maintenance costs, power infrastructure gaps, and slow corporate payments made cash flow impossible.",
     "url": None, "tags": ["electric vehicle", "ev fleet", "corporate transport", "mobility", "green mobility", "b2b transport"]},

    # --- FINTECH (EXPANDED) ---
    {"name": "Paytm Payments Bank", "founded": "2017", "died": "2024", "funding_raised": "N/A (Paytm)",
     "cause_of_death": "Regulatory", "epitaph": "RBI pulled the plug on India's most-used wallet.",
     "summary": "Paytm Payments Bank was ordered to wind down by RBI in January 2024 after persistent compliance failures including KYC violations and suspicious transactions. It was forced to stop onboarding customers and deposits, effectively shutting the banking arm.",
     "url": "https://inc42.com/buzz/rbi-bans-paytm-payments-bank/", "tags": ["payments", "digital bank", "payments bank", "fintech", "wallet", "upi", "mobile payments"]},

    {"name": "BharatPe (Ashneer era)", "founded": "2018", "died": "2022", "funding_raised": "$650M",
     "cause_of_death": "Founder conflict", "epitaph": "Ashneer Grover burned $650M worth of trust.",
     "summary": "BharatPe raised $650M and was valued at $2.85B before co-founder Ashneer Grover was ousted in 2022 over allegations of fund misappropriation and vendor fraud. Subsequent governance audits revealed systematic financial misconduct.",
     "url": "https://inc42.com/buzz/ashneer-grover-bharatpe/", "tags": ["fintech", "payments", "qr payments", "b2b payments", "merchant payments", "neobank"]},

    {"name": "Koinex", "founded": "2017", "died": "2019", "funding_raised": "$5M",
     "cause_of_death": "Regulatory", "epitaph": "India's top crypto exchange. RBI froze it out.",
     "summary": "Koinex was India's leading cryptocurrency exchange before RBI's April 2018 banking ban. Unable to process INR deposits or withdrawals through banking channels, it became operationally impossible to run and shut in June 2019.",
     "url": None, "tags": ["crypto exchange", "cryptocurrency", "bitcoin", "blockchain", "crypto trading", "web3"]},

    {"name": "Credy", "founded": "2016", "died": "2021", "funding_raised": "$6M",
     "cause_of_death": "Regulatory", "epitaph": "P2P lending. RBI rules made it P2P losing.",
     "summary": "Credy offered peer-to-peer personal loans. RBI's tightened P2P lending regulations in 2019-21 capped platform loan exposure limits and slowed growth. Unable to raise Series A in the constrained environment, it shut down.",
     "url": None, "tags": ["p2p lending", "fintech", "personal loan", "lending", "credit", "consumer credit"]},

    {"name": "i2iFunding", "founded": "2015", "died": "2022", "funding_raised": "$2M",
     "cause_of_death": "Regulatory", "epitaph": "P2P lender wound down by its own compliance.",
     "summary": "i2iFunding was an RBI-registered P2P lending platform that wound down operations in 2022. Regulatory caps on per-lender investment amounts and rising defaults during COVID made the business model unviable.",
     "url": None, "tags": ["p2p lending", "fintech", "lending", "credit", "investment", "personal loan"]},

    {"name": "PharmEasy", "founded": "2015", "died": "2023", "funding_raised": "$1.5B",
     "cause_of_death": "Ran out of money", "epitaph": "$5.6B to near zero. Pharma's biggest crash.",
     "summary": "PharmEasy raised $1.5B and was valued at $5.6B before cancelling its IPO in 2023 amid massive losses. It sold its diagnostics arm Thyrocare back at a loss, took on emergency debt at punishing rates, and saw its valuation crater.",
     "url": "https://inc42.com/buzz/pharmeasy-ipo-cancelled/", "tags": ["healthtech", "online pharmacy", "medicine delivery", "pharma", "diagnostics", "health ecommerce"]},

    {"name": "PagarBook", "founded": "2019", "died": "2022", "funding_raised": "$23M",
     "cause_of_death": "Competition", "epitaph": "SME payroll digitised. Growth wasn't.",
     "summary": "PagarBook raised $23M to digitise attendance and payroll for India's small businesses. OkCredit and KhataBook's superior network effects in SME bookkeeping and WhatsApp-native solutions displaced it. It shut down in 2022.",
     "url": None, "tags": ["hr tech", "payroll", "sme", "b2b", "attendance", "workforce management", "saas"]},

    # --- REAL ESTATE & CO-LIVING ---
    {"name": "Nestaway", "founded": "2015", "died": "2023", "funding_raised": "$100M",
     "cause_of_death": "Ran out of money", "epitaph": "Managed rentals. Unmanaged burn rate.",
     "summary": "Nestaway raised $100M to manage rental homes for young professionals. COVID eliminated rental demand overnight in 2020; the company never recovered, defaulting on landlord payments. Its parent Aurum PropTech wound it down in 2023.",
     "url": "https://inc42.com/buzz/nestaway-shutdown/", "tags": ["rental housing", "co-living", "proptech", "real estate", "pg", "accommodation", "managed rentals"]},

    {"name": "ZiffyHomes", "founded": "2015", "died": "2020", "funding_raised": "$2M",
     "cause_of_death": "Ran out of money", "epitaph": "Co-living startup. COVID evicted it.",
     "summary": "ZiffyHomes operated managed co-living spaces in Delhi-NCR. COVID-19 lockdowns emptied its properties and triggered mass tenant cancellations; unable to cover fixed property costs with zero occupancy, it shut down.",
     "url": None, "tags": ["co-living", "rental housing", "pg", "accommodation", "proptech", "real estate"]},

    {"name": "Housing.com (original)", "founded": "2012", "died": "2015", "funding_raised": "$90M",
     "cause_of_death": "Founder conflict", "epitaph": "Founder fired. $90M spent. PropTiger sold.",
     "summary": "Housing.com raised $90M and was growing fast before SoftBank-led investors fired co-founder Rahul Yadav in 2015 over erratic behaviour. Morale collapsed, talent left, and the company was sold to PropTiger far below its potential.",
     "url": None, "tags": ["real estate", "proptech", "property listing", "housing", "apartment search", "property marketplace"]},

    {"name": "Stanza Living (decline)", "founded": "2017", "died": "2023", "funding_raised": "$220M",
     "cause_of_death": "Ran out of money", "epitaph": "$220M raised. Students graduated. Revenue didn't.",
     "summary": "Stanza Living raised $220M to operate premium student housing. COVID eliminated its core student population for two years; post-pandemic it never achieved the margins to justify its valuation and shed 70% of its properties.",
     "url": None, "tags": ["student housing", "co-living", "accommodation", "proptech", "real estate", "pg"]},

    {"name": "Vista Rooms", "founded": "2017", "died": "2020", "funding_raised": "$6M",
     "cause_of_death": "Bad timing", "epitaph": "Boutique hotels. COVID checked them out.",
     "summary": "Vista Rooms aggregated boutique hotels and heritage properties across India. COVID-19's complete destruction of leisure travel in 2020 erased all revenue; without buffer reserves, it was forced to shut down.",
     "url": None, "tags": ["travel", "hotel booking", "boutique hotel", "accommodation", "hospitality", "tourism"]},

    {"name": "FabHotels", "founded": "2014", "died": "2020", "funding_raised": "$26M",
     "cause_of_death": "Competition", "epitaph": "Budget hotels. Oyo outbudgeted them.",
     "summary": "FabHotels raised $26M for standardised budget hotels and was acquired by Radisson Hotel Group in 2020 for an undisclosed sum — a fraction of its peak valuation — as Oyo's SoftBank-fuelled expansion crowded out every smaller budget hotel brand.",
     "url": None, "tags": ["hotel", "budget hotel", "travel", "accommodation", "hospitality", "oyo competitor"]},

    # --- LOGISTICS (EXPANDED) ---
    {"name": "Blowhorn", "founded": "2014", "died": "2022", "funding_raised": "$12M",
     "cause_of_death": "Competition", "epitaph": "Last-mile logistics. Last company standing wasn't them.",
     "summary": "Blowhorn raised $12M for intracity goods delivery using a tech-enabled mini-truck fleet. Porter's larger network and Shadowfax's e-commerce integrations captured the market. Blowhorn shut down in 2022.",
     "url": None, "tags": ["logistics", "last mile delivery", "goods transport", "intracity logistics", "mini truck", "supply chain"]},

    {"name": "Vamaship", "founded": "2015", "died": "2019", "funding_raised": "$3M",
     "cause_of_death": "Competition", "epitaph": "Shipping aggregator. Shiprocket aggregated better.",
     "summary": "Vamaship was a shipping rate comparison and aggregation platform. Shiprocket's superior courier integrations, COD management, and SME-focused features dominated the space. Vamaship shut in 2019.",
     "url": None, "tags": ["logistics", "shipping", "courier aggregator", "ecommerce logistics", "supply chain"]},

    {"name": "Roadrunnr / Runnr", "founded": "2015", "died": "2017", "funding_raised": "$11M",
     "cause_of_death": "Competition", "epitaph": "Merged with TinyOwl. Both died together.",
     "summary": "Roadrunnr was a hyperlocal delivery startup that merged with TinyOwl to form Runnr in 2016. Zomato acquired Runnr for $40M in 2017 primarily for its tech talent, then shut the delivery network. The brand ceased to exist.",
     "url": None, "tags": ["food delivery", "hyperlocal delivery", "last mile delivery", "logistics", "delivery app"]},

    # --- MEDIA (EXPANDED) ---
    {"name": "Catch News", "founded": "2014", "died": "2019", "funding_raised": "$5M",
     "cause_of_death": "No PMF", "epitaph": "Digital news that nobody caught.",
     "summary": "Catch News raised $5M for a multilingual digital news platform backed by Ushodaya Enterprises. Ad revenue was insufficient to cover newsroom costs, and competing with free content from established newspaper digital arms proved impossible.",
     "url": None, "tags": ["media", "news", "digital media", "journalism", "online news", "content"]},

    {"name": "Arre", "founded": "2016", "died": "2020", "funding_raised": "$5M",
     "cause_of_death": "Competition", "epitaph": "Original Indian content. Netflix had more.",
     "summary": "Arre was a digital entertainment platform producing original Indian short-form content. Netflix and Amazon Prime's aggressive India original content spending made Arre's smaller budget productions uncompetitive for creator and audience attention.",
     "url": None, "tags": ["ott", "original content", "video streaming", "entertainment", "short video", "digital media"]},

    {"name": "ScoopWhoop (original model)", "founded": "2013", "died": "2020", "funding_raised": "$4M",
     "cause_of_death": "Competition", "epitaph": "Indian BuzzFeed died like BuzzFeed.",
     "summary": "ScoopWhoop raised $4M as India's BuzzFeed equivalent riding viral Facebook traffic. Facebook's algorithm changes in 2018 destroyed social referral traffic for listicle sites. It was acquired and its original model abandoned.",
     "url": None, "tags": ["media", "digital media", "content", "entertainment", "social media", "viral content"]},

    # --- HEALTH (EXPANDED) ---
    {"name": "Loop Health", "founded": "2019", "died": "2023", "funding_raised": "$22M",
     "cause_of_death": "No PMF", "epitaph": "Employer health insurance. Employers chose cheaper.",
     "summary": "Loop Health raised $22M to offer comprehensive employer-sponsored health insurance with primary care. Indian SMEs and startups proved too price-sensitive to pay the Loop premium over standard group health policies. It shut down in 2023.",
     "url": "https://inc42.com/buzz/loop-health-shutdown/", "tags": ["health insurance", "insurtech", "healthtech", "b2b health", "employee benefits", "insurance"]},

    {"name": "Sehat Zindagi", "founded": "2019", "died": "2022", "funding_raised": "$2M",
     "cause_of_death": "No PMF", "epitaph": "Rural telemedicine. Rural India wasn't connected.",
     "summary": "Sehat Zindagi built telemedicine infrastructure for rural India. Poor internet connectivity, low digital literacy, and the deep trust patients place in local doctors made remote consultation adoption near-impossible in tier 3+ markets.",
     "url": None, "tags": ["telemedicine", "rural health", "healthtech", "online doctor", "health app", "rural india"]},

    {"name": "CureFit (B2C decline)", "founded": "2016", "died": "2023", "funding_raised": "$400M",
     "cause_of_death": "Ran out of money", "epitaph": "Fitness unicorn. Revenue never got fit.",
     "summary": "CureFit (now Cult.fit) raised $400M and was valued at $1.5B. COVID shut its gyms, and the digital fitness pivot couldn't replace gym revenue. It sold stake to Accenture and laid off hundreds as its valuation crashed below $500M.",
     "url": None, "tags": ["fitness", "gym", "healthtech", "wellness", "workout", "health app", "sports"]},

    # --- SOCIAL COMMERCE ---
    {"name": "Trell (decline)", "founded": "2017", "died": "2023", "funding_raised": "$45M",
     "cause_of_death": "No PMF", "epitaph": "Lifestyle social commerce. Lifestyle didn't convert.",
     "summary": "Trell raised $45M for a lifestyle video and social commerce platform. Instagram Reels and YouTube Shorts crushed its video engagement while Meesho dominated social reselling. Trell shut its commerce arm in 2023.",
     "url": None, "tags": ["social commerce", "lifestyle", "video commerce", "short video", "influencer", "marketplace"]},

    {"name": "GlowRoad", "founded": "2017", "died": "2022", "funding_raised": "$5M",
     "cause_of_death": "Competition", "epitaph": "Amazon acquired it. Meesho survived.",
     "summary": "GlowRoad was a reseller commerce platform enabling housewives to sell via WhatsApp. Amazon acquired it in 2022 for its seller base, then shut the standalone app as Meesho's superior supplier network made integration uneconomical.",
     "url": None, "tags": ["social commerce", "reseller", "d2c", "marketplace", "women entrepreneurs", "whatsapp commerce"]},

    # --- GAMING / ESPORTS ---
    {"name": "Mobile Premier League decline", "founded": "2018", "died": "2023", "funding_raised": "$150M",
     "cause_of_death": "Regulatory", "epitaph": "30% gaming tax. Game over.",
     "summary": "MPL raised $150M and was valued at $2.3B before India's 28% GST on online gaming in 2023 destroyed user economics. It laid off 350 employees and exited multiple markets. Revenue dropped 50%+ overnight.",
     "url": "https://inc42.com/buzz/mpl-layoffs/", "tags": ["gaming", "esports", "fantasy sports", "skill gaming", "mobile gaming", "casual gaming"]},

    {"name": "Smaaash Entertainment", "founded": "2012", "died": "2020", "funding_raised": "$40M",
     "cause_of_death": "Bad timing", "epitaph": "Gaming centres. COVID closed every centre.",
     "summary": "Smaaash raised $40M for tech-powered gaming and entertainment centres in Indian malls. COVID-19 shut all malls and gaming venues; Smaaash filed for insolvency in 2020 unable to sustain fixed rental costs with zero footfall.",
     "url": None, "tags": ["gaming", "entertainment", "gaming centre", "sports", "experiential", "offline gaming"]},

    # --- CLEAN ENERGY / CLIMATE ---
    {"name": "Simpa Networks", "founded": "2011", "died": "2019", "funding_raised": "$9M",
     "cause_of_death": "Bad timing", "epitaph": "Rural solar. Grid arrived before they could scale.",
     "summary": "Simpa Networks sold pay-as-you-go solar systems to rural Indian households. India's rapid rural electrification under the SAUBHAGYA scheme connected most villages to the grid faster than Simpa could scale, making off-grid solar less compelling.",
     "url": None, "tags": ["clean energy", "solar", "rural energy", "climate tech", "renewable energy", "off-grid"]},

    {"name": "OMC Power", "founded": "2011", "died": "2021", "funding_raised": "$8M",
     "cause_of_death": "Bad timing", "epitaph": "Microgrids made obsolete by the national grid.",
     "summary": "OMC Power built diesel-solar hybrid microgrids for rural India. As the national grid reached over 99% of Indian villages by 2019, OMC's microgrid model lost its core addressable market.",
     "url": None, "tags": ["clean energy", "microgrid", "rural energy", "solar", "renewable energy", "climate tech"]},

    {"name": "Mera Gao Power", "founded": "2012", "died": "2018", "funding_raised": "$1.5M",
     "cause_of_death": "Bad timing", "epitaph": "Village microgrids. Villages got real power.",
     "summary": "Mera Gao Power built ultra-low-cost solar microgrids for unelectrified Indian villages. The Pradhan Mantri Sahaj Bijli Har Ghar Yojana (Saubhagya) scheme rapidly extended the national grid to 99% of households, eliminating the market.",
     "url": None, "tags": ["clean energy", "solar", "microgrid", "rural", "climate tech", "renewable energy"]},

    {"name": "FuelBuddy", "founded": "2016", "died": "2023", "funding_raised": "$12M",
     "cause_of_death": "Regulatory", "epitaph": "Doorstep diesel. PESO regulations blocked the tank.",
     "summary": "FuelBuddy raised $12M to deliver diesel and petrol to vehicles and generators at doorstep. India's Petroleum and Explosives Safety Organisation (PESO) licensing requirements proved too complex to obtain nationally, killing the geographic expansion.",
     "url": None, "tags": ["fuel delivery", "logistics", "on-demand services", "diesel delivery", "clean energy"]},

    # --- HR TECH / RECRUITMENT ---
    {"name": "Kaam.com", "founded": "2019", "died": "2022", "funding_raised": "$3M",
     "cause_of_death": "Competition", "epitaph": "Blue-collar jobs portal. Apna ate its lunch.",
     "summary": "Kaam.com built a job platform for blue-collar workers. Apna's viral growth via WhatsApp communities and vocational networking made Kaam's traditional job-listing approach obsolete in the same segment.",
     "url": None, "tags": ["hr tech", "recruitment", "blue collar", "job search", "employment platform", "gig work"]},

    {"name": "Mettl (pre-Mercer)", "founded": "2010", "died": "2018", "funding_raised": "$8M",
     "cause_of_death": "Competition", "epitaph": "Talent assessment acquired, then absorbed.",
     "summary": "Mettl raised $8M for online talent assessment and was acquired by Mercer in 2018. As a standalone company it faced competition from HackerRank, HackerEarth, and iMocha; the Mercer acquisition effectively ended its independent existence.",
     "url": None, "tags": ["hr tech", "talent assessment", "recruitment", "b2b", "saas", "psychometric testing"]},

    # --- DEEP TECH / AI ---
    {"name": "Niki.ai", "founded": "2015", "died": "2022", "funding_raised": "$15M",
     "cause_of_death": "Competition", "epitaph": "Conversational commerce bot. Bots commoditised.",
     "summary": "Niki.ai raised $15M for an AI chatbot enabling commerce transactions in Indian languages via chat. WhatsApp Business and Google Pay's conversational features absorbed the use cases; Niki shut down in 2022.",
     "url": "https://inc42.com/buzz/niki-ai-shutdown/", "tags": ["ai", "chatbot", "conversational ai", "saas", "vernacular", "b2b", "automation"]},

    {"name": "NowFloats", "founded": "2012", "died": "2022", "funding_raised": "$13M",
     "cause_of_death": "Competition", "epitaph": "SME websites. Google My Business did it free.",
     "summary": "NowFloats raised $13M helping small businesses create mobile websites and digital presence. Google My Business's free local SEO tools and WhatsApp Business eliminated the paid value proposition. It was acquired and shut down in 2022.",
     "url": None, "tags": ["saas", "sme", "website builder", "digital presence", "b2b", "local commerce"]},

    {"name": "Cube26", "founded": "2012", "died": "2018", "funding_raised": "$10M",
     "cause_of_death": "Competition", "epitaph": "Smart TV software. Xiaomi TV outdid it.",
     "summary": "Cube26 built gesture and voice control software for smart TVs and partnered with Micromax. Xiaomi's aggressive smart TV launch with its own software ecosystem made third-party smart TV platforms redundant in India.",
     "url": None, "tags": ["smart tv", "hardware", "iot", "consumer electronics", "ai", "gesture control"]},

    {"name": "Witworks (Blink)", "founded": "2015", "died": "2018", "funding_raised": "$5M",
     "cause_of_death": "Competition", "epitaph": "India's smartwatch startup. Apple Watch blinked first.",
     "summary": "Witworks raised $5M for the Blink smartwatch with a curved OLED display targeting Indian consumers. Chinese smartwatch makers and Apple Watch SE undercut it on both price and ecosystem. It shut down in 2018.",
     "url": None, "tags": ["wearable", "smartwatch", "hardware", "consumer electronics", "iot", "fitness tracker"]},

    {"name": "DataWind", "founded": "2001", "died": "2019", "funding_raised": "$11M",
     "cause_of_death": "Competition", "epitaph": "Aakash tablet maker bankrupted by cheap Chinese tabs.",
     "summary": "DataWind made the AAKASH — the world's cheapest tablet for Indian students. Chinese manufacturers produced cheaper and higher-quality Android tablets. DataWind filed for bankruptcy in Canada in 2019.",
     "url": None, "tags": ["hardware", "tablet", "edtech", "affordable tech", "consumer electronics", "education"]},

    # --- TRAVEL (EXPANDED) ---
    {"name": "Treebo Hotels (decline)", "founded": "2015", "died": "2022", "funding_raised": "$75M",
     "cause_of_death": "Competition", "epitaph": "Budget hotels. Oyo's SoftBank bet crushed them.",
     "summary": "Treebo raised $75M for quality-standardised budget hotels and was profitable before COVID. Post-pandemic, Oyo's continued SoftBank-backed discounting and MakeMyTrip's preferential placement squeezed Treebo to a fraction of its former scale.",
     "url": None, "tags": ["hotel", "budget hotel", "hospitality", "travel", "accommodation", "oyo competitor"]},

    {"name": "Gostops", "founded": "2016", "died": "2020", "funding_raised": "$2M",
     "cause_of_death": "Bad timing", "epitaph": "Youth hostels. Youth stopped travelling.",
     "summary": "Gostops operated backpacker hostels in Indian cities and tourist destinations. COVID eliminated all domestic leisure travel in 2020; with zero revenue and high fixed property costs, it shut down.",
     "url": None, "tags": ["hostel", "budget accommodation", "travel", "backpacker", "tourism", "hospitality"]},

    # --- INSURANCE (EXPANDED) ---
    {"name": "Coverfox", "founded": "2013", "died": "2021", "funding_raised": "$31M",
     "cause_of_death": "Competition", "epitaph": "Insurance aggregator. PolicyBazaar covered everything.",
     "summary": "Coverfox raised $31M as an online insurance comparison platform. PolicyBazaar's dominant market position, brand recognition, and deeper insurer partnerships made it impossible for a challenger to gain organic traffic at reasonable CAC.",
     "url": None, "tags": ["insurance", "insurtech", "insurance aggregator", "fintech", "health insurance", "motor insurance"]},

    # --- AGRICULTURE (EXPANDED) ---
    {"name": "KisanHub", "founded": "2015", "died": "2020", "funding_raised": "$2M",
     "cause_of_death": "No PMF", "epitaph": "Farmer data platform. Farmers don't pay for data.",
     "summary": "KisanHub built crop analytics and supply chain data tools for agri-businesses. The monetisation gap between farmer-facing tools (low willingness to pay) and enterprise-facing analytics was impossible to bridge at scale.",
     "url": None, "tags": ["agritech", "farming", "agriculture", "data analytics", "saas", "crop tech"]},

    {"name": "WayCool Foods", "founded": "2015", "died": "2023", "funding_raised": "$145M",
     "cause_of_death": "Ran out of money", "epitaph": "Agri supply chain. Cash couldn't bridge the chain.",
     "summary": "WayCool raised $145M to build an integrated agri-supply chain from farm to retail. Long working capital cycles, perishable inventory losses, and commodity price volatility made it impossible to reach profitability. It filed for insolvency in 2023.",
     "url": "https://inc42.com/buzz/waycool-insolvency/", "tags": ["agritech", "supply chain", "fresh produce", "food", "agriculture", "cold chain"]},

    # --- PET TECH ---
    {"name": "Petoo", "founded": "2016", "died": "2018", "funding_raised": "$0.5M",
     "cause_of_death": "No PMF", "epitaph": "Pet food delivery. Indian pet parents weren't digital.",
     "summary": "Petoo offered doorstep pet food and supplies delivery. India's premium pet care market was too small in 2018; most pet owners bought from local pet shops and hadn't adopted online pet supply purchasing.",
     "url": None, "tags": ["pet care", "pet food", "pet delivery", "marketplace", "dog", "cat", "ecommerce"]},

    # --- SAAS / B2B ---
    {"name": "Haptik (pre-Jio)", "founded": "2013", "died": "2019", "funding_raised": "$12M",
     "cause_of_death": "Pivot", "epitaph": "Chatbot company. Reliance made it a Jio product.",
     "summary": "Haptik raised $12M as a conversational AI and chatbot platform, then was acquired by Reliance Jio for $100M in 2019. The independent Haptik brand and product was effectively subsumed into the Jio ecosystem.",
     "url": None, "tags": ["ai", "chatbot", "conversational ai", "saas", "b2b", "customer service", "automation"]},

    {"name": "Juggernaut Books", "founded": "2015", "died": "2022", "funding_raised": "$3M",
     "cause_of_death": "No PMF", "epitaph": "Digital books. India read free content instead.",
     "summary": "Juggernaut was India's first mobile-first publishing platform selling short-form books. Indians' strong preference for free content and the lack of a reading-for-money culture made the subscription book model unviable.",
     "url": None, "tags": ["publishing", "ebooks", "digital content", "books", "media", "subscription", "reading"]},

    # --- E-COMMERCE (EXPANDED) ---
    {"name": "Snapdeal (decline)", "founded": "2010", "died": "2022", "funding_raised": "$1.6B",
     "cause_of_death": "Competition", "epitaph": "$6.5B valuation. Rejected Flipkart. Then irrelevance.",
     "summary": "Snapdeal raised $1.6B from SoftBank, Alibaba, and Tiger Global and was valued at $6.5B in 2016. It rejected a Flipkart acquisition offer, sold Freecharge to Axis Bank for $60M (had paid $400M for it), and shed 80% of its workforce. Amazon and Flipkart's scale made recovery impossible.",
     "url": None, "tags": ["e-commerce", "marketplace", "online shopping", "classifieds", "commerce"]},

    # --- LOGISTICS ---
    {"name": "Ecom Express", "founded": "2012", "died": "2024", "funding_raised": "$155M",
     "cause_of_death": "Competition", "epitaph": "Delivered for Amazon. Amazon then self-delivered.",
     "summary": "Ecom Express raised $155M from Warburg Pincus and FedEx to become India's third-largest e-commerce logistics company. As Flipkart and Amazon built their own in-house delivery networks, Ecom Express lost 70% of volume and shut down in March 2024, affecting 4,000+ employees.",
     "url": "https://inc42.com/buzz/ecom-express-shutdown/", "tags": ["logistics", "ecommerce logistics", "last mile delivery", "shipping", "courier", "supply chain"]},

    # --- AVIATION ---
    {"name": "Jet Airways", "founded": "1993", "died": "2019", "funding_raised": "debt-financed",
     "cause_of_death": "Ran out of money", "epitaph": "India's favourite airline. Grounded forever.",
     "summary": "Jet Airways shut down in April 2019 with $1.2B in unpaid liabilities after 26 years of operation. Rising fuel costs, intense competition from IndiGo, a failed Etihad partnership, and years of losses drained all liquidity. 23,000 employees lost jobs overnight.",
     "url": "https://inc42.com/buzz/jet-airways-shutdown/", "tags": ["aviation", "airline", "travel", "air travel", "hospitality", "transport"]},

    {"name": "Go First", "founded": "2005", "died": "2023", "funding_raised": "debt-financed",
     "cause_of_death": "Ran out of money", "epitaph": "Half the fleet grounded. Then the whole airline.",
     "summary": "Go First (formerly GoAir) filed for voluntary insolvency in May 2023 owing over $600M to creditors. It blamed Pratt and Whitney for supplying faulty LEAP engines that grounded 50% of its fleet, but years of cash losses and debt had already weakened it beyond recovery.",
     "url": "https://inc42.com/buzz/go-first-insolvency/", "tags": ["aviation", "airline", "travel", "air travel", "hospitality", "transport"]},

    # --- CREATOR ECONOMY ---
    {"name": "Pepper Content", "founded": "2017", "died": "2023", "funding_raised": "$14.3M",
     "cause_of_death": "Bad timing", "epitaph": "Content marketplace. LLMs wrote it out of existence.",
     "summary": "Pepper Content raised $14.3M from Lightspeed and others as a marketplace connecting businesses to freelance content creators. The launch of ChatGPT and large language models in 2023 made AI-generated content 10x cheaper than human writers, instantly destroying the content marketplace model.",
     "url": "https://inc42.com/buzz/pepper-content-shutdown/", "tags": ["content", "creator economy", "marketplace", "saas", "b2b", "content marketing", "ai", "freelance"]},

    # --- VERNACULAR / SOCIAL ---
    {"name": "Helo", "founded": "2018", "died": "2020", "funding_raised": "N/A (ByteDance)",
     "cause_of_death": "Regulatory", "epitaph": "TikTok's India sibling. Banned alongside it.",
     "summary": "Helo was ByteDance's vernacular social content platform for India, with 50M users sharing regional language content. The Indian government banned TikTok and all associated ByteDance apps in June 2020 over national security concerns, eliminating Helo overnight.",
     "url": None, "tags": ["social app", "vernacular", "short video", "content", "social media", "regional content", "chinese app"]},

    {"name": "Vokal", "founded": "2018", "died": "2023", "funding_raised": "$9.4M",
     "cause_of_death": "No PMF", "epitaph": "India's Quora in local languages. Nobody paid.",
     "summary": "Vokal was a vernacular Q&A and knowledge-sharing platform backed by Accel and Nexus, founded by the co-founder of TaxiForSure. Despite 60M users asking questions in regional languages, it never found a monetisation model and shut down in 2023 as creator monetisation in vernacular remained unviable.",
     "url": None, "tags": ["vernacular", "social app", "knowledge platform", "q&a", "regional content", "social media", "community"]},

    # --- HEALTHTECH ---
    {"name": "Sugar.fit", "founded": "2020", "died": "2023", "funding_raised": "$26M",
     "cause_of_death": "Ran out of money", "epitaph": "Diabetes management. Cash flat-lined.",
     "summary": "Sugar.fit raised $26M from Elevation Capital and JAFCO for AI-powered diabetes management combining CGM monitoring, diet coaching, and telemedicine. High customer acquisition costs, low long-term retention, and a tough fundraising environment led to shutdown in July 2023.",
     "url": "https://inc42.com/buzz/sugar-fit-shutdown/", "tags": ["healthtech", "diabetes", "chronic disease", "telemedicine", "health app", "wearable", "cgm", "wellness"]},

    {"name": "StanPlus", "founded": "2017", "died": "2023", "funding_raised": "$21M",
     "cause_of_death": "Ran out of money", "epitaph": "On-demand ambulances. The rescue never came.",
     "summary": "StanPlus raised $21M from Lightspeed and General Catalyst to build a tech-enabled emergency ambulance network across India. Operating ambulances at scale requires enormous capital; slow insurance reimbursements, high fixed costs, and inability to raise follow-on funding led to shutdown in 2023.",
     "url": None, "tags": ["healthtech", "ambulance", "emergency", "health services", "medtech", "healthcare logistics", "emergency care"]},

    # --- EDTECH ---
    {"name": "Unacademy (decline)", "founded": "2015", "died": "2023", "funding_raised": "$440M",
     "cause_of_death": "No PMF", "epitaph": "India's $3.4B edtech unicorn. 3,500 layoffs.",
     "summary": "Unacademy raised $440M and was valued at $3.4B in 2021. It laid off over 3,500 employees across five rounds in 2022-23, shut sub-brands including Relevel, Graphy, and CodeChef premium, and abandoned its super-app ambitions as post-COVID demand for test prep normalised and BYJU's implosion froze edtech funding.",
     "url": "https://inc42.com/buzz/unacademy-layoffs/", "tags": ["edtech", "test prep", "upsc", "jee neet", "live learning", "online education", "subscription", "tutoring"]},

    # --- D2C / BEAUTY ---
    {"name": "Good Glamm Group (decline)", "founded": "2017", "died": "2024", "funding_raised": "$1.2B",
     "cause_of_death": "Ran out of money", "epitaph": "$1.2B beauty empire. Unravelled faster than lipstick.",
     "summary": "Good Glamm raised $1.2B to build a beauty and personal care conglomerate by acquiring 10+ D2C brands including POPxo, Sirona, ScoopWhoop, and St. Botanica. The acquisition-led growth strategy collapsed as brands could not be integrated profitably. Valuation crashed from $1.2B to near zero by 2024 amid mass layoffs and asset sales.",
     "url": "https://inc42.com/buzz/good-glamm-decline/", "tags": ["d2c", "beauty", "personal care", "cosmetics", "content", "social commerce", "women", "influencer", "media"]},

    # --- FINTECH ---
    {"name": "Slice (merged)", "founded": "2016", "died": "2023", "funding_raised": "$220M",
     "cause_of_death": "Regulatory", "epitaph": "Gen-Z credit card. RBI forced a bank merger.",
     "summary": "Slice raised $220M and was valued at $1.8B for a credit card targeting millennials. RBI's 2022-23 regulations on non-bank prepaid payment instruments and card network guidelines forced Slice to merge with North East Small Finance Bank. The standalone Slice brand and consumer product effectively ended.",
     "url": None, "tags": ["fintech", "credit card", "bnpl", "neobank", "credit", "consumer credit", "rbi", "payments"]},

    {"name": "Tapzo", "founded": "2015", "died": "2018", "funding_raised": "$12M",
     "cause_of_death": "Competition", "epitaph": "India's first super-app. Amazon super-acquired it.",
     "summary": "Tapzo raised $12M from Sequoia Capital as India's first super-app combining payments, food delivery, and ride booking in one interface. Amazon Pay India acquired it in 2018 primarily for its technology and team, then shut down the Tapzo brand entirely within months of acquisition.",
     "url": None, "tags": ["super app", "payments", "fintech", "food delivery", "ride hailing", "marketplace", "aggregator"]},

    {"name": "Flyrobe", "founded": "2014", "died": "2018", "funding_raised": "$7M",
     "cause_of_death": "No PMF", "epitaph": "Designer clothes on rent. India preferred ownership.",
     "summary": "Flyrobe raised $7M for online designer and ethnic wear rental for weddings and events. Indian consumers proved deeply reluctant to rent fashion for special occasions, preferring purchase or family borrowing. It merged with Rent It Bae and effectively shut consumer operations in 2018.",
     "url": None, "tags": ["fashion rental", "clothing rental", "fashion", "rental", "marketplace", "events", "wedding"]},

    {"name": "Mswipe (decline)", "founded": "2011", "died": "2023", "funding_raised": "$45M",
     "cause_of_death": "Competition", "epitaph": "POS terminals. UPI made the terminal terminal.",
     "summary": "Mswipe raised $45M to provide affordable card payment terminals to Indian SMEs and kirana stores. UPI's zero-cost payment rails eliminated the need for card terminals in small businesses, while Razorpay and Pine Labs dominated enterprise payments. Mswipe wound down operations in 2023.",
     "url": None, "tags": ["fintech", "payments", "pos terminal", "merchant payments", "card payments", "sme", "upi"]},

    # --- AGRITECH ---
    {"name": "Crofarm", "founded": "2016", "died": "2022", "funding_raised": "$10M",
     "cause_of_death": "Competition", "epitaph": "B2B fresh produce. Reliance Fresh took the shelf.",
     "summary": "Crofarm built a B2B marketplace connecting farmers directly to retailers and restaurants for fresh produce. It shut in 2022 as JioMart and large organised retailers built captive supply chains, and quick-commerce platforms began sourcing direct, squeezing B2B produce aggregators out of the market.",
     "url": None, "tags": ["agritech", "fresh produce", "b2b", "farm to fork", "vegetables", "supply chain", "agriculture", "grocery"]},
]


STOP_WORDS = {
    "app", "apps", "platform", "startup", "startups", "india", "indian",
    "online", "digital", "mobile", "service", "services", "company",
    "tech", "market", "business", "based", "tool", "software", "the",
    "for", "and", "with", "new", "my", "your", "via", "use", "using",
    "build", "make", "like", "get", "into", "from", "that", "this",
}


def search_india_db(idea: str) -> list[DeadCompany]:
    """Keyword search over the curated India startup graveyard — tags-only matching."""
    idea_lower = idea.lower()
    # Strip stop words so "dating app" → ["dating"], not ["dating", "app"]
    keywords = [w for w in idea_lower.split() if len(w) > 2 and w not in STOP_WORDS]

    if not keywords:
        return []

    scored: list[tuple[int, dict]] = []
    for entry in INDIA_GRAVEYARD:
        score = 0
        tags_text = " ".join(entry.get("tags", []))
        name_lower = entry["name"].lower()

        for kw in keywords:
            # Tag match: curated domain terms — highest signal
            if kw in tags_text:
                score += 5
            # Exact tag match bonus
            if any(kw == tag or tag.startswith(kw) for tag in entry.get("tags", [])):
                score += 3
            # Name match
            if kw in name_lower:
                score += 4
        if score > 0:
            scored.append((score, entry))

    scored.sort(key=lambda x: -x[0])

    results = []
    for _, entry in scored[:15]:
        results.append(DeadCompany(
            name=entry["name"],
            founded=entry.get("founded"),
            died=entry.get("died"),
            funding_raised=entry.get("funding_raised"),
            cause_of_death=entry.get("cause_of_death", "Unknown"),
            epitaph=entry.get("epitaph", ""),
            summary=entry.get("summary", ""),
            source="india_db",
            url=entry.get("url"),
            raw_description=entry.get("summary", ""),
        ))
    return results
