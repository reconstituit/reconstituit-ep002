"""imaginile refăcute pe ChatGPT (cele din Z-Image aveau greșeli). Loturi de 16."""
HEAD=("Generate {n} separate photorealistic documentary still images, landscape 16:9, highest resolution available, one image per item, one after another, without asking me anything in between. Same documentary, same style as the previous set: 35mm film, anamorphic lens, natural skin texture, restrained cinematic colour grade, fine film grain, July 2011 in Romania. No readable text, logos, car badges, insignia, flags or police patches anywhere. Correct anatomy: every person has exactly two arms, every hand five fingers. Save each as PNG in ~/Downloads/reconstituit-ep002 with exactly the file name before the colon. "
"CRATE = a small weathered dark green WOODEN crate made of horizontal planks, about 58 cm long, 48 cm wide and only 22 cm high, flat plank lid with two wooden battens across it, rope handles on the short ends, no metal corners, never a suitcase or trunk. FUZE = a slender dull grey steel cone about 12 cm tall with a flat ringed base. WAGON = a long pale beige-grey steel freight wagon on rails with vertical ribs and rounded roof. HOT = blazing hot July afternoon, hard sunlight, dry bleached grass. NIGHT = warm summer night, deep blue darkness, small warm light sources. MIST = early summer morning, pale low mist, soft light. || ")
R=dict(
a4_fuze="extreme close-up into an open CRATE, rows of identical FUZEs standing upright in round holes of a wooden board, slanted beam of light, dust in the air.",
a7_hand="NIGHT, a closed CRATE lying in tall dry grass, only the shadow of a hand falls across its lid, faint moonlight.",
b2_load="a goods platform beside an open WAGON in warm evening light, a worker in grey coveralls and yellow gloves pulls a pallet truck with six stacked CRATEs onto the wooden wagon floor.",
b2_papers="close-up of a clipboard with completely blurred transport forms lying on the lid of a CRATE, a pen beside it, warm evening light, very shallow depth of field.",
b5_hand="NIGHT, extreme close-up of two gloved hands threading a thin twisted steel wire with a small round lead seal through the vertical steel latch bar of a WAGON, lantern light from the left.",
b6_lantern="NIGHT, a round pool of flashlight on the vertical steel latch bar of a WAGON with a small round lead seal hanging from a thin wire loop, the rest of the wall lost in darkness.",
c4a_clock="HOT, close view of an old round station clock on an iron bracket on a faded plaster wall, simple hour strokes instead of numerals, the hands showing exactly 3:30, hard shadow on the wall.",
d1_car="HOT, an old dusty dark red Dacia 1310 estate seen from behind with its rear tailgate open, parked on a dirt track beside a single non-electrified railway line in flat fields, nobody around.",
d2_note="HOT, close-up of a man's hand in a dark navy uniform sleeve writing with a blue pen in a small checked notebook held on his dark navy trouser knee, illegible scribble, wooden wagon floor below.",
d7_road="late afternoon, a roadblock on a country road between sunflower fields, a police officer in a plain dark navy shirt and orange vest leans to the open driver's window of a white Dacia Logan sedan, a second officer behind him with a raised hand, a queue of cars.",
d8_grip="NIGHT, close-up of exactly two black-gloved hands of one adult man gripping one rung of a steel ladder on the end wall of a moving freight wagon, blurred lights passing behind.",
d8_throw="NIGHT, a CRATE in mid-fall just below the open dark side of a WAGON on rails, tall grass below, moonlight, dust.",
e1_press="night shift inside a large newspaper printing hall without windows, a fast web press with an endless blurred ribbon of newsprint over steel rollers, warm lamps.",
e1a_truck="dusk over a military training field, dark side silhouette of an old six-wheeled Soviet-era army truck carrying a raised rectangular block of forty launch tubes behind the cab, orange horizon, dust.",
e2_general="a retired officer in his late sixties with white hair in a plain dark civilian jacket and open white shirt sits in a dark television studio, worried face, one key light from the left.",
e5_paper="close-up of a railway clerk's hand in a pale blue shirt pinning one completely blurred form to a wooden board in an old dispatcher's office, warm lamp.",
# lotul 2
e6_paper="close-up of a hand in a dark navy uniform sleeve holding one crumpled, completely blurred form at his side in a bare corridor, cold fluorescent light.",
f1_row="a bare corridor with cold fluorescent light, exactly ten men in plain dark navy field uniforms sit on one long wooden bench along the wall, bareheaded, caps in their hands, heads lowered, all ten visible in perspective.",
g2_well="NIGHT, an abandoned old stone well with a broken concrete ring at the edge of a forest, nettles around it, the beam of a flashlight held outside the frame falling on its rim.",
g2_down="NIGHT, view straight down into a deep narrow dry stone well, rough stone walls, at the bottom in a circle of flashlight three closed CRATEs lying on dry leaves at different angles.",
g2a_lid="NIGHT, close-up of the closed dusty lid of a CRATE with dry leaves on it, nails and planks intact, narrow beam of light.",
g6_detector="grey early morning, a search officer in a plain dark navy polo shirt sweeps a long-handled metal detector with a round coil over high grass, headphones on, two other officers blurred behind.",
h1_corr="NIGHT, a police station corridor seen from its far end, a row of adults in ordinary summer clothes sits on plastic chairs along the wall, all seen from behind, faces hidden, fluorescent light.",
h1_swab="close-up on a steel laboratory table of a sealed clear plastic tube with a complete cotton swab fully inside it, cap closed, beside a plain paper envelope, cold light.",
h4_clock="MIST, an old round station clock on an iron post on an empty wet platform, thick mist and white reflections cover its glass so that the dial is a plain white disc.",
h5_feet="MIST, two long soft human shadows falling across railway gravel and wooden sleepers, the people casting them stay outside the frame, dew on the stones.",
h6_wire="MIST, extreme close-up of a snapped thin twisted steel wire with a small round lead seal hanging from the vertical steel latch bar of a WAGON, a drop of dew on it.",
h8_hammer="MIST, low close-up of an old claw hammer wedged under the plank lid of a CRATE on railway gravel, the lid lifted by two centimetres, splinters, only the wooden handle and part of one hand visible at the top edge of the frame.",
h9_cart="MIST, an old wooden horse cart with rubber tyres seen from directly behind on a dirt track beside a railway line, exactly four CRATEs on its flat bed, a brown horse dissolved in the mist in front.",
h12_scale="one CRATE standing on the platform of an old cast iron warehouse scale with a tall column and sliding weight, dim storeroom, warm lamp from the side, dust.",
h13_prints="MIST, close view of a few small shoe prints pressed in damp grey dust beside a railway sleeper, a thin drag mark next to them.",
k6_truck="overcast flat light, an old orange vacuum tanker truck beside a small round concrete manhole in a yard, one worker in rubber boots and long rubber gloves lowers its thick ribbed suction hose into the manhole with both hands, two men in dark jackets watch.",
k8_palm="flat grey daylight, close-up of one open hand in a wet muddy rubber glove, palm up, holding a single muddy FUZE lying across the palm, blurred yard behind.",
)
K=list(R); B=[K[:16],K[16:]]
def msg(b): return HEAD.format(n=len(B[b]))+" || ".join(f"{k}.png: {R[k]}" for k in B[b])
if __name__=="__main__":
    import sys,json; print([len(b) for b in B]); print(json.dumps(msg(int(sys.argv[1]))))
