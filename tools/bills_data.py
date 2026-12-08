# -*- coding: utf-8 -*-
"""
Single source of truth for the five updated New America model federal discussion drafts
and their balanced, source-attributed Non-Statutory Explanatory Memoranda.
"""

BILLS = [
    {
        "slug": "01-Congressional-Financial-Conflict-Prevention-Act",
        "md_slug": "01-congressional-financial-conflict-prevention-act",
        "code": "MODEL BILL A",
        "chamber_line": "H. R. ______  /  S. ______",
        "short_title": "Congressional Financial Conflict Prevention Act",
        "category": "Government Ethics & Open Books Financial Transparency",
        "statutory_anchor": "5 U.S.C. Ch. 131 (§§ 13101, 13103); 26 U.S.C. § 1043",
        "long_title": (
            "To amend title 5, United States Code, to prohibit Members of Congress, senior "
            "congressional staff, and their spouses and dependent children from acquiring, "
            "owning, or trading covered individual financial instruments, to mandate monthly "
            "machine-readable publication of holdings and trades on an Open Books portal, to "
            "provide tax-neutral divestiture parity, and for other purposes."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “Congressional Financial Conflict Prevention Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "FINDINGS AND PURPOSE.",
                "blocks": [
                    ("p1", "(a) FINDINGS.—Congress finds that—"),
                    ("p2", "(1) public office is a public trust requiring both Members of Congress and senior congressional staff to exercise legislative, drafting, and oversight duties free from actual or apparent personal financial conflicts of interest;"),
                    ("p2", "(2) Members of Congress and senior staff routinely access nonpublic briefings, regulatory intelligence, and committee markup drafts capable of materially affecting the valuation of individual corporate securities, commodities, and derivatives; and"),
                    ("p2", "(3) while the Stop Trading on Congressional Knowledge Act of 2012 (Public Law 112–105) established post-transaction disclosure rules under chapter 131 of title 5, United States Code, delayed filings, fragmented PDF disclosures, and waivable fines have proven insufficient to eliminate public concern."),
                    ("p1", "(b) PURPOSE.—The purpose of this Act is to establish a bright-line ownership prohibition covering Members of Congress and senior congressional staff, mandate monthly open-data publication of holdings and trades compatible with Open Books civic transparency portals, provide tax-neutral divestiture parity, and enforce non-waivable civil penalties."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 3.",
                "heading": "DEFINITIONS.",
                "blocks": [
                    ("p0", "Subchapter III of chapter 131 of title 5, United States Code, is amended by adding at the end the following definitions applicable to this Act:"),
                    ("p2", '(1) COVERED INDIVIDUAL.—The term “covered individual” means—'),
                    ("p3", "(A) a Member of Congress (as defined in section 13101 of title 5, United States Code);"),
                    ("p3", "(B) any covered senior congressional staff member; and"),
                    ("p3", "(C) the spouse and any dependent child (as defined in section 13101 of title 5, United States Code) of an individual described in subparagraph (A) or (B)."),
                    ("p2", '(2) COVERED SENIOR CONGRESSIONAL STAFF MEMBER.—The term “covered senior congressional staff member” means—'),
                    ("p3", "(A) any officer or employee of Congress compensated at a rate of basic pay equal to or greater than 120 percent of the minimum rate of basic pay for GS–15 of the General Schedule (consistent with section 13103(f)(9) of title 5, United States Code); and"),
                    ("p3", "(B) regardless of compensation level, any Chief of Staff, Committee Staff Director, General Counsel, or Legislative Director serving a Member, committee, subcommittee, or leadership office."),
                    ("p2", '(3) COVERED INVESTMENT.—The term “covered investment” means any individual corporate stock, corporate bond, security future, option, commodity, cryptocurrency or digital asset, or single-sector exchange-traded derivative, whether held directly or through an entity controlled by a covered individual, but does not include—'),
                    ("p3", "(A) a widely held, diversified mutual fund, exchange-traded fund (ETF), or index fund registered under the Investment Company Act of 1940 that does not concentrate holdings in a single industry sector;"),
                    ("p3", "(B) a United States Treasury bill, note, or bond, or a general-obligation municipal bond;"),
                    ("p3", "(C) a Federal, State, or local retirement account, including the Thrift Savings Plan;"),
                    ("p3", "(D) residential real property or an interest in a pre-existing family farm or closely held operating small business owned prior to taking office or employment that does not hold direct Federal procurement contracts and is fully disclosed under section 13104 of title 5, United States Code; or"),
                    ("p3", "(E) an asset held within a qualified blind trust certified under section 13104(f) of title 5, United States Code."),
                    ("p2", '(4) SUPERVISING ETHICS OFFICE.—The term “supervising ethics office” has the meaning given the term in section 13101 of title 5, United States Code.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 4.",
                "heading": "PROHIBITION ON ACQUISITION, OWNERSHIP, AND TRADING OF COVERED INVESTMENTS.",
                "blocks": [
                    ("p1", "(a) IMMEDIATE PROHIBITION ON NEW TRANSACTIONS.—Beginning on the date of enactment of this Act, no covered individual may purchase, acquire, sell short, or execute a derivative transaction involving any covered investment."),
                    ("p1", "(b) MANDATORY DIVESTMENT OR QUALIFIED BLIND TRUST.—"),
                    ("p2", "(1) SITTING MEMBERS AND SENIOR STAFF.—Not later than 180 days after the date of enactment of this Act, each sitting Member of Congress, covered senior congressional staff member, and associated spouse or dependent child shall divest all covered investments or transfer such investments into a qualified blind trust certified by the applicable supervising ethics office."),
                    ("p2", "(2) NEWLY ELECTED MEMBERS AND NEWLY HIRED SENIOR STAFF.—Not later than 90 days after taking the oath of office or commencing covered senior staff employment, each newly covered individual shall comply with paragraph (1)."),
                    ("p1", "(c) ANTI-EVASION RULE.—No covered individual may establish or direct any limited liability company, partnership, revocable trust, third-party brokerage mandate, or automated copy-trading arrangement to acquire or manage a covered investment in violation of this section."),
                    ("p1", "(d) BONA FIDE SPOUSAL COMPENSATION CARVE-OUT.—Nothing in this section prohibits the spouse of a Member of Congress or covered senior staff member from receiving employer-granted equity compensation as part of bona fide primary employment unrelated to official congressional status, provided that—"),
                    ("p2", "(1) the Member or senior staff member discloses the grant to the supervising ethics office within 15 days and recuses from any committee vote, legislative drafting, earmark, or oversight inquiry directed specifically at the employing issuer; and"),
                    ("p2", "(2) the spouse divests vested equity within 90 days after the expiration of any mandatory employer trading blackout or vesting lockup period."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 5.",
                "heading": "TAX-NEUTRAL DIVESTITURE ROLLOVER PARITY.",
                "blocks": [
                    ("p1", "(a) AMENDMENT TO INTERNAL REVENUE CODE.—Section 1043(b) of the Internal Revenue Code of 1986 (26 U.S.C. 1043(b)) is amended—"),
                    ("p2", '(1) in paragraph (1)(A), by inserting “a Member of Congress, a covered senior congressional staff member,” after “a judicial officer,”; and'),
                    ("p2", '(2) in paragraph (2)(B), by inserting “, or by the applicable supervising ethics office (as defined in section 13101 of title 5, United States Code), in the case of a Member of Congress, covered senior congressional staff member, or covered spouse or dependent child” after “judicial officers”.'),
                    ("p1", "(b) EFFECT.—Any covered individual required to divest a covered investment under section 4(b) may elect nonrecognition of capital gain upon reinvesting proceeds in permitted diversified property or United States obligations within 60 days, matching existing conflict-of-interest tax treatment afforded to executive branch and judicial officers."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 6.",
                "heading": "MONTHLY OPEN BOOKS PUBLICATION AND MANDATORY ENFORCEMENT.",
                "blocks": [
                    ("p1", "(a) MONTHLY OPEN BOOKS CONGRESSIONAL DISCLOSURE PORTAL.—Not later than 15 days after the end of each calendar month, the Clerk of the House of Representatives and the Secretary of the Senate, in coordination with each supervising ethics office, shall publish on a unified, publicly accessible Open Books Congressional Disclosure Portal—"),
                    ("p2", "(1) a complete monthly ledger of all financial holdings, blind-trust certifications, permitted fund allocations, and any divestment or permitted transactions executed by every Member of Congress, covered senior congressional staff member, and covered spouse or dependent child; and"),
                    ("p2", "(2) every notice of violation and civil penalty assessed under subsection (c), within 15 days of final determination."),
                    ("p1", "(b) OPEN PUBLIC-DOMAIN API FOR CIVIC MIRRORS.—All monthly datasets published under subsection (a) shall be released in standardized, non-proprietary JSON and CSV formats under an open public-domain feed requiring no registration, fee, or CAPTCHA, enabling immediate monthly mirroring and independent public verification on civic transparency platforms, including ACP’s Open Books site and nonpartisan watchdog portals."),
                    ("p1", "(c) NON-WAIVABLE CIVIL PENALTIES.—A Member of Congress or covered senior congressional staff member who violates section 4, or whose spouse or dependent child knowingly violates section 4, shall be assessed a mandatory civil penalty payable to the Treasury equal to the greatest of—"),
                    ("p2", "(1) 10 percent of the fair market value of each covered investment acquired, held, or traded in violation of this Act;"),
                    ("p2", "(2) 100 percent of any net profit realized from the prohibited holding or transaction; or"),
                    ("p2", "(3) $2,000 per violation."),
                    ("p1", "(d) PROHIBITION ON WAIVER AND BIENNIAL GAO AUDIT.—Neither congressional ethics committee may waive, reduce, or suspend a penalty assessed under subsection (c), except upon clear and convincing documented proof of an inadvertent clerical brokerage error cured within 10 business days with full disgorgement of any gain. The Comptroller General shall publish a biennial compliance audit."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 7.",
                "heading": "SEVERABILITY AND EFFECTIVE DATE.",
                "blocks": [
                    ("p1", "(a) SEVERABILITY.—If any provision of this Act or its application to any person or circumstance is held invalid, the remainder of the Act and its application to other persons or circumstances shall not be affected."),
                    ("p1", "(b) EFFECTIVE DATE.—Except as otherwise provided in section 4(b), this Act shall take effect on the date of enactment, and the first monthly Open Books publication under section 6(a) shall occur not later than 90 days after enactment."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "Amends 5 U.S.C. Ch. 131 (Ethics in Government / STOCK Act, Pub. L. 112–105, including the senior-staff "
                "GS-15 120% threshold in § 13103(f)(9)) and 26 U.S.C. § 1043, building on bipartisan bills such as the ETHICS Act "
                "and Restore Trust in Congress Act while adding monthly open-data syndication for Open Books platforms."
            ),
            "summary_rows": [
                ("Secs. 1–3", "Covers Members, senior congressional staff (≥120% of GS-15 base plus Chiefs of Staff, Committee Staff Directors, General Counsels, and Legislative Directors), spouses, and dependent children."),
                ("Sec. 4", "Bans new individual stock/crypto/derivative trades immediately; sets 180-day (sitting) / 90-day (new) divestment or blind-trust deadlines with narrow recusal-gated spousal employer-equity rules."),
                ("Sec. 5", "Extends 26 U.S.C. § 1043 tax-neutral divestiture rollovers to Members and senior congressional staff on equal footing with executive and judicial officers."),
                ("Secs. 6–7", "Mandates monthly machine-readable holdings/trade ledgers via a public Open Books API (mirrorable by ACP’s Open Books site), non-waivable 10%/100% profit penalties, and biennial GAO audits."),
            ],
            "guardrails": [
                "Extends rules to senior congressional staff—who frequently draft bill text and attend closed briefings—closing a major conflict gap while providing tax-neutral § 1043 rollover parity.",
                "Open public-domain monthly JSON/CSV feeds eliminate scanned-PDF friction so independent portals like ACP’s Open Books site can publish verified monthly ledgers automatically.",
            ],
            "proponents": (
                "Deliberative surveys by the Program for Public Consultation (PPC) and analyses by Campaign Legal Center show "
                "76%–85% cross-partisan support for congressional trading bans. Proponents argue including senior staff and "
                "mandating monthly machine-readable Open Books disclosure closes drafting-room loopholes and replaces sporadic "
                "PDF filings with real-time public accountability."
            ),
            "critics": (
                "Skeptical lawmakers and governance critics contend that extending divestment and monthly public ledger rules "
                "to senior staff and spouses could deter skilled policy experts and private-sector professionals from Capitol Hill "
                "service, raise household financial privacy concerns, and exceed what strict enforcement of existing STOCK Act "
                "and insider-trading statutes could accomplish."
            ),
        },
    },
    {
        "slug": "02-Patient-Price-Clarity-and-Site-Neutral-Outpatient-Care-Act",
        "md_slug": "02-patient-price-clarity-and-site-neutral-outpatient-care-act",
        "code": "MODEL BILL B",
        "chamber_line": "H. R. ______  /  S. ______",
        "short_title": "Patient Price Clarity and Site-Neutral Outpatient Care Act",
        "category": "Healthcare Pricing, Drug Net-Price & Open Books Medicare Ledger",
        "statutory_anchor": "Social Security Act § 1833(t) (42 U.S.C. § 1395l(t)); PHS Act § 2718(e) (42 U.S.C. § 300gg-18(e))",
        "long_title": (
            "To amend title XVIII of the Social Security Act to establish site-neutral Medicare "
            "Part B payments for specified off-campus hospital outpatient services, to reinvest a "
            "portion of savings in rural and safety-net emergency standby capacity, to require "
            "hospital, prescription-drug list-and-net price, and Open Books Medicare hospital "
            "spending transparency, and for other purposes."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “Patient Price Clarity and Site-Neutral Outpatient Care Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "FINDINGS AND PURPOSE.",
                "blocks": [
                    ("p1", "(a) FINDINGS.—Congress finds that—"),
                    ("p2", "(1) under Medicare Part B payment rules in section 1833 of the Social Security Act (42 U.S.C. 1395l), identical outpatient visits, imaging, and physician-administered drugs are frequently reimbursed at higher rates in off-campus hospital outpatient departments than in independent physician offices, incentivizing consolidation and raising senior coinsurance;"),
                    ("p2", "(2) opaque prescription drug rebates and pharmacy benefit manager (PBM) spreads create wide gaps between manufacturer list prices and net prices actually paid, leaving uninsured and high-deductible patients exposed to inflated list-price cost-sharing; and"),
                    ("p2", "(3) taxpayers and patients lack a clear, hospital-by-hospital public ledger showing total Medicare outlays per hospital alongside standardized service prices."),
                    ("p1", "(b) PURPOSE.—The purpose of this Act is to enact phased site-neutral Medicare outpatient payments with dedicated rural standby support, codify stable hospital and drug list-versus-net price transparency, and publish per-hospital Medicare spending openly via Open Books data feeds."),
                ],
            },
            {
                "type": "title",
                "num": "TITLE I—SITE-NEUTRAL MEDICARE OUTPATIENT PAYMENTS AND RURAL STABILIZATION",
                "heading": "",
                "blocks": [],
            },
            {
                "type": "sec",
                "num": "SEC. 101.",
                "heading": "SITE-NEUTRAL PAYMENT FOR SPECIFIED OFF-CAMPUS OUTPATIENT SERVICES.",
                "blocks": [
                    ("p1", "(a) AMENDMENT TO SECTION 1833(t).—Section 1833(t)(21) of the Social Security Act (42 U.S.C. 1395l(t)(21)) is amended to establish that, phased in linearly in equal 25 percent increments over 4 calendar years beginning January 1 of the first full year following enactment, the Medicare Part B payment amount for covered services furnished at an off-campus hospital outpatient department (including departments previously excepted under section 603 of the Bipartisan Budget Act of 2015) shall equal the applicable payment rate under the Physician Fee Schedule (42 U.S.C. 1395w-4) or the Ambulatory Surgical Center payment system for the equivalent service."),
                    ("p1", "(b) COVERED SERVICES.—Covered services include physician-administered Part B drugs and biologicals, routine clinic evaluation and management visits, and standard diagnostic imaging and laboratory services safely deliverable in independent outpatient settings."),
                    ("p1", "(c) SEPARATE BILLING IDENTIFIER AND BENEFICIARY RELIEF.—Each off-campus hospital outpatient department shall bill using a distinct National Provider Identifier (NPI) tied to its physical street address. Beneficiary coinsurance under section 1833(t)(8) shall be calculated strictly on the reduced site-neutral payment rate, prohibiting separate hospital facility fees."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 102.",
                "heading": "RURAL AND SAFETY-NET HOSPITAL EMERGENCY STANDBY STABILIZATION FUND.",
                "blocks": [
                    ("p1", "(a) TARGETED EXEMPTION.—Section 101 shall not apply to Critical Access Hospitals, Rural Emergency Hospitals, Sole Community Hospitals, or high-disproportionate-share safety-net hospitals (42 U.S.C. 1395ww(d)(5)(F)) with respect to emergency-adjacent outpatient care."),
                    ("p1", "(b) STANDBY CAPACITY GRANTS.—An amount equal to 25 percent of estimated net annual Federal Medicare Part B savings under section 101 shall be deposited into the Rural and Safety-Net Hospital Emergency Standby Stabilization Fund to directly fund 24-hour emergency department readiness, trauma staffing, and uncompensated care."),
                ],
            },
            {
                "type": "title",
                "num": "TITLE II—HOSPITAL, PRESCRIPTION DRUG, AND OPEN BOOKS MEDICARE TRANSPARENCY",
                "heading": "",
                "blocks": [],
            },
            {
                "type": "sec",
                "num": "SEC. 201.",
                "heading": "UNIFIED HOSPITAL AND FACILITY PRICE DISCLOSURE.",
                "blocks": [
                    ("p1", "(a) CODIFICATION.—Section 2718(e) of the Public Health Service Act (42 U.S.C. 300gg-18(e)) is amended to require each hospital, ambulatory surgical center, freestanding imaging center, and clinical laboratory to publish quarterly, in a single standardized JSON or CSV schema, its gross standard charges, discounted cash prices, payer-specific negotiated charges, de-identified minimum and maximum negotiated charges, and a free plain-language consumer estimator covering at least 300 shoppable services without requiring account registration."),
                    ("p1", "(b) REGULATORY STABILITY.—The Centers for Medicare & Medicaid Services (CMS) shall not materially alter mandatory schema formats more than once every 3 calendar years and shall consolidate Hospital Price Transparency (45 CFR part 180), Transparency in Coverage, and No Surprises Act reporting into one unified portal."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 202.",
                "heading": "PRESCRIPTION DRUG LIST-PRICE AND NET-PRICE TRANSPARENCY.",
                "blocks": [
                    ("p1", "(a) SIDE-BY-SIDE LIST AND ACTUAL NET PRICE DISCLOSURE.—Beginning 1 year after enactment, each prescription drug manufacturer, pharmacy benefit manager (PBM), and group health plan shall publish quarterly, by National Drug Code (NDC), in the unified public schema under section 201—"),
                    ("p2", "(1) the manufacturer Wholesale Acquisition Cost (list price);"),
                    ("p2", "(2) the actual net price paid after all manufacturer rebates, PBM discounts, spread pricing, direct-and-indirect remuneration (DIR) adjustments, and administrative price concessions, reported separately across Medicare Part B, Medicare Part D, commercial health plans, and cash self-pay; and"),
                    ("p2", "(3) the median patient out-of-pocket cost-sharing amount paid at the pharmacy counter or outpatient infusion clinic."),
                    ("p1", "(b) ANTI-RETALIATION AND CONFIDENTIALITY PROTECTION.—Disclosures under subsection (a) shall aggregate net commercial prices at the plan-type and PBM-tier level so individual patient medical records remain strictly protected under the Health Insurance Portability and Accountability Act (HIPAA) while exposing aggregate list-to-net price gaps."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 203.",
                "heading": "OPEN BOOKS PUBLIC MEDICARE HOSPITAL SPENDING LEDGER.",
                "blocks": [
                    ("p1", "(a) HOSPITAL-BY-HOSPITAL MEDICARE LEDGER.—Not later than 180 days after enactment and updated quarterly thereafter, the Administrator of CMS shall publish on a publicly accessible Open Books Healthcare Spending Portal, broken down by individual hospital CCN, physical facility, and parent health system—"),
                    ("p2", "(1) total annual and quarterly Federal Medicare Part A and Part B spending paid to the hospital;"),
                    ("p2", "(2) average Medicare payment per inpatient diagnosis-related group (DRG) and top 100 outpatient ambulatory payment classifications (APCs), compared against regional and national medians;"),
                    ("p2", "(3) the share of outpatient revenue derived from off-campus hospital outpatient facility fees; and"),
                    ("p2", "(4) for nonprofit tax-exempt hospitals, annual reported charity care outlays alongside estimated Federal and State tax-exemption benefits."),
                    ("p1", "(b) OPEN PUBLIC-DOMAIN API.—All datasets under subsection (a) and section 202 shall be published in non-proprietary JSON and CSV formats under an open public-domain feed designed for direct mirroring by independent civic transparency portals, including ACP’s Open Books site."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 204.",
                "heading": "SCALED ENFORCEMENT, DEBT COLLECTION BAR, AND OVERSIGHT.",
                "blocks": [
                    ("p1", "(a) SCALED PENALTIES AND COLLECTION BAR.—Noncompliant hospitals, facilities, manufacturers, or PBMs shall face bed-count or revenue-scaled daily civil penalties ($300 to $10,000 per day after a 45-day cure notice). A healthcare facility out of material compliance with section 201 on the date of a non-emergency shoppable service may not initiate litigation, wage garnishment, liens, or adverse credit reporting against a patient for that service until compliance is certified."),
                    ("p1", "(b) OVERSIGHT AND SEVERABILITY.—Not later than 3 years after enactment, MedPAC and GAO shall jointly evaluate impacts on patient out-of-pocket spending, drug list-to-net spreads, rural hospital margins, and vertical consolidation. If any provision of this Act is held invalid, the remainder shall not be affected."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "Amends Social Security Act § 1833(t) (42 U.S.C. § 1395l(t)) and PHS Act § 2718(e) (42 U.S.C. § 300gg-18(e); "
                "45 CFR Part 180), extending the bipartisan House-passed Lower Costs, More Transparency Act (H.R. 5378) with "
                "prescription drug list-vs-net price disclosure and a quarterly Open Books per-hospital Medicare spending ledger."
            ),
            "summary_rows": [
                ("Secs. 101–102", "Phases in 4-year site-neutral Medicare Part B payment for off-campus HOPD drugs, visits, and imaging; lowers senior coinsurance; exempts rural/safety-net hospitals and funds 25%-savings standby grants."),
                ("Sec. 201", "Codifies quarterly hospital/ASC/imaging/lab price disclosure and a 300-service consumer estimator while freezing CMS schema updates to once per 3 years and unifying overlapping portals."),
                ("Sec. 202", "Requires quarterly side-by-side disclosure of prescription drug list price (WAC) vs. actual net price paid after rebates, PBM spreads, and DIR fees across Medicare, commercial plans, and cash."),
                ("Secs. 203–204", "Publishes hospital-by-hospital Medicare spending on an Open Books open-data feed (ready for ACP’s Open Books site), sets scaled fines, bars debt collection on unposted prices, and mandates MedPAC/GAO review."),
            ],
            "guardrails": [
                "Dedicated Rural & Safety-Net Emergency Standby Fund (25% of net savings) plus 3-year CMS schema stability protect rural hospitals and cut administrative churn.",
                "Aggregating drug net prices at plan-type/PBM-tier levels preserves strict HIPAA patient privacy while exposing the list-to-net rebate gap.",
            ],
            "proponents": (
                "The Bipartisan Policy Center, Families USA, Patient Rights Advocate, and PPC surveys show 85%–94% cross-partisan "
                "backing for healthcare and drug price transparency. Proponents argue exposing drug list-vs-net spreads, publishing "
                "per-hospital Medicare spending on Open Books, and enacting site-neutrality cut taxpayer outlays, curb vertical "
                "consolidation, and empower patients and employers."
            ),
            "critics": (
                "The American Hospital Association (AHA) warns site-neutral reductions strain hospital overhead and vulnerable "
                "facilities, and contends publishing negotiated rates may facilitate tacit collusion or add compliance overhead. "
                "Pharmaceutical and PBM groups similarly argue disclosing proprietary net rebates could reduce payers’ leverage to "
                "extract confidential discounts or drive prices upward toward a visible floor."
            ),
        },
    },
    {
        "slug": "03-Honest-Upfront-Pricing-Act",
        "md_slug": "03-honest-upfront-pricing-act",
        "code": "MODEL BILL C",
        "chamber_line": "H. R. ______  /  S. ______",
        "short_title": "Honest Upfront Pricing Act",
        "category": "Affordable Housing Fee Clarity, Tax Visibility & Anti-Drip Pricing",
        "statutory_anchor": "Federal Trade Commission Act §§ 5 & 18 (15 U.S.C. §§ 45, 57a)",
        "long_title": (
            "To prohibit deceptive drip pricing—beginning with residential rental housing fees—by "
            "requiring upfront display of total mandatory prices, to require separate, clearly "
            "labeled pre-checkout disclosure of government-imposed taxes and assessments, to "
            "preserve transparent optional unbundling, and for other purposes."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “Honest Upfront Pricing Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "FINDINGS AND PURPOSE.",
                "blocks": [
                    ("p1", "(a) FINDINGS.—Congress finds that—"),
                    ("p2", "(1) housing is the largest monthly expense for American families, yet mandatory hidden rental charges—including non-refundable application fees, valet trash fees, package-locker fees, bundled technology charges, utility-billing admin fees, and mandatory rent-payment portal fees—frequently inflate actual monthly rent far above advertised listings;"),
                    ("p2", "(2) drip pricing across rental housing, live-event ticketing, lodging, telecommunications, and travel distorts comparison shopping and penalizes honest housing providers and sellers who advertise transparent prices; and"),
                    ("p2", "(3) civic accountability and informed purchasing require citizens to see government-imposed taxes and assessments broken out clearly on their own labeled line item prior to payment, separate from private seller charges."),
                    ("p1", "(b) PURPOSE.—The purpose of this Act is to mandate prominent upfront all-in pricing—leading with True Monthly All-In Housing Cost in residential rentals—require clear standalone tax-line visibility before payment, and protect legitimate optional unbundling."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 3.",
                "heading": "DEFINITIONS.",
                "blocks": [
                    ("p0", "In this Act:"),
                    ("p2", '(1) COVERED CONSUMER TRANSACTION.—The term “covered consumer transaction” means the retail lease, sale, or booking of—'),
                    ("p3", "(A) residential rental housing (including apartments, single-family rental homes, manufactured-home lots, and online rental listing marketplaces);"),
                    ("p3", "(B) live-event, concert, sporting, or entertainment tickets (primary or secondary markets);"),
                    ("p3", "(C) hotels, motels, resorts, and short-term lodging rentals;"),
                    ("p3", "(D) consumer telecommunications, cable, and broadband internet services; or"),
                    ("p3", "(E) passenger car rentals and consumer travel bookings."),
                    ("p2", '(2) TOTAL MANDATORY PRICE.—The term “Total Mandatory Price” means the maximum total dollar amount a consumer or tenant must pay to complete the transaction or occupy the leased residence—including, for residential rental housing, the True Monthly All-In Housing Cost (base rent plus all mandatory recurring monthly landlord-imposed charges such as valet trash, amenity, technology/cable bundle, pest, utility-billing admin, or payment-processing fees) as well as upfront non-refundable application, screening, and move-in fees.'),
                    ("p2", '(3) GOVERNMENT-IMPOSED TAX OR ASSESSMENT.—The term “Government-Imposed Tax or Assessment” means any sales tax, occupancy tax, excise tax, telecom tax, or statutory fee levied directly by a Federal, State, Tribal, or local government authority.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 4.",
                "heading": "MANDATORY UPFRONT ALL-IN PRICING AND PRE-CHECKOUT TAX VISIBILITY.",
                "blocks": [
                    ("p1", "(a) RESIDENTIAL RENTAL HOUSING UPFRONT COST.—Every landlord, property manager, and rental listing platform advertising residential rental housing shall display, clearly and most prominently at the first instance a monthly price appears—"),
                    ("p2", "(1) the True Monthly All-In Housing Cost inclusive of every mandatory recurring charge; and"),
                    ("p2", "(2) immediately adjacent thereto, the total of all mandatory one-time upfront move-in, administrative, or non-refundable application fees, plus a single-page standardized Lease Fee Summary prior to collecting any application fee or deposit."),
                    ("p1", "(b) GENERAL ALL-IN UPFRONT PRICE DISPLAY.—In all other covered consumer transactions, no covered seller may advertise, offer, or display a price without clearly, conspicuously, and most prominently displaying the Total Mandatory Price at the first instance any price is presented."),
                    ("p1", "(c) PROHIBITION ON DECEPTIVE LABELS AND PRE-CHECKED ADD-ONS.—No covered seller may label any private fee in a manner implying it is a Government-Imposed Tax or Assessment, charge a mandatory electronic payment fee without offering at least one fee-free payment method, or pre-select optional add-ons via default opt-out checkboxes."),
                    ("p1", "(d) SEPARATE TAX VISIBILITY LINE ITEM PRIOR TO PAYMENT.—In every covered consumer transaction (and in all itemized consumer checkout summaries across interstate e-commerce where government taxes are collected), before the consumer submits final payment authorization, the seller shall display all Government-Imposed Taxes and Assessments on their own clearly separated, distinctly labeled line item entitled “Government Taxes & Assessments” (itemized by Federal, State, and local tax category where calculated), separate from the seller’s base price and any seller-imposed fees."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 5.",
                "heading": "PRESERVATION OF GENUINE OPTIONAL UNBUNDLING.",
                "blocks": [
                    ("p1", "(a) OPTIONAL ANCILLARY SERVICES.—Nothing in this Act prohibits a landlord or covered seller from separately pricing genuinely optional add-on services (such as reserved garage parking, pet rent, optional storage units, seat upgrades, or expedited delivery), provided the consumer or tenant can reasonably lease or use the base offering without purchasing the optional service and its price is clearly disclosed prior to affirmative selection."),
                    ("p1", "(b) VARIABLE TAXES AND SHIPPING.—Government-Imposed Taxes and Assessments and destination-dependent shipping charges may be omitted from the initial pre-address advertised display if their applicability is noted and they are displayed on their own clearly labeled line item under section 4(d) before payment confirmation."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 6.",
                "heading": "REGULATORY HARMONIZATION AND SMALL-BUSINESS CURE PERIOD.",
                "blocks": [
                    ("p1", "(a) INTERAGENCY SAFE HARBOR.—A covered seller complying with Department of Transportation full-fare rules (14 CFR 399.84) or Federal Communications Commission broadband consumer labels shall be deemed compliant with section 4(b) for those covered services, provided standalone pre-checkout tax visibility under section 4(d) is satisfied."),
                    ("p1", "(b) SMALL-BUSINESS AND SMALL-LANDLORD RIGHT TO CURE.—Prior to assessing civil penalties against a business with fewer than 50 full-time employees or an independent landlord owning fewer than 10 residential rental units for a first-time, non-willful display violation, the enforcing agency shall issue written notice and a 60-day period to cure the listing or checkout screen."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 7.",
                "heading": "ENFORCEMENT, STATE LAW PRESERVATION, AND EFFECTIVE DATE.",
                "blocks": [
                    ("p1", "(a) FTC AND STATE AG ENFORCEMENT.—A violation of section 4 shall be treated as a violation of a rule defining an unfair or deceptive act or practice under section 18(a)(1)(B) of the Federal Trade Commission Act (15 U.S.C. 57a(a)(1)(B)), enforceable by the Commission under 15 U.S.C. 45 and concurrently by State Attorneys General upon prior notice to the Commission."),
                    ("p1", "(b) FEDERAL FLOOR, SEVERABILITY, AND EFFECTIVE DATE.—Nothing in this Act preempts any State or local tenant-protection or consumer-pricing law providing greater fee transparency or stricter caps on rental application fees. If any provision is held invalid, the remainder shall not be affected. This Act takes effect 180 days after enactment."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "Anchored to FTC Act §§ 5 & 18 (15 U.S.C. §§ 45, 57a), adapting bipartisan models such as the Junk Fee Prevention "
                "Act (S. 916 / H.R. 2463) while leading with residential rental-housing affordability transparency and adding a "
                "dedicated pre-checkout tax-visibility line item."
            ),
            "summary_rows": [
                ("Secs. 1–3", "Leads with residential rental housing (True Monthly All-In Housing Cost + upfront move-in/application fees) alongside ticketing, lodging, telecom, and travel."),
                ("Sec. 4", "Mandates upfront all-in rent and retail price display, requires a fee-free rent payment option, bans pre-checked add-ons, and mandates a standalone “Government Taxes & Assessments” line before checkout."),
                ("Sec. 5", "Protects genuine optional unbundling (e.g., optional parking, storage, seat upgrades) so budget-conscious tenants and buyers do not cross-subsidize perks they decline."),
                ("Secs. 6–7", "Harmonizes with DOT/FCC rules, provides a 60-day non-willful cure period for small businesses (<50 staff) and small landlords (<10 units), and preserves stronger state tenant-protection laws."),
            ],
            "guardrails": [
                "Leading with rental housing directly tackles hidden recurring housing costs while a 60-day cure period for independent landlords (<10 units) prevents punitive traps for mom-and-pop owners.",
                "Mandatory standalone tax-line visibility increases civic awareness of exact Federal, State, and local tax burdens while preventing private sellers from disguising markups as government fees.",
            ],
            "proponents": (
                "Housing advocates, bipartisan sponsors, consumer organizations, and FTC analyses argue upfront all-in rent and "
                "retail pricing restores honest comparison shopping, protects low- and middle-income renters from surprise monthly "
                "junk fees, and pairs naturally with transparent tax visibility so citizens distinguish government taxes from "
                "private seller charges."
            ),
            "critics": (
                "Analysts at the Competitive Enterprise Institute (CEI), Progressive Policy Institute (PPI), and multifamily "
                "property associations argue federal fee mandates can duplicate state landlord-tenant statutes, raise listing-software "
                "and multi-jurisdiction tax-calculation compliance costs (potentially passed back to consumers), or blur legitimate "
                "unbundled housing amenities."
            ),
        },
    },
    {
        "slug": "04-Fair-Access-to-Diagnostic-and-Repair-Data-Act",
        "md_slug": "04-fair-access-to-diagnostic-and-repair-data-act",
        "code": "MODEL BILL D",
        "chamber_line": "H. R. ______  /  S. ______",
        "short_title": "Fair Access to Diagnostic and Repair Data Act",
        "category": "Farmers’ Right to Repair, E-Waste Reduction & Ownership Freedom",
        "statutory_anchor": "FTC Act § 5 (15 U.S.C. § 45); Magnuson-Moss Warranty Act § 102(c) (15 U.S.C. § 2302(c))",
        "long_title": (
            "To empower farmers, consumers, and independent repair providers with fair, "
            "reasonable, non-discriminatory, and secure access to diagnostic data, parts, and "
            "repair tools for agricultural machinery, digital electronic equipment, and motor "
            "vehicles, to reduce electronic waste, to preserve stronger State right-to-repair "
            "laws as a Federal floor, and for other purposes."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “Fair Access to Diagnostic and Repair Data Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "FINDINGS AND PURPOSE.",
                "blocks": [
                    ("p1", "(a) FINDINGS.—Congress finds that—"),
                    ("p2", "(1) American farmers and agricultural producers operate within narrow weather-dependent planting and harvest windows where software-locked tractors, combines, and field implements cause catastrophic crop loss and rural financial hardship when owners or local mechanics cannot diagnose or clear fault codes immediately;"),
                    ("p2", "(2) manufacturer restrictions on parts, repair schematics, battery replacements, and cryptographic parts-pairing shorten the lifespan of smartphones, laptops, appliances, and commercial electronics, generating millions of tons of preventable electronic waste and toxic landfill pollution each year; and"),
                    ("p2", "(3) independent repair shops across rural and urban communities depend on equitable diagnostic access to keep agricultural machinery, consumer electronics, and motor vehicles affordable and serviceable."),
                    ("p1", "(b) PURPOSE.—The purpose of this Act is to establish a nationwide Federal floor guaranteeing farmers, equipment owners, and independent repairers fair, secure access to repair resources, curb premature electronic waste, maintain existing manufacturer tort accountability without creating new liability shields, and allow States to enact stronger protections."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 3.",
                "heading": "DEFINITIONS.",
                "blocks": [
                    ("p0", "In this Act:"),
                    ("p2", '(1) COVERED EQUIPMENT.—The term “covered equipment” means—'),
                    ("p3", "(A) agricultural, ranching, and forestry machinery and precision-farming implements (including tractors, combines, sprayers, and embedded telematics controllers);"),
                    ("p3", "(B) consumer and commercial digital electronic equipment and appliances (including smartphones, computers, tablets, power equipment, and home appliances); and"),
                    ("p3", "(C) motor vehicles sold or leased in the United States,"),
                    ("p2", "excluding medical devices regulated by the Food and Drug Administration and classified defense systems."),
                    ("p2", '(2) DIAGNOSTIC AND REPAIR DATA.—The term “diagnostic and repair data” means fault codes, sensor telemetry, service manuals, wiring schematics, firmware resets, calibration files, and bidirectional diagnostic commands necessary to diagnose, maintain, or restore covered equipment to manufacturer operational specifications.'),
                    ("p2", '(3) FAIR, REASONABLE, AND NON-DISCRIMINATORY (FRAND) TERMS.—The term “FRAND terms” means pricing, delivery timelines, and contractual access conditions equivalent to the most favorable terms offered to an authorized dealer or repair network, net of legitimate volume discounts, with digital documentation provided free of charge where distributed electronically to authorized dealers.'),
                    ("p2", '(4) AUTHORIZED SECURE GATEWAY.—The term “authorized secure gateway” means an open, industry-standardized, role-authenticated cybersecurity interface conforming to National Institute of Standards and Technology (NIST) standards that verifies the identity of a requesting owner or independent repair provider.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 4.",
                "heading": "EQUITABLE ACCESS TO DIAGNOSTIC DATA, PARTS, AND REPAIR TOOLS.",
                "blocks": [
                    ("p1", "(a) AFFIRMATIVE ACCESS DUTY.—An original equipment manufacturer (OEM) of covered equipment shall make available to farmers, product owners, and independent repair providers, on FRAND terms—"),
                    ("p2", "(1) replacement parts, diagnostic tools, firmware updates, and service documentation equivalent to those provided to authorized dealers; and"),
                    ("p2", "(2) standardized, bidirectional diagnostic and repair data, including direct wireless or onboard telematics parity where physical ports are restricted, and field-accessible fault-code diagnostics for agricultural machinery so repairs can be completed on-farm without dealership towing."),
                    ("p1", "(b) PROHIBITION ON ANTI-COMPETITIVE PARTS PAIRING AND E-WASTE DESIGN LOCKS.—An OEM may not employ cryptographic parts-pairing, software serialization locks, or intentional firmware degradation whose primary function is to disable functionality, trigger persistent nuisance warnings, or block installation of compatible, non-counterfeit replacement parts (including batteries, displays, sensors, and agricultural drivetrain modules)."),
                    ("p1", "(c) REINFORCEMENT OF WARRANTY ANTI-TYING.—Consistent with section 102(c) of the Magnuson-Moss Warranty—Federal Trade Commission Improvement Act (15 U.S.C. 2302(c)), no OEM may condition or void a written or implied warranty solely because an owner or independent provider performed maintenance or installed compatible aftermarket parts."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 5.",
                "heading": "CYBERSECURITY, INTELLECTUAL PROPERTY, SAFETY, AND PRESERVATION OF EXISTING TORT LAW.",
                "blocks": [
                    ("p1", "(a) NARROW TECHNICAL SAFEGUARDS.—Nothing in this Act shall require an OEM to—"),
                    ("p2", "(1) divulge proprietary source code, underlying algorithms, or trade secrets beyond the compiled interfaces, manuals, and diagnostic outputs required to perform maintenance or repair;"),
                    ("p2", "(2) weaken device or vehicle cybersecurity; an OEM may require bidirectional diagnostic access to traverse an authorized secure gateway audited against NIST standards; or"),
                    ("p2", "(3) enable modification or circumvention of Federal emissions control systems under the Clean Air Act, safety-critical braking or driver-assistance calibration locks, or anti-theft immobilizers without verified lawful owner authorization."),
                    ("p1", "(b) NO SPECIAL MANUFACTURER LIABILITY SHIELD.—Nothing in this Act grants original equipment manufacturers any new immunity or statutory liability shield, nor alters existing Federal or State product-liability, warranty, negligence, or comparative-fault tort law governing manufacturers, independent repairers, or equipment owners."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 6.",
                "heading": "ENFORCEMENT, JOINT TECHNICAL COMMITTEE, AND PRESERVATION OF STRONGER STATE LAWS.",
                "blocks": [
                    ("p1", "(a) FTC AND STATE ENFORCEMENT.—A violation of section 4 shall be treated as an unfair or deceptive act or practice under section 5 of the Federal Trade Commission Act (15 U.S.C. 45), enforceable by the Commission and concurrently by State Attorneys General."),
                    ("p1", "(b) JOINT TECHNICAL ADVISORY COMMITTEE.—Not later than 120 days after enactment, the FTC, jointly with NIST, the Department of Agriculture, and the Department of Transportation, shall convene a Technical Advisory Committee comprising farmers, electronics-repair technicians, e-waste recyclers, independent mechanics, cybersecurity engineers, and OEM representatives to maintain open secure-gateway standards."),
                    ("p1", "(c) FEDERAL FLOOR, NOT A CEILING.—This Act establishes a nationwide minimum Federal floor for repair access. Nothing in this Act shall preempt, supersede, or limit any State or local statute, regulation, or common-law right that affords farmers, consumers, or independent repair providers broader equipment coverage, greater access to parts or data, stronger anti-parts-pairing rules, or stronger remedies."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 7.",
                "heading": "SEVERABILITY AND EFFECTIVE DATE.",
                "blocks": [
                    ("p1", "(a) SEVERABILITY.—If any provision of this Act is held invalid, the remainder shall not be affected."),
                    ("p1", "(b) EFFECTIVE DATE.—This Act shall take effect 1 year after the date of enactment."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "Anchored to FTC Act § 5 (15 U.S.C. § 45) and Magnuson-Moss § 102(c) (15 U.S.C. § 2302(c)), drawing on the FTC’s "
                "2021 Nixing the Fix report, state agricultural & electronics Right to Repair statutes (e.g., Colorado, Oregon, "
                "California, New York), and bipartisan federal proposals such as the REPAIR Act (H.R. 1566 / S. 1379)."
            ),
            "summary_rows": [
                ("Secs. 1–3", "Leads with farmers’ agricultural/forestry equipment uptime and consumer/commercial e-waste reduction alongside motor vehicles; defines FRAND access and NIST secure gateways."),
                ("Sec. 4", "Mandates FRAND parity for parts, tools, manuals, and on-farm/wireless diagnostics; bars anti-competitive parts-pairing locks on batteries, screens, and farm modules; reinforces Magnuson-Moss."),
                ("Sec. 5", "Protects source code, NIST cybersecurity gateways, and Clean Air Act emissions/safety locks while expressly granting NO special manufacturer liability shield beyond existing comparative-fault tort law."),
                ("Secs. 6–7", "Creates a joint FTC–NIST–USDA–DOT technical committee, authorizes FTC and State AG enforcement, and operates strictly as a Federal floor so stronger State repair laws remain fully intact."),
            ],
            "guardrails": [
                "Preserves existing tort/comparative-fault accountability rather than creating a blanket OEM liability shield, and protects States’ ability to serve as laboratories with stronger repair standards.",
                "Includes USDA alongside FTC, NIST, and DOT on the technical committee so farm-field repair realities and e-waste longevity are represented alongside cybersecurity engineering.",
            ],
            "proponents": (
                "Farmers, agricultural bureaus, environmental advocates fighting e-waste, independent repair shops, and the FTC’s "
                "Nixing the Fix report argue cutting dealer monopolies lowers repair bills, prevents harvest downtime, extends device "
                "lifespans, and that preserving stronger state laws prevents federal bills from being used to roll back state gains."
            ),
            "critics": (
                "Major equipment manufacturers, electronics OEMs, and dealer groups such as NADA argue that without federal "
                "preemption, differing state technical mandates create costly multi-state compliance patchworks; they also contend "
                "that removing explicit OEM liability safe harbors increases litigation exposure for faulty third-party repairs and "
                "prefer voluntary industry Memoranda of Understanding (MOUs)."
            ),
        },
    },
    {
        "slug": "05-Clean-Infrastructure-Permitting-Capacity-and-Accountability-Act",
        "md_slug": "05-clean-infrastructure-permitting-capacity-and-accountability-act",
        "code": "MODEL BILL E",
        "chamber_line": "H. R. ______  /  S. ______",
        "short_title": "Clean Infrastructure Permitting Capacity and Accountability Act",
        "category": "Clean Energy, Grid, Water, Broadband & Transit Permitting",
        "statutory_anchor": "NEPA §§ 107, 109 (42 U.S.C. §§ 4336a, 4336c, Pub. L. 118–5); APA § 706 (5 U.S.C. § 706); 28 U.S.C. § 2401(a)",
        "long_title": (
            "To build upon the National Environmental Policy Act review timelines enacted in the "
            "Fiscal Responsibility Act of 2023 by funding agency scientific capacity, shared "
            "digital baselines, and early Tribal and community consultation strictly for clean "
            "energy, electric grid, clean water, broadband, and public transit projects, while "
            "preserving full judicial vacatur authority and providing a 2-year judicial review "
            "window, and for other purposes."
        ),
        "sections": [
            {
                "type": "sec",
                "num": "SECTION 1.",
                "heading": "SHORT TITLE.",
                "blocks": [
                    ("p0", 'This Act may be cited as the “Clean Infrastructure Permitting Capacity and Accountability Act”.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 2.",
                "heading": "FINDINGS AND PURPOSE.",
                "blocks": [
                    ("p1", "(a) FINDINGS.—Congress finds that—"),
                    ("p2", "(1) in the Fiscal Responsibility Act of 2023 (Public Law 118–5), Congress already codified statutory 1-year Environmental Assessment and 2-year Environmental Impact Statement deadlines, page limits, and single-lead-agency coordination in section 107 of the National Environmental Policy Act of 1969 (42 U.S.C. 4336a);"),
                    ("p2", "(2) statutory clocks alone cannot accelerate clean-energy generation, high-voltage electric transmission, clean-water systems, rural broadband, or public transit unless federal permitting offices possess adequate scientific staffing, shared ecological baseline data, and front-loaded community and Tribal consultation; and"),
                    ("p2", "(3) credible judicial accountability requires both a reasonable window for affected citizens and communities to seek review—longer than compressed 150-day bars, yet more predictable than the default 6-year period in section 2401(a) of title 28, United States Code—and full preservation of federal courts’ power under section 706 of title 5, United States Code, to vacate unlawful or materially flawed permits."),
                    ("p1", "(b) PURPOSE.—The purpose of this Act is to operationalize existing 2023 NEPA timelines strictly for clean infrastructure—excluding fossil fuels and extractive mining—through agency capacity, shared digital data, funded early consultation, full judicial vacatur authority, and a balanced 2-year judicial review period."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 3.",
                "heading": "DEFINITIONS AND EXPLICIT EXCLUSIONS.",
                "blocks": [
                    ("p0", "In this Act:"),
                    ("p2", '(1) COVERED CLEAN INFRASTRUCTURE PROJECT.—The term “covered clean infrastructure project” means exclusively a project requiring Federal environmental authorization for—'),
                    ("p3", "(A) interstate or regional electric power transmission lines, grid-enhancing technologies, substations, and distribution-grid modernization;"),
                    ("p3", "(B) zero-emission or renewable clean energy generation (including solar, wind, geothermal, hydropower modernization, and zero-carbon baseload) and grid-scale energy storage;"),
                    ("p3", "(C) public drinking-water, lead-pipe replacement, stormwater, or wastewater treatment infrastructure;"),
                    ("p3", "(D) high-speed broadband internet fiber and wireless deployment; or"),
                    ("p3", "(E) public mass transit, electrified rail, passenger rail, and active-transportation corridors."),
                    ("p2", '(2) EXPLICIT EXCLUSION OF FOSSIL FUELS AND EXTRACTIVE MINING.—Notwithstanding any other provision of law, the term “covered clean infrastructure project” expressly excludes—'),
                    ("p3", "(A) coal, oil, or natural gas exploration, drilling, leasing, or extraction;"),
                    ("p3", "(B) fossil-fuel pipelines, liquefied natural gas (LNG) terminals, refineries, petrochemical plants, or fossil-fuel power generation facilities; and"),
                    ("p3", "(C) hardrock, coal, or extractive surface or subsurface mining operations."),
                    ("p2", '(3) FINAL FEDERAL AUTHORIZATION.—The term “final Federal authorization” means any final permit, right-of-way, record of decision, or finding of no significant impact issued for a covered clean infrastructure project.'),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 4.",
                "heading": "IMPLEMENTING EXISTING 2023 NEPA TIMELINES FOR CLEAN INFRASTRUCTURE.",
                "blocks": [
                    ("p1", "(a) BUILDING ON PUBLIC LAW 118–5.—Recognizing that section 107(g) of the National Environmental Policy Act of 1969 (42 U.S.C. 4336a(g)), as enacted by the Fiscal Responsibility Act of 2023 (Public Law 118–5), already establishes 1-year EA and 2-year EIS deadlines and single-lead-agency duties, the Federal Permitting Improvement Steering Council and lead agencies shall establish dedicated Clean Infrastructure Priority Queues so covered clean infrastructure projects consistently meet those existing statutory timelines without sacrificing analytical rigor."),
                    ("p1", "(b) TARGETED CATEGORICAL EXCLUSION ADOPTION.—Pursuant to section 109 of the National Environmental Policy Act of 1969 (42 U.S.C. 4336c), a lead agency may adopt low-impact categorical exclusions established by another Federal agency for previously disturbed rights-of-way (including reconductoring existing power lines, burying broadband fiber along highways, and repairing existing water mains or transit corridors) solely for covered clean infrastructure projects."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 5.",
                "heading": "CLEAN PERMITTING CAPACITY FUND AND SHARED DIGITAL BASELINES.",
                "blocks": [
                    ("p1", "(a) SCIENTIFIC AND TECHNICAL STAFFING CAPACITY.—There is established in the Treasury a Clean Infrastructure Permitting Capacity Fund—financed through appropriations and transparent, cost-calibrated review fees for large commercial clean-energy and transmission developers (waived for municipalities, public transit agencies, rural water districts, and Indian Tribes)—exclusively dedicated to hiring federal environmental scientists, biologists, cultural-resource specialists, and interagency project managers."),
                    ("p1", "(b) OPEN FEDERAL GIS AND ECOLOGICAL BASELINE REPOSITORY.—Within 18 months of enactment, the Council on Environmental Quality and the U.S. Geological Survey shall deploy a standardized, public digital repository of federal ecological, hydrological, grid-corridor, and cultural-sensitivity baseline layers so agencies and communities share authoritative scientific data upfront rather than repeating redundant surveys."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 6.",
                "heading": "FRONT-LOADED COMMUNITY AND TRIBAL CONSULTATION.",
                "blocks": [
                    ("p1", "(a) MANDATORY EARLY SCOPING.—Within 45 days after an application for a covered clean infrastructure project is filed, the lead agency shall open a publicly indexed early consultation window with affected local governments, frontline communities, and federally recognized Indian Tribes."),
                    ("p1", "(b) TECHNICAL ASSISTANCE GRANTS.—Not less than 20 percent of receipts in the Clean Infrastructure Permitting Capacity Fund under section 5(a) shall be dedicated to Technical Assistance Grants enabling Indian Tribes and frontline communities to retain independent technical and legal experts to engage meaningfully during early project siting and mitigation design."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 7.",
                "heading": "PRESERVATION OF SUBSTANTIVE ENVIRONMENTAL STANDARDS.",
                "blocks": [
                    ("p0", "Nothing in this Act amends, weakens, or waives any substantive air-quality, clean-water, drinking-water, hazardous-waste, cultural-heritage, or species-protection requirement under the Clean Air Act (42 U.S.C. 7401 et seq.), the Clean Water Act (33 U.S.C. 1251 et seq.), the Safe Drinking Water Act, the National Historic Preservation Act, or the Endangered Species Act of 1973 (16 U.S.C. 1531 et seq.)."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 8.",
                "heading": "BALANCED TWO-YEAR JUDICIAL REVIEW AND FULL VACATUR AUTHORITY.",
                "blocks": [
                    ("p1", "(a) TWO-YEAR STATUTE OF LIMITATIONS.—Notwithstanding the default 6-year period in section 2401(a) of title 28, United States Code, a civil action challenging a final Federal authorization for a covered clean infrastructure project may be commenced not later than 2 years after the date of publication of final notice in the Federal Register, providing a balanced middle-ground filing window between short 150-day bars and 6-year uncertainty."),
                    ("p1", "(b) EQUITABLE TOLLING.—The 2-year period under subsection (a) shall be tolled with respect to claims based on newly discovered material environmental noncompliance, undisclosed scientific fraud, or substantive agency deviation from permit mitigation conditions."),
                    ("p1", "(c) FULL PRESERVATION OF JUDICIAL VACATUR POWER.—Nothing in this Act restricts, limits, or alters the authority of a Federal court under section 706(2) of title 5, United States Code (the Administrative Procedure Act), to hold unlawful and set aside (vacate) any flawed, arbitrary, capricious, or unlawful Federal permit or authorization. Courts shall retain full equitable discretion to cancel a flawed permit or fashion appropriate relief."),
                ],
            },
            {
                "type": "sec",
                "num": "SEC. 9.",
                "heading": "GAO ACCOUNTABILITY AUDIT, SEVERABILITY, AND EFFECTIVE DATE.",
                "blocks": [
                    ("p1", "(a) GAO AUDIT.—Not later than 3 years after enactment, the Comptroller General shall submit a public report comparing clean-infrastructure review completion times against the 2023 statutory baselines in 42 U.S.C. 4336a(g), Tribal consultation grant utilization, judicial review durations, and environmental compliance outcomes."),
                    ("p1", "(b) SEVERABILITY AND EFFECTIVE DATE.—If any provision of this Act is held invalid, the remainder shall not be affected. This Act takes effect 90 days after enactment."),
                ],
            },
        ],
        "memo": {
            "lineage": (
                "Explicitly credits the Fiscal Responsibility Act of 2023 (Pub. L. 118–5), which already codified 1-year EA and "
                "2-year EIS deadlines in NEPA § 107(g) (42 U.S.C. § 4336a(g)); narrows permitting acceleration strictly to clean "
                "infrastructure while preserving APA § 706(2) vacatur authority and moderating 28 U.S.C. § 2401(a) from 6 years to 2 years."
            ),
            "summary_rows": [
                ("Secs. 1–3", "Strictly scopes acceleration to electric transmission/grid, clean energy/storage, clean water, broadband, and public transit—explicitly excluding fossil fuels and extractive mining."),
                ("Sec. 4", "Credits existing 2023 statutory timelines (42 U.S.C. § 4336a(g)) instead of restating them; creates Clean Infrastructure Priority Queues and targeted right-of-way categorical exclusions."),
                ("Secs. 5–7", "Funds agency scientists and shared GIS baselines (waiving fees for towns/Tribes), reserves 20% for Tribal/frontline Technical Assistance Grants, and keeps Clean Air/Water/ESA intact."),
                ("Secs. 8–9", "Sets a balanced 2-year judicial filing window (with tolling for fraud/noncompliance), explicitly preserves courts’ full APA § 706(2) power to vacate flawed permits, and mandates GAO audits."),
            ],
            "guardrails": [
                "Respects existing 2023 law rather than duplicating deadlines, proving faster clean-infrastructure builds can be driven by scientific staffing and shared baseline data rather than weakening environmental oversight.",
                "Replaces 150-day litigation cutoffs and anti-vacatur limits with a 2-year middle ground (vs. 6-year default) and full judicial power to cancel unlawful permits.",
            ],
            "proponents": (
                "Clean-energy advocates, environmental-justice groups (echoing concerns raised by Earthjustice and LCV), and "
                "grid-modernization supporters argue targeting speed strictly at clean energy, transmission, water, broadband, and "
                "transit—while funding agency scientists, Tribal input, a 2-year review window, and full judicial vacatur—accelerates "
                "decarbonization without locking in fossil fuels or gutting legal accountability."
            ),
            "critics": (
                "Industry groups, bipartisan all-of-the-above permitting sponsors (such as backers of the Manchin–Barrasso Energy "
                "Permitting Reform Act), and some infrastructure economists argue excluding natural gas and domestic critical-mineral "
                "mining undermines grid reliability and clean-tech supply chains, and contend a 2-year lawsuit window plus full vacatur "
                "risk still leaves major capital projects exposed to financing uncertainty."
            ),
        },
    },
]
