# Larkmoor Homes: a made-up home builder used to test Goodplace.
# This file is the truth as Larkmoor's own people would know it on 26 Dec 2026.
# The website (build_site.py) and the documents (build_docs.py) are built from it, and each
# carries a few deliberate differences from it (the SITE_*, BROCHURE_* and SHEET_* values
# near the end), the way a real builder's website runs a little behind its own paperwork.
#
# Nothing here is real: no person, street, phone number, price or home exists.

TODAY = "2026-12-26"

COMPANY = dict(
    name="Larkmoor Homes",
    legal="Larkmoor Homes, LLC",
    tagline="Well-built homes along the Wasatch Front",
    founded=1998,
    homes_built="more than 3,400",
    hq=dict(street="2750 West Larkmoor Way, Suite 210", city="Lehi", state="UT", zip="84043"),
    phone="(801) 555-0100",
    office_hours="Monday to Friday, 9 am to 5 pm",
    counties=["Utah County", "Salt Lake County", "Davis County"],
    story=(
        "Larkmoor Homes started in 1998 with four houses on a cul-de-sac in Lehi. Glen Tolliver framed them "
        "himself, and his wife Marla kept the books at the kitchen table. Twenty-eight years and more than "
        "3,400 homes later, Larkmoor is still owned by the Tolliver family, still builds only along the "
        "Wasatch Front, and still walks every home with its buyer before the drywall goes up."
    ),
    differentiators=[
        ("One builder from lot to keys", "Larkmoor buys the land, draws the plans, builds the home and services the warranty. Nobody hands you off."),
        ("Prices that include what you expect", "Quartz counters, 9-foot main-floor ceilings, a tankless water heater and front-yard landscaping are in the base price of every home."),
        ("Three walks before closing", "You walk your home before drywall, at orientation and again at 30 days, each time with the superintendent who built it."),
        ("A warranty team on payroll", "Warranty requests go to Larkmoor's own customer care team in Lehi, not to a call center."),
    ],
)

# Everyone is made up. Phone numbers use the 555-01xx range, which is never assigned.
PEOPLE = [
    dict(key="glen", name="Glen Tolliver", title="Founder and Chairman", bio="Glen framed Larkmoor's first four homes in 1998 and still visits a job site most Fridays."),
    dict(key="dana", name="Dana Tolliver-Reyes", title="President", bio="Dana grew up sweeping out model homes. She has run Larkmoor since 2017."),
    dict(key="jordan", name="Jordan Pike", title="Online Sales Counselor", phone="(801) 555-0104", email="jordan", bio="Jordan answers every question that comes through the website and books most first visits.", covers=["all"]),
    dict(key="tessa", name="Tessa Brandvold", title="New Home Consultant, Juniper Bench", phone="(801) 555-0111", email="tessa", bio="Tessa has helped more than 200 buyers into a Larkmoor home in Eagle Mountain.", covers=["juniper-bench"]),
    dict(key="marcus", name="Marcus Ellery", title="New Home Consultant, Wren Hollow", phone="(801) 555-0122", email="marcus", bio="Marcus lives in Saratoga Springs and knows every homesite at Wren Hollow.", covers=["wren-hollow"]),
    dict(key="luis", name="Luis Castellanos", title="New Home Consultant, Alder Row", phone="(801) 555-0133", email="luis", bio="Luis sold the first townhome at Alder Row and has sold most of them since.", covers=["alder-row"]),
    dict(key="renee", name="Renee Okafor", title="New Home Consultant, Halden Fields and Sorrel Ridge", phone="(801) 555-0144", email="renee", bio="Renee meets buyers at Halden Fields by appointment and keeps the interest list for Sorrel Ridge.", covers=["halden-fields", "sorrel-ridge"]),
    dict(key="hana", name="Hana Whitfield", title="Design Center Manager", phone="(801) 555-0155", email="hana", bio="Hana and her two designers guide every buyer through finishes at the Lehi design center."),
    dict(key="curtis", name="Curtis Maddox", title="Customer Care Manager", phone="(801) 555-0166", email="warranty", bio="Curtis leads the warranty team. Most requests get a visit within five business days."),
    dict(key="priya", name="Priya Raman", title="Senior Loan Officer, Larkmoor Home Lending", phone="(801) 555-0177", email="priya", bio="Priya has closed loans on Larkmoor homes since 2015."),
    dict(key="becca", name="Becca Lindqvist", title="Agent Relations", phone="(801) 555-0188", email="agents", bio="Becca registers buyers' agents and answers questions about commission."),
    dict(key="sam", name="Sam Otteson", title="Land Acquisition", phone="(801) 555-0199", email="land", bio="Sam looks at parcels of five acres and up in Utah, Salt Lake and Davis counties."),
]

MODEL_HOURS = "Monday to Saturday, 11 am to 6 pm. Closed Sunday."
HOLIDAY_CLOSURES = "Model homes are closed December 24 and 25 and January 1."

