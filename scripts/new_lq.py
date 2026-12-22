# New lesson questions: scenarios and decisions, not trivia. Correct answer is always first (the app shuffles).
LQ = {
"souls": [
 ["An enemy flees behind their Guardian on low health just as a fresh wave reaches you. What's usually worth more?", ["Last-hit the wave: missed souls are gone for good", "Chase the kill under their Guardian", "Back to the shop to spend", "Push the wave into their Guardian"], "Missed last-hits never come back. Chasing a hero who'll make it to safety costs you a whole wave."],
 ["Roughly how many souls is an enemy hero kill worth at 10:00?", ["About 700", "About 200", "About 2,200", "About 100"], "Hero bounty is **200 + 50 per minute**, so about 700 at 10:00. It caps at 2,200."],
 ["Why does a late-game pick swing the match more than an early one?", ["Hero bounties grow 50 per minute, up to 2,200", "Late kills also kill troopers", "Respawn timers stop growing", "Kills late give ability points"], "Bounties scale with time: **200 + 50 per minute, capped at 2,200**."],
 ["In Dota a support can play with little gold. Why doesn't that work in Deadlock?", ["Souls are your XP too, so no farm means no levels", "Supports can't buy items", "Healing costs souls", "Supports don't get assists"], "Souls are **money and XP at once**. Starve yourself and you fall behind in items *and* power."]],
"orbs": [
 ["Why shoot your own green orb instead of waiting for it to pop?", ["The enemy can deny it before it pops", "It's worth double when shot", "Unshot orbs go to the enemy", "It refills your stamina"], "An unshot orb pops for the killing team after about a second, but the enemy can **deny it first**. Shooting confirms it."],
 ["Your trooper dies to the enemy and an orange orb rises. What's the move?", ["Shoot it before they do to deny it", "Ignore it, it's theirs", "Melee the ground orb", "Walk over it"], "Orange means the enemy got the kill. **Shooting it first denies** them those souls."],
 ["The enemy laner is great at denying. How do you protect your last-hits?", ["Finish troopers with melee: it confirms instantly", "Shoot orbs from further away", "Only last-hit with abilities", "Wait for orbs to drop to the ground"], "**Melee kills confirm automatically**, so there's nothing to deny."],
 ["You're losing trades in lane and can't fight. How do you still hurt the enemy's farm?", ["Deny the orange orbs from your troopers they kill", "Push the wave into their Guardian", "Leave the lane to farm Haunts", "Stand behind your Guardian"], "Denying takes souls away from them without a fight. A lane can be won on souls alone."],
 ["An enemy walks over the ground orb from a trooper you killed. What happens?", ["Nothing: only your team can pick it up", "They steal half", "It's destroyed", "It turns into a floating orb"], "The **ground orb belongs to the team that got the kill**. It can't be denied."]],
"sharing": [
 ["Why does a duo lane barely cost you any farm?", ["Two players near a kill get 54% each: 108% in total", "Only the last-hitter gets souls", "Duo lanes get a bonus wave", "Supports don't take souls"], "Sharing between **2 pays 54% each**, so the team actually earns more than one solo farmer."],
 ["Mid-game, all six of you stand on one wave. Each gets 16%. What's the better move?", ["Spread out to farm, then group for objectives", "Keep all six on the wave", "All go to the jungle together", "Back to base until the next objective"], "Six on one wave splits it six ways. **Spread out to farm, group up to take objectives.**"],
 ["Your teammate set up the kill and you landed it. Do they still get souls?", ["Yes, if they damaged the target in the last 10 s or were nearby", "No, only the killer is paid", "Only if they have fewer souls", "Only on the first kill"], "You get an assist if you **damaged them in the last 10 seconds** or were nearby."],
 ["You're farming alone when an enemy wanders into you. Why is a solo kill extra valuable?", ["A solo kill pays 125% of the bounty", "Solo kills give a free item", "It resets your cooldowns", "It reveals the enemy team"], "A **solo kill pays 125%** of the hero's bounty."]],
"haunted": [
 ["You've farmed Haunts for two minutes and you're low with enemies nearby. Why play safe?", ["Haunted souls are lost if you die before they turn secured", "Haunts respawn faster if you live", "Low-health heroes earn fewer souls", "Your Guardian loses health"], "Jungle souls arrive **haunted**. Die before they secure and you lose them."],
 ["An ally dies carrying lots of haunted souls. What should you do?", ["Heavy melee their Soul Bag before the enemy does", "Leave it: it returns to them", "Shoot it to secure it", "Ignore it, bags only go to enemies"], "Anyone can claim a **Soul Bag** with a heavy melee within 3 minutes, including the enemy."],
 ["Which souls are safe the moment you get them?", ["Trooper and hero-kill souls", "Haunt souls", "Crate souls", "Sinner's Sacrifice souls"], "Only neutral sources pay haunted souls. Lane and kill souls are secured straight away."]],
"boons": [
 ["Your ultimate unlocks at 3,800 souls, not at a set time. What does that mean in lane?", ["Better farm gets your ultimate online sooner", "Everyone gets it at 6 minutes", "Kills don't affect it", "You have to buy it in the shop"], "Ultimate unlocks at **level 7, 3,800 souls**. Out-farming your lane means an earlier ultimate."],
 ["You have exactly 1 ability point. What can you buy?", ["A first upgrade (costs 1)", "A second upgrade (costs 2)", "A third upgrade (costs 5)", "Nothing until you have 5"], "Ability upgrades cost **1, 2 and 5 points**."],
 ["Why should even supports care about farming?", ["Each boon raises bullet damage, spirit power and health", "Supports need souls to heal", "Boons only matter for carries", "Farming reduces respawn time"], "Every **boon** raises base bullet damage, melee, spirit power and health, for every role."]],
"melee": [
 ["An enemy Abrams winds up a heavy melee at you. What's the best answer?", ["Parry (F) as it lands: they're stunned for 2.75 s", "Melee back at the same time", "Jump over them", "Reload and shoot"], "A good parry **stuns the attacker for 2.75 s**, and they take 25% more damage from everyone."],
 ["You parry an enemy melee. Who benefits from the 25% damage bonus?", ["Your whole team, from every source", "Only you", "Only your melee", "Only bullet damage"], "The parried hero takes **+25% damage from all sources** while stunned. Call it so your team piles in."],
 ["Why not spam parry every time an enemy gets close?", ["A missed parry goes on a 4.5 s cooldown", "It costs stamina", "It slows you", "It drains health"], "Whiff it and parry is down for **4.5 s**, which is exactly when they'll melee you."],
 ["Which of these can you parry?", ["Guardian and trooper melee", "Most abilities", "Walker stomps", "Bullets"], "Parry blocks **melee**, including Guardians and troopers. Walker stomps and most abilities can't be parried."]],
"map": [
 ["Your wave is dead and the next one is 20 s away. Best use of the time?", ["Break nearby crates or hit a Haunt, then return", "Stand still at the wave", "Walk back to base", "Go to another lane"], "Downtime is farm time. **Crates and Haunts near your lane**, then back for the wave."],
 ["Your zipline only reaches partway down the lane. Why?", ["Zipline range depends on your troopers' push", "Ziplines unlock at 10:00", "Enemies cut it", "It's random"], "How far you can ride depends on **where your troopers are**."],
 ["You need to cross the map fast. What do the 4 teleporters do?", ["Link in pairs to the other side of the map", "Take you to any lane", "Send you to base", "Work only for the team ahead"], "The **4 teleporters link in pairs**."]],
"objectives": [
 ["It's 11:30 and your team is ready to dive the enemy Guardian. Why might you wait a moment?", ["Guardians lose their damage resistance at 12:00", "Guardians heal fully at 12:00", "Guardians can't be hit before 15:00", "Waiting spawns the Urn"], "Guardians **lose their damage resistance at 12:00**. Walkers lose theirs at 18:00."],
 ["Your team breaks a Guardian while your support is dead. Does the support get the 1,375 souls?", ["No: only living heroes are paid", "Yes, everyone on the team is paid", "Yes, double for dying", "Only if they assisted"], "A Guardian pays **1,375 souls to every living hero**. Take objectives before you trade lives."],
 ["The enemy Walker is about to fall. Why get there in person?", ["Heroes nearby get a quarter of its 3,675 souls", "Only the last hitter gets souls", "It drops an item", "Nobody gets souls unless nearby"], "A Walker pays **3,675 souls**: a quarter to heroes nearby, the rest split across the team."],
 ["You've cleared a lane's Guardian and Walker. What's next on that lane?", ["2 Base Guardians, then the Shrines", "The Patron straight away", "Another Walker", "The Mid-Boss"], "After the Walker come **2 Base Guardians**, then the 2 Shrines inside the base."]],
"patron": [
 ["Your team is shooting the enemy Patron but both Shrines are still up. What's happening?", ["Nothing: the Patron can't be damaged yet", "Normal damage", "Double damage", "It's healing them"], "The Patron is **untargetable until both Shrines fall**."],
 ["The Patron collapses into its pit. Where must your team fight?", ["Inside the pit", "Anywhere in range", "On the ziplines", "Back at the Shrines"], "The Weakened Patron **only takes damage from inside the pit**."],
 ["You finish phase 1 of the enemy Patron, but your team is low. What's the risk of staying?", ["Their respawn timers were cut by up to 20 s", "The Patron heals to full", "Your Patron loses health", "Nothing, they're all dead"], "Finishing phase 1 **cuts the defenders' respawns by up to 20 s**. They'll be back soon."]],
"urn": [
 ["The first Urn spawned at 10:00 by the Yellow lane. Where does the 15:00 one spawn?", ["By the Green lane", "By the Yellow lane again", "In the middle", "In your base"], "The Urn **alternates between the Yellow and Green lanes** every 5 minutes."],
 ["You're carrying the Urn and an enemy closes in. What makes you drop it?", ["A stun or an enemy melee", "Taking any bullet", "Jumping", "Reloading"], "**Any stun or enemy melee** (and some abilities) drops the Urn."],
 ["You grab the Urn near a zipline. Fastest way to the drop-off?", ["Run it: the carrier can't use ziplines or teleporters", "Take the zipline", "Teleport", "Throw it to a teammate"], "Carriers **can't use ziplines, teleporters or parry**, but get +2 m/s speed and slow immunity."],
 ["You deliver the Urn. Why does your team stay near the drop-off?", ["The reward drops as orbs the enemy can deny", "To pick up a second Urn", "To guard your Patron", "No reason"], "The reward comes as **orbs the enemy can deny**. Secure them."],
 ["Why not take a slow route with the Urn?", ["After 45 s its value starts decaying", "It explodes", "It returns to spawn", "It turns into haunted souls"], "Deliver within **45 s** or the reward shrinks."]],
"rift": [
 ["Your team is 20% behind on net worth. Why prioritise the Unstable Rift?", ["You capture in about 6 s; they need about 18", "It's worth more when behind", "The enemy can't enter it", "It gives a free Walker"], "The **trailing team captures faster**: about 6 s versus 18 s at a 20% gap."],
 ["Two of your team and one enemy are in the circle. Is your team capturing?", ["No: it only counts when one team is alone", "Yes, you have more players", "Yes, at half speed", "Only if you're behind"], "Clear the circle completely. **One team alone** is the only way it counts."],
 ["You capture the Rift. Where do you go next?", ["Push that lane with the Rift Troopers", "Straight to the Mid-Boss", "Back to base", "Into the jungle"], "Capturing spawns **big Rift Troopers** in that lane. Push with them."],
 ["The Rift has been contested for 50 s. What happens at 60?", ["A draw: 13 orbs drop for anyone to grab", "The team with more kills wins", "It resets", "The defenders win"], "A **60-second** contest ends in a draw that drops **13 soul orbs**."]],
"midboss": [
 ["Your team kills the Mid-Boss with enemies nearby. What matters most next?", ["Heavy melee the 3 Rejuvenator crystals before they steal them", "Leave immediately", "Shoot the crystals", "Wait for them to fly to you"], "Crystals are claimed by **heavy melee**, and **either team** can take them."],
 ["Your team holds Rejuvenator credits. When should you force a fight?", ["Within the next 3 minutes", "Right before they expire, after 5 minutes", "Only after 30:00", "Never, save them"], "For **3 minutes**, a teammate who dies revives on the spot. That's your window."],
 ["The Mid-Boss died for the first time at 20:00. When is it back?", ["27:00", "22:00", "25:00", "30:00"], "It respawns **7 minutes** after its first death, then 6, then 5."],
 ["Your gun hero shoots the Mid-Boss from the edge of its pit. What's wrong?", ["It only takes damage from inside the pit", "It's immune to bullets", "It needs melee", "Nothing"], "Get **inside the pit**, or your damage does nothing."]],
"jungle": [
 ["It's 3:00 and your wave is pushed. Which Haunts can you farm?", ["Small ones only", "Small and medium", "All sizes", "None until 8:00"], "Small Haunts from **2:00**, medium from 5:00, large from 8:00."],
 ["You and an ally both hit a Haunt. How are the souls split?", ["Evenly between allies who damaged it", "All to the last hitter", "Across your whole team", "To the nearest hero"], "Haunt souls are **split evenly among allies who damaged it**."],
 ["Why take Sinner's Sacrifice when you're safe rather than mid-fight?", ["It pays haunted souls you'd lose by dying", "It heals the enemy", "It reveals you on the map", "It only pays if you're full health"], "Its 310+ souls arrive **haunted**. Die and they're gone."]],
"comeback": [
 ["Your team is well behind. What's your best way back?", ["Objectives and farm pay the trailing team up to 28.5% more", "Fight every enemy you see", "Turtle in base until late", "Give up the Rift"], "A trailing team gets **up to 28.5% more souls** from troopers, Haunts, sacrifices and objectives."],
 ["You're the richest player on the winning team. Why play a bit safer?", ["Your death pays the enemy up to 92% extra", "Rich heroes take more damage", "You lose items on death", "Your respawn is doubled"], "Killing a hero richer than their team's average pays **up to 92% more**."],
 ["It's 9:00 and you're your team's poorest player. What's helping you?", ["Passive souls for the two poorest per team", "Free items", "Double trooper souls", "A free Rejuvenator"], "From **8:00** the two lowest net worth players on each team earn passive souls."]],
"itemcats": [
 ["You keep dying before you get to use your damage. Which category are you missing?", ["Vitality", "Weapon", "Spirit", "More of what you already have"], "Glass-cannon builds give away bounties. **Vitality** keeps you alive long enough to deal damage."],
 ["Your hero's damage comes from abilities. Which category is your 'spell amp'?", ["Spirit", "Weapon", "Vitality", "None: abilities don't scale"], "**Spirit** items raise spirit power, cooldowns, durations and range."],
 ["Why can spending mostly in one category make you stronger than the items alone?", ["Each category has an investment bonus that grows as you spend", "Matching colours unlock a set bonus", "The shop gives discounts", "It doesn't, only items count"], "Souls spent in a category fill its **investment bonus**, such as extra weapon damage or health."]],
"tiers": [
 ["You have 2,400 souls. What can you buy?", ["One tier 2 and one tier 1", "One tier 3", "Three tier 1s and a tier 2", "One tier 4"], "Tier 1 is **800**, tier 2 **1,600**: 2,400 exactly."],
 ["You've been saving 6,000 souls for a tier 4 but keep dying. Better?", ["Spend now on smaller items that keep you alive", "Keep saving", "Sell your items", "Stop buying for the game"], "Banked souls don't fight. Spend steadily and **stay alive**."],
 ["Two items cost 3,200. What does that tell you?", ["Both are tier 3", "Both are Weapon items", "They're equally good for you", "They build into each other"], "Prices are flat by tier: **800, 1,600, 3,200, 6,400**."]],
"actives": [
 ["An enemy Haze starts Bullet Dance on you. When do you press Metal Skin?", ["Now, while she's shooting", "Before she arrives", "After it ends", "Never, it doesn't help"], "**Metal Skin** makes you immune to bullets briefly. Timing it into her ultimate wastes it."],
 ["The enemy team has three stuns. What should your carry hold for the team fight?", ["Unstoppable", "Healing Rite", "Extra Stamina", "Fleetfoot"], "**Unstoppable** makes you immune to stuns, silences, sleep, roots and disarms for a while."],
 ["Why do good players hold actives instead of pressing them on cooldown?", ["The right moment matters more than the uptime", "Actives cost souls each use", "Pressing them reveals you", "They break after 3 uses"], "Like Dota actives, value comes from **timing**."]],
"sustain": [
 ["You're a gun hero against a team that heals a lot. Which anti-heal fits your damage?", ["Toxic Bullets", "Healbane", "Healing Booster", "Extra Regen"], "**Toxic Bullets** applies anti-heal through your bullets. Healbane works off spirit damage."],
 ["You're a spirit hero against a Kelvin who keeps healing his team. Which item?", ["Healbane", "Toxic Bullets", "Rapid Rounds", "Sprint Boots"], "**Healbane** turns your spirit damage into anti-heal."],
 ["Harass keeps sending you back to base and you lose waves. Cheapest fix?", ["A healing item like Healing Rite", "A tier 4 damage item", "Ignore it", "Swap lanes"], "Cheap sustain keeps you in lane. Every trip home is a lost wave."]],
"resists": [
 ["Haze and Wraith keep killing you. What do you buy?", ["Bullet resist, like Bullet Resilience", "Spirit Resilience", "Extra Spirit", "Mystic Burst"], "They deal **bullet damage**, so buy bullet resist."],
 ["Your Seven combos do less to a target with Spirit Resilience. Answer?", ["A spirit shredder like Mystic Vulnerability", "More cooldown", "Bullet Resilience", "Extra Health"], "**Shredders cut enemy resists**: Spirit Shredder and Mystic Vulnerability for spirit damage."],
 ["Should you buy both kinds of resist early, just in case?", ["No: buy for the damage that's actually killing you", "Yes, always both", "Neither, resists are late game", "Only spirit resist"], "Read the scoreboard and the death recap. **Buy for what's killing you.**"]],
"cc": [
 ["Your ally is stunned and about to die. Which item saves them?", ["Divine Barrier", "Knockdown", "Slowing Hex", "Extra Health"], "**Divine Barrier** shields and cleanses an ally."],
 ["You want shorter stuns all game without pressing anything. Which item?", ["Debuff Reducer", "Unstoppable", "Dispel Magic", "Knockdown"], "**Debuff Reducer** is passive: every debuff on you wears off faster."],
 ["You land Knockdown on an enemy. When does the stun happen?", ["About 2 s later", "Instantly", "After 5 s", "Only if they're slowed"], "**Knockdown** stuns after a 2 s delay. Use it on targets that can't escape in time."]],
"cooldowns": [
 ["Your team fight depends on your ultimate. Which item gives you a second one?", ["Refresher", "Echo Shard", "Extra Charge", "Duration Extender"], "**Refresher** resets all your abilities. Echo Shard can't reset an ultimate."],
 ["Your key ability has charges. Most direct upgrade?", ["Extra Charge", "Compress Cooldown", "Mystic Burst", "Rapid Rounds"], "**Extra Charge** adds another charge."],
 ["Your slow wears off before your team can follow up. Which item helps?", ["Duration Extender", "Extra Charge", "Echo Shard", "Rapid Rounds"], "**Duration Extender** makes your ability effects last longer."]],
"scaling": [
 ["You're on Seven and buy Headshot Booster. Why is that weak?", ["Seven's damage comes from abilities, not headshots", "Seven can't headshot", "It's too expensive", "It's a Vitality item"], "Match items to **where your damage comes from**. Seven is a spirit hero."],
 ["You're on Haze. Which category is your core?", ["Weapon", "Spirit", "Vitality only", "None"], "Haze is a **gun hero**: her ultimate and passive are about bullets."],
 ["You're on a hybrid like Infernus. How should you build?", ["Mix Weapon and Spirit, plus Vitality", "Spirit only", "Weapon only", "Vitality only"], "**Hybrids** mix both damage types, and everyone needs some Vitality."]],
"roles": [
 ["Your team has five damage dealers. You're on Abrams. What do you stack?", ["Health, resists and lifesteal", "Glass Cannon", "Spirit power only", "Long Range"], "Be the frontline: **health, resists and lifesteal**."],
 ["You're Kelvin and your team keeps losing fights narrowly. What helps most?", ["Healing and cooldown items for the team", "A tier 4 gun item", "Only movement items", "Nothing, supports don't buy"], "Supports win fights with **heals and uptime**: Healing Nova, Rescue Beam, Refresher."],
 ["You're an assassin hero. What does your build need?", ["Burst and mobility", "Team heals", "Only resists", "Slow farming items"], "Assassins want to **get in and burst**: Mystic Burst, Headshot Booster, Fleetfoot."]],
"counters": [
 ["You die to Seven's ultimate every fight. What do you buy?", ["Spirit Shielding or Spirit Resilience", "Bullet Resilience", "Metal Skin", "Rapid Rounds"], "His ultimate is **spirit damage**. Buy spirit resist."],
 ["The enemy has Kelvin healing and you're a gun carry. What do you buy?", ["Toxic Bullets", "Healbane", "Extra Regen", "Sprint Boots"], "As a gun hero, **Toxic Bullets** is your anti-heal."],
 ["A Wraith is shredding you with bullets. Which active saves you?", ["Metal Skin", "Spirit Shielding", "Healbane", "Echo Shard"], "**Metal Skin** makes you briefly immune to bullets."]],
"herofit": [
 ["A hero's ultimate boosts their bullets. What should they buy?", ["Weapon items", "Spirit items", "Only Vitality", "Nothing"], "If the kit pays off through bullets, **Weapon** items multiply it."],
 ["Your hero's abilities scale with spirit power. What should they buy?", ["Spirit items", "Weapon items", "Only Vitality", "No items"], "Spirit-scaling abilities want **Spirit** items."],
 ["A melee brawler is building. Which item fits?", ["Melee Charge", "Long Range", "Sharpshooter", "Extra Spirit"], "Melee brawlers want **Melee Charge**, Lifestrike and Crushing Fists."]],
}
