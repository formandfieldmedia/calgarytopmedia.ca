// Calgary Top Media, contenu de base en français. Les services, industries et lieux viennent des modules x-*.mjs.
export const site = {
  tagline: 'Production médiatique commerciale à Calgary et partout en Alberta.',
  tag: 'Excellence créative. Précision technique. Stratégie commerciale.',
  area: 'Calgary, la région de Calgary et l’Alberta',
};

export const photos = { hero: 'Équipe de tournage éclairant un plateau avant une prise' };

export const services = {};
export const industries = {};

export const ui = { skip: 'Passer au contenu', home: 'Accueil', menu: 'Menu', close: 'Fermer', search: 'Recherche', index: 'Index', searchPh: 'Rechercher des services, des industries et des questions…', searchMenu: 'Rechercher des services et des industries', primary: 'Navigation principale', breadcrumb: 'Fil d’Ariane', cta: 'Discuter d’un projet', company: 'Entreprise', overview: 'Aperçu', ftWhere: 'Calgary, la région de Calgary et l’Alberta.', ftSvc: 'Services', ftInd: 'Industries', ftTor: 'Calgary', ftCo: 'Entreprise', siteIndex: 'Plan du site', privacy: 'Confidentialité', filter: 'Filtrer les résultats' };

export const pathways = {
  advertising: { fslug: 'publicite', name: 'Publicité et messages publicitaires', short: 'Un message, une campagne, de la production vidéo ou de la photographie publicitaire',
    lede: 'Messages pour la télé, la diffusion en continu et le numérique, campagnes nationales et d’affichage, messages de produits et direction créative, pour les marques comme pour les agences. Un concept préliminaire suffit pour commencer.',
    types: ['Film publicitaire ou film de marque', 'Production vidéo', 'Message publicitaire télé', 'Message pour la diffusion en continu ou la télé connectée', 'Campagne numérique ou sur les médias sociaux', 'Campagne nationale ou internationale', 'Campagne d’affichage ou d’affichage numérique', 'Message publicitaire de produit', 'Photographie publicitaire', 'Direction créative', 'Autre chose'] },
  energy: { fslug: 'energie', name: 'Services pétroliers, pétrole et gaz, et énergie', short: 'Publicité d’équipement, opérations sur le terrain, installations, électricité et investisseurs',
    lede: 'Médias pour les entreprises de services pétroliers, les fabricants d’équipement, les producteurs, les exploitants de pipelines et du secteur intermédiaire, les services publics et les promoteurs de production d’électricité : publicité d’équipement, films sur le terrain et en installation, photographie technique et communications aux investisseurs. L’accès au site, les séances d’orientation et les exigences de sécurité sont planifiés avec l’exploitant avant le départ de toute équipe.',
    types: ['Message publicitaire d’équipement pétrolier', 'Film ou photographie des opérations sur le terrain', 'Film d’entreprise pétrolière ou gazière', 'Documentation de pipeline ou d’installation', 'Médias pour l’électricité ou les services publics', 'Médias de projet d’énergie renouvelable', 'Présentation aux investisseurs du secteur de l’énergie', 'Autre chose'] },
  documentation: { fslug: 'construction-infrastructures', name: 'Construction et infrastructures', short: 'Suivi de chantier, accéléré et médias d’infrastructure',
    lede: 'Suivi de l’avancement des travaux, photographie et cinématographie de chantier, accéléré à long terme, médias d’infrastructure et d’architecture, visites virtuelles et plans d’étage, pour une étape ou pour toute la durée d’un projet.',
    types: ['Suivi d’avancement des travaux', 'Photographie de chantier', 'Accéléré à long terme', 'Documentation d’infrastructure', 'Photographie d’architecture', 'Visite virtuelle ou plans d’étage', 'Documentation de remise de projet', 'Autre chose'] },
  engineering: { fslug: 'ingenierie', name: 'Ingénierie et architecture', short: 'Films de projets, photographie technique, appels d’offres et captation 3D',
    lede: 'Médias pour les firmes de génie-conseil, les entreprises IAC et IAGC, les architectes et les propriétaires d’infrastructures : films de projets et de capacités, photographie technique, médias d’appels d’offres et captation de la réalité. Production médiatique seulement; l’ingénierie demeure l’affaire de professionnels inscrits.',
    types: ['Film de projet d’ingénierie', 'Film de capacités d’ingénierie', 'Photographie technique', 'Médias de proposition et d’appel d’offres', 'Captation de la réalité ou numérisation 3D', 'Documentation de l’état existant', 'Autre chose'] },
  datacentre: { fslug: 'centres-donnees', name: 'Centres de données et technologie', short: 'Lancements d’installations, messages technologiques et documentation du cycle de vie',
    lede: 'Médias pour les promoteurs et les exploitants de centres de données, les infrastructures d’IA et d’infonuagique, les télécommunications et les entreprises technologiques, du développement et de la construction jusqu’à la mise en service, l’ouverture et l’agrandissement. La confidentialité et l’accès contrôlé sont convenus par écrit avant la production.',
    types: ['Campagne de lancement de centre de données', 'Message publicitaire technologique', 'Documentation de construction de centre de données', 'Médias de mise en service ou d’ouverture', 'Photographie d’installation', 'Autre chose'] },
  industrial: { fslug: 'fabrication-ressources', name: 'Fabrication, mines et ressources', short: 'Fabrication, démonstration de produits, mines et aérospatiale',
    lede: 'Médias pour les fabricants, les ateliers de fabrication, les sociétés minières et de ressources, et les fabricants de l’aérospatiale et de la défense : films et photographie industriels, démonstrations de produits et campagnes de capacités, produits dans des usines et des sites en activité.',
    types: ['Film industriel ou manufacturier', 'Photographie industrielle', 'Film de démonstration de produit', 'Médias pour les mines ou les ressources', 'Médias de fabrication aérospatiale ou de défense', 'Autre chose'] },
  corporate: { fslug: 'entreprise', name: 'Entreprises et grandes organisations', short: 'Films de marque, communications, investisseurs, événements et personnes',
    lede: 'Films de marque d’entreprise, communications internes et externes, médias pour les investisseurs et les résultats, portraits de dirigeants, production d’événements, campagnes de recrutement et médias de sécurité et de formation, pour des organisations de toutes tailles et de tous secteurs.',
    types: ['Film de marque d’entreprise', 'Communications d’entreprise', 'Communications aux investisseurs', 'Portraits de dirigeants ou photographie d’entreprise', 'Production d’événement d’entreprise', 'Campagne de recrutement', 'Médias de sécurité ou de formation', 'Autre chose'] },
  enterprise: { fslug: 'partenariats', name: 'Partenariats à long terme', short: 'Ententes annuelles, mandats permanents, ententes multisites et partenariats d’agence',
    lede: 'Programmes de production annuels, mandats mensuels, ententes nationales et multisites, partenariats de production avec des agences et programmes de documentation à long terme. Chacun est établi selon un calendrier, un ensemble de sites ou un portefeuille, et proposé individuellement.',
    types: ['Programme de production annuel', 'Mandat mensuel', 'Entente nationale ou multisite', 'Partenariat de production avec une agence', 'Programme de documentation à long terme', 'Appel d’offres officiel', 'Autre chose'] },
  production: { fslug: 'demande-generale', name: 'Demande générale', short: 'Design, imprimé, numérique ou toute autre demande',
    lede: 'Design graphique et identité de marque, conception de rapports annuels et de présentations, impression, sites Web d’entreprise et plateformes numériques, ou une question qui n’entre dans aucun autre parcours.',
    types: ['Design graphique ou identité de marque', 'Conception de rapport annuel ou de présentation', 'Impression', 'Site Web d’entreprise ou plateforme numérique', 'Autre chose'] },
};

