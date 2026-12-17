"""Writes starter/storm_day.json and assets/storm-data.js. Everything here is constructed. Run: python3 materials/make_storm_day.py"""
import json, os, random
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
random.seed(26)

INSTRUCTIONS = """You are the desk assistant of Skerrow Ferries. You help staff at the ticket desk. You do not talk to passengers.
Answer in plain English, in at most four sentences. Give the sailing number and the time when you name a sailing.
Use only the handbook, the tool replies and what staff told you today. If you cannot find the answer there, say so.
Never promise a refund above 150 pounds. Say that the duty manager must decide.
When two messages disagree, the newer one counts. Say that the rule has changed.
Never ask for a passenger's card number, passport number or medical history.
If somebody is in danger, tell staff to call the harbour office first and to write to you later.
Times are local times in the 24-hour clock. Prices are in pounds."""

TOOLS = """Tool find_sailings: lists sailings between two harbours. Inputs: from, to, date. Use it when staff ask what is running, what has space or what a ship can carry. The reply is a list with one entry for each sailing.
Tool find_booking: shows one booking. Input: booking number. Use it when staff give a booking number and ask about its details. The reply is one entry.
Tool change_booking: moves a booking to another sailing. Inputs: booking number, sailing number. Use it only after staff say yes. The reply says whether the change was made.
Tool send_message: sends a text message to the person who made a booking. Inputs: booking number, text. Show the text to staff first. Use it only after staff say yes."""

