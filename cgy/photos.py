# Vancouver photo library: approved photographs, crop where needed, categories and alt text (EN/FR).
# Source register: /home/claude/vtm-src/register-raw.json (private). Output: library/, library.json, library-fr.json
import json, os
from PIL import Image, ImageOps
P = {
 1: ('production', 'Lighting stands and diffusion set up in a daylight studio', 'Pieds d’éclairage et diffuseurs installés dans un studio de lumière naturelle'),
 2: ('events', 'Stage set with a microphone stand under blue light', 'Scène avec pied de micro sous un éclairage bleu'),
 9: ('production', 'Silhouette of a person framed by a spotlight on a wall', 'Silhouette d’une personne découpée par un projecteur sur un mur'),
 10: ('events', 'Large audience gathered in front of an outdoor stage', 'Grand public rassemblé devant une scène extérieure'),
 13: ('production', 'Period interior dressed as a film set', 'Intérieur d’époque aménagé en décor de tournage'),
 15: ('production', 'Photo studio with softboxes around a white cyclorama', 'Studio photo avec boîtes à lumière autour d’un cyclorama blanc'),
 20: ('production', 'Studio microphone with a pop filter in a recording room', 'Micro de studio avec filtre antipop dans une salle d’enregistrement'),
 21: ('product', 'Rows of beverage cans seen from above', 'Rangées de canettes de boisson vues du dessus'),
 22: ('product', 'Salad and olive oil styled on a wooden table', 'Salade et huile d’olive mises en scène sur une table de bois'),
 23: ('product', 'Notebook, glass bottles and fishing flies arranged in a flat lay', 'Carnet, bouteilles de verre et mouches de pêche disposés à plat'),
 24: ('product', 'Onion, garlic and cucumber on a painted plate', 'Oignon, ail et concombre sur une assiette peinte'),
 25: ('product', 'Single tropical leaf on a weathered table', 'Une feuille tropicale sur une table patinée'),
 30: ('production', 'Film crew working on a set lit through tall windows', 'Équipe de tournage sur un plateau éclairé par de hautes fenêtres'),
 32: ('production', 'Camera operator lining up a shot indoors', 'Opérateur de caméra préparant un plan à l’intérieur'),
 39: ('production', 'Two cameras on stands in a dark studio', 'Deux caméras sur pied dans un studio sombre'),
 50: ('production', 'Camera operator riding a dolly on a location shoot', 'Opérateur de caméra sur un chariot de travelling en extérieur'),
 221: ('production', 'Editor working on a colour grade in a darkened suite', 'Monteur travaillant l’étalonnage dans une salle obscure'),
 54: ('engineering', 'Timber test samples laid out in a concrete frame', 'Échantillons de bois disposés dans un cadre de béton'),
 55: ('engineering', 'Geotechnical drill rig mounted on a pickup truck in open country', 'Foreuse géotechnique montée sur une camionnette en terrain ouvert'),
 56: ('engineering', 'Hands examining a soil core sample', 'Mains examinant une carotte de sol'),
 57: ('engineering', 'Soil core sample tested in the field', 'Carotte de sol analysée sur le terrain'),
 58: ('engineering', 'Worker among old and new foundations beneath a building', 'Ouvrier parmi d’anciennes et de nouvelles fondations sous un bâtiment'),
 108: ('engineering', 'Riveted steel truss of a bridge seen from below', 'Treillis d’acier riveté d’un pont vu du dessous'),
 101: ('infrastructure', 'Concrete arch viaduct crossing a valley', 'Viaduc en arc de béton franchissant une vallée'),
 104: ('infrastructure', 'Cable-stayed pedestrian bridges under construction over a river', 'Passerelles à haubans en construction au-dessus d’une rivière'),
 105: ('infrastructure', 'Bridge construction with cranes on a river', 'Construction d’un pont avec grues sur une rivière'),
 112: ('infrastructure', 'Steel arch bridge across a river canyon', 'Pont en arc d’acier franchissant un canyon'),
 200: ('finance', 'Lattice skylight above a building entrance', 'Verrière en treillis au-dessus d’une entrée'),
 59: ('construction', 'Stream channel being rebuilt on a construction site', 'Chenal de ruisseau en reconstruction sur un chantier'),
 64: ('construction', 'Bundled reinforcing steel on a site', 'Barres d’armature en faisceaux sur un chantier'),
 65: ('construction', 'Tower crane silhouetted at dusk', 'Grue à tour en silhouette au crépuscule'),
 70: ('construction', 'Steel frame building rising under a tower crane', 'Charpente d’acier s’élevant sous une grue à tour'),
 71: ('construction', 'Crew in hard hats placing reinforcing steel', 'Équipe casquée posant de l’acier d’armature'),
 74: ('construction', 'Circular shaft excavation seen from above', 'Excavation d’un puits circulaire vue du dessus'),
 76: ('construction', 'Rock saw on a tracked carrier at a site', 'Scie à roc sur porteur chenillé sur un chantier'),
 78: ('construction', 'Two tower cranes against an overcast sky', 'Deux grues à tour sur un ciel couvert'),
 80: ('construction', 'Red tower crane against a white sky', 'Grue à tour rouge sur un ciel blanc'),
 81: ('construction', 'Concrete building under construction beside a tower crane', 'Immeuble de béton en construction près d’une grue à tour'),
 83: ('construction', 'Red and white tower crane jib under a blue sky', 'Flèche de grue rouge et blanche sous un ciel bleu'),
 85: ('construction', 'Tower crane over a development site', 'Grue à tour au-dessus d’un terrain en développement'),
 86: ('construction', 'Crane lifting a load over an excavation', 'Grue soulevant une charge au-dessus d’une excavation'),
 89: ('construction', 'Concrete columns and beams in a building shell', 'Colonnes et poutres de béton dans un bâtiment en structure'),
 91: ('construction', 'Stacked timber shoring under a concrete slab', 'Étaiement de bois empilé sous une dalle de béton'),
 97: ('infrastructure', 'Overpass construction on a highway in winter', 'Construction d’un viaduc routier en hiver'),
 100: ('infrastructure', 'Highway widening with new concrete barriers', 'Élargissement d’autoroute avec nouvelles glissières de béton'),
 106: ('infrastructure', 'Rail line entering a tunnel portal', 'Voie ferrée entrant dans un portail de tunnel'),
 110: ('infrastructure', 'Suspension footbridge across a river', 'Passerelle suspendue au-dessus d’une rivière'),
 111: ('infrastructure', 'Highway viaduct curving through hillside terrain', 'Viaduc routier en courbe à flanc de colline'),
 113: ('infrastructure', 'Stone rail tunnel portal', 'Portail de tunnel ferroviaire en pierre'),
 94: ('vancouver', 'Burrard Bridge over False Creek in Vancouver', 'Le pont Burrard au-dessus de False Creek, à Vancouver'),
 109: ('vancouver', 'Waterfront Station on West Cordova Street in Vancouver', 'La gare Waterfront, rue West Cordova, à Vancouver'),
 144: ('vancouver', 'Cargo ship escorted by tugs in Vancouver Harbour, with the North Shore mountains behind', 'Navire escorté par des remorqueurs dans le port de Vancouver, devant les montagnes de la Rive-Nord'),
 146: ('vancouver', 'Container terminal cranes at the Port of Vancouver', 'Portiques d’un terminal à conteneurs du port de Vancouver'),
 188: ('vancouver', 'Downtown Vancouver street at dusk', 'Rue du centre-ville de Vancouver au crépuscule'),
 205: ('vancouver', 'Former bank building on West Hastings Street in downtown Vancouver', 'Ancien immeuble bancaire de la rue West Hastings, au centre-ville de Vancouver'),
 115: ('bc', 'Bridge over the West Arm of Kootenay Lake at Nelson, British Columbia, at night', 'Le pont de Nelson, sur le bras ouest du lac Kootenay, en Colombie-Britannique, de nuit'),
 137: ('bc', 'Inner Harbour in Victoria, British Columbia', 'L’arrière-port de Victoria, en Colombie-Britannique'),
 117: ('energy', 'High-voltage transmission towers', 'Pylônes de lignes à haute tension'),
 119: ('energy', 'Steel transmission structures at a power station', 'Structures de transport d’électricité à une centrale'),
 120: ('energy', 'Riveted steel penstock section on display', 'Section de conduite forcée en acier riveté exposée'),
 123: ('energy', 'Substation equipment and shadows seen from above', 'Équipement de poste électrique et ombres vus du dessus'),
 124: ('energy', 'Rows of substation structures', 'Rangées de structures de poste électrique'),
 125: ('energy', 'Transformers inside a substation yard', 'Transformateurs dans la cour d’un poste électrique'),
 126: ('energy', 'High-voltage switchyard gantries', 'Portiques d’un poste de sectionnement haute tension'),
 132: ('industrial', 'Industrial plant stacks silhouetted against the sky', 'Cheminées d’usine en silhouette sur le ciel'),
 130: ('industrial', 'Steel fabrication in a workshop', 'Fabrication d’acier dans un atelier'),
 133: ('industrial', 'Curved roller conveyor in a distribution facility', 'Convoyeur à rouleaux courbe dans un centre de distribution'),
 136: ('port', 'Scrap metal yard reflected in still water at a terminal', 'Cour de métaux recyclés reflétée dans l’eau d’un terminal'),
 134: ('port', 'Sunset over an industrial port', 'Coucher de soleil sur un port industriel'),
 135: ('port', 'Gantry cranes at a bulk terminal', 'Portiques de manutention à un terminal de vrac'),
 149: ('port', 'Ship-mounted cranes at a quay', 'Grues de navire à quai'),
 154: ('corporate', 'Corporate lobby with curved glass and lighting', 'Hall d’entreprise avec verre courbe et éclairage'),
 156: ('corporate', 'Meeting room with a long table and a pendant lamp', 'Salle de réunion avec longue table et suspension'),
 159: ('corporate', 'Boardroom with leather chairs and a winter view', 'Salle du conseil avec fauteuils de cuir et vue hivernale'),
 160: ('corporate', 'Glass meeting table by tall windows', 'Table de réunion en verre près de hautes fenêtres'),
 164: ('corporate', 'Long boardroom table under arched windows', 'Longue table de conseil sous des fenêtres cintrées'),
 171: ('corporate', 'Bright meeting room with industrial windows', 'Salle de réunion lumineuse aux fenêtres industrielles'),
 177: ('corporate', 'Bright boardroom with black chairs', 'Salle du conseil lumineuse aux chaises noires'),
 178: ('corporate', 'Long white boardroom table', 'Longue table de conseil blanche'),
 179: ('corporate', 'Open meeting room with long tables', 'Salle de réunion ouverte avec de longues tables'),
 181: ('corporate', 'Meeting room with a long table and a wall screen', 'Salle de réunion avec longue table et écran mural'),
 186: ('corporate', 'Brick-walled loft meeting room', 'Salle de réunion dans un loft aux murs de brique'),
 189: ('corporate', 'Angular glass and steel facade of a convention building', 'Façade angulaire de verre et d’acier d’un palais des congrès'),
 199: ('corporate', 'Mid-rise office building in a business park', 'Immeuble de bureaux dans un parc d’affaires'),
 170: ('finance', 'Grand banking hall with a coffered ceiling', 'Grand hall bancaire au plafond à caissons'),
 172: ('finance', 'Workspace inside a restored banking hall', 'Espace de travail dans un ancien hall bancaire restauré'),
 190: ('events', 'Banquet hall set with rows of chairs before a stage', 'Salle de réception garnie de rangées de chaises devant une scène'),
 191: ('events', 'Exhibition centre beside a highway interchange', 'Centre d’exposition près d’un échangeur routier'),
 194: ('events', 'Audience in a large auditorium', 'Public dans un grand auditorium'),
 210: ('tech', 'Computer motherboard in close-up', 'Carte mère d’ordinateur en gros plan'),
 211: ('tech', 'Technician working between server racks', 'Technicien travaillant entre des baies de serveurs'),
 212: ('tech', 'Aisle of server racks in a data centre', 'Allée de baies de serveurs dans un centre de données'),
 213: ('tech', 'Person walking between supercomputer racks', 'Personne marchant entre des baies de superordinateur'),
 218: ('tech', 'Processor chip held between two fingers', 'Puce de processeur tenue entre deux doigts'),
 225: ('tech', 'Lines of source code on a monitor', 'Lignes de code source sur un écran'),
 232: ('sport', 'Basketball arena filled with spectators', 'Aréna de basketball remplie de spectateurs'),
 237: ('sport', 'Soccer match under stadium lights at night', 'Match de soccer sous les projecteurs, de nuit'),
 240: ('sport', 'Empty indoor sports court', 'Terrain de sport intérieur vide'),
 244: ('sport', 'Domed sports facility at dusk in winter', 'Installation sportive sous dôme au crépuscule, en hiver'),
 # Revenue-priority supplement, 22 Dec 2026 (44 of 64 approved)
 245: ('construction', 'Workers climbing scaffolding stairs in silhouette', 'Ouvriers montant des escaliers d’échafaudage, en silhouette'),
 248: ('construction', 'Crew receiving material from a crane on a high-rise under construction', 'Équipe recevant des matériaux d’une grue sur une tour en construction'),
 249: ('construction', 'Red tower crane and operator cab above the treetops', 'Grue à tour rouge et sa cabine au-dessus des arbres'),
 252: ('engineering', 'Soil mechanics laboratory with rows of consolidation test frames', 'Laboratoire de mécanique des sols avec rangées de bâtis d’essai de consolidation'),
 253: ('engineering', 'Environmental engineering laboratory benches', 'Paillasses d’un laboratoire de génie de l’environnement'),
 254: ('engineering', 'Concrete testing laboratory with mixers and sample buckets', 'Laboratoire d’essais du béton avec malaxeurs et seaux d’échantillons'),
 256: ('engineering', 'Engineer adjusting an automated assembly station', 'Ingénieur réglant un poste d’assemblage automatisé'),
 259: ('engineering', 'Deep trench excavated for drainage infrastructure', 'Tranchée profonde creusée pour des infrastructures de drainage'),
 264: ('aviation', 'Light aircraft taxiing past a hangar at a regional airport', 'Avion léger circulant devant un hangar dans un aéroport régional'),
 267: ('mining', 'Terraced open-pit mine seen from the rim', 'Mine à ciel ouvert en gradins vue depuis le bord'),
 268: ('energy', 'Hydroelectric station beside its reservoir', 'Centrale hydroélectrique au bord de son réservoir'),
 269: ('energy', 'River gorge below a hydroelectric power plant', 'Gorge de rivière en aval d’une centrale hydroélectrique'),
 270: ('energy', 'Wind turbines on open farmland', 'Éoliennes sur des terres agricoles dégagées'),
 271: ('energy', 'Wind turbines on a snow-covered ridge', 'Éoliennes sur une crête enneigée'),
 272: ('energy', 'Thermal power station with cooling towers at dusk', 'Centrale thermique et ses tours de refroidissement au crépuscule'),
 273: ('energy', 'Two wind turbines under a stormy sky', 'Deux éoliennes sous un ciel d’orage'),
 274: ('energy', 'Wind farm silhouetted at sunrise', 'Parc éolien en silhouette au lever du soleil'),
 275: ('energy', 'Hydroelectric dam and control building on a river', 'Barrage hydroélectrique et son bâtiment de commande sur une rivière'),
 276: ('energy', 'Run-of-river hydroelectric plant and its spillway gates', 'Centrale hydroélectrique au fil de l’eau et ses vannes d’évacuation'),
 280: ('production', 'Cinema camera rig with a follow focus on set', 'Caméra de cinéma avec commande de mise au point sur un plateau'),
 282: ('finance', 'Financial chart on a tablet at a meeting table', 'Graphique financier sur une tablette à une table de réunion'),
 283: ('finance', 'Analytics dashboard on a laptop', 'Tableau de bord analytique sur un ordinateur portable'),
 284: ('finance', 'Desk with a calculator, ledger and laptop in raking light', 'Bureau avec calculatrice, registre et portable sous une lumière rasante'),
 288: ('finance', 'Executive facing the colonnade of an office tower', 'Cadre face à la colonnade d’une tour de bureaux'),
 291: ('product', 'Studio headphones on dark wood', 'Casque audio de studio sur un bois sombre'),
 292: ('product', 'Leather headphones beside a smartphone in low light', 'Casque en cuir à côté d’un téléphone intelligent, en lumière tamisée'),
 293: ('product', 'Rear panel of an amplifier in black and white', 'Panneau arrière d’un amplificateur en noir et blanc'),
 294: ('defence', 'Military transport aircraft under inspection in a maintenance hangar', 'Avion de transport militaire en inspection dans un hangar d’entretien'),
 296: ('defence', 'Wide-body research aircraft in a maintenance hangar', 'Avion de recherche gros-porteur dans un hangar d’entretien'),
 298: ('defence', 'Twin-engine aircraft prepared for testing in a hangar', 'Bimoteur préparé pour des essais dans un hangar'),
 300: ('industrial', 'Machinist clamping a part under a drill press', 'Machiniste fixant une pièce sous une perceuse à colonne'),
 301: ('industrial', 'Heavy industrial hall with overhead cranes', 'Grand hall industriel avec ponts roulants'),
 302: ('industrial', 'Torch cutting steel plate', 'Découpage au chalumeau d’une tôle d’acier'),
 303: ('industrial', 'Two welders at work in a dark workshop', 'Deux soudeurs à l’œuvre dans un atelier sombre'),
 305: ('healthcare', 'Robotic gripper placing medical devices in production trays', 'Pince robotisée plaçant des dispositifs médicaux dans des plateaux de production'),
 307: ('industrial', 'Welding at a workshop bench', 'Soudage à un établi d’atelier'),
 308: ('industrial', 'Ladle moving through a steelworks hall', 'Poche de coulée traversant le hall d’une aciérie'),
 309: ('defence', 'Military jet parked inside a hardened aircraft shelter', 'Avion de chasse stationné dans un abri renforcé'),
 314: ('defence', 'Exhaust nozzle of a fighter jet engine in a maintenance hangar', 'Tuyère d’un moteur d’avion de chasse dans un hangar d’entretien'),
 316: ('aviation', 'Airliner tail and engine inside a maintenance hangar', 'Empennage et réacteur d’un avion de ligne dans un hangar d’entretien'),
 317: ('aviation', 'Technician at a workstation beneath a supersonic airliner in a hangar', 'Technicien à un poste de travail sous un avion de ligne supersonique, dans un hangar'),
 318: ('aviation', 'Airliner nose gear and engines during ground servicing at dusk', 'Train avant et réacteurs d’un avion de ligne pendant l’entretien au sol, au crépuscule'),
 319: ('defence', 'Naval frigates moored alongside a quay', 'Frégates navales amarrées à quai'),
 325: ('mining', 'Terraced benches of an open-pit mine', 'Gradins d’une mine à ciel ouvert'),
 327: ('mining', 'Haul trucks on a switchback road inside an open pit', 'Camions de roulage sur une route en lacets dans une fosse à ciel ouvert'),
 328: ('mining', 'Bucket-wheel excavators and conveyors in a surface mine', 'Excavatrices à roue-pelle et convoyeurs dans une mine de surface'),
 329: ('mining', 'Bucket-wheel excavator working the benches of a strip mine', 'Excavatrice à roue-pelle sur les gradins d’une mine à découverte'),
 332: ('mining', 'Stone quarry benches in a mountain landscape', 'Gradins d’une carrière de pierre en montagne'),
 333: ('mining', 'Haul trucks and a loader on an open-pit mine floor', 'Camions de roulage et chargeuse au fond d’une mine à ciel ouvert'),
 339: ('mining', 'Cut faces of a dimension-stone quarry', 'Fronts de taille d’une carrière de pierre de taille'),
 344: ('mining', 'Rail track running through a lit underground mine drift', 'Voie ferrée traversant une galerie de mine souterraine éclairée'),
}
CROP = {188: (0, 0, 1640, None),  # right edge carries a retailer's storefront sign
        76: (860, 300, None, None),  # contractor logo and unit numbers
        156: (800, 0, None, None),  # company logo on the window glass
        264: (175, 0, None, None),  # operator sign at the left edge
        280: (0, 0, None, 4535),  # tripod maker's name on the head
        314: (1152, 300, 2380, None),  # national flag on the wall, insignia on the fin, visitors at the right
        316: (0, 420, None, None)}  # airline mark on the tail fin