export const faq = [
  ['Que fait une entreprise de production médiatique commerciale?', 'Elle planifie, produit et finalise des médias à usage commercial : messages publicitaires et campagnes, films de marque et d’entreprise, photographie, documentation technique, de terrain et de chantier, design et numérique. Un seul producteur mène le projet du mandat jusqu’aux fichiers finaux.'],
  ['Que signifie multidisciplinaire en pratique?', 'Publicité, médias pour l’énergie et l’industrie, documentation de construction et d’ingénierie, communications d’entreprise et aux investisseurs, photographie, captation 3D, design et numérique sont planifiés ensemble sous un même producteur. Un seul mandat peut en combiner plusieurs sans fournisseurs distincts.'],
  ['Publiez-vous des prix ou des forfaits?', 'Non. Chaque mandat est défini, planifié et proposé individuellement. La proposition précise les livrables, le calendrier, l’équipe, les droits d’utilisation et les honoraires de votre projet, et rien n’est réservé avant son approbation.'],
  ['Offrez-vous des services d’ingénierie?', 'Non. Nous produisons des médias sur des travaux d’ingénierie : films, photographie, médias d’appels d’offres et captation 3D. Nous sommes une entreprise de production médiatique, pas une firme d’ingénierie : l’ingénierie, la géoscience, l’arpentage et l’inspection restent confiés à vos professionnels inscrits.'],
  ['Pouvez-vous travailler sur des sites de forage, des usines et des chantiers actifs?', 'Oui. L’accès au site, les séances d’orientation, l’équipement de protection individuelle, les accompagnateurs et les permis sont organisés avec l’exploitant ou l’entrepreneur principal en préproduction, et le tournage est planifié en fonction des opérations, jamais l’inverse.'],
  ['Où travaillez-vous?', 'À Calgary, dans la région de Calgary et partout en Alberta, ainsi que pour des mandats nationaux et internationaux qualifiés. Les équipes se déplacent à votre lieu, des tours du centre-ville aux sites sur le terrain; nous n’exploitons pas de studio ni de bureau ouverts au public.'],
  ['Pouvez-vous livrer en français et en anglais?', 'Oui. Les versions française et anglaise, les sous-titres et les sous-titres codés sont planifiés dès le départ, de sorte que les campagnes nationales et les publics bilingues sont servis sans seconde production.'],
  ['Comment la confidentialité est-elle assurée?', 'Le matériel est transmis sous entente de confidentialité au moyen de liens de visionnement à accès contrôlé. Les équipements, installations, projets et résultats non divulgués sont filmés sur des plateaux fermés ou des sites contrôlés au besoin, et rien n’est publié ni réutilisé sans approbation écrite.'],
  ['À qui appartiennent les images et les photos?', 'La propriété et l’utilisation sont définies par écrit dans chaque proposition : médias, territoires, durée, talents et musique. Les usages à long terme et internes sont convenus d’avance afin que les contenus puissent être réutilisés sans surprise.'],
  ['Travaillez-vous sur des programmes à long terme autant que sur des projets ponctuels?', 'Oui. Une grande partie du travail se fait en partenariats annuels, en mandats mensuels et en programmes de documentation qui suivent un projet, une installation ou un calendrier de campagnes. Chaque programme est défini et proposé individuellement.'],
];