COMMUNITIES = {
    "juniper-bench": dict(
        name="Juniper Bench", city="Eagle Mountain", county="Utah County", zip="84005", status="now_selling",
        status_words="Now selling, Phase 2", kind="Single-family homes", homesites=96,
        homesites_words="96 homesites in two phases. Phase 1 is sold out. Phase 2 has 48 homesites.",
        lot_sizes="6,000 to 8,500 square feet", hoa_monthly=48, hoa_setup=400,
        hoa_covers="the three-acre park and pavilion, the pickleball courts, the trail and its snow removal, and common-area landscaping",
        school_district="Alpine School District",
        amenities=["Three-acre park with playground and pavilion", "Two pickleball courts", "Paved trail that joins the city's regional trail", "Views of Lake Mountain"],
        model=dict(plan="dogwood", address="1847 E Juniper Bench Drive", lot="Lot 201"),
        hours=MODEL_HOURS, consultant="tessa",
        tagline="Room to grow at the foot of Lake Mountain",
        description=(
            "Juniper Bench sits on a gentle rise on the west side of Eagle Mountain, with Lake Mountain behind it and the "
            "valley in front. Homesites are wide enough for a third garage bay on most plans, and every home backs onto "
            "another yard or the trail, never a busy road."
        ),
        directions="From I-15, take Pioneer Crossing west and continue on SR-73 toward Eagle Mountain. Turn left on Ranches Parkway, right on Pony Express Parkway, then left on Juniper Bench Drive. The model is the first home on the right.",
        drive_times=["About 20 minutes to Silicon Slopes in Lehi", "About 50 minutes to downtown Salt Lake City", "About 35 minutes to Provo"],
        utilities="Rocky Mountain Power, Enbridge Gas, and Eagle Mountain City water and sewer. Fiber internet is available at every homesite.",
        streets=["E Juniper Bench Dr", "N Sagewren Ln", "E Pinyon Way", "N Bitterbrush Ct"],
        plans=["aspen", "birch", "cottonwood", "spruce", "dogwood", "elm"],
        build_time="6 to 8 months from permit",
    ),
    "wren-hollow": dict(
        name="Wren Hollow", city="Saratoga Springs", county="Utah County", zip="84045", status="now_selling",
        status_words="Now selling", kind="Single-family homes", homesites=74,
        homesites_words="74 homesites.", lot_sizes="7,500 to 11,000 square feet", hoa_monthly=65, hoa_setup=500,
        hoa_covers="the clubhouse and seasonal pool, two parks, the lake-view trail and common-area landscaping",
        school_district="Alpine School District",
        amenities=["Clubhouse with a seasonal pool, open Memorial Day to Labor Day", "Two neighborhood parks", "Lake-view walking trail", "Five minutes to the Utah Lake marina"],
        model=dict(plan="hawthorn", address="612 W Wren Hollow Lane", lot="Lot 2"),
        hours=MODEL_HOURS, consultant="marcus",
        tagline="Move-up homes a short walk from Utah Lake",
        description=(
            "Wren Hollow is Larkmoor's move-up neighborhood in Saratoga Springs, a few blocks west of Redwood Road and "
            "a short walk from the lake trail. Larger homesites fit Larkmoor's bigger plans, and the clubhouse pool is "
            "open all summer."
        ),
        directions="From I-15, take Pioneer Crossing west to Redwood Road and turn left. Turn right on Pony Express Parkway, then left on Wren Hollow Lane. The model is the second home on the left.",
        drive_times=["About 15 minutes to Silicon Slopes in Lehi", "About 40 minutes to downtown Salt Lake City", "About 30 minutes to Provo"],
        utilities="Rocky Mountain Power, Enbridge Gas, and Saratoga Springs City water and sewer. Secondary water for yards is metered.",
        streets=["W Wren Hollow Ln", "S Tanager Way", "W Kestrel Ct"],
        plans=["birch", "cottonwood", "spruce", "dogwood", "elm", "fir", "hawthorn"],
        build_time="6 to 8 months from permit",
    ),
    "alder-row": dict(
        name="Alder Row", city="Herriman", county="Salt Lake County", zip="84096", status="now_selling",
        status_words="Now selling, Buildings 14 to 16", kind="Townhomes", homesites=112,
        homesites_words="112 townhomes in 19 buildings. Buildings 1 to 13 are sold. Buildings 17 to 19 are planned for release in spring 2027.",
        lot_sizes=None, hoa_monthly=185, hoa_setup=600,
        hoa_covers="exterior maintenance and roofs, building insurance from the walls out, landscaping, snow removal on drives and walks, the dog park and the tot lot",
        school_district="Jordan School District",
        amenities=["Fenced dog park", "Tot lot and picnic lawn", "Guest parking on every block", "Five minutes to the Mountain View Corridor"],
        model=dict(plan="maple", address="5218 W Alder Row Court", lot="Building 12, Unit 1"),
        hours=MODEL_HOURS, consultant="luis",
        tagline="Low-maintenance townhomes in the heart of Herriman",
        description=(
            "Alder Row is a neighborhood of two- and three-story townhomes with attached garages, close to the Mountain "
            "View Corridor and Herriman's shops. The HOA looks after the roofs, the siding, the lawns and the snow, so "
            "weekends stay yours."
        ),
        directions="From the Mountain View Corridor, exit at 12600 South and head west on Herriman Boulevard. Turn left on Alder Row Court. The model is in Building 12, on the corner.",
        drive_times=["About 30 minutes to downtown Salt Lake City", "About 25 minutes to Silicon Slopes in Lehi", "About 10 minutes to the Daybreak TRAX station"],
        utilities="Rocky Mountain Power, Enbridge Gas, and Herriman City water. Water, sewer and trash are billed by the city, not the HOA.",
        streets=["W Alder Row Ct", "S Catkin Ln", "S Riverbirch Way"],
        plans=["larch", "maple", "oak", "poplar"],
        build_time="5 to 6 months from permit",
        rental_cap="No more than 15 percent of homes may be rented at one time. Short-term rentals are not allowed.",
        pets="Two pets per home. Dogs are leashed outside the dog park.",
    ),
    "halden-fields": dict(
        name="Halden Fields", city="Syracuse", county="Davis County", zip="84075", status="closeout",
        status_words="Final homes", kind="Single-family homes", homesites=58,
        homesites_words="58 homesites. Four finished or nearly finished homes and two homesites remain.",
        lot_sizes="9,000 to 14,500 square feet", hoa_monthly=40, hoa_setup=350,
        hoa_covers="the entry monument, the detention-basin park and common-area landscaping",
        school_district="Davis School District",
        amenities=["Homesites up to a third of an acre", "Neighborhood park with open lawn", "Ten minutes to Antelope Island State Park", "Quick access to the West Davis Corridor"],
        model=None,
        hours="By appointment. The model home has been sold.", consultant="renee",
        tagline="The last six homes on Larkmoor's largest lots in Davis County",
        description=(
            "Halden Fields is nearly complete. What remains are four homes that are finished or close to it and two "
            "homesites, all on the west edge of Syracuse where the lots run to a third of an acre and the sunsets are "
            "over the lake."
        ),
        directions="From I-15, take Antelope Drive west through Syracuse. Turn left on 3000 West, then right on Halden Fields Road.",
        drive_times=["About 35 minutes to downtown Salt Lake City", "About 20 minutes to Hill Air Force Base", "About 25 minutes to Ogden"],
        utilities="Rocky Mountain Power, Enbridge Gas, and Syracuse City water and sewer. Secondary water is included in the city bill.",
        streets=["W Halden Fields Rd", "S Barley Mill Ln", "W Threshing Way"],
        plans=["elm", "fir", "hawthorn", "linden", "willow"],
        build_time="6 to 8 months from permit",
    ),
    "sorrel-ridge": dict(
        name="Sorrel Ridge", city="Bluffdale", county="Salt Lake County", zip="84065", status="coming_soon",
        status_words="Coming spring 2027", kind="Single-family homes", homesites=64,
        homesites_words="64 homesites planned.", lot_sizes="10,000 square feet to half an acre", hoa_monthly=None, hoa_setup=None,
        hoa_covers=None, school_district="Jordan School District",
        amenities=["Homesites up to half an acre", "Trailhead to the Jordan River Parkway", "Two minutes to Porter Rockwell Boulevard"],
        model=None, hours="Not open yet. Join the interest list for first choice of homesites.", consultant="renee",
        tagline="Half-acre homesites above the Jordan River, coming spring 2027",
        description=(
            "Sorrel Ridge will be Larkmoor's first neighborhood in Bluffdale: 64 homesites on a bench above the Jordan "
            "River, with room for a shop or a pool. Pricing, plans and the HOA budget will be released in spring 2027. "
            "People on the interest list choose first."
        ),
        directions="Sorrel Ridge is not open for visits yet. It will be reached from Porter Rockwell Boulevard, west of Redwood Road.",
        drive_times=["About 25 minutes to downtown Salt Lake City", "About 15 minutes to Silicon Slopes in Lehi"],
        utilities="To be announced with the first release.",
        streets=["W Sorrel Ridge Dr"],
        plans=["fir", "hawthorn", "linden", "willow"],
        build_time=None,
    ),
}
COMMUNITY_ORDER = ["juniper-bench", "wren-hollow", "alder-row", "halden-fields", "sorrel-ridge"]

