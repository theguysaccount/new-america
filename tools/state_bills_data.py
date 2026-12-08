# -*- coding: utf-8 -*-
"""
Three state-legislature-ready model bills adapting New America federal frameworks
for rapid state adoption, each paired with a balanced Non-Statutory Explanatory Memorandum.
"""

STATE_BILLS = [
    {
        "level": "state",
        "slug": "01-State-Honest-Rental-Housing-and-Tax-Visibility-Act",
        "md_slug": "01-state-honest-rental-housing-and-tax-visibility-act",
        "code": "STATE MODEL 1",
        "chamber_line": "STATE BILL NO. ______",
        "short_title": "State Honest Rental Housing and Tax Visibility Act",
        "category": "State Affordable Housing Fee Clarity & Tax Visibility",
        "statutory_anchor": "State Unfair & Deceptive Acts and Practices (UDAP) Statute; State Residential Landlord–Tenant Act",
        "long_title": (
            "AN ACT relating to transparent residential rental housing pricing and pre-checkout "
            "tax visibility; requiring upfront disclosure of True Monthly All-In Housing Cost "
            "and standardized Lease Fee Summaries; permitting portable tenant screening reports; "
            "mandating a standalone tax-visibility line item prior to payment; and providing "
            "enforcement by the Attorney General."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “State Honest Rental Housing and Tax Visibility Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "DEFINITIONS.",
                "blocks": [
                    ("p0", "As used in this Act:"),
                    ("p2", '(1) LANDLORD.—“Landlord” means an owner, lessor, sublessor, property management company, or online listing platform offering residential dwelling units or manufactured-home lots for lease within this State.'),
                    ("p2", '(2) TRUE MONTHLY ALL-IN HOUSING COST.—“True Monthly All-In Housing Cost” means the sum of base monthly rent plus every mandatory recurring landlord-imposed fee, including valet trash, package locker, bulk technology or cable bundles, amenity charges, pest control, administrative billing fees, and mandatory utility-submetering service fees.'),
                    ("p2", '(3) PORTABLE TENANT SCREENING REPORT.—“Portable tenant screening report” means a consumer credit, eviction, and background report prepared within the preceding 30 days by a consumer reporting agency at a prospective tenant’s request and made available directly to landlords at no charge to the landlord.'),
                    ("p2", '(4) GOVERNMENT-IMPOSED TAX OR ASSESSMENT.—“Government-Imposed Tax or Assessment” means any sales tax, occupancy tax, excise tax, or statutory fee levied directly by the State, a county, a municipality, or a special taxing district.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 3.",
                "heading": "UPFRONT RENTAL PRICING, LEASE FEE SUMMARY, AND SCREENING FAIRNESS.",
                "blocks": [
                    ("p1", "(a) TRUE MONTHLY ALL-IN DISPLAY.—Every residential rental advertisement, online listing, or price quote in this State shall display the True Monthly All-In Housing Cost clearly and most prominently at the first instance any monthly price appears, accompanied immediately by the total of all mandatory one-time upfront move-in or administrative fees."),
                    ("p1", "(b) ONE-PAGE LEASE FEE SUMMARY.—Prior to collecting any application fee, holding fee, or security deposit, a landlord shall provide a standardized one-page Lease Fee Summary itemizing every mandatory recurring charge, every mandatory one-time fee, and every optional add-on service."),
                    ("p1", "(c) PORTABLE SCREENING REPORTS AND FEE-FREE PAYMENT.—"),
                    ("p2", "(1) A landlord who accepts a valid portable tenant screening report may not charge the prospective tenant an additional application or screening fee; any landlord charging a screening fee shall limit the fee to actual verifiable third-party screening cost and refund unused fees if the unit is leased prior to screening."),
                    ("p2", "(2) Every landlord accepting electronic rent payments shall provide at least one fee-free method of paying rent."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 4.",
                "heading": "PRE-CHECKOUT TAX VISIBILITY AND OPTIONAL UNBUNDLING.",
                "blocks": [
                    ("p1", "(a) SEPARATE TAX VISIBILITY LINE ITEM.—In every covered retail, lodging, ticketing, telecommunications, and residential lease transaction conducted within this State where government taxes or assessments are collected, the seller or landlord shall display all Government-Imposed Taxes and Assessments on their own clearly separated, distinctly labeled line item entitled “State & Local Government Taxes” prior to final payment confirmation."),
                    ("p1", "(b) PRESERVATION OF OPTIONAL UNBUNDLING.—Nothing in this Act prohibits a landlord or seller from separately pricing genuinely optional add-on services (such as reserved garage parking, optional storage, pet accommodations, or optional upgrades), provided the base unit or service is fully usable without purchasing the optional add-on."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 5.",
                "heading": "SMALL-LANDLORD CURE PERIOD, ENFORCEMENT, AND EFFECTIVE DATE.",
                "blocks": [
                    ("p1", "(a) SMALL-LANDLORD AND SMALL-BUSINESS RIGHT TO CURE.—Prior to assessing civil penalties against an independent landlord owning fewer than 10 residential units or a small business with fewer than 50 employees for a first-time, non-willful display violation, the Attorney General shall issue written notice and a 60-day opportunity to cure."),
                    ("p1", "(b) UDAP ENFORCEMENT AND LOCAL FLOOR.—A violation of section 3 or section 4 constitutes an unfair or deceptive act or practice under the State Consumer Protection Act, enforceable by the Attorney General. Nothing in this Act preempts stricter municipal tenant-protection ordinances."),
                    ("p1", "(c) SEVERABILITY AND EFFECTIVE DATE.—If any provision of this Act is held invalid, the remainder shall not be affected. This Act takes effect 180 days after enactment."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "State-level fork of New America Model Bill C (Honest Upfront Pricing Act), anchored to State Unfair & "
                "Deceptive Acts and Practices (UDAP) statutes and residential landlord–tenant codes, enabling immediate "
                "state enactment without awaiting federal congressional action."
            ),
            "summary_rows": [
                ("Secs. 1–2", "Defines True Monthly All-In Housing Cost, Portable Tenant Screening Reports (valid 30 days), and State/Local Government-Imposed Taxes."),
                ("Sec. 3", "Mandates upfront all-in rent display, a one-page Lease Fee Summary before deposits, portable-screening acceptance / at-cost screening caps, and a fee-free rent payment option."),
                ("Sec. 4", "Requires a standalone “State & Local Government Taxes” visibility line before payment while protecting genuine optional unbundling (parking, storage, upgrades)."),
                ("Sec. 5", "Grants small landlords (<10 units) and small businesses (<50 staff) a 60-day non-willful cure period, authorizes Attorney General UDAP enforcement, and preserves stronger local rules."),
            ],
            "guardrails": [
                "Portable tenant screening reports stop renters from paying repeated non-refundable application fees across multiple apartments without imposing price controls on base rent.",
                "A 60-day right-to-cure for independent landlords (<10 units) shields small property owners from inadvertent technical listing violations.",
            ],
            "proponents": (
                "Tenant advocates, housing affordability coalitions, and consumer groups argue upfront all-in rent listings "
                "eliminate surprise monthly junk fees, cut duplicate screening expenses for working families moving between "
                "apartments, and pair naturally with transparent pre-checkout state and local tax visibility."
            ),
            "critics": (
                "State apartment and realtor associations caution that differing state and municipal disclosure templates "
                "raise software and legal compliance overhead for multi-state property managers, and raise fraud-verification "
                "concerns regarding third-party portable tenant screening reports unless strictly standardized."
            ),
        },
    },
    {
        "level": "state",
        "slug": "02-State-Farmers-and-E-Waste-Right-to-Repair-Act",
        "md_slug": "02-state-farmers-and-e-waste-right-to-repair-act",
        "code": "STATE MODEL 2",
        "chamber_line": "STATE BILL NO. ______",
        "short_title": "State Farmers’ and E-Waste Right to Repair Act",
        "category": "State Agricultural Machinery & Digital Electronics Repair Rights",
        "statutory_anchor": "State Consumer Protection / UDAP Statute (Building on Colorado HB23-1011 & Oregon SB 1596)",
        "long_title": (
            "AN ACT establishing the State Agricultural Machinery and Digital Electronics Right "
            "to Repair Act; requiring fair and reasonable access to on-farm diagnostic tools, "
            "parts, and repair documentation; prohibiting anti-competitive parts-pairing locks "
            "that accelerate electronic waste; preserving existing State tort law; and providing "
            "enforcement by the Attorney General."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “State Farmers’ and E-Waste Right to Repair Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "PURPOSE AND SCOPE.",
                "blocks": [
                    ("p1", "(a) PURPOSE.—The purpose of this Act is to ensure farmers, ranchers, consumers, and independent repair providers within this State can timely diagnose and repair agricultural machinery and digital electronic equipment, reducing rural harvest downtime and preventing millions of pounds of premature electronic waste."),
                    ("p1", "(b) COVERED EQUIPMENT.—This Act applies to—"),
                    ("p2", "(1) agricultural, ranching, and forestry machinery and precision-farming implements sold or used in this State; and"),
                    ("p2", "(2) consumer and commercial digital electronic equipment and household appliances sold or used in this State,"),
                    ("p1", "excluding medical devices regulated by the Federal Food and Drug Administration, off-road heavy mining equipment, and public-safety radio systems."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 3.",
                "heading": "FAIR AND REASONABLE ACCESS TO REPAIR RESOURCES AND BAN ON PARTS PAIRING.",
                "blocks": [
                    ("p1", "(a) MANDATORY ACCESS.—An original equipment manufacturer (OEM) shall make available to any equipment owner or independent repair provider in this State, on fair and reasonable terms equivalent to those offered to authorized repair providers—"),
                    ("p2", "(1) parts, diagnostic tools, embedded software updates, and service documentation (with digital documentation provided at no charge when distributed electronically to authorized dealers); and"),
                    ("p2", "(2) on-farm diagnostic code readers, firmware resets, and calibration tools necessary to return agricultural equipment to full field operation without dealer transport."),
                    ("p1", "(b) PROHIBITION ON ANTI-COMPETITIVE PARTS PAIRING.—For digital electronic equipment and agricultural components first manufactured on or after the effective date, an OEM may not use software serialization or parts pairing to—"),
                    ("p2", "(1) prevent an independent repair provider or owner from installing a compatible, non-counterfeit replacement part (including batteries, displays, charging ports, or field sensors);"),
                    ("p2", "(2) reduce device performance or battery capacity solely because a replacement part was installed outside an authorized network; or"),
                    ("p2", "(3) display persistent, non-dismissible warning messages impairing normal use."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 4.",
                "heading": "NARROW SAFEGUARDS AND PRESERVATION OF EXISTING STATE TORT LAW.",
                "blocks": [
                    ("p1", "(a) TRADE SECRETS, CYBERSECURITY, AND EMISSIONS.—Nothing in this Act requires an OEM to divulge proprietary source code beyond repair necessity, weaken device cybersecurity authentication, or allow resetting or bypassing of Federal or State emissions controls, safety-critical braking locks, or anti-theft immobilizers without verified owner authorization."),
                    ("p1", "(b) NO NEW MANUFACTURER IMMUNITY.—Nothing in this Act grants manufacturers any special statutory liability shield or alters existing State product-liability, implied-warranty, negligence, or comparative-fault tort law."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 5.",
                "heading": "ENFORCEMENT, FEDERAL COMPATIBILITY, AND EFFECTIVE DATE.",
                "blocks": [
                    ("p1", "(a) ATTORNEY GENERAL ENFORCEMENT.—A violation of section 3 is an unfair or deceptive trade practice under this State’s Consumer Protection Act, enforceable by the Attorney General with civil penalties calibrated per violation."),
                    ("p1", "(b) COMPATIBILITY WITH FEDERAL MINIMUM FLOORS.—If Federal right-to-repair legislation is enacted establishing a minimum floor, every stronger protection in this Act shall remain in full force."),
                    ("p1", "(c) SEVERABILITY AND EFFECTIVE DATE.—If any provision of this Act is held invalid, the remainder shall not be affected. This Act takes effect January 1 of the second calendar year following enactment."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "State-level fork of New America Model Bill D, building directly on enacted state precedents—specifically "
                "Colorado’s HB23-1011 (first U.S. agricultural equipment right-to-repair law, effective 2024) and Oregon’s "
                "SB 1596 (2024, first state electronics right-to-repair law explicitly prohibiting parts pairing)."
            ),
            "summary_rows": [
                ("Secs. 1–2", "Targets agricultural/forestry machinery and digital electronics/appliances while carving out FDA medical devices and public-safety radio systems."),
                ("Sec. 3", "Mandates fair and reasonable access to parts, tools, free digital manuals, and on-farm diagnostics, and bans anti-competitive parts-pairing locks that accelerate e-waste."),
                ("Sec. 4", "Protects proprietary source code, cybersecurity authentication, and emissions/safety controls while explicitly granting NO special manufacturer liability shield."),
                ("Sec. 5", "Enforces via State Attorney General UDAP authority and preserves stronger State provisions alongside any future Federal floor."),
            ],
            "guardrails": [
                "Combines Colorado’s proven agricultural-access framework with Oregon’s anti-parts-pairing ban in a single clean state statute.",
                "Preserves existing state comparative-fault tort accountability instead of inserting a blanket manufacturer immunity clause.",
            ],
            "proponents": (
                "State farm bureaus, rural independent mechanics, municipal waste-reduction agencies, and consumer repair "
                "groups argue state-level enactment delivers immediate relief during planting/harvest seasons, keeps repair "
                "dollars in local towns, and extends smartphone, laptop, and appliance lifespans to curb toxic e-waste."
            ),
            "critics": (
                "Equipment manufacturers, electronics OEMs, and dealer associations contend state-by-state repair laws create "
                "fragmented national compliance burdens, prefer voluntary industry Memoranda of Understanding (MOUs), and "
                "argue removing explicit OEM liability shields increases legal uncertainty around defective aftermarket parts."
            ),
        },
    },
    {
        "level": "state",
        "slug": "03-State-Employee-Site-Neutral-and-Open-Books-Health-Act",
        "md_slug": "03-state-employee-site-neutral-and-open-books-health-act",
        "code": "STATE MODEL 3",
        "chamber_line": "STATE BILL NO. ______",
        "short_title": "State Employee Site-Neutral and Open Books Health Act",
        "category": "State Health Purchasing, Drug Net-Price & Open Books Transparency",
        "statutory_anchor": "State Employee Health Plan Procurement Statute; State All-Payer Claims Database (APCD) & NASHP Model Framework",
        "long_title": (
            "AN ACT reforming State Employee Health Plan and State-regulated outpatient billing "
            "to establish site-neutral reimbursement for off-campus hospital outpatient services; "
            "reinvesting savings in rural hospital emergency standby capacity; requiring PBM "
            "prescription-drug list-versus-net price transparency; and publishing hospital spending "
            "on the State Open Books portal."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “State Employee Site-Neutral and Open Books Health Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "SITE-NEUTRAL PURCHASING FOR THE STATE EMPLOYEE HEALTH PLAN.",
                "blocks": [
                    ("p1", "(a) SITE-NEUTRAL REIMBURSEMENT MANDATE.—Beginning with the next contract renewal cycle following enactment, the State Employee Health Plan (and any managed-care administrator contracting therewith) shall reimburse off-campus hospital outpatient departments for routine evaluation and management visits, standard diagnostic imaging, and outpatient physician-administered drugs at rates no greater than the Plan’s freestanding physician-office or ambulatory surgical center fee schedule."),
                    ("p1", "(b) PROHIBITION ON FACILITY FEES AND UNIQUE NPI BILLING.—No hospital or health system contracting with the State Employee Health Plan may assess a separate outpatient facility fee to covered public employees, teachers, or retirees for services subject to subsection (a). Every off-campus outpatient location shall submit claims using a distinct location-specific National Provider Identifier (NPI)."),
                    ("p1", "(c) RURAL HOSPITAL EMERGENCY STANDBY REINVESTMENT.—Critical Access Hospitals and designated rural safety-net hospitals are exempt from subsection (a) for emergency-adjacent care. Twenty-five percent of net annual State Employee Health Plan savings under subsection (a) shall be appropriated to a State Rural Emergency Standby Grant supporting 24-hour rural emergency rooms and obstetrics readiness."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 3.",
                "heading": "PBM LIST-VERSUS-NET DRUG PRICE TRANSPARENCY AND SPREAD BAN.",
                "blocks": [
                    ("p1", "(a) FULL PASS-THROUGH CONTRACTING.—Every Pharmacy Benefit Manager (PBM) contracting with the State Employee Health Plan or State Medicaid managed-care program shall operate on a 100 percent transparent pass-through model, prohibiting spread pricing (billing the State more than the amount reimbursed to the dispensing pharmacy) and remitting 100 percent of manufacturer rebates directly to the State plan or patient at the point of sale."),
                    ("p1", "(b) QUARTERLY LIST-AND-NET PUBLIC REPORT.—Contracting PBMs and insurers shall submit quarterly public datasets showing, by National Drug Code (NDC), the Wholesale Acquisition Cost (list price), the actual net price paid by the State plan after all rebates and concessions, and median employee out-of-pocket cost."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 4.",
                "heading": "STATE OPEN BOOKS HOSPITAL SPENDING PORTAL.",
                "blocks": [
                    ("p1", "(a) PUBLIC HOSPITAL SPENDING LEDGER.—Not later than 180 days after enactment and updated quarterly, the State Health Authority (utilizing the State All-Payer Claims Database and State Employee Health Plan claims) shall publish on the State Open Books portal, by individual hospital and parent health system—"),
                    ("p2", "(1) total annual State Employee Health Plan and State Medicaid payments per hospital;"),
                    ("p2", "(2) hospital-specific average prices for the 100 most common inpatient and outpatient procedures compared to State medians;"),
                    ("p2", "(3) the share of hospital outpatient billings attributable to off-campus facility fees; and"),
                    ("p2", "(4) nonprofit hospital charity-care outlays compared against State and local property and income tax exemptions."),
                    ("p1", "(b) OPEN PUBLIC-DOMAIN FEED.—All datasets under section 3(b) and subsection (a) shall be released in non-proprietary JSON and CSV formats under an open public-domain feed requiring no login or fee, compatible with independent civic portals such as ACP’s Open Books site, while strictly de-identifying patient records under HIPAA."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 5.",
                "heading": "ENFORCEMENT, SEVERABILITY, AND EFFECTIVE DATE.",
                "blocks": [
                    ("p1", "(a) CONTRACT COMPLIANCE AND COLLECTION BAR.—Compliance with sections 2 through 4 is an enforceable condition of participation in the State Employee Health Plan. A noncompliant hospital may not balance-bill public employees or initiate extraordinary debt collection for barred facility fees."),
                    ("p1", "(b) SEVERABILITY AND EFFECTIVE DATE.—If any provision of this Act is held invalid, the remainder shall not be affected. This Act takes effect 180 days after enactment."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "State-level fork of New America Model Bill B, leveraging states’ direct purchasing power over State "
                "Employee Health Plans (teachers, troopers, public workers) and Medicaid—drawing on National Academy for "
                "State Health Policy (NASHP) site-neutral model legislation without colliding with federal ERISA preemption."
            ),
            "summary_rows": [
                ("Sec. 2", "Enacts site-neutral outpatient rates and bans off-campus facility fees for the State Employee Health Plan, requires unique off-campus NPIs, exempts rural hospitals, and directs 25% of savings to rural ER standby grants."),
                ("Sec. 3", "Requires 100% pass-through PBM contracting (banning hidden spread pricing) and quarterly public disclosure of drug list price (WAC) vs. net price actually paid."),
                ("Sec. 4", "Publishes per-hospital State Health Plan & Medicaid spending, procedure benchmarks, facility-fee shares, and nonprofit charity-care comparisons on an open public-domain Open Books JSON/CSV feed."),
                ("Sec. 5", "Enforces via State plan contracting conditions and bars hospital balance-billing or extraordinary debt collection against public employees for prohibited facility fees."),
            ],
            "guardrails": [
                "Targets State Employee Health Plans and Medicaid directly, avoiding ERISA preemption challenges that often block state mandates on self-insured private corporate plans.",
                "Pairs site-neutral purchasing savings with a 25% Rural Emergency Standby Grant so rural hospitals gain transparent funding rather than losing emergency coverage.",
            ],
            "proponents": (
                "NASHP policy analysts, state treasurers, public-employee unions, and taxpayer advocates argue using the "
                "State’s own market leverage immediately lowers state-budget healthcare costs and teacher/worker premiums, "
                "exposes hidden PBM spread pricing, and builds live proof points for broader commercial and federal reform."
            ),
            "critics": (
                "State hospital associations (echoing American Hospital Association arguments) warn that cutting outpatient "
                "payments for large public-employee plans reduces hospital margins used to cross-subsidize uncompensated care "
                "and may cause dominant health systems to drop out of State plan networks; PBM groups contend banning spread "
                "pricing removes fixed-price risk-sharing options some employers prefer."
            ),
        },
    },
]
