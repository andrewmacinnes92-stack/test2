"""Regional pages for areas outside the South of England and the North West.

Rendered by region_page() in build.py. These pages don't claim an office address in the area:
they describe the area, the claims we see there and the fact that our team covers it.
Keep local facts general and true. Don't invent addresses, people or past cases.
"""

_TEAM_LOCATIONS = "Scotland, Suffolk, Birmingham, Manchester and Surrey"

REGIONS = [
    # ------------------------------------------------------------------ Scotland
    {'key': 'scotland.html',
     'route': 'loss-assessors-scotland/',
     'group': 'Scotland',
     'place': 'Scotland',
     'short': 'Scotland',
     'title': 'Loss Assessors in Scotland | Independent Claims Consultants',
     'desc': 'Independent loss assessors covering the whole of Scotland, from Glasgow and Edinburgh to Aberdeen '
             'and the Highlands. Fire, flood, storm and escape of water claims. No win, no fee.',
     'h1': 'Loss assessors <span>in Scotland</span>',
     'lead': 'Our team includes loss assessors in Scotland, so homeowners, landlords and businesses from the '
             'Borders to the Highlands have an expert on their side, not their insurer\'s.',
     'image': ('storm-rain', 'Heavy rain falling on a street'),
     'intro': ['When fire, flood, storm or a burst pipe damages your property, your insurer sends a loss adjuster '
               'to look after its side of the claim. We look after yours. We prepare, present and negotiate your '
               'claim so you get everything you\'re entitled to.',
               'Not every firm of loss assessors covers Scotland, and some of the biggest only work in England '
               'and Wales. Our team includes loss assessors in Scotland, so we can inspect the damage, meet your '
               'insurer\'s loss adjuster and oversee the repairs wherever your property is.',
               'Scottish property brings its own challenges, from sandstone tenements with shared roofs and closes '
               'to granite houses, farms and remote properties exposed to the worst of the winter weather. We make '
               'sure your claim reflects the real cost of putting things right.'],
     'areas': ['Glasgow', 'Edinburgh', 'Aberdeen and Aberdeenshire', 'Inverness and the Highlands', 'Dundee',
               'Perth and Kinross', 'Stirling', 'Fife', 'Ayrshire', 'Lanarkshire', 'Dumfries and Galloway',
               'The Scottish Borders', 'Moray', 'Argyll and Bute', 'The Lothians', 'Falkirk'],
     'claims': [('storm', 'Storm and wind damage',
                 'Winter storms regularly damage roofs, chimneys and outbuildings across Scotland. Insurers often '
                 'argue wear and tear: we make sure storm damage is properly evidenced and paid.',
                 'storm.html'),
                ('droplet', 'Burst and frozen pipes',
                 'Cold snaps can freeze pipes, which then burst and flood homes and businesses. Escape of water '
                 'claims are often bigger than they first look.',
                 'escape.html'),
                ('building', 'Tenements and shared buildings',
                 'Damage to a shared roof, close or stairwell can involve several owners, a property factor and '
                 'more than one insurer. We untangle who pays for what and push your claim forward.',
                 'home-claims.html'),
                ('flood', 'River and surface water flooding',
                 'Rivers across Scotland have flooded homes and businesses in recent years, and heavy rain can '
                 'overwhelm drains in towns and cities. We manage flood claims from drying out to settlement.',
                 'flood.html')],
     'faqs': [('Do you cover the whole of Scotland?',
               '<p>Yes. Our team includes loss assessors in Scotland, and we cover the whole country, including '
               'the Highlands and Islands. Call us and we\'ll tell you how quickly we can get to you.</p>'),
              ('My flat is in a tenement and the damage started in a neighbour\'s property. Can you help?',
               '<p>Yes. Claims in shared buildings can involve several owners, a property factor and more than one '
               'insurer. We work out which policy should pay for which part of the damage and deal with all of '
               'them for you.</p>')]},
    {'key': 'glasgow.html',
     'route': 'loss-assessors-glasgow/',
     'group': 'Scotland',
     'place': 'Glasgow',
     'short': 'Glasgow',
     'title': 'Loss Assessors in Glasgow | Independent Claims Consultants',
     'desc': 'Independent loss assessors for Glasgow and the west of Scotland. Fire, flood, storm, tenement and '
             'escape of water claims handled for you. No win, no fee.',
     'h1': 'Loss assessors <span>in Glasgow</span>',
     'lead': 'If your home, flat or business in Glasgow has been damaged, our Scotland team will handle your '
             'insurance claim for you and fight for the full settlement.',
     'image': ('homes-terrace', 'A row of traditional terraced houses'),
     'intro': ['Your insurer has its own expert, the loss adjuster, working on its side of the claim. We\'re your '
               'expert. We prepare and negotiate your claim and make sure nothing is missed.',
               'Much of Glasgow is made up of traditional sandstone tenements. When water comes through from the '
               'flat above, a roof is damaged in a storm or a fire spreads through a close, the claim can involve '
               'several owners, the property factor and more than one insurer. That\'s exactly the kind of claim '
               'where having your own loss assessor makes the biggest difference.',
               'We also help Glasgow landlords with damaged lets and lost rent, and businesses with damage to '
               'premises, stock and business interruption.'],
     'areas': ['City centre and Merchant City', 'West End', 'Southside', 'East End', 'Partick', 'Shawlands',
               'Dennistoun', 'Govan', 'Bearsden', 'Milngavie', 'Paisley', 'Clydebank', 'Rutherglen', 'Newton Mearns',
               'East Kilbride', 'Motherwell'],
     'claims': [('droplet', 'Water from the flat above',
                 'One of the most common claims in tenement flats. We establish where the water came from, which '
                 'policy should respond and claim the full cost of the damage.',
                 'escape.html'),
                ('building', 'Shared roofs and closes',
                 'Storm damage to a shared roof or a fire in the close affects everyone. We deal with the factor, '
                 'the other owners and the insurers for you.',
                 'home-claims.html'),
                ('key', 'Landlords and HMOs',
                 'If your let property is damaged we handle the claim and the repairs, and claim for the rent you '
                 'lose while it can\'t be let.',
                 'landlords.html'),
                ('briefcase', 'Shops, bars and restaurants',
                 'We claim for the damage to your premises and stock, and for the income you lose while you\'re '
                 'closed.',
                 'bi.html')],
     'faqs': [('Do you have loss assessors in Glasgow?',
               '<p>Our team includes loss assessors in Scotland who cover Glasgow and the whole of the west of '
               'Scotland. Call us and we\'ll arrange to see the damage as soon as we can.</p>'),
              ('Water came through from the flat above. Whose insurance pays?',
               '<p>It depends on the cause and on each owner\'s policy. Usually you claim on your own policy for '
               'the damage to your flat, but the details matter. We\'ll work it out and deal with the insurers for '
               'you.</p>')]},
    {'key': 'edinburgh.html',
     'route': 'loss-assessors-edinburgh/',
     'group': 'Scotland',
     'place': 'Edinburgh and the Lothians',
     'short': 'Edinburgh',
     'title': 'Loss Assessors in Edinburgh | Independent Claims Consultants',
     'desc': 'Independent loss assessors for Edinburgh and the Lothians. Fire, flood, escape of water and storm '
             'claims for homes, listed buildings and businesses. No win, no fee.',
     'h1': 'Loss assessors <span>in Edinburgh</span>',
     'lead': 'From New Town flats to family homes and businesses across the Lothians, our Scotland team makes sure '
             'your insurance claim is settled in full.',
     'image': ('policy-woman', 'A woman reading through her insurance policy documents'),
     'intro': ['After a fire, flood or major leak, your insurer appoints a loss adjuster to protect its interests. '
               'We protect yours. We take over the whole claim, from the first inspection to the final payment.',
               'Edinburgh\'s Old and New Towns are a World Heritage Site, and the city has a huge number of listed '
               'and historic buildings. Repairing them properly can mean specialist trades, traditional materials '
               'and planning consents, and those costs must be in your claim from the start or you may be left '
               'paying the difference.',
               'Many homes are flats in shared buildings, where a single leak or storm can affect several owners '
               'and insurers. We sort out who pays for what and keep your claim moving.'],
     'areas': ['New Town', 'Old Town', 'Leith', 'Stockbridge', 'Bruntsfield', 'Marchmont', 'Morningside',
               'Corstorphine', 'Portobello', 'Musselburgh', 'Dalkeith', 'Livingston', 'Linlithgow',
               'North Berwick', 'Haddington', 'Penicuik'],
     'claims': [('home', 'Listed and historic buildings',
                 'Like-for-like repairs to period properties cost more. We make sure your claim covers doing the '
                 'job properly, not a cheaper alternative.',
                 'home-claims.html'),
                ('droplet', 'Escape of water in flats',
                 'Leaks between flats are common in shared buildings. We find the cause, identify the right policy '
                 'and claim the full cost.',
                 'escape.html'),
                ('fire', 'Fire and smoke',
                 'We arrange emergency help and alternative accommodation, then prepare a complete claim for the '
                 'building and your contents.',
                 'fire.html'),
                ('briefcase', 'Businesses and hospitality',
                 'For shops, restaurants, hotels and offices we claim for the damage and the income you lose.',
                 'bi.html')],
     'faqs': [('My property is listed. Will my insurer pay for specialist repairs?',
               '<p>If your policy covers the damage, it should pay for repairs that are appropriate for the '
               'building, which can mean specialist trades and materials. Insurers don\'t always offer that at '
               'first. We make sure your claim reflects the true cost.</p>'),
              ('Do you cover the Lothians as well as the city?',
               '<p>Yes. Our Scotland team covers Edinburgh and the whole of the Lothians, and the rest of '
               'Scotland.</p>')]},
    {'key': 'aberdeen.html',
     'route': 'loss-assessors-aberdeen/',
     'group': 'Scotland',
     'place': 'Aberdeen and Aberdeenshire',
     'short': 'Aberdeen',
     'title': 'Loss Assessors in Aberdeen & Aberdeenshire | ICC Loss Assessors',
     'desc': 'Independent loss assessors covering Aberdeen, Aberdeenshire and the North East of Scotland. Storm, '
             'flood, fire and escape of water claims. No win, no fee.',
     'h1': 'Loss assessors in <span>Aberdeen and Aberdeenshire</span>',
     'lead': 'Our Scotland team covers Aberdeen and the whole of the North East, so you don\'t have to face your '
             'insurer\'s loss adjuster alone, however far you are from the city.',
     'image': ('storm-chimney', 'A house roof with a chimney stack blown down in a storm'),
     'intro': ['Few loss assessors cover the North East of Scotland properly. We do. We\'ll inspect the damage, '
               'deal with your insurer and its loss adjuster, and negotiate your settlement.',
               'Storms coming in off the North Sea can damage roofs, chimneys and outbuildings, and the Dee, the '
               'Don and other rivers in the area have flooded homes and businesses in the past. Rural properties '
               'and farms can be hard hit, and slow to get help.',
               'Aberdeen\'s granite buildings are built to last, but when they\'re damaged, repairs need the right '
               'materials and skills. We make sure your claim covers them.'],
     'areas': ['Aberdeen city', 'Bridge of Don', 'Dyce', 'Westhill', 'Cults', 'Peterculter', 'Stonehaven',
               'Banchory', 'Aboyne', 'Ballater', 'Inverurie', 'Ellon', 'Peterhead', 'Fraserburgh', 'Huntly',
               'Turriff'],
     'claims': [('storm', 'Storm damage',
                 'Roofs, chimneys, windows and outbuildings. We make sure the damage is put down to the storm, not '
                 'wear and tear.',
                 'storm.html'),
                ('flood', 'River flooding',
                 'We manage flood claims from emergency drying to the final settlement, including alternative '
                 'accommodation.',
                 'flood.html'),
                ('home', 'Rural homes and farms',
                 'Farmhouses, steadings and outbuildings often need specialist assessment. We make sure nothing is '
                 'left out of the claim.',
                 'home-claims.html'),
                ('briefcase', 'Business claims',
                 'Damage to premises, stock and equipment, plus the income you lose while you recover.',
                 'bi.html')],
     'faqs': [('Will you come out to rural Aberdeenshire?',
               '<p>Yes. We cover the whole of Aberdeenshire and the North East, not just the city. Call us and '
               'we\'ll arrange a visit.</p>'),
              ('My insurer says the storm damage is wear and tear. Can you help?',
               '<p>Often, yes. Insurers commonly use wear and tear to reduce or reject storm claims. We look at the '
               'evidence, the weather records and the policy wording, and challenge the decision where it\'s '
               'wrong.</p>')]},
    {'key': 'highlands.html',
     'route': 'loss-assessors-highlands/',
     'group': 'Scotland',
     'place': 'Inverness and the Highlands',
     'short': 'the Highlands',
     'title': 'Loss Assessors in Inverness & the Highlands | ICC Loss Assessors',
     'desc': 'Independent loss assessors covering Inverness, the Highlands and Islands. Storm, flood, fire and '
             'escape of water claims for homes, farms, holiday lets and businesses. No win, no fee.',
     'h1': 'Loss assessors in <span>Inverness and the Highlands</span>',
     'lead': 'Living or working in the Highlands shouldn\'t mean going without help with your insurance claim. '
             'Our Scotland team covers Inverness, the Highlands and the Islands.',
     'image': ('inspector', 'A loss assessor inspecting damage to a property'),
     'intro': ['When your property is damaged, your insurer has a loss adjuster on its side. Most loss assessors '
               'never come this far north. We do, and we\'ll handle your claim from start to finish.',
               'Remote homes, crofts, farms and holiday lets face storms, heavy rain and long, cold winters. When '
               'something goes wrong, repairs can take longer and cost more, because trades and materials have '
               'further to travel. Your claim needs to reflect that.',
               'If you run a holiday let, guest house or hotel, we\'ll also claim for the bookings and income you '
               'lose while the property is out of action.'],
     'areas': ['Inverness', 'Nairn', 'Aviemore', 'Fort William', 'Dingwall', 'Tain', 'Dornoch', 'Wick',
               'Thurso', 'Ullapool', 'Portree and Skye', 'Lochaber', 'Badenoch and Strathspey', 'Moray coast',
               'The Western Isles', 'Orkney and Shetland'],
     'claims': [('storm', 'Storm damage',
                 'Exposed properties take the brunt of winter storms. We evidence the damage properly and challenge '
                 'wear and tear arguments.',
                 'storm.html'),
                ('droplet', 'Frozen and burst pipes',
                 'Long cold spells and empty properties increase the risk. We check what your policy says about '
                 'unoccupancy and claim the full cost.',
                 'escape.html'),
                ('key', 'Holiday lets and guest houses',
                 'We claim for the damage and the lost bookings while the property can\'t be used.',
                 'landlords.html'),
                ('fire', 'Fire',
                 'From chimney and stove fires to serious house fires, we arrange emergency help and a complete '
                 'claim.',
                 'fire.html')],
     'faqs': [('Do you really cover the Highlands and Islands?',
               '<p>Yes. Our team includes loss assessors in Scotland and we cover the whole country, including the '
               'Highlands and Islands. Call us and we\'ll talk about how we can help with your claim.</p>'),
              ('Will my insurer pay more because repairs cost more in a remote area?',
               '<p>A claim should cover the reasonable cost of repairs where your property actually is, including '
               'extra travel and delivery costs for trades and materials. We make sure those costs are included.'
               '</p>')]},

    # ------------------------------------------------------------------ East Anglia
    {'key': 'suffolk.html',
     'route': 'loss-assessors-suffolk/',
     'group': 'East Anglia',
     'place': 'Suffolk and Ipswich',
     'short': 'Suffolk',
     'title': 'Loss Assessors in Suffolk & Ipswich | Independent Claims Consultants',
     'desc': 'Independent loss assessors with a team member in Suffolk, covering Ipswich, Bury St Edmunds and '
             'the whole county. Fire, flood, storm and subsidence claims. No win, no fee.',
     'h1': 'Loss assessors in <span>Suffolk and Ipswich</span>',
     'lead': 'Our team includes a loss assessor in Suffolk, so homeowners, landlords and businesses across the '
             'county have a local expert on their side.',
     'image': ('homes-terrace', 'A row of traditional houses'),
     'intro': ['Your insurer\'s loss adjuster works for your insurer. We work for you. We take over your claim, '
               'present it in full and negotiate the best possible settlement.',
               'Suffolk has some of the finest historic buildings in the country, from timber-framed medieval '
               'houses to thatched cottages. Repairing them after a fire or flood takes specialist trades and '
               'materials, and it\'s easy for a claim to be underestimated.',
               'Clay soils in parts of the county can shrink in dry summers and cause cracking, and low-lying '
               'areas can flood. Whatever has happened, we\'ll make sure your claim is handled properly.'],
     'areas': ['Ipswich', 'Bury St Edmunds', 'Felixstowe', 'Lowestoft', 'Sudbury', 'Woodbridge', 'Stowmarket',
               'Newmarket', 'Haverhill', 'Hadleigh', 'Aldeburgh', 'Southwold', 'Framlingham', 'Lavenham',
               'Beccles', 'Mildenhall'],
     'claims': [('fire', 'Thatch and chimney fires',
                 'Fires in thatched properties can spread fast and cause huge damage. We arrange emergency help and '
                 'make sure specialist rethatching and repairs are fully claimed.',
                 'fire.html'),
                ('home', 'Listed and timber-framed homes',
                 'Like-for-like repairs to period properties cost more. We make sure your insurer pays for the job '
                 'done properly.',
                 'home-claims.html'),
                ('subsidence', 'Subsidence',
                 'Shrinkable clay soils can cause cracking in dry summers. We manage subsidence claims through '
                 'investigation, monitoring and repair.',
                 'subsidence.html'),
                ('flood', 'Flood',
                 'From river flooding to surface water after heavy rain, we manage the claim from drying out to '
                 'final settlement.',
                 'flood.html')],
     'faqs': [('Do you have a loss assessor in Suffolk?',
               '<p>Yes. Our team includes a loss assessor in Suffolk, covering the whole county. Call us and '
               'we\'ll arrange a visit.</p>'),
              ('My home is thatched. Is a fire claim different?',
               '<p>It can be. Rethatching and repairs to period properties need specialist trades, and the full '
               'cost must be in the claim from the start. We make sure it is.</p>')]},
    {'key': 'norfolk.html',
     'route': 'loss-assessors-norfolk/',
     'group': 'East Anglia',
     'place': 'Norfolk and Norwich',
     'short': 'Norfolk',
     'title': 'Loss Assessors in Norfolk & Norwich | Independent Claims Consultants',
     'desc': 'Independent loss assessors covering Norwich, the Broads and the whole of Norfolk. Fire, flood, storm '
             'and escape of water claims for homes, holiday lets and businesses. No win, no fee.',
     'h1': 'Loss assessors in <span>Norfolk and Norwich</span>',
     'lead': 'From Norwich to the coast and the Broads, our East Anglia loss assessor will handle your insurance '
             'claim and fight for the full settlement.',
     'image': ('water-damage', 'Standing water across the floor of a room'),
     'intro': ['After damage to your home or business, your insurer\'s loss adjuster looks after the insurer. '
               'We look after you. We handle the whole claim so you don\'t have to.',
               'Norfolk has flint cottages, thatched roofs, listed buildings and many riverside and coastal homes. '
               'Each brings its own risks, from fire in thatch to flooding and storms off the North Sea, and its '
               'own repair costs.',
               'Holiday lets and hospitality businesses are a big part of the county. If yours is damaged, we\'ll '
               'also claim for the bookings and income you lose.'],
     'areas': ['Norwich', 'Great Yarmouth', 'King\'s Lynn', 'Cromer', 'Sheringham', 'Wells-next-the-Sea',
               'Holt', 'North Walsham', 'Wroxham and the Broads', 'Dereham', 'Swaffham', 'Thetford', 'Wymondham',
               'Diss', 'Fakenham', 'Hunstanton'],
     'claims': [('flood', 'Flooding',
                 'Riverside, Broads and low-lying coastal properties can be at risk. We manage the claim from '
                 'drying out to settlement.',
                 'flood.html'),
                ('fire', 'Thatch and chimney fires',
                 'We make sure specialist rethatching and repairs are fully included in your claim.',
                 'fire.html'),
                ('key', 'Holiday lets',
                 'We claim for the damage and the lost bookings while the property can\'t be let.',
                 'landlords.html'),
                ('storm', 'Storm damage',
                 'Coastal winds can damage roofs and outbuildings. We make sure storm damage isn\'t written off as '
                 'wear and tear.',
                 'storm.html')],
     'faqs': [('Do you cover the whole of Norfolk?',
               '<p>Yes. Our East Anglia loss assessor covers Norwich and the whole county, including the coast and '
               'the Broads.</p>'),
              ('My holiday let is damaged. Can I claim for lost bookings?',
               '<p>Many policies for holiday lets include cover for loss of income. We check your policy and claim '
               'for the bookings you lose while the property is out of action.</p>')]},

    # ------------------------------------------------------------------ Midlands
    {'key': 'birmingham.html',
     'route': 'loss-assessors-birmingham/',
     'group': 'The Midlands',
     'place': 'Birmingham and the West Midlands',
     'short': 'Birmingham',
     'title': 'Loss Assessors in Birmingham & the West Midlands | ICC',
     'desc': 'Independent loss assessors with a team member in Birmingham, covering the West Midlands. Fire, '
             'flood, escape of water and business interruption claims. No win, no fee.',
     'h1': 'Loss assessors in <span>Birmingham and the West Midlands</span>',
     'lead': 'Our team includes a loss assessor in Birmingham, so homes and businesses across the West Midlands '
             'have an expert on their side, not their insurer\'s.',
     'image': ('business-warehouse', 'Aisle of a warehouse with stock on tall racking'),
     'intro': ['When your property is damaged, your insurer appoints a loss adjuster to look after its interests. '
               'We look after yours. We prepare and negotiate your claim so nothing is missed.',
               'Birmingham and the Black Country have thousands of manufacturers, warehouses, shops and '
               'restaurants. After a fire or flood, the damage to the building is often only part of the loss: '
               'stock, machinery and lost income can be worth far more, and they\'re where claims are most often '
               'undervalued.',
               'We also help homeowners and landlords across the region, from Victorian terraces to new-build '
               'flats.'],
     'areas': ['Birmingham city centre', 'Edgbaston', 'Moseley', 'Harborne', 'Sutton Coldfield', 'Solihull',
               'Wolverhampton', 'Walsall', 'West Bromwich', 'Dudley', 'Sandwell', 'Coventry', 'Redditch',
               'Bromsgrove', 'Tamworth', 'Lichfield'],
     'claims': [('briefcase', 'Business interruption',
                 'We calculate and claim the income you lose while your business recovers, not just the damage '
                 'to the building.',
                 'bi.html'),
                ('building', 'Factories, warehouses and stock',
                 'Machinery, stock and specialist equipment are easy to undervalue. We make sure every item is '
                 'claimed properly.',
                 'commercial.html'),
                ('fire', 'Fire',
                 'From kitchen fires to major commercial fires, we take over the claim and the emergency '
                 'arrangements.',
                 'fire.html'),
                ('key', 'Landlords',
                 'We handle claims for damaged lets and the rent you lose while they can\'t be let.',
                 'landlords.html')],
     'faqs': [('Do you have a loss assessor in Birmingham?',
               '<p>Yes. Our team includes a loss assessor in Birmingham covering the West Midlands. Call us and '
               'we\'ll arrange a visit as soon as we can.</p>'),
              ('My business has had a fire. Can you claim for lost income as well as the damage?',
               '<p>If your policy includes business interruption cover, yes. We calculate the income you lose '
               'while you recover and claim it alongside the damage. <a href="bi.html">Read about business '
               'interruption claims</a>.</p>')]},
    {'key': 'east-midlands.html',
     'route': 'loss-assessors-east-midlands/',
     'group': 'The Midlands',
     'place': 'Nottingham, Leicester and Derby',
     'short': 'the East Midlands',
     'title': 'Loss Assessors in Nottingham, Leicester & Derby | ICC',
     'desc': 'Independent loss assessors covering the East Midlands: Nottingham, Leicester, Derby and beyond. '
             'Fire, flood, subsidence and business claims. No win, no fee.',
     'h1': 'Loss assessors in <span>the East Midlands</span>',
     'lead': 'Our Midlands team covers Nottingham, Leicester, Derby and the towns around them, so you have your own '
             'expert to deal with your insurer.',
     'image': ('homes-bristol', 'A street of terraced houses'),
     'intro': ['Your insurer\'s loss adjuster is there for your insurer. We\'re there for you. We take over the '
               'claim, make sure it\'s complete and negotiate the settlement.',
               'The River Trent and its tributaries have flooded homes and businesses across the region, and clay '
               'soils in some areas can lead to subsidence in dry summers.',
               'The East Midlands is also home to a huge number of warehouses, distribution centres and '
               'manufacturers, where a single fire or flood can stop the business. We claim for the damage and '
               'the income you lose.'],
     'areas': ['Nottingham', 'West Bridgford', 'Beeston', 'Mansfield', 'Newark', 'Leicester', 'Loughborough',
               'Hinckley', 'Market Harborough', 'Derby', 'Burton upon Trent', 'Belper', 'Chesterfield',
               'Northampton', 'Kettering', 'Lincoln'],
     'claims': [('flood', 'River flooding',
                 'We manage flood claims from emergency drying to final settlement, including alternative '
                 'accommodation.',
                 'flood.html'),
                ('subsidence', 'Subsidence',
                 'We manage subsidence claims through investigation, monitoring and repair.',
                 'subsidence.html'),
                ('briefcase', 'Warehouses and business interruption',
                 'Stock, equipment and lost income. We make sure your business claim is complete.',
                 'bi.html'),
                ('fire', 'Fire',
                 'We arrange emergency help and prepare a complete claim for the building and contents.',
                 'fire.html')],
     'faqs': [('Which parts of the East Midlands do you cover?',
               '<p>All of it, including Nottinghamshire, Leicestershire, Derbyshire, Northamptonshire and '
               'Lincolnshire.</p>'),
              ('My insurer has offered less than I expected. Can you help?',
               '<p>Yes. We regularly take on claims after an offer has been made. We\'ll review it and tell you '
               'honestly whether we think it can be improved.</p>')]},

    # ------------------------------------------------------------------ North
    {'key': 'liverpool.html',
     'route': 'loss-assessors-liverpool/',
     'group': 'The North',
     'place': 'Liverpool and Merseyside',
     'short': 'Liverpool',
     'title': 'Loss Assessors in Liverpool & Merseyside | ICC Loss Assessors',
     'desc': 'Independent loss assessors covering Liverpool, the Wirral and Merseyside from our North West head '
             'office. Fire, flood, escape of water and landlord claims. No win, no fee.',
     'h1': 'Loss assessors in <span>Liverpool and Merseyside</span>',
     'lead': 'Our head office in Hale is under an hour from Liverpool, so homes and businesses across Merseyside '
             'have an experienced loss assessor close at hand.',
     'image': ('landlord-flats', 'A red-brick Victorian block of flats'),
     'intro': ['Your insurer has a loss adjuster working for it. We work for you. We take over the claim and '
               'negotiate the best possible settlement.',
               'Liverpool has a large number of rented homes, student lets and houses in multiple occupation, '
               'many in older Victorian buildings. When they\'re damaged, landlords face repairs, tenants who '
               'need rehousing and lost rent. We handle all of it.',
               'We also help homeowners across Merseyside and businesses from the city centre to the docks.'],
     'areas': ['Liverpool city centre', 'Anfield', 'Allerton', 'Wavertree', 'Woolton', 'Crosby', 'Bootle',
               'Southport', 'Formby', 'Birkenhead', 'Wallasey', 'West Kirby', 'St Helens', 'Widnes', 'Runcorn',
               'Prescot'],
     'claims': [('key', 'Landlords, HMOs and student lets',
                 'We handle the claim and the repairs, and claim for the rent you lose.',
                 'landlords.html'),
                ('droplet', 'Escape of water',
                 'Leaks in older buildings and flats can cause widespread damage. We claim the full cost.',
                 'escape.html'),
                ('fire', 'Fire',
                 'We arrange emergency help and prepare a complete claim.',
                 'fire.html'),
                ('briefcase', 'Businesses',
                 'Damage to premises and stock, plus the income you lose while you recover.',
                 'bi.html')],
     'faqs': [('How quickly can you get to Liverpool?',
               '<p>Our head office in Hale, near Altrincham, is under an hour away. Call us and we\'ll arrange a '
               'visit as soon as we can.</p>'),
              ('I\'m a landlord with a damaged HMO. Can you help?',
               '<p>Yes. We handle claims for HMOs and other lets, including the repairs, the tenants and the rent '
               'you lose. <a href="landlords.html">Read about landlord claims</a>.</p>')]},
    {'key': 'lancashire.html',
     'route': 'loss-assessors-lancashire/',
     'group': 'The North',
     'place': 'Lancashire',
     'short': 'Lancashire',
     'title': 'Loss Assessors in Lancashire | Preston, Blackpool & Lancaster | ICC',
     'desc': 'Independent loss assessors covering Lancashire from our North West head office: Preston, Blackpool, '
             'Lancaster, Blackburn and Burnley. Fire, flood and business claims. No win, no fee.',
     'h1': 'Loss assessors <span>in Lancashire</span>',
     'lead': 'From Preston and Blackpool to Lancaster and the Pennine towns, our North West team will handle your '
             'insurance claim and fight for the full settlement.',
     'image': ('manchester-street', 'A busy street in a North West city'),
     'intro': ['Your insurer\'s loss adjuster works for your insurer. We\'re on your side. We prepare, present and '
               'negotiate your claim so you get everything you\'re entitled to.',
               'Rivers across Lancashire have flooded homes and businesses in recent years, and many towns have '
               'older stone terraces and former mill buildings that need the right repairs.',
               'On the coast, hotels, guest houses and hospitality businesses can lose valuable trade after a fire '
               'or flood. We claim for the income you lose as well as the damage.'],
     'areas': ['Preston', 'Blackpool', 'Lytham St Annes', 'Fleetwood', 'Lancaster', 'Morecambe', 'Blackburn',
               'Burnley', 'Accrington', 'Chorley', 'Leyland', 'Ormskirk', 'Clitheroe', 'Nelson', 'Rossendale',
               'Garstang'],
     'claims': [('flood', 'Flood',
                 'We manage flood claims from drying out to settlement, including alternative accommodation.',
                 'flood.html'),
                ('briefcase', 'Hotels and hospitality',
                 'Damage, lost bookings and business interruption. We make sure your claim is complete.',
                 'bi.html'),
                ('home', 'Older stone and terraced homes',
                 'We make sure repairs are like for like, with the right materials.',
                 'home-claims.html'),
                ('fire', 'Fire',
                 'We arrange emergency help and prepare a complete claim.',
                 'fire.html')],
     'faqs': [('Do you cover the whole of Lancashire?',
               '<p>Yes. Our head office team in Hale covers the whole of Lancashire and the North West.</p>'),
              ('My hotel has been damaged. Can I claim for lost bookings?',
               '<p>If your policy includes business interruption cover, yes. We calculate the income you lose and '
               'claim it alongside the damage.</p>')]},
    {'key': 'yorkshire.html',
     'route': 'loss-assessors-yorkshire/',
     'group': 'The North',
     'place': 'Yorkshire',
     'short': 'Yorkshire',
     'title': 'Loss Assessors in Yorkshire | Leeds, York, Sheffield & Hull | ICC',
     'desc': 'Independent loss assessors covering Yorkshire: Leeds, Sheffield, York, Hull, Bradford and beyond. '
             'Fire, flood, storm and business claims. No win, no fee.',
     'h1': 'Loss assessors <span>in Yorkshire</span>',
     'lead': 'From Leeds and Sheffield to York, Hull and the Dales, our northern team makes sure your insurance '
             'claim is handled by someone on your side.',
     'image': ('storm-rain', 'Heavy rain falling on a street'),
     'intro': ['After a fire, flood or major leak, your insurer appoints a loss adjuster to look after its side. '
               'We look after yours, handling the whole claim from start to finish.',
               'Yorkshire knows flooding. York, Leeds, Hull and towns along the county\'s rivers have all seen '
               'serious floods, and heavy rain can overwhelm drains anywhere. Flood claims are complicated, and '
               'drying out and repairs can take months.',
               'Many homes are traditional stone or brick terraces, and many businesses are in older mill and '
               'industrial buildings. We make sure the repairs are done properly and fully paid for.'],
     'areas': ['Leeds', 'Sheffield', 'York', 'Hull', 'Bradford', 'Wakefield', 'Huddersfield', 'Halifax',
               'Harrogate', 'Doncaster', 'Rotherham', 'Barnsley', 'Scarborough', 'Whitby', 'Skipton', 'Selby'],
     'claims': [('flood', 'River and surface water flooding',
                 'We manage flood claims from emergency drying to final settlement, including alternative '
                 'accommodation.',
                 'flood.html'),
                ('home', 'Stone and period properties',
                 'Like-for-like repairs need the right materials. We make sure your claim pays for them.',
                 'home-claims.html'),
                ('briefcase', 'Business interruption',
                 'We claim for the income you lose while your business recovers.',
                 'bi.html'),
                ('storm', 'Storm damage',
                 'Roofs, chimneys and outbuildings. We challenge wear and tear arguments.',
                 'storm.html')],
     'faqs': [('Do you cover the whole of Yorkshire?',
               '<p>Yes. We cover North, West, South and East Yorkshire. Call us and we\'ll arrange a visit.</p>'),
              ('My home has flooded before. Is a second claim harder?',
               '<p>It can be, especially if your cover or terms have changed. We check your policy and make sure '
               'the claim is presented properly.</p>')]},

    # ------------------------------------------------------------------ Wales
    {'key': 'wales.html',
     'route': 'loss-assessors-wales/',
     'group': 'Wales',
     'place': 'Wales',
     'short': 'Wales',
     'title': 'Loss Assessors in Wales | Cardiff, Swansea & Newport | ICC',
     'desc': 'Independent loss assessors covering Wales: Cardiff, Swansea, Newport and beyond. Storm, flood, fire '
             'and escape of water claims. No win, no fee.',
     'h1': 'Loss assessors <span>in Wales</span>',
     'lead': 'From Cardiff and Swansea to the valleys and the coast, our team will handle your insurance claim and '
             'fight for everything you\'re entitled to.',
     'image': ('storm-chimney', 'A house roof with a chimney stack blown down in a storm'),
     'intro': ['Your insurer has a loss adjuster looking after its side of the claim. We look after yours. We '
               'prepare, present and negotiate the claim so nothing is missed.',
               'Storms coming in off the Atlantic can damage roofs and chimneys across Wales, and rivers in South '
               'Wales and the valleys have flooded homes and businesses in recent years.',
               'Many homes are stone terraces and cottages with slate roofs, and the coast has a large number of '
               'holiday lets. We make sure repairs are like for like and that lost income is claimed too.'],
     'areas': ['Cardiff', 'Swansea', 'Newport', 'Barry', 'Bridgend', 'Pontypridd', 'Merthyr Tydfil',
               'Caerphilly', 'Neath', 'Port Talbot', 'Llanelli', 'Carmarthen', 'Aberystwyth', 'Wrexham',
               'Pembrokeshire', 'North Wales coast'],
     'claims': [('storm', 'Storm damage',
                 'We evidence storm damage properly and challenge wear and tear arguments.',
                 'storm.html'),
                ('flood', 'Flooding',
                 'We manage flood claims from drying out to settlement, including alternative accommodation.',
                 'flood.html'),
                ('key', 'Holiday lets and landlords',
                 'We claim for the damage and the bookings or rent you lose.',
                 'landlords.html'),
                ('droplet', 'Escape of water',
                 'Leaks and burst pipes often cause more damage than first appears. We claim the full cost.',
                 'escape.html')],
     'faqs': [('Do you cover the whole of Wales?',
               '<p>Yes. We cover South, West, Mid and North Wales. Call us and we\'ll talk about your claim.</p>'),
              ('My insurer has rejected my storm claim. Can you help?',
               '<p>Often, yes. We look at the evidence, the weather records and your policy wording, and challenge '
               'the decision where it\'s wrong. <a href="a-rejected.html">Read about rejected claims</a>.</p>')]},
]