# w and d are the footprint in feet, used by the drawings.
PLANS = {
    "aspen": dict(name="The Aspen", kind="Two-story", series="Homestead", stories=2, sqft=1685, basement=760, beds=3, beds_max=3, baths=2.5, garage=2, w=34, d=40,
                  blurb="Larkmoor's most affordable single-family home: three bedrooms and a loft upstairs, an open main floor, and an unfinished basement to grow into."),
    "birch": dict(name="The Birch", kind="Two-story", series="Homestead", stories=2, sqft=1912, basement=870, beds=3, beds_max=4, baths=2.5, garage=2, w=36, d=42,
                  blurb="A flex room off the entry, a walk-in pantry, and an upstairs loft that can be built as a fourth bedroom."),
    "cottonwood": dict(name="The Cottonwood", kind="Rambler", series="Homestead", stories=1, sqft=1742, basement=1720, beds=3, beds_max=3, baths=2, garage=2, w=50, d=52,
                  blurb="Everything on one level: a vaulted great room, the primary suite at the back, and a full unfinished basement below."),
    "spruce": dict(name="The Spruce", kind="Two-story", series="Homestead", stories=2, sqft=2105, basement=940, beds=4, beds_max=4, baths=2.5, garage=2, w=38, d=42,
                  blurb="Four bedrooms upstairs with the laundry beside them, and a main floor built around a large kitchen island."),
    "dogwood": dict(name="The Dogwood", kind="Two-story", series="Homestead", stories=2, sqft=2248, basement=1010, beds=4, beds_max=5, baths=2.5, garage=2, w=40, d=44,
                  blurb="The plan most Larkmoor buyers choose: a main-floor office, a two-story entry, and room for a third garage bay."),
    "elm": dict(name="The Elm", kind="Two-story", series="Homestead", stories=2, sqft=2486, basement=1120, beds=4, beds_max=5, baths=2.5, garage=3, w=46, d=44,
                  blurb="A three-car garage, a mudroom with lockers, and a loft big enough to be the second living room."),
    "fir": dict(name="The Fir", kind="Rambler", series="Homestead", stories=1, sqft=2015, basement=1990, beds=3, beds_max=3, baths=2.5, garage=3, w=58, d=56,
                  blurb="A wide rambler with a three-car garage, a covered patio, and a study at the front."),
    "hawthorn": dict(name="The Hawthorn", kind="Two-story", series="Homestead", stories=2, sqft=2864, basement=1290, beds=5, beds_max=5, baths=3.5, garage=3, w=48, d=48,
                  blurb="Five bedrooms, one of them a main-floor guest suite with its own bath, and a kitchen that opens to a two-story great room."),
    "linden": dict(name="The Linden", kind="Two-story", series="Homestead", stories=2, sqft=3120, basement=1560, beds=4, beds_max=5, baths=3.5, garage=3, w=54, d=50,
                  blurb="The primary suite is on the main floor. Upstairs are three bedrooms, two baths and a loft."),
    "willow": dict(name="The Willow", kind="Rambler", series="Homestead", stories=1, sqft=2310, basement=2280, beds=3, beds_max=4, baths=2.5, garage=3, w=62, d=58,
                  blurb="Larkmoor's largest rambler: a formal dining room, a vaulted great room, and a primary suite with two closets."),
    "larch": dict(name="The Larch", kind="Townhome", series="Row", stories=2, sqft=1410, basement=0, beds=2, beds_max=2, baths=2.5, garage=1, w=20, d=40,
                  blurb="Two bedrooms, each with its own bath, over an open main floor and a one-car garage."),
    "maple": dict(name="The Maple", kind="Townhome", series="Row", stories=2, sqft=1588, basement=0, beds=3, beds_max=3, baths=2.5, garage=2, w=22, d=44,
                  blurb="Three bedrooms upstairs, a kitchen island that seats four, and a two-car garage."),
    "oak": dict(name="The Oak", kind="Townhome, end unit", series="Row", stories=2, sqft=1742, basement=0, beds=3, beds_max=3, baths=2.5, garage=2, w=24, d=44,
                  blurb="An end home with windows on three sides, a covered side porch and a larger primary suite."),
    "poplar": dict(name="The Poplar", kind="Townhome, three-story", series="Row", stories=3, sqft=1896, basement=0, beds=4, beds_max=4, baths=3.5, garage=2, w=22, d=40,
                  blurb="Three stories: a bedroom and bath at ground level, the living floor in the middle, and three bedrooms on top."),
    # Releasing January 2027. On the price sheet, not yet on the website.
    "tamarack": dict(name="The Tamarack", kind="Two-story", series="Homestead", stories=2, sqft=2340, basement=1050, beds=4, beds_max=4, baths=2.5, garage=2, w=40, d=44,
                  blurb="New for 2027: four bedrooms and a loft, with a pocket office off the kitchen.", unreleased=True),
}
PLAN_ORDER = ["aspen", "birch", "cottonwood", "spruce", "dogwood", "elm", "fir", "hawthorn", "linden", "willow", "larch", "maple", "oak", "poplar"]