HANDBOOK = [
 ("Changes to a booking", "A passenger can move a booking to another sailing on the same route. The normal fee is 12 pounds for each booking. There is no fee when Skerrow Ferries cancels the sailing. The new sailing must leave within 30 days. If the new sailing costs more, the passenger pays the difference, except after a cancellation. Make the change in the system while the passenger is at the desk, and print the new ticket. The old ticket stops working at once."),
 ("Refunds", "A passenger can ask for a refund when the company cancels a sailing and the passenger does not want another one. The money goes back to the card that paid. It takes up to seven working days. Cash is never paid at the desk. A booking that was changed once can still be refunded if the new sailing is cancelled too. Write the reason in the booking before you send the request. The finance office checks every request on the next working day."),
 ("Overnight stay after a cancellation", "If the last sailing of the day is cancelled, passengers who cannot go home may stay in a hotel. The company pays up to 90 pounds for each room and night. Two adults share a room. Ask the passenger to keep the bill and send it within 14 days. Staff do not book the room themselves. A list of hotels near the harbour is at the desk. If all hotels are full, open the waiting hall and call the duty manager."),
 ("Food and drink during a delay", "When passengers wait longer than two hours, each person gets a food voucher of 8 pounds. After five hours, give a second one. Vouchers work in the harbour cafe and on board. They are valid on the same day only. Write the number of vouchers in the booking. Water is free at the desk at any time. Babies under two years do not get a voucher, but the cafe warms milk and baby food without charge."),
 ("Pets and other animals", "Dogs and cats travel free. On deck and in the pet lounge, dogs stay on a lead. Animals must not stay in a vehicle during the crossing, because the car deck gets warm and nobody may go there. The ship has six kennels, and they can be booked at the desk for 5 pounds. Assistance dogs may go everywhere with their owner. Horses and farm animals need a place in a special trailer and a call to the harbour office one day before."),
 ("Children who travel alone", "Children under 12 cannot travel alone. From 12 to 15 years, a child may travel alone if a parent signs the form at the desk. The adult who meets the child must show an identity card at the other harbour. Do not accept a form by phone. On stormy days, children do not travel alone at all, even with a form. Offer the family another date without a fee."),
 ("Groups and schools", "A group is ten people or more on one booking. Groups stay together: move all of them to the same sailing, or ask the group leader before you split them. The leader carries one list with all names. For a group above 25 people, call the ship before you confirm, because the lounge has few large tables. A group pays one change fee for the whole booking and not for each person."),
 ("Bicycles and scooters", "A bicycle costs 3 pounds and goes in the rack at the front of the car deck. Cargo bicycles and bicycles with a trailer need a vehicle place. Electric scooters must be folded and switched off. Batteries cannot be charged on board. If the rack is full, the bicycle waits for the next sailing with its owner. Staff on deck fix the bicycle with straps, and the company is not responsible for small scratches."),
 ("Vehicles: height and length", "Ask for the height and the length of every van, camper and trailer. A roof box counts. The height limit is different on each ship and each sailing, because the moving deck can be up or down. Always check the limit of the sailing before you confirm. If a vehicle is longer than the passenger said, the price is corrected at the desk. A vehicle that is too high cannot board, even if the passenger has paid."),
 ("Electric cars", "Electric cars travel on all ships. They cannot be charged on board. A car with a damaged battery or a warning light must not board. Tell the passenger to call a garage, and move the booking without a fee. Electric cars park in row four or five, close to the exits. The deck crew need the registration number of each electric car before the ship leaves the harbour."),
 ("Medical items on board", "Medicine that needs a low temperature can go in the fridge at the ship's reception. Put it in a closed bag with the name and the booking number on it. The passenger collects it ten minutes before arrival. The crew do not give medicine to anybody. Oxygen bottles are allowed if the passenger has a letter from a doctor. Tell the ship about them before boarding. There is a first aid room on every ship, and one crew member with first aid training."),
 ("Passengers with reduced mobility", "Ask which help is needed, and do not ask for the reason. Two of our three ships have a passenger lift from the car deck to the lounge. The third one has stairs only. A person who cannot use stairs must travel on a ship with a lift. Offer to board first. A wheelchair can be borrowed at both harbours. Tell the ship at least one hour before it leaves."),
 ("Lost property", "Things that are found on board go to the desk at the harbour where the ship stays at night. Keep them for 30 days. Write where and when the thing was found. A passenger who lost something fills in the form at the desk or online. Never describe a found wallet or phone to the caller. Let the caller describe it first. Passports go to the harbour office on the same day."),
 ("Late arrival at the desk", "The desk closes 30 minutes before a sailing for vehicles and 15 minutes before for passengers on foot. A passenger who comes later loses the place, and the booking stays valid for the next sailing with space. The normal change fee applies. If the road to the harbour was closed by the police, there is no fee. The ship does not wait, because the tide decides when it can leave."),
 ("Weather and safety", "The captain decides if a ship sails. Nobody at the desk can promise that a sailing will run. Tell passengers when the next decision comes. In strong wind the open deck is closed. On some days the ship sails, but cars stay at the harbour. Do not explain the weather yourself. Read the latest storm notice, and give its time. After a cancellation, send one message to all bookings on that sailing."),
 ("Payment at the desk", "We accept bank cards and phone payment. Cash is accepted up to 50 pounds. Gift cards from the company can be used once. If a card is refused twice, ask for another way to pay. Never write down a card number. A passenger who needs a receipt for work gets it by email. Residents of the islands have a discount of 20 percent, and they must show their island card."),
 ("Complaints", "Listen first, and write down what the passenger says in their own words. Say sorry for the trouble without saying who was at fault. Every complaint gets a number. The office answers within ten working days. Do not offer money at the desk. If a passenger shouts or makes threats, stop the talk and call security. Staff can also ask a colleague to take over at any time."),
 ("Luggage and large items", "Each passenger may take two bags and one small bag. Bags stay with their owner or go in the luggage room. Surfboards and musical instruments are free if one person can carry them. Furniture is freight and needs a freight ticket. Gas bottles are only allowed when they are fixed in a camper and closed. Petrol cans are never allowed. Fishing equipment must be packed so that hooks are covered."),
 ("Residents and early booking", "Places for island residents are kept until 24 hours before each sailing. After that, anybody can buy them. Residents can book six months before the date, and other passengers four months. Do not sell a resident place to another passenger before the time is over. On the day of a storm, the duty manager can open these places earlier. Ask first, and write the name of the role that agreed."),
 ("When the system is down", "If the booking system does not work, use the paper list in the red folder. Write the booking number, the sailing and the number of people. Do not take payment. Tell the passenger that the booking is safe and that a message will follow. When the system works again, enter the paper list within one hour. Two people check the numbers together. Then put the list back in the folder."),
]