TEAM_LOCATIONS = _TEAM_LOCATIONS


# We cover these areas from our offices; we don't claim a base in each one.
_WORDING = [
    ("Our team includes loss assessors in Scotland, so homeowners", "We cover the whole of Scotland, so homeowners"),
    ("Our team includes loss assessors in Scotland, so we can inspect", "We cover the whole of Scotland, so we can inspect"),
    ("Yes. Our team includes loss assessors in Scotland, and we cover the whole country, including",
     "Yes. We cover the whole of Scotland, including"),
    ("Yes. Our team includes loss assessors in Scotland and we cover the whole country, including the",
     "Yes. We cover the whole of Scotland, including the"),
    ("Our team includes loss assessors in Scotland who cover Glasgow and the whole of the west of Scotland.",
     "We cover Glasgow and the whole of the west of Scotland, along with the rest of the UK."),
    ("Do you have loss assessors in Glasgow?", "Do you cover Glasgow?"),
    ("our Scotland team will handle your insurance claim", "we'll handle your insurance claim"),
    ("our Scotland team makes sure", "we make sure"),
    ("Our Scotland team covers", "We cover"),
    ("Independent loss assessors with a team member in Suffolk, covering", "Independent loss assessors covering"),
    ("Our team includes a loss assessor in Suffolk, so homeowners, landlords and businesses across the county have a local expert",
     "We cover the whole of Suffolk, so homeowners, landlords and businesses across the county have an expert"),
    ("Do you have a loss assessor in Suffolk?", "Do you cover the whole of Suffolk?"),
    ("Yes. Our team includes a loss assessor in Suffolk, covering the whole county.",
     "Yes. We cover the whole county, from Ipswich to the coast."),
    ("our East Anglia loss assessor will handle", "we'll handle"),
    ("Our East Anglia loss assessor covers", "We cover"),
    ("Independent loss assessors with a team member in Birmingham, covering the West Midlands.",
     "Independent loss assessors covering Birmingham and the West Midlands."),
    ("Our team includes a loss assessor in Birmingham, so homes and businesses across the West Midlands",
     "We cover Birmingham and the whole of the West Midlands, so homes and businesses across the region"),
    ("Do you have a loss assessor in Birmingham?", "Do you cover Birmingham and the West Midlands?"),
    ("Yes. Our team includes a loss assessor in Birmingham covering the West Midlands.",
     "Yes. We cover Birmingham, the Black Country, Coventry and the whole of the West Midlands."),
    ("Our Midlands team covers", "We cover"),
    ("our northern team makes sure", "we make sure"),
]


def _fix(v):
    if isinstance(v, str):
        for a, b in _WORDING:
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [_fix(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_fix(x) for x in v)
    if isinstance(v, dict):
        return {k: _fix(x) for k, x in v.items()}
    return v


REGIONS = [_fix(r) for r in REGIONS]