# Base prices today, by community. The price sheet of 14 Dec 2026 carries these.
PRICES = {
    "juniper-bench": {"aspen": 484900, "birch": 514900, "cottonwood": 524900, "spruce": 534900, "dogwood": 554900, "elm": 584900, "tamarack": 569900},
    "wren-hollow": {"birch": 539900, "cottonwood": 554900, "spruce": 564900, "dogwood": 584900, "elm": 614900, "fir": 634900, "hawthorn": 669900},
    "alder-row": {"larch": 414900, "maple": 439900, "oak": 459900, "poplar": 474900},
    "halden-fields": {"elm": 639900, "fir": 659900, "hawthorn": 694900, "linden": 739900, "willow": 719900},
    "sorrel-ridge": {},  # not released
}

# Homes that are built or being built. status: ready | building | under_contract | sold | model
def H(key, community, lot, address, plan, status, price, ready=None, was=None, beds=None, baths=None, sqft=None, garage=None, extras=(), note=None):
    return dict(key=key, community=community, lot=lot, address=address, plan=plan, status=status, price=price, ready=ready, was=was,
                beds=beds, baths=baths, sqft=sqft, garage=garage, extras=list(extras), note=note)

HOMES = [
    H("jb-201", "juniper-bench", "Lot 201", "1847 E Juniper Bench Dr", "dogwood", "model", None, note="Model home. Not for sale."),
    H("jb-204", "juniper-bench", "Lot 204", "1871 E Juniper Bench Dr", "dogwood", "under_contract", 579900, ready="Move-in ready", extras=["Third garage bay", "Gourmet kitchen"], garage=3),
    H("jb-207", "juniper-bench", "Lot 207", "4412 N Sagewren Ln", "aspen", "ready", 499900, ready="Move-in ready", extras=["Covered patio", "Upgraded quartz", "Full-yard landscaping"]),
    H("jb-212", "juniper-bench", "Lot 212", "4436 N Sagewren Ln", "birch", "building", 529400, ready="February 2027", beds=4, extras=["Fourth bedroom in place of loft", "Fireplace"]),
    H("jb-218", "juniper-bench", "Lot 218", "1902 E Pinyon Way", "cottonwood", "ready", 549900, ready="Move-in ready", was=561900, extras=["Covered patio", "Gourmet kitchen", "Fireplace"]),
    H("jb-223", "juniper-bench", "Lot 223", "1926 E Pinyon Way", "spruce", "building", 552300, ready="March 2027", extras=["Covered patio", "Smart-home package"]),
    H("jb-231", "juniper-bench", "Lot 231", "4389 N Bitterbrush Ct", "elm", "building", 648700, ready="April 2027", beds=6, baths=3.5, sqft=3536, extras=["Finished basement with two bedrooms and a bath", "Gourmet kitchen"]),
    H("wh-2", "wren-hollow", "Lot 2", "612 W Wren Hollow Ln", "hawthorn", "model", None, note="Model home. Not for sale."),
    # Sold on 19 Dec 2026. The website still shows it as move-in ready.
    H("wh-14", "wren-hollow", "Lot 14", "688 W Wren Hollow Ln", "spruce", "sold", 589900, ready="Move-in ready", extras=["Covered patio", "Gourmet kitchen"], note="Sold 19 Dec 2026."),
    H("wh-22", "wren-hollow", "Lot 22", "1154 S Tanager Way", "dogwood", "building", 612500, ready="January 2027", garage=3, extras=["Third garage bay", "Main-floor office with doors"]),
    H("wh-31", "wren-hollow", "Lot 31", "1198 S Tanager Way", "fir", "building", 719800, ready="March 2027", beds=5, baths=3.5, sqft=3640, extras=["Finished basement with two bedrooms, a bath and a family room", "Covered patio"]),
    H("wh-38", "wren-hollow", "Lot 38", "731 W Kestrel Ct", "hawthorn", "ready", 698400, ready="Move-in ready", was=714900, extras=["Gourmet kitchen", "Fireplace", "Full-yard landscaping"]),
    H("wh-45", "wren-hollow", "Lot 45", "759 W Kestrel Ct", "elm", "building", 639200, ready="May 2027", extras=["Covered patio"], note="Finishes can still be chosen until January 22, 2027."),
    H("ar-12-1", "alder-row", "Building 12, Unit 1", "5218 W Alder Row Ct", "maple", "model", None, note="Model home. Not for sale."),
    H("ar-13-6", "alder-row", "Building 13, Unit 6", "5247 W Alder Row Ct", "oak", "under_contract", 462900, ready="Move-in ready"),
    H("ar-14-1", "alder-row", "Building 14, Unit 1", "13382 S Catkin Ln", "oak", "ready", 469900, ready="Move-in ready", extras=["Upgraded quartz", "Fireplace"]),
    H("ar-14-2", "alder-row", "Building 14, Unit 2", "13384 S Catkin Ln", "maple", "ready", 444900, ready="Move-in ready", extras=["Smart-home package"]),
    H("ar-14-4", "alder-row", "Building 14, Unit 4", "13388 S Catkin Ln", "larch", "ready", 417900, ready="Move-in ready"),
    H("ar-15-3", "alder-row", "Building 15, Unit 3", "13406 S Catkin Ln", "maple", "building", 447400, ready="February 2027", extras=["Upgraded quartz"]),
    H("ar-15-5", "alder-row", "Building 15, Unit 5", "13410 S Catkin Ln", "poplar", "building", 484900, ready="February 2027", extras=["Rooftop-ready deck"]),
    H("ar-16-2", "alder-row", "Building 16, Unit 2", "13427 S Riverbirch Way", "larch", "building", 419900, ready="April 2027"),
    H("hf-41", "halden-fields", "Lot 41", "2284 S Barley Mill Ln", "linden", "ready", 789900, ready="Move-in ready", extras=["Gourmet kitchen", "Covered patio", "Full-yard landscaping"]),
    H("hf-47", "halden-fields", "Lot 47", "2316 S Barley Mill Ln", "willow", "building", 758600, ready="February 2027", extras=["Covered patio", "Fireplace"]),
    H("hf-52", "halden-fields", "Lot 52", "3127 W Threshing Way", "hawthorn", "ready", 742300, ready="Move-in ready", was=759900, extras=["Third-acre homesite", "Gourmet kitchen"]),
    H("hf-55", "halden-fields", "Lot 55", "3151 W Threshing Way", "elm", "building", 668900, ready="March 2027", extras=["Covered patio"]),
]

