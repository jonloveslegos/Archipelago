from BaseClasses import Location
import typing


class AdvData(typing.NamedTuple):
    id: typing.Optional[int]
    game_id: str
    vanilla_item_id: str
    region: str


class DustAETAdvancement(Location):
    game: str = "DustAET"


advancement_table = {
    "Starting Ability 1": AdvData(0, "Starting Ability 1", "~3", 'The Glade P1'),
    "Starting Ability 2": AdvData(0, "Starting Ability 2", "~4", 'The Glade P1'),
    "Starting Ability 3": AdvData(0, "Starting Ability 3", "~5", 'The Glade P1'),
    "Ability 0": AdvData(0, "Ability 0", "~0", 'The Glade P2'), # Glade | Dust Storm ability orb
    "Ability 1": AdvData(0, "Ability 1", "~1", 'Aurora Village'), # Abadis Forest | Ability orb from beating Fuse
    "Ability 2": AdvData(0, "Ability 2", "~2", 'The Sorrowing Meadow'),
    "Ability 10": AdvData(0, "Ability 10", "~10", 'The Glade P2'), # Glade | Ability at start
    "Ability 12": AdvData(0, "Ability 12", "~12", 'The Glade P2'), # Glade | Aerial Dust Storm ability orb 
    "Ability 14": AdvData(0, "Ability 14", "~14", 'Cirromon Caverns P2'),
    "Ability 15": AdvData(0, "Ability 15", "~15", 'Blackmoor Mountains'),
    "Ability 16": AdvData(0, "Ability 16", "~16", 'The Sorrowing Meadow'),
    "Ability 17": AdvData(0, "Ability 17", "~17", 'Blackmoor Mountains'),
    "Blue Resonance Gem": AdvData(0, "Blue Resonance Gem", "321", 'Aurora Village'), # Archers' Pass | Item from meeting Haley
    "Red Resonance Gem": AdvData(0, "Red Resonance Gem", "322", 'Aurora Village'), # Cirromon Caverns | Gift from accepting Blop quest
    "Green Resonance Gem": AdvData(0, "Green Resonance Gem", "323", 'The Sorrowing Meadow'),
    "Yellow Resonance Gem": AdvData(0, "Yellow Resonance Gem", "324", 'Blackmoor Mountains'),
    "White Resonance Gem": AdvData(0, "White Resonance Gem", "325", 'Aurora Village'), # Ivydale | Item from Corbin
    "Rainbow Resonance Gem": AdvData(0, "Equip cave12 RainbowKey 1", "328", 'The Sorrowing Meadow'),
    "Challenge 1 Giant Augment": AdvData(0, "challenge00 0equip", "126", 'Aurora Village'), # Abadis Forest | Trial reward
    "Challenge 2 Key 1": AdvData(0, "challenge01 0key", "305", 'Aurora Village'), # Village | Trial key
    "Challenge 2 Wetsuit": AdvData(0, "challenge01b 0equip", "194", 'Aurora Village'), # Village | Trial reward
    "Challenge 3 Spectral Vest": AdvData(0, "challenge02 0equip", "199", 'Aurora Village'),
    "Challenge 4 Warrior Pendant": AdvData(0, "challenge03 0equip", "79", 'Cirromon Caverns P2'),
    "Challenge 5 Ring": AdvData(0, "challenge04 0equip", "251", 'The Sorrowing Meadow'),
    "Challenge 6 Chest 1 Item 1": AdvData(0, "challenge05 0", "131", 'Cirromon Caverns P2'), # Archers' Pass | Trial chest
    "Challenge 6 Scrap Augment": AdvData(0, "challenge05 0equip", "128", 'Cirromon Caverns P2'), # Archers' Pass | Trial reward
    "Glade Key 1": AdvData(0, "intro01 0key", "305", 'The Glade P1'), # Glade | Key left of start
    "Glade Key 2": AdvData(0, "intro05 0key", "305", 'The Glade P2'), # Glade | Key inside first wind tunnel
    "Glade Key 3": AdvData(0, "intro06 0key", "305", 'The Glade P2'), # Glade | Second key inside double key cave
    "Glade Key 4": AdvData(0, "intro06 1key", "305", 'The Glade P2'), # Glade | First key inside double key cave
    "Glade Key 5": AdvData(0, "intro07 0key", "305", 'The Glade P2'), # Glade | Key in room above shop
    "Glade Key 6": AdvData(0, "intro07b 0key", "305", 'Aurora Village'), # Glade | Key behind bomb wall near shop
    "Glade Key 7": AdvData(0, "intro07b 1key", "305", 'Aurora Village'), # Glade | Key next to shop save
    "Glade Key 8": AdvData(0, "intro08c 0key", "305", 'Cirromon Caverns P1'), # Glade | First key after slide next to friend
    "Glade Key 9": AdvData(0, "intro08c 1key", "305", 'Cirromon Caverns P1'), # Glade | Second key after slide next to friend
    "Glade Chest 1 Item 1": AdvData(0, "intro01b 0", "0", 'The Glade P2'), # Glade | Chest near start (Item 1)
    "Glade Chest 1 Item 2": AdvData(0, "intro01b 0", "1", 'The Glade P2'), # Glade | Chest near start (Item 2)
    "Glade Chest 1 Item 3": AdvData(0, "intro01b 0", "301", 'The Glade P2'), # Glade | Chest near start (Item 3)
    "Glade Chest 2 Item 1": AdvData(0, "intro05 0", "2", 'The Glade P2'), # Glade | Chest above first wind tunnel (Item 1)
    "Glade Chest 2 Item 2": AdvData(0, "intro05 0", "2", 'The Glade P2'), # Glade | Chest above first wind tunnel (Item 2)
    "Glade Chest 2 Item 3": AdvData(0, "intro05 0", "182", 'The Glade P2'), # Glade | Chest above first wind tunnel (Item 3)
    "Glade Chest 3 Item 1": AdvData(0, "intro07b 0", "0", 'The Glade P2'), # Glade | Chest at shop (Item 1)
    "Glade Chest 3 Item 2": AdvData(0, "intro07b 0", "0", 'The Glade P2'), # Glade | Chest at shop (Item 2)
    "Glade Chest 3 Item 3": AdvData(0, "intro07b 0", "61", 'The Glade P2'), # Glade | Chest at shop (Item 3)
    "Glade Chest 4 Item 1": AdvData(0, "intro02b 0", "2", 'Cirromon Caverns P2'), # Glade | Chest after alternate region entrance slide (Item 1)
    "Glade Chest 4 Item 2": AdvData(0, "intro02b 0", "2", 'Cirromon Caverns P2'), # Glade | Chest after alternate region entrance slide (Item 2)
    "Glade Chest 4 Item 3": AdvData(0, "intro02b 0", "192", 'Cirromon Caverns P2'), # Glade | Chest after alternate region entrance slide (Item 3)
    "Glade Wall 1": AdvData(0, "intro01b 0wall", "4", 'The Glade P2'), # Glade | Wall right of start
    "Glade Wall 2": AdvData(0, "intro01b 1wall", "4", 'The Glade P2'), # Glade | Wall blocking initial chest
    "Glade Wall 3": AdvData(0, "intro05 0wall", "4", 'The Glade P2'), # Glade | Wall at first wind tunnel
    "Glade Wall 4": AdvData(0, "intro06 0wall", "4", 'The Glade P2'), # Glade | Second wall blocking double key cave
    "Glade Wall 5": AdvData(0, "intro06 1wall", "4", 'The Glade P2'), # Glade | First wall blocking double key cave
    "Glade Wall 6": AdvData(0, "intro02b 0wall", "4", 'Aurora Village'), # Glade | First bomb wall at alternate region entrance
    "Glade Wall 7": AdvData(0, "intro07b 0wall", "4", 'Aurora Village'), # Glade | Bomb wall left of shop
    "Glade Wall 8": AdvData(0, "intro07b 1wall", "4", 'Aurora Village'), # Glade | Bomb wall right of shop
    "Glade Wall 9": AdvData(0, "intro08 0wall", "4", 'Aurora Village'), # Glade | First bomb wall in room right of save
    "Glade Wall 10": AdvData(0, "intro08 1wall", "4", 'Aurora Village'), # Glade | Second bomb wall in room right of save
    "Glade Wall 11": AdvData(0, "intro08b 0wall", "4", 'Aurora Village'),
    "Glade Wall 12": AdvData(0, "intro08b 1wall", "4", 'Aurora Village'),
    "Glade Wall 13": AdvData(0, "intro02b 1wall", "4", 'Cirromon Caverns P1'), # Glade | Second bomb wall at alternate region entrance
    "Glade Wall 14": AdvData(0, "intro08c 0wall", "4", 'Cirromon Caverns P1'), # Glade | Bomb wall after slide next to friend
    "Glade Wall 15": AdvData(0, "intro08c 1wall", "4", 'Cirromon Caverns P1'), # Glade | Wall after slide next to friend
    "Glade Fidget Feeble Fruit Gift 1": AdvData(0, "Equip intro02 0 5", "0", 'The Glade P2'), # Glade | Fidget Gift after first fight (Item 1)
    "Glade Fidget Feeble Fruit Gift 2": AdvData(0, "Equip intro02 0 5", "0", 'The Glade P2'), # Glade | Fidget Gift after first fight (Item 2)
    "Glade Fidget Feeble Fruit Gift 3": AdvData(0, "Equip intro02 0 5", "0", 'The Glade P2'), # Glade | Fidget Gift after first fight (Item 3)
    "Glade Fidget Feeble Fruit Gift 4": AdvData(0, "Equip intro02 0 5", "0", 'The Glade P2'), # Glade | Fidget Gift after first fight (Item 4)
    "Glade Fidget Feeble Fruit Gift 5": AdvData(0, "Equip intro02 0 5", "0", 'The Glade P2'), # Glade | Fidget Gift after first fight (Item 5)
    "Glade Shopkeeper Blueprint Gift": AdvData(0, "Blueprint intro07b 190 1", "-190", 'The Glade P2'), # Glade | Gift from shopkeeper
    "Sanctuary Standing Item": AdvData(0, "sanc02 0equip", "326", 'Aurora Village'), # Sanctuary | Item on table
    "Village Key 1": AdvData(0, "village05 0key", "305", 'Aurora Village'), # Village | Second key after bomb wall
    "Village Key 2": AdvData(0, "village05 1key", "305", 'Aurora Village'), # Village | First key after bomb wall
    "Village Wall 1": AdvData(0, "village05 0wall", "4", 'Aurora Village'), # Village | Bomb wall at cave entrance
    "Village Chest 1 Item 1": AdvData(0, "village02 0", "10", 'Aurora Village'), # Village | Chest on left side (Item 1)
    "Village Chest 1 Item 2": AdvData(0, "village02 0", "10", 'Aurora Village'), # Village | Chest on left side (Item 2)
    "Village Chest 1 Item 3": AdvData(0, "village02 0", "10", 'Aurora Village'), # Village | Chest on left side (Item 3)
    "Village Chest 1 Item 4": AdvData(0, "village02 0", "3", 'Aurora Village'), # Village | Chest on left side (Item 4)
    "Village Chest 1 Item 5": AdvData(0, "village02 0", "242", 'Aurora Village'), # Village | Chest on left side (Item 5)
    "Village Chest 2 Item 1": AdvData(0, "village03 0", "10", 'Aurora Village'), # Village | Chest on right side (Item 1)
    "Village Chest 2 Item 2": AdvData(0, "village03 0", "300", 'Aurora Village'), # Village | Chest on right side (Item 2)
    "Village Chest 2 Item 3": AdvData(0, "village03 0", "62", 'Aurora Village'), # Village | Chest on right side (Item 3)
    "Village Fidget Doll 1": AdvData(0, "Equip village03 307 2", "307", 'Cirromon Caverns P1'),
    "Village Fidget Doll 2": AdvData(0, "Equip village03 307 2", "307", 'Cirromon Caverns P1'),
    "Village Hotdog 1": AdvData(0, "Equip village03 16 3", "16", 'Everdawn Basin'),
    "Village Hotdog 2": AdvData(0, "Equip village03 16 3", "16", 'Everdawn Basin'),
    "Village Hotdog 3": AdvData(0, "Equip village03 16 3", "16", 'Everdawn Basin'),
    "Village Birthday Cake 1": AdvData(0, "Equip village02alt0 BirthdayCake 2", "20", 'Cirromon Caverns P1'),
    "Village Birthday Cake 2": AdvData(0, "Equip village02alt0 BirthdayCake 2", "20", 'Cirromon Caverns P1'),
    "Village Revival Stone 1": AdvData(0, "Equip village02alt0 301 2", "301", 'Cirromon Caverns P1'),
    "Village Revival Stone 2": AdvData(0, "Equip village02alt0 301 2", "301", 'Cirromon Caverns P1'),
    "Village NPC Blueprint Gift": AdvData(0, "Blueprint village01 128 1", "-128", 'Aurora Village'), # Village | Avgustin gift
    "Village Key Gift 1": AdvData(0, "Equip village01 TreasureKey 3", "305", 'Aurora Village'),
    "Village Key Gift 2": AdvData(0, "Equip village01 TreasureKey 3", "305", 'Aurora Village'),
    "Village Key Gift 3": AdvData(0, "Equip village01 TreasureKey 3", "305", 'Aurora Village'),
    "Ivydale Key 1": AdvData(0, "ivy01 0key", "305", 'Cirromon Caverns P2'), # Ivydale | First key after slide
    "Ivydale Key 2": AdvData(0, "ivy01 1key", "305", 'Cirromon Caverns P2'), # Ivydale | Second key after slide
    "Ivydale Wall 1": AdvData(0, "ivy01 0wall", "4", 'Ivydale Glen'), # Ivydale | Second wall blocking cave exit
    "Ivydale Wall 2": AdvData(0, "ivy01 1wall", "4", 'Ivydale Glen'), # Ivydale | First wall blocking cave exit
    "Ivydale Wall 3": AdvData(0, "ivy02 0wall", "4", 'Ivydale Glen'), # Ivydale | Bomb wall after fall
    "Ivydale Laundry": AdvData(0, "ivy02 0equip", "338", 'Ivydale Glen'), # Ivydale | Item next to ivy
    "Smith Chest 1 Item 1": AdvData(0, "smith03 0", "126", 'Archers\' Pass'), # Archers' Pass | Chest behind false wall at shop
    "Smith Chest 2 Item 1": AdvData(0, "smith03b 2", "301", 'Archers\' Pass'), # Archers' Pass | Third chest in secret room from finger leap
    "Smith Chest 3 Item 1": AdvData(0, "smith03b 0", "194", 'Archers\' Pass'), # Archers' Pass | First chest in secret room from finger leap
    "Smith Chest 4 Item 1": AdvData(0, "smith03b 1", "65", 'Archers\' Pass'), # Archers' Pass | Second chest in secret room from finger leap
    "Smith Key 1": AdvData(0, "smith00 0key", "305", 'Archers\' Pass'),
    "Smith Key 3": AdvData(0, "smith04b 0key", "305", 'Archers\' Pass'),
    "Smith Key 4": AdvData(0, "smith04b 1key", "305", 'Archers\' Pass'),
    "Smith Key 2": AdvData(0, "smith04 0key", "305", 'Archers\' Pass'), # Archers' Pass | Key in hole at room after shop
    "Smith Key 7": AdvData(0, "smith05 0key", "305", 'Cirromon Caverns P2'),
    "Smith Key 6": AdvData(0, "smith05 1key", "305", 'Cirromon Caverns P2'),
    "Smith Key 8": AdvData(0, "smith05 2key", "305", 'Cirromon Caverns P2'),
    "Smith Key 5": AdvData(0, "smith06 0key", "305", 'Archers\' Pass'), # Archers' Pass | Key right before Smith
    "Smith Wall 1": AdvData(0, "smith00 0wall", "4", 'Archers\' Pass'),
    "Smith Wall 2": AdvData(0, "smith04 0wall", "4", 'Archers\' Pass'), # Archers' Pass | Wall in hole at room after shop
    "Smith Wall 3": AdvData(0, "smith04 1wall", "4", 'Archers\' Pass'), # Archers' Pass | First wall blocking many gem doors room
    "Smith Wall 4": AdvData(0, "smith04 2wall", "4", 'Archers\' Pass'), # Archers' Pass | Second wall blocking many gem doors room
    "Forest Chest 4 Item 1": AdvData(0, "forest09b 0", "16", 'Abadis Forest'),
    "Forest Chest 4 Item 2": AdvData(0, "forest09b 0", "132", 'Abadis Forest'),
    "Forest Chest 3 Item 1": AdvData(0, "forest08 0", "12", 'Abadis Forest'), # Abadis Forest | Chest next to slime in room after blue gem door (Item 1)
    "Forest Chest 3 Item 2": AdvData(0, "forest08 0", "12", 'Abadis Forest'), # Abadis Forest | Chest next to slime in room after blue gem door (Item 2)
    "Forest Chest 3 Item 3": AdvData(0, "forest08 0", "12", 'Abadis Forest'), # Abadis Forest | Chest next to slime in room after blue gem door (Item 3)
    "Forest Chest 3 Item 4": AdvData(0, "forest08 0", "14", 'Abadis Forest'), # Abadis Forest | Chest next to slime in room after blue gem door (Item 4)
    "Forest Chest 3 Item 5": AdvData(0, "forest08 0", "300", 'Abadis Forest'), # Abadis Forest | Chest next to slime in room after blue gem door (Item 5)
    "Forest Chest 3 Item 6": AdvData(0, "forest08 0", "305", 'Abadis Forest'), # Abadis Forest | Chest next to slime in room after blue gem door (Item 6)
    "Forest Chest 2 Item 1": AdvData(0, "forest04c 0", "301", 'Abadis Forest'),
    "Forest Chest 2 Item 2": AdvData(0, "forest04c 0", "200", 'Abadis Forest'),
    "Forest Chest 1 Item 1": AdvData(0, "forest02 0", "124", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 1)
    "Forest Chest 1 Item 2": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 2)
    "Forest Chest 1 Item 3": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 3)
    "Forest Chest 1 Item 4": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 4)
    "Forest Chest 1 Item 5": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 5)
    "Forest Chest 1 Item 6": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 6)
    "Forest Chest 1 Item 7": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 7)
    "Forest Chest 1 Item 8": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 8)
    "Forest Chest 1 Item 9": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 9)
    "Forest Chest 1 Item 10": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 10)
    "Forest Chest 1 Item 11": AdvData(0, "forest02 0", "1", 'Abadis Forest'), # Abadis Forest | Chest inside wind tunnel (Item 11)
    "Forest Key 1": AdvData(0, "forest03 0key", "305", 'Abadis Forest'), # Abadis Forest | Key in room after first shop
    "Forest Key 2": AdvData(0, "forest07 0key", "305", 'Abadis Forest'), # Abadis Forest | Key on random ledge near blue gem door
    "Forest Key 3": AdvData(0, "forest08 0key", "305", 'Abadis Forest'), # Abadis Forest | Key on ledge above left entrance of destroyed camp
    "Forest Key 4": AdvData(0, "forest08 1key", "305", 'Abadis Forest'), # Abadis Forest | Key above gap in bridge at destroyed camp
    "Forest Key 5": AdvData(0, "forest09 0key", "305", 'Abadis Forest'), # Abadis Forest | Key at waterfall
    "Forest Key 6": AdvData(0, "forest11 0key", "305", 'Abadis Forest'), # Abadis Forest | Key in room after Fuse
    "Forest Wall 1": AdvData(0, "forest07 0wall", "4", 'Abadis Forest'),
    "Forest Wall 2": AdvData(0, "forest08c 0wall", "4", 'Abadis Forest'), # Abadis Forest | Bomb wall above fire wall
    "Forest Wall 3": AdvData(0, "forest09 0wall", "4", 'Abadis Forest'), # Abadis Forest | First wall blocking waterfall
    "Forest Wall 4": AdvData(0, "forest09 1wall", "4", 'Abadis Forest'), # Abadis Forest | Second wall blocking waterfall
    "Forest Haley Device": AdvData(0, "forest07 0equip", "320", 'Abadis Forest'),
    "Poisioned Event Item 1": AdvData(0, "SideEvent 8 3 2", "3", 'Aurora Village'), # Get poisoned (Item 1)
    "Poisioned Event Item 2": AdvData(0, "SideEvent 8 3 2", "3", 'Aurora Village'), # Get poisoned (Item 2)
    "Cove Key 1": AdvData(0, "cove01b 0key", "305", 'Hidden Cove'),
    "Cove Key 2": AdvData(0, "cove01b 1key", "305", 'Hidden Cove'),
    "Cove Wall 1": AdvData(0, "cove01 0wall", "4", 'Hidden Cove'),
    "Cove Teleport Stone": AdvData(0, "cove02 0equip", "300", 'Hidden Cove'),
    "Cove Chest 1 Item 1": AdvData(0, "cove01 0", "14", 'Hidden Cove'),
    "Cove Chest 1 Item 2": AdvData(0, "cove01 0", "14", 'Hidden Cove'),
    "Cove Chest 1 Item 3": AdvData(0, "cove01 0", "14", 'Hidden Cove'),
    "Cove Chest 1 Item 4": AdvData(0, "cove01 0", "71", 'Hidden Cove'),
    "Farm Chest 1 Item 1": AdvData(0, "farm01 0", "10", 'Geehan\'s Farm'),
    "Farm Chest 1 Item 2": AdvData(0, "farm01 0", "10", 'Geehan\'s Farm'),
    "Farm Chest 1 Item 3": AdvData(0, "farm01 0", "10", 'Geehan\'s Farm'),
    "Farm Chest 1 Item 4": AdvData(0, "farm01 0", "191", 'Geehan\'s Farm'),
    "Farm Wall 1": AdvData(0, "farm01 0wall", "4", 'Geehan\'s Farm'),
    "Farm Wall 2": AdvData(0, "farm01 1wall", "4", 'Geehan\'s Farm'),
    "Farm Wall 3": AdvData(0, "farm01 2wall", "4", 'Geehan\'s Farm'),
    "Farm Wall 4": AdvData(0, "farm01 3wall", "4", 'Geehan\'s Farm'),
    "Farm Wall 5": AdvData(0, "farm01 4wall", "4", 'Geehan\'s Farm'),
    "Farm Wall 6": AdvData(0, "farm02 0wall", "4", 'Geehan\'s Farm'),
    "Farm Watch": AdvData(0, "farm02 0equip", "341", 'Geehan\'s Farm'),
    "Cave Wall 1": AdvData(0, "cave02b 0wall", "4", 'Cirromon Caverns P1'), # Cirromon Caverns | First bomb wall blocking main path
    "Cave Wall 2": AdvData(0, "cave02b 1wall", "4", 'Cirromon Caverns P2'), # Cirromon Caverns | Second bomb wall blocking main path
    "Cave Key 1": AdvData(0, "cave02 0key", "305", 'Cirromon Caverns P1'), # Cirromon Caverns | Key at entrance
    "Cave Key 2": AdvData(0, "cave02b 0key", "305", 'Cirromon Caverns P2'), # Cirromon Caverns | Third key in wind tunnel after slide
    "Cave Key 3": AdvData(0, "cave02b 1key", "305", 'Cirromon Caverns P2'), # Cirromon Caverns | First key in wind tunnel after slide
    "Cave Key 4": AdvData(0, "cave02b 2key", "305", 'Cirromon Caverns P2'), # Cirromon Caverns | Second key in wind tunnel after slide
    "Cave Key 5": AdvData(0, "cave05b 0key", "305", 'Cirromon Caverns P1'),
    "Cave Key 6": AdvData(0, "cave05b 1key", "305", 'Cirromon Caverns P1'),
    "Cave Key 7": AdvData(0, "cave05b 2key", "305", 'Cirromon Caverns P1'),
    "Cave Key 8": AdvData(0, "cave08 0key", "305", 'Cirromon Caverns P1'), # Cirromon Caverns | Key next to first sheep
    "Cave Key 9": AdvData(0, "cave12 0key", "305", 'Cirromon Caverns P1'), # Cirromon Caverns | Key inside town next to wall
    "Cave Key 10": AdvData(0, "cave12b 0key", "305", 'The Sorrowing Meadow'),
    "Cave Key 11": AdvData(0, "cave12b 1key", "305", 'Cirromon Caverns P1'),
    "Cave Key 12": AdvData(0, "cave12b 2key", "305", 'Cirromon Caverns P1'),
    "Cave Key 13": AdvData(0, "cave13 0key", "305", 'Cirromon Caverns P1'), # Cirromon Caverns | Key in room above town
    "Cave Key 14": AdvData(0, "cave19 0key", "305", 'Cirromon Caverns P2'),
    "Cave Key 15": AdvData(0, "cave21 0key", "305", 'Cirromon Caverns P2'),
    "Cave Key 16": AdvData(0, "cave21 1key", "305", 'Cirromon Caverns P2'),
    "Cave Key 17": AdvData(0, "cave23 0key", "305", 'The Sorrowing Meadow'),
    "Cave Key 18": AdvData(0, "cave27 0key", "305", 'Cirromon Caverns P2'),
    "Cave Wall 4": AdvData(0, "cave12 0wall", "4", 'Cirromon Caverns P1'), # Cirromon Caverns | Wall inside town
    "Cave Wall 5": AdvData(0, "cave12 1wall", "4", 'Cirromon Caverns P2'),
    "Cave Wall 6": AdvData(0, "cave13 0wall", "4", 'The Sorrowing Meadow'),
    "Cave Wall 7": AdvData(0, "cave15 0wall", "4", 'Cirromon Caverns P1'),
    "Cave Wall 9": AdvData(0, "cave27 0wall", "4", 'Cirromon Caverns P1'),
    "Cave Wall 8": AdvData(0, "cave19 0wall", "4", 'The Sorrowing Meadow'),
    "Cave Chest 2 Item 1": AdvData(0, "cave04 0", "-252", 'Cirromon Caverns P1'), # Cirromon Caverns | Upper chest in hole before town
    "Cave Chest 9 Item 1": AdvData(0, "cave27 0", "-254", 'The Sorrowing Meadow'),
    "Cave Chest 8 Item 1": AdvData(0, "cave24 0", "13", 'The Sorrowing Meadow'),
    "Cave Chest 8 Item 2": AdvData(0, "cave24 0", "13", 'The Sorrowing Meadow'),
    "Cave Chest 8 Item 3": AdvData(0, "cave24 0", "13", 'The Sorrowing Meadow'),
    "Cave Chest 8 Item 4": AdvData(0, "cave24 0", "13", 'The Sorrowing Meadow'),
    "Cave Chest 8 Item 5": AdvData(0, "cave24 0", "13", 'The Sorrowing Meadow'),
    "Cave Chest 8 Item 6": AdvData(0, "cave24 0", "249", 'The Sorrowing Meadow'),
    "Cave Chest 7 Item 1": AdvData(0, "cave22 0", "-195", 'The Sorrowing Meadow'),
    "Cave Chest 6 Item 1": AdvData(0, "cave19b 0", "-139", 'Cirromon Caverns P2'),
    "Cave Chest 5 Item 1": AdvData(0, "cave17 0", "15", 'The Sorrowing Meadow'),
    "Cave Chest 5 Item 2": AdvData(0, "cave17 0", "12", 'The Sorrowing Meadow'),
    "Cave Chest 5 Item 3": AdvData(0, "cave17 0", "12", 'The Sorrowing Meadow'),
    "Cave Chest 5 Item 4": AdvData(0, "cave17 0", "12", 'The Sorrowing Meadow'),
    "Cave Chest 5 Item 5": AdvData(0, "cave17 0", "12", 'The Sorrowing Meadow'),
    "Cave Chest 5 Item 6": AdvData(0, "cave17 0", "12", 'The Sorrowing Meadow'),
    "Cave Chest 5 Item 7": AdvData(0, "cave17 0", "73", 'The Sorrowing Meadow'),
    "Cave Chest 4 Item 1": AdvData(0, "cave05b 0", "15", 'Cirromon Caverns P1'),
    "Cave Chest 4 Item 2": AdvData(0, "cave05b 0", "13", 'Cirromon Caverns P1'),
    "Cave Chest 4 Item 3": AdvData(0, "cave05b 0", "250", 'Cirromon Caverns P1'),
    "Cave Chest 3 Item 1": AdvData(0, "cave04 1", "10", 'Cirromon Caverns P1'), # Cirromon Caverns | Lower chest in hole before town (Item 1)
    "Cave Chest 3 Item 2": AdvData(0, "cave04 1", "10", 'Cirromon Caverns P1'), # Cirromon Caverns | Lower chest in hole before town (Item 2)
    "Cave Chest 3 Item 3": AdvData(0, "cave04 1", "10", 'Cirromon Caverns P1'), # Cirromon Caverns | Lower chest in hole before town (Item 3)
    "Cave Chest 3 Item 4": AdvData(0, "cave04 1", "-70", 'Cirromon Caverns P1'), # Cirromon Caverns | Lower chest in hole before town (Item 4)
    "Cave Chest 1 Item 1": AdvData(0, "cave02 0", "127", 'Cirromon Caverns P1'), # Cirromon Caverns | First chest near entrance (Item 1)
    "Cave Chest 1 Item 2": AdvData(0, "cave02 0", "12", 'Cirromon Caverns P1'), # Cirromon Caverns | First chest near entrance (Item 2)
    "Cave Chest 1 Item 3": AdvData(0, "cave02 0", "12", 'Cirromon Caverns P1'), # Cirromon Caverns | First chest near entrance (Item 3)
    "Cave Chest 1 Item 4": AdvData(0, "cave02 0", "12", 'Cirromon Caverns P1'), # Cirromon Caverns | First chest near entrance (Item 4)
    "Cave Wall 3": AdvData(0, "cave05b 0wall", "4", 'Cirromon Caverns P1'),
    "Cave Light Ring": AdvData(0, "Equip cave12 249 1", "249", 'Cirromon Caverns P2'), # Cirromon Caverns | Gift from accepting FloHop quest
    "Cave Doenjang 1": AdvData(0, "Equip cave12 Doenjang 3", "17", 'Cirromon Caverns P1'), # Cirromon Caverns | FloHop Red Moss quest reward (Item 1)
    "Cave Doenjang 2": AdvData(0, "Equip cave12 Doenjang 3", "17", 'Cirromon Caverns P1'), # Cirromon Caverns | FloHop Red Moss quest reward (Item 2)
    "Cave Doenjang 3": AdvData(0, "Equip cave12 Doenjang 3", "17", 'Cirromon Caverns P1'), # Cirromon Caverns | FloHop Red Moss quest reward (Item 3)
    "Cave Reed's Box": AdvData(0, "Equip cave12 ReedBox 1", "339", 'Cirromon Caverns P1'),
    "Cave Sheep 1": AdvData(0, "Equip cave08 0 GappySheep 1", "336", 'Cirromon Caverns P2'), # Cirromon Caverns | Sheep next to key before town
    "Cave Sheep 2": AdvData(0, "Equip cave12 0 GappySheep 1", "336", 'Cirromon Caverns P2'),
    "Cave Sheep 3": AdvData(0, "Equip cave12 1 GappySheep 1", "336", 'The Sorrowing Meadow'), # Cirromon Caverns | Sheep inside town past slide
    "Cave Sheep 4": AdvData(0, "Equip cave13 0 GappySheep 1", "336", 'Cirromon Caverns P1'), # Cirromon Caverns | Sheep in room above town
    "Cave Sheep 5": AdvData(0, "Equip cave15 0 GappySheep 1", "336", 'Cirromon Caverns P1'), # Cirromon Caverns | Sheep in room two below town
    "Cave Sheep 6": AdvData(0, "Equip cave21 0 GappySheep 1", "336", 'The Sorrowing Meadow'),
    "Cave Red Moss 1": AdvData(0, "cave24 0equip", "337", 'The Sorrowing Meadow'),
    "Cave Red Moss 2": AdvData(0, "cave24 1equip", "337", 'The Sorrowing Meadow'),
    "Cave Red Moss 3": AdvData(0, "cave24 2equip", "337", 'The Sorrowing Meadow'),
    "Cave Stick": AdvData(0, "cave14 0equip", "335", 'The Sorrowing Meadow'), # Cirromon Caverns | Item in room below town through slide
    "Cave Red Orb": AdvData(0, "cave15 1equip", "306", 'Cirromon Caverns P1'),
    "Meadow Key 1": AdvData(0, "grave03 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 2": AdvData(0, "grave04 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 3": AdvData(0, "grave04 1key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 4": AdvData(0, "grave04 2key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 5": AdvData(0, "grave07 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 6": AdvData(0, "grave07 1key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 7": AdvData(0, "grave11 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 8": AdvData(0, "grave20 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 9": AdvData(0, "grave21 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 10": AdvData(0, "grave21 1key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 11": AdvData(0, "grave21 2key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 12": AdvData(0, "grave23 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 13": AdvData(0, "grave24 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 14": AdvData(0, "grave24 1key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 15": AdvData(0, "grave13 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 16": AdvData(0, "grave13b 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 17": AdvData(0, "grave13b 1key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 18": AdvData(0, "grave13b 2key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 19": AdvData(0, "grave22 0key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 20": AdvData(0, "grave22 1key", "305", 'The Sorrowing Meadow'),
    "Meadow Key 21": AdvData(0, "grave22 2key", "305", 'The Sorrowing Meadow'),
    "Meadow Chest 11 Item 1": AdvData(0, "grave24 0", "16", 'The Sorrowing Meadow'),
    "Meadow Chest 11 Item 2": AdvData(0, "grave24 0", "16", 'The Sorrowing Meadow'),
    "Meadow Chest 11 Item 3": AdvData(0, "grave24 0", "16", 'The Sorrowing Meadow'),
    "Meadow Chest 11 Item 4": AdvData(0, "grave24 0", "16", 'The Sorrowing Meadow'),
    "Meadow Chest 11 Item 5": AdvData(0, "grave24 0", "15", 'The Sorrowing Meadow'),
    "Meadow Chest 11 Item 6": AdvData(0, "grave24 0", "15", 'The Sorrowing Meadow'),
    "Meadow Chest 10 Item 1": AdvData(0, "grave22 0", "253", 'The Sorrowing Meadow'),
    "Meadow Chest 10 Item 2": AdvData(0, "grave22 0", "11", 'The Sorrowing Meadow'),
    "Meadow Chest 10 Item 3": AdvData(0, "grave22 0", "11", 'The Sorrowing Meadow'),
    "Meadow Chest 10 Item 4": AdvData(0, "grave22 0", "11", 'The Sorrowing Meadow'),
    "Meadow Chest 10 Item 5": AdvData(0, "grave22 0", "11", 'The Sorrowing Meadow'),
    "Meadow Chest 10 Item 6": AdvData(0, "grave22 0", "11", 'The Sorrowing Meadow'),
    "Meadow Chest 9 Item 1": AdvData(0, "grave14 0", "18", 'The Sorrowing Meadow'),
    "Meadow Chest 9 Item 2": AdvData(0, "grave14 0", "-134", 'The Sorrowing Meadow'),
    "Meadow Chest 8 Item 1": AdvData(0, "grave13 0", "16", 'The Sorrowing Meadow'),
    "Meadow Chest 8 Item 2": AdvData(0, "grave13 0", "16", 'The Sorrowing Meadow'),
    "Meadow Chest 8 Item 3": AdvData(0, "grave13 0", "16", 'The Sorrowing Meadow'),
    "Meadow Chest 8 Item 4": AdvData(0, "grave13 0", "-198", 'The Sorrowing Meadow'),
    "Meadow Chest 7 Item 1": AdvData(0, "grave07 0", "76", 'The Sorrowing Meadow'),
    "Meadow Wall 4": AdvData(0, "grave07 0wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 5": AdvData(0, "grave07 1wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 6": AdvData(0, "grave07 2wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 7": AdvData(0, "grave09 0wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 8": AdvData(0, "grave09 1wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 9": AdvData(0, "grave09 2wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 10": AdvData(0, "grave11 0wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 11": AdvData(0, "grave11 1wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 12": AdvData(0, "grave15 0wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 13": AdvData(0, "grave15 1wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 14": AdvData(0, "grave15 2wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 15": AdvData(0, "grave15 3wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 16": AdvData(0, "grave15 4wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 17": AdvData(0, "grave20 0wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 18": AdvData(0, "grave20 1wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 19": AdvData(0, "grave20 2wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 20": AdvData(0, "grave20 3wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 21": AdvData(0, "grave20 4wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 22": AdvData(0, "grave20 5wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 23": AdvData(0, "grave24 0wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 24": AdvData(0, "grave24 1wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 25": AdvData(0, "grave24 2wall", "4", 'The Sorrowing Meadow'),
    "Meadow Wall 26": AdvData(0, "grave24 3wall", "4", 'The Sorrowing Meadow'),
    "Meadow Chest 6 Item 1": AdvData(0, "grave05 0", "-132", 'The Sorrowing Meadow'),
    "Meadow Chest 5 Item 1": AdvData(0, "grave09 0", "197", 'The Sorrowing Meadow'),
    "Meadow Chest 4 Item 1": AdvData(0, "grave08 0", "-256", 'Cirromon Caverns P1'),
    "Meadow Chest 3 Item 1": AdvData(0, "grave04 0", "305", 'The Sorrowing Meadow'),
    "Meadow Wall 3": AdvData(0, "grave04 0wall", "4", 'The Sorrowing Meadow'),
    "Meadow Chest 2 Item 1": AdvData(0, "grave03 0", "74", 'The Sorrowing Meadow'),
    "Meadow Chest 2 Item 2": AdvData(0, "grave03 0", "14", 'The Sorrowing Meadow'),
    "Meadow Chest 2 Item 3": AdvData(0, "grave03 0", "14", 'The Sorrowing Meadow'),
    "Meadow Chest 2 Item 4": AdvData(0, "grave03 0", "14", 'The Sorrowing Meadow'),
    "Meadow Chest 1 Item 1": AdvData(0, "grave01b 0", "17", 'Blackmoor Mountains'),
    "Meadow Chest 1 Item 2": AdvData(0, "grave01b 0", "17", 'Blackmoor Mountains'),
    "Meadow Chest 1 Item 3": AdvData(0, "grave01b 0", "17", 'Blackmoor Mountains'),
    "Meadow Wall 1": AdvData(0, "grave01b 0wall", "4", 'Blackmoor Mountains'),
    "Meadow Wall 2": AdvData(0, "grave03 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion A Item": AdvData(0, "mansiona02 0equip", "330", 'The Sorrowing Meadow'),
    "Mansion A Key 1": AdvData(0, "mansiona01 0key", "305", 'The Sorrowing Meadow'),
    "Mansion A Wall 1": AdvData(0, "mansiona01 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion A Wall 2": AdvData(0, "mansiona01 1wall", "4", 'The Sorrowing Meadow'),
    "Mansion A Wall 3": AdvData(0, "mansiona01 2wall", "4", 'The Sorrowing Meadow'),
    "Mansion A Wall 4": AdvData(0, "mansiona01 3wall", "4", 'The Sorrowing Meadow'),
    "Mansion A Wall 5": AdvData(0, "mansiona01 4wall", "4", 'The Sorrowing Meadow'),
    "Mansion A Wall 6": AdvData(0, "mansiona01 5wall", "4", 'The Sorrowing Meadow'),
    "Mansion A Wall 7": AdvData(0, "mansiona01 6wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Chest 1 Item 1": AdvData(0, "mansionb01 0", "-75", 'The Sorrowing Meadow'),
    "Mansion B Key 1": AdvData(0, "mansionb01 0key", "305", 'The Sorrowing Meadow'),
    "Mansion B Wall 1": AdvData(0, "mansionb01 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Wall 2": AdvData(0, "mansionb01 1wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Wall 3": AdvData(0, "mansionb01 2wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Wall 4": AdvData(0, "mansionb01 3wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Wall 5": AdvData(0, "mansionb01 4wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Wall 6": AdvData(0, "mansionb01 5wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Wall 7": AdvData(0, "mansionb02 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Wall 8": AdvData(0, "mansionb02 1wall", "4", 'The Sorrowing Meadow'),
    "Mansion B Key 2": AdvData(0, "mansionb03 0key", "305", 'The Sorrowing Meadow'),
    "Mansion B Item": AdvData(0, "mansionb03 0equip", "331", 'The Sorrowing Meadow'),
    "Mansion C Key 1": AdvData(0, "mansionc01 0key", "305", 'The Sorrowing Meadow'),
    "Mansion C Key 2": AdvData(0, "mansionc01 1key", "305", 'The Sorrowing Meadow'),
    "Mansion C Key 3": AdvData(0, "mansionc01 2key", "305", 'The Sorrowing Meadow'),
    "Mansion C Key 4": AdvData(0, "mansionc03 0key", "305", 'The Sorrowing Meadow'),
    "Mansion C Wall 1": AdvData(0, "mansionc01 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 2": AdvData(0, "mansionc01 1wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 3": AdvData(0, "mansionc01 2wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 4": AdvData(0, "mansionc01 3wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 5": AdvData(0, "mansionc01 4wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 6": AdvData(0, "mansionc02 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 7": AdvData(0, "mansionc02 1wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 8": AdvData(0, "mansionc02 2wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Wall 9": AdvData(0, "mansionc02 3wall", "4", 'The Sorrowing Meadow'),
    "Mansion C Chest 1 Item 1": AdvData(0, "mansionc02 0", "-199", 'The Sorrowing Meadow'),
    "Mansion C Item": AdvData(0, "mansionc04 0equip", "332", 'The Sorrowing Meadow'),
    "Mansion D Key 1": AdvData(0, "mansiond01 0key", "305", 'The Sorrowing Meadow'),
    "Mansion D Chest 1 Item 1": AdvData(0, "mansiond02 0", "-133", 'The Sorrowing Meadow'),
    "Mansion D Chest 2 Item 1": AdvData(0, "mansiond02 1", "-255", 'The Sorrowing Meadow'),
    "Mansion D Wall 1": AdvData(0, "mansiond01 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 2": AdvData(0, "mansiond01 1wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 3": AdvData(0, "mansiond02 0wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 4": AdvData(0, "mansiond02 1wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 5": AdvData(0, "mansiond02 2wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 6": AdvData(0, "mansiond02 3wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 7": AdvData(0, "mansiond02 4wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 8": AdvData(0, "mansiond02 5wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Wall 9": AdvData(0, "mansiond02 6wall", "4", 'The Sorrowing Meadow'),
    "Mansion D Item": AdvData(0, "mansiond02 0equip", "333", 'The Sorrowing Meadow'),
    "Mountain Cooler": AdvData(0, "snow10 0equip", "308", 'Blackmoor Mountains'),
    "Mountain Key 1": AdvData(0, "snow03 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 2": AdvData(0, "snow03 1key", "305", 'Blackmoor Mountains'),
    "Mountain Key 3": AdvData(0, "snow05 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 4": AdvData(0, "snow06 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 5": AdvData(0, "snow06 1key", "305", 'Blackmoor Mountains'),
    "Mountain Key 6": AdvData(0, "snow07 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 7": AdvData(0, "snow07 1key", "305", 'Blackmoor Mountains'),
    "Mountain Key 8": AdvData(0, "snow11 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 9": AdvData(0, "snow12 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 10": AdvData(0, "snow14 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 11": AdvData(0, "snow15 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 12": AdvData(0, "snow17 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 13": AdvData(0, "snow18 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 14": AdvData(0, "snow21 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 15": AdvData(0, "snow22 0key", "305", 'Blackmoor Mountains'),
    "Mountain Key 16": AdvData(0, "snow22 1key", "305", 'Blackmoor Mountains'),
    "Mountain Wall 1": AdvData(0, "snow08 0wall", "4", 'Blackmoor Mountains'),
    "Mountain Wall 2": AdvData(0, "snow11 0wall", "4", 'Blackmoor Mountains'),
    "Mountain Wall 3": AdvData(0, "snow13 0wall", "4", 'Blackmoor Mountains'),
    "Mountain Wall 4": AdvData(0, "snow14 0wall", "4", 'Blackmoor Mountains'),
    "Mountain Wall 5": AdvData(0, "snow23 0wall", "4", 'Blackmoor Mountains'),
    "Mountain Wall 6": AdvData(0, "snow23 1wall", "4", 'Blackmoor Mountains'),
    "Mountain Chest 1 Item 1": AdvData(0, "snow02 0", "19", 'Blackmoor Mountains'),
    "Mountain Chest 1 Item 2": AdvData(0, "snow02 0", "19", 'Blackmoor Mountains'),
    "Mountain Chest 1 Item 3": AdvData(0, "snow02 0", "19", 'Blackmoor Mountains'),
    "Mountain Chest 1 Item 4": AdvData(0, "snow02 0", "-77", 'Blackmoor Mountains'),
    "Mountain Chest 2 Item 1": AdvData(0, "snow04 1", "-257", 'Blackmoor Mountains'),
    "Mountain Chest 3 Item 1": AdvData(0, "snow05 0", "-201", 'Blackmoor Mountains'),
    "Mountain Chest 4 Item 1": AdvData(0, "snow07 0", "258", 'Blackmoor Mountains'),
    "Mountain Chest 5 Item 1": AdvData(0, "snow11 0", "21", 'Blackmoor Mountains'),
    "Mountain Chest 5 Item 2": AdvData(0, "snow11 0", "21", 'Blackmoor Mountains'),
    "Mountain Chest 5 Item 3": AdvData(0, "snow11 0", "-78", 'Blackmoor Mountains'),
    "Mountain Chest 6 Item 1": AdvData(0, "snow14 0", "200", 'Blackmoor Mountains'),
    "Mountain Chest 7 Item 1": AdvData(0, "snow20 0", "19", 'Blackmoor Mountains'),
    "Mountain Chest 7 Item 2": AdvData(0, "snow20 0", "-78", 'Blackmoor Mountains'),
    "Mountain Chest 8 Item 1": AdvData(0, "snow21 0", "300", 'Blackmoor Mountains'),
    "Mountain Chest 8 Item 2": AdvData(0, "snow21 0", "-136", 'Blackmoor Mountains'),
    "Mountain Chest 9 Item 1": AdvData(0, "snow22 0", "-79", 'Blackmoor Mountains'),
    "Mountain Chest 10 Item 1": AdvData(0, "snow23 0", "20", 'Blackmoor Mountains'),
    "Mountain Chest 10 Item 2": AdvData(0, "snow23 0", "20", 'Blackmoor Mountains'),
    "Mountain Chest 10 Item 3": AdvData(0, "snow23 0", "20", 'Blackmoor Mountains'),
    "Mountain Chest 10 Item 4": AdvData(0, "snow23 0", "20", 'Blackmoor Mountains'),
    "Mountain Chest 11 Item 1": AdvData(0, "snow23 1", "259", 'Blackmoor Mountains'),
    "Mountain Chest 12 Item 1": AdvData(0, "snow25 0", "-202", 'Blackmoor Mountains'),
    "Snow-filled Cooler": AdvData(0, "Equip lava08 342 1", "342", 'Blackmoor Mountains'),
    "Lava Chest 1 Item 1": AdvData(0, "lava02 0", "258", 'Everdawn Basin'),
    "Lava Chest 2 Item 1": AdvData(0, "lava07 0", "23", 'Everdawn Basin'),
    "Lava Chest 2 Item 2": AdvData(0, "lava07 0", "23", 'Everdawn Basin'),
    "Lava Chest 2 Item 3": AdvData(0, "lava07 0", "-203", 'Everdawn Basin'),
    "Lava Chest 3 Item 1": AdvData(0, "lava08b 0", "-80", 'Everdawn Basin'),
    "Lava Chest 4 Item 1": AdvData(0, "lava08b 1", "253", 'Everdawn Basin'),
    "Lava Chest 4 Item 2": AdvData(0, "lava08b 1", "24", 'Everdawn Basin'),
    "Lava Chest 5 Item 1": AdvData(0, "lava09 0", "16", 'Everdawn Basin'),
    "Lava Chest 5 Item 2": AdvData(0, "lava09 0", "16", 'Everdawn Basin'),
    "Lava Chest 5 Item 3": AdvData(0, "lava09 0", "16", 'Everdawn Basin'),
    "Lava Chest 5 Item 4": AdvData(0, "lava09 0", "16", 'Everdawn Basin'),
    "Lava Chest 5 Item 5": AdvData(0, "lava09 0", "12", 'Everdawn Basin'),
    "Lava Chest 5 Item 6": AdvData(0, "lava09 0", "12", 'Everdawn Basin'),
    "Lava Chest 5 Item 7": AdvData(0, "lava09 0", "12", 'Everdawn Basin'),
    "Lava Chest 5 Item 8": AdvData(0, "lava09 0", "12", 'Everdawn Basin'),
    "Lava Chest 5 Item 9": AdvData(0, "lava09 0", "15", 'Everdawn Basin'),
    "Lava Chest 5 Item 10": AdvData(0, "lava09 0", "15", 'Everdawn Basin'),
    "Lava Chest 5 Item 11": AdvData(0, "lava09 0", "15", 'Everdawn Basin'),
    "Lava Chest 5 Item 12": AdvData(0, "lava09 0", "15", 'Everdawn Basin'),
    "Lava Chest 6 Item 1": AdvData(0, "lava09 1", "305", 'Everdawn Basin'),
    "Lava Chest 7 Item 1": AdvData(0, "lava11b 0", "-204", 'Everdawn Basin'),
    "Lava Chest 8 Item 1": AdvData(0, "lava12 0", "-260", 'Everdawn Basin'),
    "Lava Chest 9 Item 1": AdvData(0, "lava13 0", "22", 'Everdawn Basin'),
    "Lava Chest 9 Item 2": AdvData(0, "lava13 0", "22", 'Everdawn Basin'),
    "Lava Chest 9 Item 3": AdvData(0, "lava13 0", "22", 'Everdawn Basin'),
    "Lava Chest 9 Item 4": AdvData(0, "lava13 0", "22", 'Everdawn Basin'),
    "Lava Chest 10 Item 1": AdvData(0, "lava15 0", "21", 'Everdawn Basin'),
    "Lava Chest 10 Item 2": AdvData(0, "lava15 0", "21", 'Everdawn Basin'),
    "Lava Chest 11 Item 1": AdvData(0, "lava16 0", "-138", 'Everdawn Basin'),
    "Lava Chest 12 Item 1": AdvData(0, "lava18b 0", "261", 'Everdawn Basin'),
    "Lava Key 1": AdvData(0, "lava03 0key", "305", 'Everdawn Basin'),
    "Lava Key 2": AdvData(0, "lava03 1key", "305", 'Everdawn Basin'),
    "Lava Key 3": AdvData(0, "lava09 0key", "305", 'Everdawn Basin'),
    "Lava Key 4": AdvData(0, "lava09 1key", "305", 'Everdawn Basin'),
    "Lava Key 5": AdvData(0, "lava09b 0key", "305", 'Everdawn Basin'),
    "Lava Key 6": AdvData(0, "lava09b 1key", "305", 'Everdawn Basin'),
    "Lava Key 7": AdvData(0, "lava09b 2key", "305", 'Everdawn Basin'),
    "Lava Key 8": AdvData(0, "lava09b 3key", "305", 'Everdawn Basin'),
    "Lava Key 9": AdvData(0, "lava13 0key", "305", 'Everdawn Basin'),
    "Lava Key 10": AdvData(0, "lava15 0key", "305", 'Everdawn Basin'),
    "Lava Key 11": AdvData(0, "lava15 1key", "305", 'Everdawn Basin'),
    "Lava Key 12": AdvData(0, "lava15 2key", "305", 'Everdawn Basin'),
    "Lava Key 13": AdvData(0, "lava17 0key", "305", 'Everdawn Basin'),
    "Lava Key 14": AdvData(0, "lava17 1key", "305", 'Everdawn Basin'),
    "Lava Key 15": AdvData(0, "lava18 0key", "305", 'Everdawn Basin'),
    "Lava Wall 1": AdvData(0, "lava08 0wall", "4", 'Everdawn Basin'),
    "Lava Wall 2": AdvData(0, "lava12 0wall", "4", 'Everdawn Basin'),
    "Lava Wall 3": AdvData(0, "lava15 0wall", "4", 'Everdawn Basin'),
    "Lava Wall 4": AdvData(0, "lava15 1wall", "4", 'Everdawn Basin'),
    "Lava Wall 5": AdvData(0, "lava16 0wall", "4", 'Everdawn Basin'),
    "Lava Wall 6": AdvData(0, "lava17 0wall", "4", 'Everdawn Basin'),
    "Lava Wall 7": AdvData(0, "lava17 1wall", "4", 'Everdawn Basin'),
    "General Gaius": AdvData(None, "", "", 'Everdawn Basin'),
    "Shop Filthy Pendant 1": AdvData(0, "Shop Filthy Pendant 0", "60", "The Glade P2"), # Glade | Shop Filthy Pendant (purchase 1)
    "Shop Filthy Pendant 2": AdvData(0, "Shop Filthy Pendant 1", "60", "Abadis Forest"), # Glade | Shop Filthy Pendant (purchase 2)
    "Shop Filthy Pendant 3": AdvData(0, "Shop Filthy Pendant 2", "60", "Abadis Forest"), # Glade | Shop Filthy Pendant (purchase 3)
    "Shop Filthy Pendant 4": AdvData(0, "Shop Filthy Pendant 3", "60", "Abadis Forest"), # Glade | Shop Filthy Pendant (purchase 4)
    "Shop Egg Shell 1": AdvData(0, "Shop Egg Shell 0", "120", "The Glade P2"), # Glade | Shop Egg Shell (purchase 1)
    "Shop Egg Shell 2": AdvData(0, "Shop Egg Shell 1", "120", "Abadis Forest"), # Glade | Shop Egg Shell (purchase 2)
    "Shop Egg Shell 3": AdvData(0, "Shop Egg Shell 2", "120", "Abadis Forest"), # Glade | Shop Egg Shell (purchase 3)
    "Shop Egg Shell 4": AdvData(0, "Shop Egg Shell 3", "120", "Abadis Forest"), # Glade | Shop Egg Shell (purchase 4)
    "Shop Sand Paper 1": AdvData(0, "Shop Sand Paper 0", "121", "The Glade P2"), # Glade | Shop Sand Paper (purchase 1)
    "Shop Sand Paper 2": AdvData(0, "Shop Sand Paper 1", "121", "Abadis Forest"), # Glade | Shop Sand Paper (purchase 2)
    "Shop Sand Paper 3": AdvData(0, "Shop Sand Paper 2", "121", "Abadis Forest"), # Glade | Shop Sand Paper (purchase 3)
    "Shop Sand Paper 4": AdvData(0, "Shop Sand Paper 3", "121", "Abadis Forest"), # Glade | Shop Sand Paper (purchase 4)
    "Shop Dull Whetstone 1": AdvData(0, "Shop Dull Whetstone 0", "122", "The Glade P2"), # Glade | Shop Dull Whetstone (purchase 1)
    "Shop Dull Whetstone 2": AdvData(0, "Shop Dull Whetstone 1", "122", "Abadis Forest"), # Glade | Shop Dull Whetstone (purchase 2)
    "Shop Dull Whetstone 3": AdvData(0, "Shop Dull Whetstone 2", "122", "Abadis Forest"), # Glade | Shop Dull Whetstone (purchase 3)
    "Shop Dull Whetstone 4": AdvData(0, "Shop Dull Whetstone 3", "122", "Abadis Forest"), # Glade | Shop Dull Whetstone (purchase 4)
    "Shop Leaf Vest 1": AdvData(0, "Shop Leaf Vest 0", "180", "The Glade P2"), # Glade | Shop Leaf Vest (purchase 1)
    "Shop Leaf Vest 2": AdvData(0, "Shop Leaf Vest 1", "180", "Abadis Forest"), # Glade | Shop Leaf Vest (purchase 2)
    "Shop Leaf Vest 3": AdvData(0, "Shop Leaf Vest 2", "180", "Abadis Forest"), # Glade | Shop Leaf Vest (purchase 3)
    "Shop Leaf Vest 4": AdvData(0, "Shop Leaf Vest 3", "180", "Abadis Forest"), # Glade | Shop Leaf Vest (purchase 4)
    "Shop Bark Shirt 1": AdvData(0, "Shop Bark Shirt 0", "181", "The Glade P2"), # Glade | Shop Bark Shirt (purchase 1)
    "Shop Bark Shirt 2": AdvData(0, "Shop Bark Shirt 1", "181", "Abadis Forest"), # Glade | Shop Bark Shirt (purchase 2)
    "Shop Bark Shirt 3": AdvData(0, "Shop Bark Shirt 2", "181", "Abadis Forest"), # Glade | Shop Bark Shirt (purchase 3)
    "Shop Bark Shirt 4": AdvData(0, "Shop Bark Shirt 3", "181", "Abadis Forest"), # Glade | Shop Bark Shirt (purchase 4)
    "Shop Cotton Vest 1": AdvData(0, "Shop Cotton Vest 0", "182", "The Glade P2"), # Glade | Shop Cotton Vest (purchase 1)
    "Shop Cotton Vest 2": AdvData(0, "Shop Cotton Vest 1", "182", "Abadis Forest"), # Glade | Shop Cotton Vest (purchase 2)
    "Shop Cotton Vest 3": AdvData(0, "Shop Cotton Vest 2", "182", "Abadis Forest"), # Glade | Shop Cotton Vest (purchase 3)
    "Shop Cotton Vest 4": AdvData(0, "Shop Cotton Vest 3", "182", "Abadis Forest"), # Glade | Shop Cotton Vest (purchase 4)
    "Shop Dull Ring 1": AdvData(0, "Shop Dull Ring 0", "241", "The Glade P2"), # Glade | Shop Dull Ring (purchase 1)
    "Shop Dull Ring 2": AdvData(0, "Shop Dull Ring 1", "241", "Abadis Forest"), # Glade | Shop Dull Ring (purchase 2)
    "Shop Dull Ring 3": AdvData(0, "Shop Dull Ring 2", "241", "Abadis Forest"), # Glade | Shop Dull Ring (purchase 3)
    "Shop Dull Ring 4": AdvData(0, "Shop Dull Ring 3", "241", "Abadis Forest"), # Glade | Shop Dull Ring (purchase 4)
    "Shop Treasure Key 1": AdvData(0, "Shop Treasure Key 0", "305", "Cirromon Caverns P2"), # Glade | Shop Treasure Ring (purchase 1)
    "Shop Treasure Key 2": AdvData(0, "Shop Treasure Key 1", "305", "Cirromon Caverns P2"), # Glade | Shop Treasure Ring (purchase 2)
    "Shop Treasure Key 3": AdvData(0, "Shop Treasure Key 2", "305", "The Sorrowing Meadow"), # Glade | Shop Treasure Ring (purchase 3)
    "Shop Treasure Key 4": AdvData(0, "Shop Treasure Key 3", "305", "The Sorrowing Meadow"), # Glade | Shop Treasure Ring (purchase 4)
    "Shop Treasure Key 5": AdvData(0, "Shop Treasure Key 4", "305", "Blackmoor Mountains"), # Glade | Shop Treasure Ring (purchase 5)
    "Shop Treasure Key 6": AdvData(0, "Shop Treasure Key 5", "305", "Blackmoor Mountains"), # Glade | Shop Treasure Ring (purchase 6)
    "Level 1": AdvData(0, "Level1", "!", "The Glade P2"),
    "Level 2": AdvData(0, "Level2", "!", "The Glade P2"),
    "Level 3": AdvData(0, "Level3", "!", "Abadis Forest"),
    "Level 4": AdvData(0, "Level4", "!", "Abadis Forest"),
    "Level 5": AdvData(0, "Level5", "!", "Abadis Forest"),
    "Level 6": AdvData(0, "Level6", "!", "Abadis Forest"),
    "Level 7": AdvData(0, "Level7", "!", "Abadis Forest"),
    "Level 8": AdvData(0, "Level8", "!", "Cirromon Caverns P1"),
    "Level 9": AdvData(0, "Level9", "!", "Cirromon Caverns P1"),
    "Level 10": AdvData(0, "Level10", "!", "Cirromon Caverns P1"),
    "Level 11": AdvData(0, "Level11", "!", "Cirromon Caverns P1"),
    "Level 12": AdvData(0, "Level12", "!", "Cirromon Caverns P2"),
    "Level 13": AdvData(0, "Level13", "!", "Cirromon Caverns P2"),
    "Level 14": AdvData(0, "Level14", "!", "Cirromon Caverns P2"),
    "Level 15": AdvData(0, "Level15", "!", "Cirromon Caverns P2"),
    "Level 16": AdvData(0, "Level16", "!", "Cirromon Caverns P2"),
    "Level 17": AdvData(0, "Level17", "!", "Cirromon Caverns P2"),
    "Level 18": AdvData(0, "Level18", "!", "Cirromon Caverns P2"),
    "Level 19": AdvData(0, "Level19", "!", "Cirromon Caverns P2"),
    "Level 20": AdvData(0, "Level20", "!", "Cirromon Caverns P2"),
    "Level 21": AdvData(0, "Level21", "!", "Cirromon Caverns P2"),
    "Level 22": AdvData(0, "Level22", "!", "Cirromon Caverns P2"),
    "Level 23": AdvData(0, "Level23", "!", "Cirromon Caverns P2"),
    "Level 24": AdvData(0, "Level24", "!", "Blackmoor Mountains"),
    "Level 25": AdvData(0, "Level25", "!", "Blackmoor Mountains"),
    "Level 26": AdvData(0, "Level26", "!", "Blackmoor Mountains"),
    "Level 27": AdvData(0, "Level27", "!", "Blackmoor Mountains"),
    "Level 28": AdvData(0, "Level28", "!", "Blackmoor Mountains"),
    "Level 29": AdvData(0, "Level29", "!", "Blackmoor Mountains"),
    "Level 30": AdvData(0, "Level30", "!", "Everdawn Basin"),
    "Level 31": AdvData(0, "Level31", "!", "Everdawn Basin"),
    "Level 32": AdvData(0, "Level32", "!", "Everdawn Basin"),
    "Level 33": AdvData(0, "Level33", "!", "Everdawn Basin"),
    "Level 34": AdvData(0, "Level34", "!", "Everdawn Basin"),
    "Level 35": AdvData(0, "Level35", "!", "Everdawn Basin"),
    "Level 36": AdvData(0, "Level36", "!", "Everdawn Basin"),
    "Level 37": AdvData(0, "Level37", "!", "Everdawn Basin"),
    "Level 38": AdvData(0, "Level38", "!", "Everdawn Basin"),
    "Level 39": AdvData(0, "Level39", "!", "Everdawn Basin"),
    "Level 40": AdvData(0, "Level40", "!", "Everdawn Basin"),
    "Level 41": AdvData(0, "Level41", "!", "Everdawn Basin"),
    "Level 42": AdvData(0, "Level42", "!", "Everdawn Basin"),
    "Level 43": AdvData(0, "Level43", "!", "Everdawn Basin"),
    "Level 44": AdvData(0, "Level44", "!", "Everdawn Basin"),
    "Level 45": AdvData(0, "Level45", "!", "Everdawn Basin"),
    "Level 46": AdvData(0, "Level46", "!", "Everdawn Basin"),
    "Level 47": AdvData(0, "Level47", "!", "Everdawn Basin"),
    "Level 48": AdvData(0, "Level48", "!", "Everdawn Basin"),
    "Level 49": AdvData(0, "Level49", "!", "Everdawn Basin"),
    "Level 50": AdvData(0, "Level50", "!", "Everdawn Basin"),
    "Level 51": AdvData(0, "Level51", "!", "Everdawn Basin"),
    "Level 52": AdvData(0, "Level52", "!", "Everdawn Basin"),
    "Level 53": AdvData(0, "Level53", "!", "Everdawn Basin"),
    "Level 54": AdvData(0, "Level54", "!", "Everdawn Basin"),
    "Level 55": AdvData(0, "Level55", "!", "Everdawn Basin"),
    "Level 56": AdvData(0, "Level56", "!", "Everdawn Basin"),
    "Level 57": AdvData(0, "Level57", "!", "Everdawn Basin"),
    "Level 58": AdvData(0, "Level58", "!", "Everdawn Basin"),
    "Level 59": AdvData(0, "Level59", "!", "Everdawn Basin"),
    "Level 60": AdvData(0, "Level60", "!", "Everdawn Basin"),
}

i = 1
for adv in advancement_table:
    if advancement_table[adv].id is not None:
        advancement_table[adv] = AdvData(i, advancement_table[adv].game_id, advancement_table[adv].vanilla_item_id, advancement_table[adv].region)
        # print(adv+"|"+advancement_table[adv].game_id)
        i += 1
    else:
        advancement_table[adv] = AdvData(None, advancement_table[adv].game_id, advancement_table[adv].vanilla_item_id, advancement_table[adv].region)

exclusion_table = {
}

events_table = {
}

lookup_id_to_name: typing.Dict[int, str] = {data.id: item_name for item_name, data in advancement_table.items() if data.id}