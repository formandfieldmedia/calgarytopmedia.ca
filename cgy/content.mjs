// Calgary Top Media, core English content. Services, industries and places are added from the x-*.mjs modules.
export const site = {
  name: 'Calgary Top Media',
  short: 'CGY',
  origin: 'https://calgarytopmedia.ca',
  // Owner to verify before launch: the inbox must exist and receive mail (directive section 18).
  email: 'sales@calgarytopmedia.ca',
  tagline: 'Commercial media production in Calgary and across Alberta.',
  tag: 'Creative excellence. Technical precision. Commercial strategy.',
  area: 'Calgary, the Calgary Region and Alberta',
};

// Fixed photographic slots (library ids). The hero leads with commercial filmmaking (directive 2: advertising and video
// production first), never another city's skyline.
export const photos = {
  hero: { id: 'y01002', alt: 'Film crew lighting a set before a take' },
};

export const services = [];
export const industries = [];

export const pathways = [
  { slug: 'advertising', value: 'advertising', name: 'Advertising and commercials', short: 'A commercial, a campaign, video production or advertising photography',
    lede: 'Television, streaming and digital commercials, national and out-of-home campaigns, product commercials and creative direction, for brands and for agencies. An early concept is enough to start.',
    types: ['Commercial or brand film', 'Video production', 'Television commercial', 'Streaming or connected TV commercial', 'Digital or social media campaign', 'National or international campaign', 'Out-of-home or digital billboard campaign', 'Product commercial', 'Advertising photography', 'Creative direction', 'Something else'] },
  { slug: 'energy', value: 'energy', name: 'Oilfield, oil and gas, and energy', short: 'Equipment commercials, field operations, facilities, power and investor media',
    lede: 'Media for oilfield service companies, equipment manufacturers, producers, pipeline and midstream operators, utilities and power developers: equipment advertising, field and facility films, technical photography and investor communications. Site access, orientations and safety requirements are planned with the operator before any crew travels.',
    types: ['Oilfield equipment commercial', 'Field operations film or photography', 'Oil and gas corporate film', 'Pipeline or facility documentation', 'Power or utility media', 'Renewable energy project media', 'Energy investor presentation', 'Something else'] },
  { slug: 'documentation', value: 'documentation', name: 'Construction and infrastructure', short: 'Progress documentation, timelapse and infrastructure media',
    lede: 'Construction progress documentation, construction photography and cinematography, long-term timelapse, infrastructure and architectural media, virtual tours and floor plans, for one milestone or the life of a project.',
    types: ['Construction progress documentation', 'Construction photography', 'Long-term timelapse', 'Infrastructure documentation', 'Architectural photography', 'Virtual tour or floor plans', 'Project handover documentation', 'Something else'] },
  { slug: 'engineering', value: 'engineering', name: 'Engineering and architecture', short: 'Project films, technical photography, pursuits and 3D capture',
    lede: 'Media for engineering consultancies, EPC and EPCM firms, architects and infrastructure owners: project and capability films, technical photography, pursuit media and reality capture. Media production only; the engineering stays with registered professionals.',
    types: ['Engineering project film', 'Engineering capability film', 'Technical photography', 'Proposal and pursuit media', 'Reality capture or 3D scanning', 'Existing-condition documentation', 'Something else'] },
  { slug: 'datacentre', value: 'datacentre', name: 'Data centres and technology', short: 'Facility launches, technology commercials and lifecycle documentation',
    lede: 'Media for data centre developers and operators, AI and cloud infrastructure, telecommunications and technology companies, from development and construction to commissioning, opening and expansion. Confidentiality and controlled access are agreed in writing before production.',
    types: ['Data centre launch campaign', 'Technology commercial', 'Data centre construction documentation', 'Commissioning or opening media', 'Facility photography', 'Something else'] },
  { slug: 'industrial', value: 'industrial', name: 'Manufacturing, mining and resources', short: 'Manufacturing, product demonstration, mining and aerospace media',
    lede: 'Media for manufacturers, fabricators, mining and resource companies and aerospace and defence manufacturers: industrial films and photography, product demonstrations and capability campaigns, produced on working floors and sites.',
    types: ['Industrial or manufacturing film', 'Industrial photography', 'Product demonstration film', 'Mining or resources media', 'Aerospace or defence manufacturing media', 'Something else'] },
  { slug: 'corporate', value: 'corporate', name: 'Corporate and enterprise', short: 'Brand films, communications, investors, events and people',
    lede: 'Corporate brand films, internal and external communications, investor and results media, executive portraits, event production, recruitment campaigns and safety and training media, for organizations of every size and sector.',
    types: ['Corporate brand film', 'Corporate communications', 'Investor communications', 'Executive portraits or corporate photography', 'Corporate event production', 'Recruitment campaign', 'Safety or training media', 'Something else'] },
  { slug: 'enterprise', value: 'enterprise', name: 'Long-term partnerships', short: 'Annual agreements, retainers, multi-location and agency partnerships',
    lede: 'Annual production programs, monthly retainers, national and multi-location agreements, agency production partnerships and long-term documentation programs. Each one is scoped to a calendar, a set of sites or a portfolio, and proposed individually.',
    types: ['Annual production program', 'Monthly retainer', 'National or multi-location agreement', 'Agency production partnership', 'Long-term documentation program', 'Formal RFP', 'Something else'] },
  { slug: 'production', value: 'production', name: 'General enquiry', short: 'Design, print, digital or anything else',
    lede: 'Graphic design and brand identity, annual report and presentation design, printing, enterprise websites and digital platforms, or a question that does not fit another pathway.',
    types: ['Graphic design or brand identity', 'Annual report or presentation design', 'Printing', 'Enterprise website or digital platform', 'Something else'] },
];