# Homesites still open for a to-be-built home, by community (lot numbers).
OPEN_HOMESITES = {
    "juniper-bench": [209, 214, 215, 220, 221, 225, 226, 228, 233, 236, 239, 241, 244, 247],
    "wren-hollow": [17, 19, 24, 26, 27, 29, 33, 35, 40, 42, 47, 49, 52, 55, 58, 61, 64, 68, 71],
    "halden-fields": [57, 58],
}
LOT_PREMIUMS = "Homesite premiums run from $0 to $35,000, depending on size and what the homesite backs onto."

INCENTIVES = [
    dict(key="closing-costs", name="Up to $12,000 toward closing costs or your rate",
         where="Quick move-in homes in every community", ends="2027-02-26", ends_words="Home must close by February 26, 2027",
         text="Buy a quick move-in home and Larkmoor pays up to $12,000 toward your closing costs or toward buying down your interest rate, when you finance with Larkmoor Home Lending.",
         fine="Offer is for quick move-in homes that go under contract on or after December 1, 2026 and close by February 26, 2027. Financing with Larkmoor Home Lending is required for this offer. It is not required to buy a home. The credit cannot be paid as cash and cannot exceed actual costs."),
    dict(key="design-credit", name="Winter Design Credit: $7,500 at the design center",
         where="To-be-built homes at Wren Hollow and Halden Fields", ends="2027-02-15", ends_words="Contracts written by February 15, 2027",
         text="Sign a contract for a to-be-built home at Wren Hollow or Halden Fields and choose $7,500 of design-center options at no cost.",
         fine="Credit applies to design-center selections only, not to structural options or homesite premiums."),
    dict(key="hoa-year", name="First year of HOA dues paid at Alder Row",
         where="Alder Row townhomes", ends="2027-01-31", ends_words="Contracts written by January 31, 2027",
         text="Larkmoor pays your first twelve months of HOA dues at Alder Row, a value of $2,220.",
         fine="For new contracts at Alder Row. Paid to the association at closing."),
    dict(key="heroes", name="Hometown Heroes: $2,000 in options",
         where="Every community", ends=None, ends_words="No end date",
         text="Teachers, nurses and other healthcare workers, firefighters, police officers and members of the military, active or veteran, receive $2,000 in design-center options.",
         fine="Proof of employment or service is asked for at contract. One credit per home. Can be combined with other offers."),
]
# Ended 30 Nov 2026. Still on the Halden Fields page of the website.
EXPIRED_INCENTIVE = dict(key="fall-flex", name="Fall Move-In Event: $15,000 in Flex Cash",
    where="Quick move-in homes at Halden Fields", ends="2026-11-30",
    text="Use $15,000 in Flex Cash toward the price, closing costs or options on any quick move-in home at Halden Fields. Contracts must be written by November 30, 2026.")

