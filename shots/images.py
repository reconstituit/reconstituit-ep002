"""id | m=oameni, o=obiecte/locuri | prompt. Fiecare imagine se generează o singură dată. Trenul întreg vine din 3D; aici apar doar bucăți de vagon din aproape.
Minorii: niciodată chip, doar mâini, umbre, siluete foarte departe, din spate."""
STYLE_M=(" Photorealistic still frame from a high-end true crime documentary, 35mm film, anamorphic lens, natural skin texture, anatomically correct hands, relaxed natural posture, plain smooth unmarked fabric, realistic scale and gravity, restrained cinematic colour grade, clear foreground, midground and background, fine film grain. July 2011 in Romania.")
STYLE_O=(" Photorealistic still frame from a high-end true crime documentary, 35mm film, anamorphic lens, an empty scene containing only the described place and objects, believable worn metal, wood and concrete, all surfaces plain and blank, realistic scale and gravity, restrained cinematic colour grade, clear depth, fine film grain. July 2011 in Romania.")
HOT="Blazing hot July afternoon, hard sunlight, shimmering heat haze, bleached dry grass, "
NIGHT="Warm summer night, deep blue darkness, "
MIST="Early summer morning, low pale mist, soft diffused light, "
WAG="a long pale beige-grey steel freight wagon with vertical ribbed walls and a rounded roof"
CEF="a Romanian railway worker in his fifties with a grey moustache and a sunburnt lined face, faded dark blue work overalls, a plain orange reflective vest and a plain dark blue cap"
MEC="a heavyset Romanian train driver in his mid fifties with short grey hair, a round tired unshaven face, a pale blue short-sleeved shirt and dark trousers"
JAN="a Romanian gendarme in his early thirties with short dark hair and a square clean-shaven face, plain dark navy field uniform with rolled sleeves, plain dark navy cap and black boots"
GEN="men in plain dark navy field uniforms, plain dark navy caps and black boots"
PROC="a military prosecutor in his fifties with silver hair and thin metal glasses, dark charcoal suit, white shirt, dark tie"
POL="a Romanian police officer in his forties with a short beard, plain dark navy polo shirt, plain dark cap, work gloves"
CR="dark green wooden crate the size of a small suitcase, with two wooden battens on the lid and rope handles"
FZ="small cone-shaped dull grey metal fuze, about as long as a hand"
I={
"a1_station":("o",HOT+"an almost empty old Romanian border railway station seen along the tracks, rusty rails running to the horizon, a low faded station building on the left, a single bench in the shade, air trembling above the rails."),
"a2_walk":("m",HOT+CEF+" walks on grey gravel along "+WAG+", seen from behind at three-quarter angle, a long-handled inspection hammer in his right hand, long line of wagons ahead of him."),
"a2_stop":("m",HOT+"medium close-up of "+CEF+", he has just stopped and stares at something at chest height just outside the frame, mouth slightly open, sweat on his temples, the blurred steel wall of a freight wagon behind him."),
"x1_call":("m",HOT+CEF+" stands on grey gravel beside a freight wagon, turned back over his shoulder, left arm raised and waving for someone far away, shouting, inspection hammer in his right hand."),
"a4_fuze":("o","Extreme close-up of rows of identical "+FZ+"s standing upright in the carved wooden holders of an open dark green crate, one slanted beam of light, dust in the air, deep shadow around."),
"a5_gend":("m",HOT+"medium shot of "+JAN+", standing guard with a slung rifle beside the open door of a brown wooden-floored freight wagon, squinting into the sun, calm tired face."),
"a6_map":("m",HOT+"three plain-clothes investigators in short-sleeved shirts seen from behind lean over a large paper railway map spread on the bonnet of a dark car next to railway tracks, one points at it with a pen."),
"a7_hand":("o",NIGHT+"close view of the lid of a "+CR+" lying in tall dry grass, the dark shadow of a hand falling across the lid from the left, faint moonlight."),
"b2_factory":("o","Late afternoon in July, an old Romanian industrial plant with long brick halls and one tall chimney at the foot of green forested mountains, a railway siding entering through an open steel gate, warm low sun."),
"b2_load":("m","Interior of a loading dock beside "+WAG+" with its side wall slid open, a warehouse worker in a grey coverall and yellow gloves pushes a pallet jack carrying six dark green wooden crates onto the wagon floor, warm evening light."),
"b2_papers":("o","Close-up of a transport clipboard with several blurred stamped paper forms lying on top of a "+CR+", a pen beside it, warm evening light from an open loading gate, shallow depth of field so the text is unreadable."),
"b3_rocket":("o","Studio-like close-up in a dark workshop of one single "+FZ+" standing upright on a worn wooden bench, crisp machined rings, a rim of cold light, everything else black."),
"b4_door":("m","Evening light, two railway workers in grey coveralls and gloves push the tall sliding side wall of "+WAG+" shut, both leaning into it with straight arms, seen from the side."),
"b5_hand":("m",NIGHT+"extreme close-up of two gloved hands threading a thin twisted steel wire with a small round lead seal through the steel latch of a freight wagon, a lantern lighting the metal from the left."),
"b6_patrol":("m",NIGHT+"two "+GEN+" walk side by side with flashlights along a line of stationary freight wagons in a railway yard, seen from behind, two beams crossing on the gravel, a yard lamp far behind."),
"b6_lantern":("o",NIGHT+"a round pool of flashlight on the steel latch and small lead seal of a freight wagon, the rest of the wagon wall disappearing in darkness."),
"c4a_clock":("o",HOT+"an old round station clock on an iron bracket showing half past three, faded plaster wall, hard shadow, empty platform out of focus below."),
"d1_car":("o",HOT+"an old dusty dark red Dacia 1310 estate with its boot open parked on a dirt track beside a single railway line in a wide open field of dry grass, heat haze."),
"d1_cans":("m",HOT+MEC+" walks away from a railway embankment carrying one heavy metal jerrycan in each hand, shoulders pulled down by the weight, toward an old dark red Dacia 1310 estate waiting on a dirt track."),
"d2_look":("m",HOT+JAN+" sits in the half-open door of a brown freight wagon and looks out to the right with narrowed suspicious eyes, one hand on the door edge."),
"d2_note":("m","Close-up of a man's hand in a dark navy sleeve writing with a blue ballpoint pen in a small checked pocket notebook held on his knee, blurred scribble, bright sunlight, brown wooden wagon floor below."),
"d3_mec":("m","A plain interview room with a grey metal table and one window with half-closed blinds, "+MEC+" sits at the table with bowed head and clasped hands, stripes of daylight across his shirt."),
"d4_face":("m","Tight close-up of "+MEC+" in a dim interview room, looking down in shame and beginning to speak, stripes of daylight from blinds on his face."),
"d6_field":("o",HOT+"wide view of a single railway line crossing an endless flat field of dry yellow grass in southern Romania, deep fresh tyre marks on the dirt track beside it, a dark oil stain on the gravel."),
"d7_road":("m","Late afternoon July, a roadblock on a country road between sunflower fields, two police officers in plain dark navy shirts and orange vests stop a white Dacia Logan, one leans to the driver's window, more cars queue behind."),
"d7_heli":("o","A dark helicopter flying low above an endless dry cornfield at golden hour, corn bent by the rotor wash, long shadow on the field."),
"d8_jump":("m",NIGHT+"a grown man in dark clothes and a hood runs beside a slowly rolling freight wagon and reaches with both hands for its steel side ladder, seen from behind, motion blur in the gravel."),
"d8_grip":("m",NIGHT+"close-up of an adult's two black-gloved hands gripping the rungs of a steel ladder on the end of a moving freight wagon, blurred lights passing behind."),
"d8_throw":("o",NIGHT+"a "+CR+" tumbling out of the dark open side of a freight wagon toward tall grass, frozen in mid-fall just below the wagon floor, moonlight, dust."),
"d9_empty":("o",HOT+"low view through tall dry grass next to a railway embankment, flattened empty grass, a grasshopper on a stem in the foreground, wide empty field behind."),
"d10_cans":("o",HOT+"two empty dented metal jerrycans lying on their side in dry grass beside a dirt track, a few drops of fuel on the dust, railway line behind."),
"e1_press":("o",NIGHT+"inside a large newspaper printing hall, a fast web press with an endless blurred ribbon of newsprint running over steel rollers, warm lamps, ink stained floor."),
"e1a_truck":("o","Dusk over a military training field, the dark silhouette of an old six-wheeled army truck carrying a raised rectangular rack of forty rocket tubes on its back, orange horizon, dust, seen from the side in the distance."),
"e2_mic":("m","A spokesman in a grey suit seen from behind stands at a lectern in front of a cluster of plain microphones and bright camera lights, silhouettes of journalists beyond."),
"e2_general":("m","A retired army officer in his late sixties with white hair and a dark civilian jacket sits in a dark television studio, worried face, one key light from the left, cameras as dark shapes."),
"e3_paper":("m","Close-up of a hand in a grey suit sleeve pushing a single stamped paper form across a polished factory office desk toward the camera, blurred text, window light."),
"e4_paper":("m","Close-up of a woman's hand in a dark blazer sleeve taking a single stamped paper form from a glass desk in a modern trading company office, blurred text, cold window light."),
"e5_paper":("m","Close-up of the hand of a railway clerk in a pale blue shirt clipping a single stamped paper form on a wooden board in an old dispatcher's office, blurred text, a lamp."),
"e6_paper":("m","Close-up of a hand in a dark navy uniform sleeve holding a single crumpled stamped paper form at his side in a bare corridor, blurred text, fluorescent light."),
"e7_fax":("o","An old grey fax machine on a duty officer's desk at night, a sheet of paper slowly coming out of it, green display glow, blurred print."),
"e8_crates":("o","Four "+CR+"s standing side by side on a bare concrete floor under one hanging lamp, long shadows, dark warehouse behind."),
"e9_shadow":("m",NIGHT+"the long shadow of a grown man in a coat falling across a factory loading floor past stacked dark green crates, the man himself outside the frame, one yellow lamp."),
"e9_list":("m","Over-the-shoulder view of an investigator in a white shirt running his finger down a long blurred list of names on paper, desk lamp, dark office."),
"f1_row":("m","A bare corridor with cold fluorescent light, a row of "+GEN+" sits on a long wooden bench along the wall, caps in their hands, heads lowered, seen in sharp perspective from the end of the bench so that the row runs out of the frame."),
"f2_tv":("m","Inside a dim wooden freight wagon used as a guard room, four "+GEN+" seen from behind sit on benches in front of a small old television, its blue-white glow outlining their shoulders, the screen itself hidden behind them."),
"f2_proc":("m","Cold office light, "+PROC+" sits behind a desk with a thick file and looks straight ahead over his glasses, severe attentive face, dark blinds behind."),
"f3_face":("m","Close-up of "+JAN+" bareheaded, sitting under cold neon light in a bare office, jaw tight, eyes raised."),
"f4_talk":("m","Medium close-up of "+JAN+" bareheaded, at a table under cold neon light, leaning forward and speaking firmly, both open hands resting on the table."),
"g1_search":("m","Blue dusk at the edge of a forest, four search officers in plain dark navy polo shirts and caps walk in a line through tall grass with flashlights, seen from behind, last light between the trees."),
"g2_well":("o",NIGHT+"an old abandoned stone well with a broken concrete ring at the edge of a forest, nettles around it, one flashlight beam falling on its rim."),
"g2_down":("o",NIGHT+"view straight down into a deep dry stone well, a circle of flashlight at the bottom lighting three closed dark green wooden crates lying on dry leaves at different angles."),
"g2a_lid":("o",NIGHT+"close-up of the closed lid of a "+CR+" covered with dust and dry leaves, both steel clasps still shut, narrow beam of light."),
"g3_street":("o",NIGHT+"a quiet poor street at the edge of a town with low houses and wooden fences, one orange street lamp, a burnt charred wooden crate lying on the dirt verge."),
"g3_empty":("o","Close view into a small charred wooden crate, black burnt boards, ash, empty wooden holders inside, flashlight from above."),
"g4_sack":("o",NIGHT+"a white woven raffia sack lying half hidden in dark bushes, its mouth open, several "+FZ+"s catching the flashlight inside."),
"x3_radio":("m",NIGHT+"close-up of "+POL+" kneeling by dark bushes, holding a small plain black radio near his mouth, tense eyes, flashlight glow from below."),
"g6_detector":("m","Grey early morning, a search officer in a plain dark navy polo shirt sweeps a metal detector over high grass, seen from the side, other officers blurred behind."),
"g6_hands":("m","Close-up of two hands in worn work gloves parting tall wet grass and feeling the soil slowly, grey morning light."),
"g6a_men":("m","Two men in dark civilian jackets seen from behind stand by an unmarked black car at the edge of a small town at dawn and watch a dark street, thin mist."),
"h1_raid":("m",NIGHT+"police officers in plain dark navy uniforms with flashlights walk quickly through the yard of a low house, seen from behind, long beams in the dust, a dog house and laundry line."),
"h1_corr":("m",NIGHT+"a police station corridor, several adults in ordinary summer clothes sit on plastic chairs along the wall seen from behind and from far away, faces not visible, fluorescent light."),
"h1_swab":("o","Close-up of a sealed clear evidence tube with a cotton swab lying on a steel laboratory table beside an open paper envelope, cold light."),
"h2_snow":("o","Winter, an empty small railway station covered in fresh snow, untouched rails under snow, one lamp on in the blue dusk, silence."),
"h3_file":("m","Late summer light in an office, "+PROC+" closes a thick grey case file on his desk and rests his hand on it, half-closed blinds."),
"h4_clock":("o",MIST+"an old round station clock on an iron post in thick mist, its glass white with reflected sky so that no hands are visible, wet empty platform."),
"h5_feet":("o",MIST+"two long soft shadows falling across railway gravel and a wooden sleeper, whoever casts them stays outside the frame, dew on the stones."),
"h6_wire":("o",MIST+"extreme close-up of a broken twisted steel wire with a small round lead seal hanging from the latch of a freight wagon, a drop of dew on it."),
"h6_page":("o",NIGHT+"a single empty sheet of white paper lying on a dark desk under a small lamp, a fountain pen beside it, deep shadows."),
"h8_hammer":("o",MIST+"low close-up of an old claw hammer wedged under the lid of a "+CR+" on railway gravel, the lid lifted by two fingers' width, splinters, dark gap inside."),
"h8_open":("o",MIST+"an open dark green wooden crate on railway gravel, its lid thrown aside, rows of dull grey metal cones inside, an old claw hammer lying next to it."),
"h9_cart":("o",MIST+"an old wooden horse cart with rubber tyres seen from directly behind on a dirt track beside railway lines, four small dark green crates on its flat bed, a brown horse and the front of the cart dissolved in the mist."),
"h10_sil":("o",MIST+"far away on an empty railway line two very small dark human silhouettes seen from behind, almost dissolved in thick pale mist, wide empty frame."),
"h12_scale":("o","An old cast iron platform scale in a dim storeroom with one "+CR+" standing on it, warm lamp, dust."),
"h13_prints":("o",MIST+"close view of small shoe prints in damp grey dust beside a railway sleeper, a thin drag mark next to them."),
"i1_house":("o",NIGHT+"a low poor house with a tin roof at the edge of a town near a railway embankment, one small window flickering with blue television light, a horse cart in the yard."),
"i2_tv":("o",NIGHT+"dark small living room seen from behind an old armchair, a small old television glowing blue-white on a cabinet, on its screen a blurred picture of a freight train, the room otherwise empty and dark."),
"i3_glass":("o",NIGHT+"a glass of water tipped over on a plastic tablecloth in the blue flicker of a television, water running to the table edge, a chair pushed back."),
"i4_sack":("o",NIGHT+"a white woven raffia sack standing on the dirt floor of a dark shed, its top being pulled shut by a cord, the hands only as shadows on the wall."),
"i5_drag":("o",NIGHT+"a white woven sack lying in dry grass beside a railway line, a long drag mark leading to it through the dust, distant signal light."),
"k1_mec":("m","Late afternoon, "+MEC+" seen from behind walks away from a railway depot gate with a small old bag in his hand, long shadow, empty yard."),
"k2_door":("o","The tall heavy wooden double doors of an old Romanian courthouse, closed, worn brass handles, cold side light on the stone steps."),
"k2a_caps":("o","Five plain dark navy uniform caps lying in a row on a long wooden bench in an empty corridor, cold window light."),
"k3_corr":("m","A long corridor of a military court, three officers in plain dark olive dress uniforms walk away from the camera carrying folders, tall windows, cold light."),
"k3_shoulder":("m","Close-up from behind of the shoulder and neck of an officer in a plain dark olive dress uniform sitting in a courtroom, blurred judge's bench in front, side light."),
"k4_archive":("o","A dim court archive with endless shelves of grey files, one gap where a single file is missing, one hanging bulb, dust."),
"k6_pit":("o","Overcast flat light, an open round concrete cesspit with dark dirty water at the edge of a yard, its concrete lid moved aside, trampled mud."),
"k6_truck":("m","Overcast flat light, an old orange vacuum tanker truck parked beside an open concrete pit, a worker in rubber boots and long rubber gloves holds its thick ribbed suction hose down into the pit with both hands, two men in dark jackets watch."),
"k7_desk":("o",NIGHT+"a crowded operations desk seen from above, a paper railway map, three plain radios, coffee cups, scattered photographs turned face down, one lamp."),
"k8_water":("o","Macro of dark muddy water in a steel bucket slowly settling, a dull grey metal cone tip just breaking the surface, flat grey light."),
"k8_palm":("m","Close-up of one open hand in a wet muddy rubber glove holding a single muddy "+FZ+", flat grey daylight, blurred yard behind."),
"k9_bench":("o","A repair workshop bench with a long row of old scratched "+FZ+"s, some dull with age, brushes and rags, soft window light."),
}
# personaje care revin: ChatGPT (ține mai bine aceeași față); restul: Z-Image
GPT=[k for k,v in I.items() if any(c in v[1] for c in (CEF,MEC,JAN,PROC))]
def full(k): return I[k][1]+(STYLE_M if I[k][0]=="m" else STYLE_O)
if __name__=="__main__":
    print(len(I),"imagini;",sum(v[0]=="m" for v in I.values()),"cu oameni")