export const districts = [
  ['Centre-ville de Calgary', 'Le centre des sièges sociaux de l’Ouest canadien : sociétés énergétiques, pipelinières, financières et professionnelles dans des tours reliées par le réseau de passerelles +15. Médias d’entreprise, de direction et pour les investisseurs dans des bureaux en activité.'],
  ['Beltline et Victoria Park', 'Des rues denses et mixtes au sud du centre-ville, le parc du Stampede et le BMO Centre : agences, événements, hôtellerie et production de congrès.'],
  ['East Village', 'Un quartier reconstruit au confluent des rivières Bow et Elbow, avec la bibliothèque centrale, de nouvelles tours résidentielles et des espaces publics contemporains.'],
  ['Inglewood et Ramsay', 'Une rue principale patrimoniale, des entreprises créatives, des microbrasseries et la frange industrielle le long des voies ferrées : un décor vivant pour la production de produits et de marques.'],
  ['Districts industriels du sud-est', 'Foothills, Starfield, Shepard et les parcs industriels voisins : fabrication, équipement, distribution et cours de services sur le terrain pour le secteur de l’énergie.'],
  ['Nord-est et aéroport', 'L’aéroport international de Calgary, l’aviation, la logistique et la distribution le long de Deerfoot Trail et de Stoney Trail.'],
  ['University District et nord-ouest', 'L’Université de Calgary, le Foothills Medical Centre et des espaces de recherche et de technologie dans le nord-ouest de la ville.'],
  ['Airdrie', 'Une ville en forte croissance au nord de Calgary, sur le corridor QE2, avec des projets industriels et logistiques.'],
  ['Comté de Rocky View et Balzac', 'Des campus de distribution et de logistique, des terrains industriels et des terres agricoles au nord, à l’est et à l’ouest de la ville.'],
  ['Cochrane', 'Une ville en croissance à l’ouest de Calgary, dans les contreforts de la vallée de la Bow, avec des projets résidentiels, commerciaux et industriels légers.'],
  ['Okotoks et comté de Foothills', 'Au sud de Calgary : une ville en croissance, des ranchs et des terres agricoles, et le paysage des contreforts vers High River.'],
  ['Chestermere et Strathmore', 'À l’est de Calgary : des communautés riveraines d’un lac, l’agriculture et le corridor de la Transcanadienne vers le comté de Wheatland.'],
  ['Canmore et la vallée de la Bow', 'Des paysages de montagne le long de la Transcanadienne vers Banff et Kananaskis, utilisés depuis longtemps pour le cinéma, la publicité et la production en plein air.'],
  ['Alberta', 'Champs pétroliers, sables bitumineux, pipelines et traitement, électricité, agriculture, mines et foresterie dans toute la province. Les équipes se rendent sur les sites, dans les usines et sur les projets, où que soit le travail.'],
];

export const secondaryIndustries = ['Éducation et établissements de recherche', 'Tourisme', 'Institutions culturelles', 'Organismes sans but lucratif'];