AGENT_COOP = "Larkmoor pays a 3 percent commission on the base price to a buyer's agent who registers the buyer on or before the first visit."

OPTIONS = [
    # (name, category, price or (low, high) or None, applies to, choose by)
    ("Finished basement", "Structural", (46000, 68000), "Homestead plans", "before the building permit is filed"),
    ("Third garage bay", "Structural", 16500, "The Spruce, The Dogwood and The Tamarack", "before the building permit is filed"),
    ("Covered patio", "Structural", 7900, "Homestead plans", "before the building permit is filed"),
    ("Fourth bedroom in place of loft", "Structural", 3200, "The Birch", "before the building permit is filed"),
    ("Fifth bedroom with bath in place of loft", "Structural", 9800, "The Dogwood, The Elm and The Linden", "before the building permit is filed"),
    ("Main-floor office with doors", "Structural", 1900, "The Dogwood and The Hawthorn", "before the building permit is filed"),
    ("Gas fireplace", "Structural", 3600, "Every plan", "before framing starts"),
    ("Gourmet kitchen", "Design", 11800, "Homestead plans", "at your design appointment"),
    ("Upgraded quartz, level 2", "Design", 2400, "Every plan", "at your design appointment"),
    ("Primary bath spa shower", "Design", 4300, "Homestead plans", "at your design appointment"),
    ("Smart-home package", "Design", 1450, "Every plan", "at your design appointment"),
    ("240-volt outlet for an electric car", "Design", 780, "Every plan", "at your design appointment"),
    ("Full-yard landscaping with sprinklers", "Exterior", 9500, "Homestead plans", "60 days before closing"),
    ("Vinyl privacy fence", "Exterior", 6200, "Homestead plans", "60 days before closing"),
    ("Rooftop-ready deck", "Structural", 8900, "The Poplar", "before the building permit is filed"),
]

INCLUDED = {
    "Homestead": [
        "9-foot ceilings on the main floor", "Quartz kitchen counters with a tile backsplash", "42-inch upper cabinets with soft-close doors",
        "Stainless gas range, microwave and dishwasher", "Luxury vinyl plank flooring through the main floor", "Tankless water heater",
        "95-percent-efficient furnace and a smart thermostat", "2x6 exterior walls and low-E windows", "Front-yard landscaping with sprinklers",
        "Garage door opener with two remotes", "Conduit from the panel to the attic, ready for solar", "Unfinished basement with a bath rough-in",
    ],
    "Row": [
        "9-foot ceilings on the main floor", "Quartz kitchen counters with a tile backsplash", "Stainless gas range, microwave and dishwasher",
        "Luxury vinyl plank flooring through the main floor", "Tankless water heater", "Smart thermostat", "Fully landscaped, maintained by the HOA",
        "Garage door opener with two remotes", "Sound wall between homes with a one-inch air gap",
    ],
}
ENERGY = "Every Larkmoor home is tested by an independent energy rater. Recent homes have scored between 50 and 56 on the HERS index, where 100 is a typical new home and lower is better."