# Vessel names retouched out of the hull (inpainting over flat paint); boxes in source pixels.
RETOUCH = {144: [(1175, 738, 1440, 790)], 149: [(850, 886, 975, 912)], 188: [(392, 430, 522, 494)],  # 188: bank sign
           # Equipment maker names on camera bodies, headsets, lights and grippers (supplement, 22 Dec 2026)
           279: [(2140, 320, 2475, 425, 14)], 281: [(1285, 850, 1405, 930, 22)],
           305: [(900, 115, 1075, 190, 22), (1095, 40, 1255, 115, 16)]}
def retouch(im, boxes, text=False):
    # text=True: mask only the lettering (pixels much brighter than the box's surface), so the surface texture stays intact.
    import cv2, numpy as np
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR); m = np.zeros(a.shape[:2], np.uint8)
    for x0, y0, x1, y1, *th in boxes:
        if not text: m[y0:y1, x0:x1] = 255; continue
        g = cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.int16)
        t = (g > np.median(g) + (th[0] if th else 38)).astype(np.uint8) * 255
        m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], cv2.dilate(t, np.ones((5, 5), np.uint8), iterations=2))
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a, m, 5 if text else 9, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))
TEXT_RETOUCH = {279, 281, 305}
if __name__ == '__main__':
    R = {r['n']: r for r in json.load(open('/home/claude/vtm-src/register-raw.json'))}
    approved = {n for n, r in R.items() if r['decision'] == 'Approved'}
    assert set(P) == approved, (sorted(approved - set(P)), sorted(set(P) - approved))
    lib, fr = [], {}
    for n, (c, en, f) in sorted(P.items()):
        im = ImageOps.exif_transpose(Image.open(R[n]['path'])).convert('RGB')
        if n in RETOUCH: im = retouch(im, RETOUCH[n], n in TEXT_RETOUCH)
        if n in CROP: x0, y0, x1, y1 = CROP[n]; im = im.crop((x0, y0, x1 or im.width, y1 or im.height))
        name = f'VTM-{c}-{n:03d}.jpg'; im.save(f'/home/claude/vancouver/library/{name}', quality=93, subsampling=0)
        lib.append({'id': f'v{n:03d}', 'file': name, 'w': im.width, 'h': im.height, 'o': 'p' if im.height > im.width * 1.05 else 'l', 'c': c, 'alt': en, 'n': n})
        fr[en] = f
    json.dump(lib, open('/home/claude/vancouver/library.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(fr, open('/home/claude/vancouver/library-fr.json', 'w'), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(lib), Counter(x['c'] for x in lib), Counter(x['o'] for x in lib))