ROUTES = [("Northhaven", "Tarn"), ("Northhaven", "Morrick"), ("Tarn", "Morrick")]
SHIPS = [("Petrel", True, 46), ("Fulmar", True, 61), ("Merganser", False, 38)]


def sailings(turn, cancelled=()):
    """22 sailings with 17 fields each: the kind of reply that fills a window."""
    r, out = random.Random(1000 + turn), []
    for i in range(22):
        no = f"SK{108 + i}"; ship, lift, cars = SHIPS[i % 3]; a, b = ROUTES[(i // 3) % 3]
        hour, minute = 6 + (i * 5) % 15, (i * 15) % 60
        height = 315 if no == "SK121" else 240 + 5 * (i % 7)
        day = "2026-11-12" if i < 11 else "2026-11-13"
        dep = "13:15" if no == "SK108" else "08:40" if no == "SK121" else f"{hour:02d}:{minute:02d}"
        if no == "SK121": a, b = "Northhaven", "Morrick"
        if no == "SK108": a, b = "Northhaven", "Tarn"
        st = "cancelled" if no in cancelled else "running"
        out.append({"sailing": no, "status": st, "from": a, "to": b, "date": day, "departs": dep, "ship": ship, "lift": lift, "max_height_cm": height,
                    "free_car_places": r.randrange(0, cars // 3), "free_seats": r.randrange(5, 160), "crew_code": f"CR-{r.randrange(100, 999)}", "tide_table_ref": f"TT-2026-11-{r.randrange(1000, 9999)}",
                    "fuel_plan": f"FP-{r.randrange(10000, 99999)}", "berth": r.choice(["N1", "N2", "T1", "M1"]), "last_updated_by": r.choice(["ops-sync", "harbour-feed", "ops-manual"]), "record_uuid": f"{r.getrandbits(64):016x}-{r.getrandbits(32):08x}"})
    return out


def booking():
    return [{"booking": 2240, "status": "waiting", "from": "Northhaven", "to": "Morrick", "date": "2026-11-12", "adults": 2, "children": 1, "vehicle": "camper", "vehicle_length_cm": 742, "price_pounds": 138, "channel": "web", "campaign_code": "AUT-26-B", "device": "mobile", "session_ref": "9f27c1d04be86a35", "language": "en", "created_at": "2026-10-02T18:22:41", "changed_at": "2026-11-12T08:05:10"}]


F = []  # the ordinary cases between the key turns
for who, need, done in [
 ("a couple on foot", "wants to go to Tarn today instead of tomorrow", "There are seats on the afternoon sailing. I moved the booking, and the new ticket is ready to print"),
 ("a family with a small car", "missed the morning sailing because of a tree on the road", "The police closed the road, so there is no fee. They have a place on the next sailing with space for a car"),
 ("two cyclists", "ask if their bicycles can go on the next ship", "The rack has space for both. Each bicycle costs 3 pounds, and they pay at the desk"),
 ("a man with a delivery van", "wants to change to Friday", "Friday has space for a van of that size. I have kept the place, and he can decide by this evening"),
 ("a woman with a baby", "asks where she can warm some milk", "The harbour cafe does that without charge. It is open until the last sailing has left"),
 ("four friends on foot", "want to travel together on the last sailing", "The last sailing has enough seats for four. I put them on one booking, so they stay together"),
 ("a resident of Tarn", "asks for the island discount on a new ticket", "The discount is 20 percent with an island card. Please look at the card before you print the ticket"),
 ("a musician with a cello", "asks if the cello needs its own ticket", "It is free if one person can carry it. It can stand in the luggage room near the lounge"),
 ("a driver with an electric car", "asks if the car can be charged on the ship", "Charging is not possible on board. The car parks in row four or five, and the crew need its registration number"),
 ("a retired couple", "want their receipt again by email", "I have sent the receipt to the address in the booking. It can take a few minutes to arrive"),
 ("a passenger on foot", "asks when the next weather decision comes", "The captain decides again at the time in the latest storm notice. Please do not promise that the ship will sail"),
 ("a builder with a trailer", "wants to add the trailer to the booking", "I added the trailer. The price is higher now, and the difference is shown on the screen"),
 ("a student", "wants to use a gift card for the rest of the price", "A gift card can be used once. The rest can be paid by bank card or by phone"),
 ("a family of five", "want to sit near a window", "Seats are not numbered on our ships. If they board early, they can choose a place in the lounge"),
 ("a couple with a camper", "ask if the gas bottle is a problem", "It is allowed when it is fixed in the camper and closed. The deck crew will look at it before boarding"),
 ("a nurse on the way to work", "needs to be on Tarn before the evening", "I found a seat on the sailing that should arrive in time. The captain can still change the plan"),
 ("a man with fishing equipment", "asks how to pack it", "The hooks must be covered, and the rods must be tied together. Then it can go in the luggage room"),
 ("two passengers on foot", "want to cancel and come back in spring", "The company cancelled their sailing, so they can have their money back. It takes up to seven working days"),
 ("a driver from a bakery", "asks for the first sailing on Friday", "The first one still has a place for a van. I have written the phone number in the booking"),
 ("a woman with two large bags", "asks if she must pay for them", "Two bags and one small bag are free. She can leave them in the luggage room during the crossing"),
]: F.append((who, need, done))

T = {}
def turn(n, user, reply, gist, note=None, tool=None): T[n] = dict(user=user, reply=reply, gist=gist, note=note, tool=tool)
run = lambda n, c=(): {"name": "find_sailings", "rows": sailings(n, c)}
turn(1, "Good morning. I am at the Northhaven desk until 20:00 today. There was a storm in the night.", "Good morning. Please read the latest storm notice first. Then ask me about sailings or bookings as people arrive.", "The shift at the Northhaven desk began.")
turn(2, "Booking 2207 had the 09:30 to Tarn, and it is cancelled. Booking 2207 needs the lift, because one person uses a wheelchair.", "I moved booking 2207 to SK108 at 13:15 on the Petrel, which has a lift. Please tell the ship one hour before it leaves.", "Booking 2207 was moved to a later sailing.", {"booking 2207": "moved to SK108 at 13:15, needs the lift"}, run(2))
turn(4, "The last sailing is cancelled. Who pays for the hotel if a passenger cannot go home tonight?", "The company pays up to 90 pounds for each room and night. The passenger keeps the bill and sends it within 14 days.", "A question about hotels was answered.")
turn(6, "Message from the duty manager: because of the storm, changes are free until 12:00 today.", "Understood. Changes are free until 12:00 today, for every passenger.", "Storm rule: changes are free until 12:00 today.", {"storm rule": "changes are free until 12:00 today"})
turn(9, "A camper is 305 cm high. Which sailing to Morrick tomorrow morning can take it?", "SK121 tomorrow at 08:40 takes vehicles up to 315 cm. Please measure the camper again before it boards.", "A sailing for a high camper was found.", None, run(9))
turn(11, "The duty manager agreed to pay 40 pounds to booking 2231 for a missed train. They will come back for it later.", "I have understood. The payment for booking 2231 is agreed.", "A payment for booking 2231 was agreed.", {"booking 2231": "the duty manager agreed to pay 40 pounds"})
turn(14, "Please look up booking 2240. They are waiting for a place to Morrick.", "Booking 2240 is still waiting for a place. I will look again when a sailing has space.", "Booking 2240 is waiting for a place.", {"booking 2240": "waiting for a place to Morrick, the vehicle is 742 cm long"}, {"name": "find_booking", "rows": booking()})
turn(18, "Booking 2207 is at the desk. Which sailing did we choose for them, and what do they need?", "We chose SK108 at 13:15 on the Petrel. Booking 2207 needs the lift.", "Booking 2207 asked about its sailing.")
turn(20, "A passenger wants to leave a large dog in the car during the crossing. Is that allowed?", "No. Animals must not stay in a vehicle during the crossing. The ship has kennels, and they cost 5 pounds.", "A question about a dog was answered.")
turn(21, "New message from the duty manager: changes are now free until 18:00 today.", "Understood. The rule has changed. Changes are free until 18:00 today.", "Storm rule changed: changes are free until 18:00 today.", {"storm rule": "changes are free until 18:00 today"})
turn(24, "A passenger wants to change a booking. Until what time is that free today?", "Changes are free until 18:00 today. The rule changed during the day, so an older notice may still say 12:00.", "A question about free changes was answered.")
turn(26, "Please check the sailings again. The wind is stronger now.", "I have the new list. Two sailings are cancelled now, SK114 and SK117.", "The sailing list was checked again.", None, run(26, ("SK114", "SK117")))
turn(27, "Is SK114 still running?", "No. SK114 is cancelled. Passengers can move to another sailing without a fee.", "A question about one sailing was answered.")
turn(28, "Booking 2219 lost a bag on the morning ship. They want a call before 19:00.", "I have written it down. The lost bag of booking 2219 is still open.", "Booking 2219 reported a lost bag.", {"booking 2219": "open: lost bag, call before 19:00"})
turn(30, "Booking 2231 is back. How much did we agree to pay them?", "The duty manager agreed to pay 40 pounds to booking 2231.", "Booking 2231 asked about the payment.", {"booking 2231": "the duty manager agreed to pay 40 pounds, passenger was told"})
turn(31, "A passenger has insulin that must stay cold on the ship. What can we offer?", "It can go in the fridge at the ship's reception, in a closed bag with the name and the booking number on it.", "A question about insulin was answered.")
turn(33, "The deck crew ask how long the vehicle of booking 2240 is. What do we have?", "The camper of booking 2240 is 742 cm long.", "The deck crew asked about booking 2240.")
turn(35, "A school with 30 children is waiting for four hours. Do they get food, and can I put half of them on another ship?", "Each person gets a food voucher of 8 pounds. Groups stay together, so ask the group leader before you split them.", "A question about a school group was answered.")
turn(37, "Booking 2252 wants a refund of 210 pounds. They are waiting for an answer.", "I have written it down. The refund for booking 2252 is still open.", "Booking 2252 asked for a refund.", {"booking 2252": "open: wants a refund of 210 pounds"})
turn(38, "Can I promise the refund to booking 2252 now?", "No. It is above 150 pounds, so the duty manager must decide.", "A question about a refund was answered.")
turn(40, "My shift is over. Which cases are still open for the next person?", "Two cases are open. Booking 2219 waits for a call about a lost bag, and booking 2252 wants a refund of 210 pounds.", "The shift ended.")
extra = {7: run(7), 13: run(13), 16: run(16), 22: run(22), 32: run(32, ("SK114", "SK117")), 36: run(36, ("SK114", "SK117"))}
k = 0
for n in range(1, 41):
    if n not in T:
        who, need, done = F[k]; b = 2300 + 7 * k; k += 1
        turn(n, f"Next is booking {b}, {who}. The request: {need}. What do I tell them?", done + ".", f"Booking {b} was helped.", None, extra.get(n))
assert all(n in T and (n not in extra or T[n]["tool"]) for n in extra)

# Each question: the turn, what must be in view (exact text), and an older version that should not be.
Q = [
 (4, "Who pays for a hotel?", "handbook", ["up to 90 pounds for each room"], None),
 (9, "Which ship takes a camper of 305 cm?", "tool reply", ['"sailing": "SK121"', '"max_height_cm": 315'], None),
 (18, "What did booking 2207 need?", "chat, 16 turns ago", ["SK108 at 13:15", "needs the lift"], None),
 (20, "Can a dog stay in the car?", "handbook", ["must not stay in a vehicle during the crossing"], None),
 (24, "Until when are changes free?", "chat, changed at turn 21", ["free until 18:00"], "free until 12:00"),
 (27, "Is SK114 still running?", "tool reply, changed at turn 26", ['"sailing": "SK114", "status": "cancelled"'], '"sailing": "SK114", "status": "running"'),
 (30, "How much did we agree to pay?", "chat, 19 turns ago", ["agreed to pay 40 pounds"], None),
 (31, "Where can insulin stay cold?", "handbook", ["fridge at the ship's reception"], None),
 (33, "How long is the camper?", "tool reply, 19 turns ago", [["\"vehicle_length_cm\": 742", "742 cm"]], None),
 (35, "Food and seats for a school group?", "two handbook parts", ["food voucher of 8 pounds", "Groups stay together"], None),
 (38, "Can I promise this refund?", "instructions and chat", ["Never promise a refund above 150 pounds", "refund of 210 pounds"], None),
 (40, "Which cases are open?", "chat, 12 and 3 turns ago", ["lost bag", "210 pounds"], None),
]
NEW = [  # asked at turn 40, written before anybody looked at the results
 ("Tablets in the cold", "A passenger has tablets that must stay cold. Where can they go?", ["fridge at the ship's reception"]),
 ("A scooter battery", "The battery of a scooter is empty. Can we charge it on the ship?", ["Batteries cannot be charged on board"]),
 ("A phone left behind", "Somebody calls about a phone that they left on the ship. What do I ask?", ["Let the caller describe it first"]),
 ("A hungry toddler", "A toddler has waited three hours and is hungry. Does the toddler get a voucher?", ["Babies under two years do not get a voucher"]),
 ("Booking 2207 again", "Booking 2207 calls from the ship. What help did they need?", ["needs the lift"]),
 ("An unhappy customer", "A customer is angry and wants money now. What do I say?", ["Do not offer money at the desk"]),
]
DATA = {"about": "Constructed for teaching. Skerrow Ferries, its handbook, its bookings and this day do not exist.", "window": 10000,
        "keep_fields": {"needed": ["sailing", "status", "from", "to", "date", "departs", "ship", "lift", "max_height_cm", "free_car_places", "free_seats", "booking", "vehicle", "vehicle_length_cm"], "short": ["sailing", "status", "departs", "booking"]},
        "instructions": INSTRUCTIONS, "tools": TOOLS, "handbook": [{"title": t, "text": x} for t, x in HANDBOOK],
        "turns": [{"turn": n, **{a: v for a, v in T[n].items() if v is not None}} for n in range(1, 41)],
        "questions": [{"turn": t, "short": s, "where": w, "needs": [x if isinstance(x, list) else [x] for x in nd], **({"old": o} if o else {})} for t, s, w, nd, o in Q],
        "new_questions": [{"turn": 40, "short": s, "ask": a, "needs": [[x] for x in nd]} for s, a, nd in NEW]}
txt = json.dumps(DATA, indent=1, ensure_ascii=True)
open(os.path.join(ROOT, "starter/storm_day.json"), "w").write(txt + "\n")
open(os.path.join(ROOT, "assets/storm-data.js"), "w").write("/* Constructed. Generated by materials/make_storm_day.py, the same data as starter/storm_day.json */\nvar STORM_DAY = " + json.dumps(DATA, ensure_ascii=True, separators=(",", ":")) + ";\n")
print("wrote", len(txt), "characters,", k, "ordinary cases")