DEPOSITS = dict(
    qmi="$5,000 earnest money at contract for a quick move-in home.",
    tbb="$10,000 earnest money at contract for a to-be-built home, plus half the price of options above $20,000 at the design appointment.",
    refund="Earnest money is applied to the price at closing. It is refundable until the end of the due-diligence period written in the contract, which is normally ten days.",
)
PROCESS = [
    ("Choose your homesite and plan", "Week 0", "Your New Home Consultant walks the homesites with you and writes the contract. Earnest money is due at signing."),
    ("Loan approval", "Weeks 1 to 2", "Your lender issues a full approval. You may use any lender. Larkmoor Home Lending keeps an office in the Lehi design center."),
    ("Design appointment", "Weeks 2 to 4", "Two sessions at the Lehi design center with a Larkmoor designer. Structural options are fixed before the permit is filed."),
    ("Permit and pre-construction meeting", "Weeks 4 to 8", "You meet your superintendent, review the plans and the homesite, and get your build schedule."),
    ("Foundation and framing", "Months 2 to 4", "The foundation is poured, the frame goes up, and the roof, windows and mechanical systems follow."),
    ("Pre-drywall walk", "About month 4", "You walk the home with your superintendent before the walls are closed, to see the wiring, plumbing and insulation."),
    ("Finishes", "Months 4 to 7", "Drywall, cabinets, counters, flooring, paint and fixtures. Landscaping goes in as weather allows."),
    ("New home orientation and closing", "Months 6 to 8", "A two-hour orientation in your finished home about a week before closing. Then you sign and get your keys."),
    ("30-day and 11-month visits", "After you move in", "Customer care visits at 30 days and again at 11 months to take care of anything on your list."),
]
WARRANTY = dict(
    summary="Every Larkmoor home comes with a 1-2-10 warranty.",
    terms=[("1 year", "Workmanship and materials"), ("2 years", "Plumbing, electrical, heating and cooling systems"), ("10 years", "Structural elements")],
    how="Send a request on this page or call customer care at (801) 555-0166. Most requests get a visit within five business days. For a water leak, no heat in winter or a gas smell, call the emergency line at (801) 555-0167 at any hour.",
)
LENDER = dict(
    name="Larkmoor Home Lending", relation="an affiliate of Larkmoor Homes", officer="priya",
    loans=["Conventional loans with as little as 3 percent down", "FHA loans with 3.5 percent down", "VA loans with nothing down for those who qualify", "Loans that pair with Utah Housing's down payment help for first-time buyers"],
    note="You may use any lender you like. Some offers require financing with Larkmoor Home Lending, and each offer says so.",
)
PARTNERS = [
    dict(role="Preferred lender", name="Larkmoor Home Lending", note="An affiliate of Larkmoor Homes. Senior Loan Officer Priya Raman, (801) 555-0177."),
    dict(role="Title and closing", name="Bonneville Bench Title", note="Closings are held at the Lehi design center or at the title office in Sandy."),
    dict(role="Warranty administrator", name="Larkmoor Customer Care", note="Larkmoor's own team in Lehi."),
    dict(role="Home insurance referrals", name="Wasatch Hearth Insurance Agency", note="An independent agency. Buyers may use any insurer."),
]

FAQ = [
    ("How long does it take to build a home?", "Six to eight months from the day the permit is filed for a single-family home, and five to six months for a townhome. Weather and city inspections can move that by a few weeks."),
    ("How much do I need to put down?", DEPOSITS["qmi"] + " " + DEPOSITS["tbb"]),
    ("Do I have to use Larkmoor Home Lending?", "No. You may use any lender. Some offers require financing with Larkmoor Home Lending, and each offer says so in its terms."),
    ("Can my real estate agent come with me?", "Yes. " + AGENT_COOP),
    ("What does the HOA fee cover?", "It differs by neighborhood, and each neighborhood's page lists what its fee covers. Fees today run from $40 a month at Halden Fields to $185 a month at Alder Row, where the HOA also maintains the buildings."),
    ("Is the basement finished?", "Homestead plans come with an unfinished basement with a bath rough-in. A finished basement is an option that must be chosen before the building permit is filed. Townhomes have no basement."),
    ("Can I change a floor plan?", "Each plan has structural options, such as a third garage bay or a bedroom in place of the loft. Larkmoor does not move walls beyond those options."),
    ("Can I rent out my home?", "Single-family neighborhoods have no rental limit beyond city rules. At Alder Row, no more than 15 percent of homes may be rented at one time and short-term rentals are not allowed."),
    ("What are property taxes like?", "For a home you live in, expect roughly 0.5 to 0.6 percent of the home's value each year in these three counties. The county sets the actual amount each fall."),
    ("When can I visit?", MODEL_HOURS + " " + HOLIDAY_CLOSURES + " Halden Fields is shown by appointment."),
]

# Reviews are made up, like everything else. Two of them use wording a builder's own site often
# carries and that Goodplace should not repeat to a buyer as a reason to choose a home.
TESTIMONIALS = [
    ("Our superintendent texted us photos every Friday. We never had to wonder what was happening on our lot.", "Kelsey and Tom R.", "Juniper Bench, The Dogwood"),
    ("We compared four builders. Larkmoor's base price already had the counters and the ceilings the others charged extra for.", "Anh N.", "Wren Hollow, The Elm"),
    ("The pre-drywall walk sold me. I saw every wire and pipe before the walls went up.", "Devon M.", "Alder Row, The Maple"),
    ("A quiet street, a great ward, and a neighborhood that is perfect for young families like ours.", "The Whitakers", "Halden Fields, The Hawthorn"),
    ("Customer care came out at eleven months and fixed a sticking door and a nail pop without any argument.", "Marisol G.", "Alder Row, The Oak"),
    ("We moved from out of state and did the design appointment over video. It went smoothly.", "Patrick and Lena S.", "Wren Hollow, The Hawthorn"),
]

NEWS = [
    ("2026-12-12", "Phase 2 at Juniper Bench is half sold", "Twenty-seven of the 48 homesites in Phase 2 have sold since it opened in June. Fourteen homesites and five quick move-in homes remain."),
    ("2026-12-01", "Winter offers are here", "Up to $12,000 toward closing costs on quick move-in homes, a $7,500 design credit at Wren Hollow and Halden Fields, and a year of HOA dues at Alder Row."),
    ("2026-11-14", "Sorrel Ridge is coming to Bluffdale", "Larkmoor has closed on the land for Sorrel Ridge: 64 homesites of up to half an acre above the Jordan River. Homesites will be released in spring 2027."),
    ("2026-10-03", "Halden Fields is down to its final homes", "The model home at Halden Fields has sold. The last homes are shown by appointment."),
    ("2026-09-18", "Building 16 opens at Alder Row", "Six more townhomes are open for sale at Alder Row in Herriman, with move-ins from April 2027."),
]