export const faq = [
  ['What does a commercial media production company do?', 'It plans, produces and finishes media for business use: commercials and campaigns, brand and corporate films, photography, technical, field and construction documentation, design and digital work. One producer carries a project from the brief to the final files.'],
  ['What does multidisciplinary mean in practice?', 'Advertising, energy and industrial media, construction and engineering documentation, corporate and investor communications, photography, 3D capture, design and digital work are planned together under one producer. A single engagement can include several of them without separate suppliers.'],
  ['Do you publish prices or packages?', 'No. Every engagement is scoped, planned and proposed individually. A proposal sets out the deliverables, schedule, crew, usage rights and fees for your project, and nothing is booked until it is approved.'],
  ['Do you provide engineering services?', 'No. We produce media about engineering work: films, photography, pursuit media and 3D capture. We are a media production company, not an engineering firm: engineering, geoscience, surveying and inspection remain with your registered professionals.'],
  ['Can you work on well sites, plants and active construction sites?', 'Yes. Site access, orientations, personal protective equipment, escorts and permits are arranged with the operator or prime contractor in pre-production, and filming is scheduled around operations, never the other way round.'],
  ['Where do you work?', 'Across Calgary, the Calgary Region and Alberta, and on qualified national and international engagements. Crews travel to your location, from downtown towers to field sites; we do not operate a public studio or storefront office.'],
  ['Can you deliver in English and French?', 'Yes. English and French versions, subtitles and captions are planned from the start, so national campaigns and bilingual audiences are covered without a second production.'],
  ['How is confidentiality handled?', 'Material is shared under non-disclosure agreements through access-controlled review links. Unreleased equipment, facilities, projects and results are filmed on closed sets or controlled sites where needed, and nothing is published or reused without written approval.'],
  ['Who owns the footage and photography?', 'Ownership and usage are defined in writing in each proposal: media, territories, duration, talent and music. Long-term and internal uses are agreed up front so assets can be reused without surprises.'],
  ['Do you work on long-term programs as well as single projects?', 'Yes. Much of the work runs as annual partnerships, monthly retainers and documentation programs that follow a project, a facility or a campaign calendar. Each program is scoped and proposed individually.'],
];

// Calgary and region: one line per place, shown on the Calgary and Alberta hub page.
export const districts = [
  ['Downtown Calgary', 'Western Canada’s head office centre: energy, pipeline, financial and professional firms in towers linked by the +15 walkway network. Executive, corporate and investor media in working offices.'],
  ['Beltline and Victoria Park', 'Dense mixed-use streets south of downtown, Stampede Park and the BMO Centre: agencies, events, hospitality and conference production.'],
  ['East Village', 'A rebuilt district where the Bow and Elbow rivers meet, with the Central Library, new residential towers and contemporary public space.'],
  ['Inglewood and Ramsay', 'Heritage main street, creative businesses, breweries and the industrial edge along the rail lines: a working backdrop for product and brand production.'],
  ['Southeast industrial districts', 'Foothills, Starfield, Shepard and the surrounding industrial parks: fabrication, equipment, distribution and field service yards for the energy sector.'],
  ['Northeast and the airport', 'Calgary International Airport, aviation, logistics and distribution along Deerfoot Trail and Stoney Trail.'],
  ['University District and the northwest', 'The University of Calgary, Foothills Medical Centre and research and technology space in the city’s northwest.'],
  ['Airdrie', 'A fast-growing city north of Calgary on the QE2 corridor, with industrial and logistics development.'],
  ['Rocky View County and Balzac', 'Distribution and logistics campuses, industrial land and agriculture around the north, east and west of the city.'],
  ['Cochrane', 'A growing town west of Calgary in the Bow Valley foothills, with residential, commercial and light industrial development.'],
  ['Okotoks and Foothills County', 'South of Calgary: a growing town, ranch and farm land, and the foothills landscape toward High River.'],
  ['Chestermere and Strathmore', 'East of Calgary: lake communities, agriculture and the Trans-Canada corridor into Wheatland County.'],
  ['Canmore and the Bow Valley', 'Mountain landscapes along the Trans-Canada Highway toward Banff and Kananaskis, long used for film, commercial and outdoor production.'],
  ['Alberta', 'Oilfields, oil sands, pipelines and processing, power, agriculture, mining and forestry across the province. Crews travel to field sites, plants and projects wherever the work is.'],
];

export const secondaryIndustries = ['Education and research institutions', 'Tourism', 'Cultural institutions', 'Non-profit organizations'];