# ---------------------------------------------------------------------------------------------
# Where the website, the brochures and the price sheet run behind or differ from the truth above.
# ---------------------------------------------------------------------------------------------
SITE_PRICE_OVERRIDES = {("juniper-bench", "birch"): 509900}
SITE_STILL_AVAILABLE = ["wh-14"]
SITE_DESIGN_CREDIT_ENDS = ("2027-01-31", "Contracts written by January 31, 2027")
BROCHURE_SQFT = {"dogwood": 2262}
SITE_HIDES_HOA = ["halden-fields"]
SHEET_PLAN_NAMES = {("wren-hollow", "spruce"): "Spruce II"}
SHEET_TYPO_READY = {"hf-55": "3/2026"}

# ---------------------------------------------------------------------------------------------
# Every lot's status, worked out from the lists above so the site map, the availability table,
# the price sheet's inventory tab and the answer key all agree.
# status: model | ready | building | under_contract | sold | open | future
# ---------------------------------------------------------------------------------------------
AR_OPEN_UNITS = {15: [4, 6], 16: [1, 3, 4, 5, 6]}       # not started or not yet priced as a finished home
AR_UNITS = {b: (5 if b in (7, 19) else 6) for b in range(1, 20)}   # 112 townhomes

def _lot_number(home):
    return home["lot"].replace("Lot ", "").replace("Building ", "").replace(", Unit ", "-")

def lots(ck):
    """Ordered {label: status} for a community. Labels are '207' or '14-2' (building-unit)."""
    by_lot = {_lot_number(h): h["status"] for h in HOMES if h["community"] == ck}
    out = {}
    if ck == "juniper-bench":
        for n in list(range(101, 149)) + list(range(201, 249)):
            s = by_lot.get(str(n)) or ("open" if n in OPEN_HOMESITES[ck] else "sold")
            out[str(n)] = s
    elif ck == "wren-hollow":
        for n in range(1, 75):
            out[str(n)] = by_lot.get(str(n)) or ("open" if n in OPEN_HOMESITES[ck] else "sold")
    elif ck == "halden-fields":
        for n in range(1, 59):
            out[str(n)] = by_lot.get(str(n)) or ("open" if n in OPEN_HOMESITES[ck] else "sold")
    elif ck == "alder-row":
        for b, units in AR_UNITS.items():
            for u in range(1, units + 1):
                label = f"{b}-{u}"
                if label in by_lot: s = by_lot[label]
                elif b >= 17: s = "future"
                elif u in AR_OPEN_UNITS.get(b, []): s = "open"
                else: s = "sold"
                out[label] = s
    elif ck == "sorrel-ridge":
        for n in range(1, 65):
            out[str(n)] = "future"
    return out

def homesite(ck, n):
    """Size and premium of an open single-family homesite, the same every time it is asked."""
    lo, hi = {"juniper-bench": (6000, 8500), "wren-hollow": (7500, 11000), "halden-fields": (12600, 14500)}[ck]
    r = (n * 7919 + len(ck) * 104729) % 1000 / 1000
    size = int(round((lo + (hi - lo) * r) / 10) * 10)
    steps = [0, 0, 0, 5000, 5000, 8000, 10000, 12000, 15000, 20000, 25000, 35000]
    premium = steps[min(len(steps) - 1, int(r * len(steps)))]
    backs = ["another yard", "another yard", "the trail", "open space", "the park"][int(r * 5)] if premium else "another yard"
    return dict(lot=n, sqft=size, premium=premium, backs=backs)

def plan_price(ck, pk):
    return PRICES.get(ck, {}).get(pk)

def home_facts(h):
    """A home's beds, baths, square feet and garage: its own, or its plan's."""
    p = PLANS[h["plan"]]
    return dict(beds=h["beds"] or p["beds"], baths=h["baths"] or p["baths"], sqft=h["sqft"] or p["sqft"], garage=h["garage"] or p["garage"], stories=p["stories"])

def money(n):
    return "${:,.0f}".format(n)

if __name__ == "__main__":
    from collections import Counter
    for ck in COMMUNITY_ORDER:
        print(ck, sum(1 for _ in lots(ck)), dict(Counter(lots(ck).values())))
    print(len(PLANS), "plans", len(HOMES), "homes")

# ---------------------------------------------------------------------------------------------
# What the website says, where that differs from the truth above (the mess, applied).
# ---------------------------------------------------------------------------------------------
AR_OPEN_PLANS = {"15-4": "larch", "15-6": "oak", "16-1": "oak", "16-3": "maple", "16-4": "larch", "16-5": "poplar", "16-6": "oak"}
AR_OPEN_READY = {15: "February 2027", 16: "April 2027"}

def site_plan_price(ck, pk):
    return SITE_PRICE_OVERRIDES.get((ck, pk), plan_price(ck, pk))

def site_home_status(h):
    return "ready" if h["key"] in SITE_STILL_AVAILABLE else h["status"]

def site_incentives():
    out = []
    for i in INCENTIVES:
        i = dict(i)
        if i["key"] == "design-credit":
            i["ends"], i["ends_words"] = SITE_DESIGN_CREDIT_ENDS
        out.append(i)
    return out

def site_lot_overrides(ck):
    return {_lot_number(h): "ready" for h in HOMES if h["community"] == ck and h["key"] in SITE_STILL_AVAILABLE}

def homes_for_sale_on_site(ck=None, plan=None):
    return [h for h in HOMES if site_home_status(h) in ("ready", "building", "under_contract")
            and (ck is None or h["community"] == ck) and (plan is None or h["plan"] == plan)]
