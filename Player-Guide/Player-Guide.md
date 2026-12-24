
## Making a crawler

**Build a crawler** opens the character builder:

![The Character Builder, step by step](images/Player-Guide/character-builder.gif)

*The six steps: Background, Combat, Stats, Story, Starting gear, and the recap.*

![The Combat step](images/Player-Guide/builder-combat.png)

1. Weapon skills, including ones made in this world
2. Hand-to-hand skills
3. Attack spells
4. What the choice needs and comes with (a spell needs INT 4 and brings Mana potions)


- If you can create actors, it is in Foundry's **Create Actor** dialog.
- If you can't, it is at the top of the Actors sidebar. The finished crawler goes to the GM's client, which creates it for you.

A crawler made blank instead, without the builder, starts with **Unarmed Combat** at Rank 3 and **Heal** on its hotlist.

The builder has six steps:

1. **Background.** Human or animal (an animal crawler needs the GM's agreement). Choose one background per stage, then two different skills from each. Skills can't repeat across backgrounds.
2. **Combat.** Your starting attack at Rank 3, plus one more combat option at Rank 3: weapon skills, hand-to-hand skills, or an attack spell. An attack spell needs INT 4 or higher and comes with five Standard Mana Potions. Only spells that cost **4 Mana or less** are offered.
3. **Stats.**
   - Use the standard array: assign 2, 3, 4, 5 and 6, once each.
   - Or roll 1d6 per stat, rerolling 1s. Every roll is posted to chat.
4. **Story.** Past trauma, loose end and regret. Write your own or roll them, or fill them in later on the sheet.
5. **Starting gear.** Clothing, a useful item, something weird, and your starting weapon. You can also leave this for later.
6. **Recap & confirmation.**

The builder offers only what this world has:

- **Backgrounds** come from the world's items and compendiums. The Homebrew Items compendium has 72 homebrew backgrounds, so the builder works without the game's content.
- **Book combat options** show only when their skill or spell is in the world or a compendium.
- **Attack skills and spells made in your game** are offered too, after the book's: those in the homebrew compendiums, the world's items, the GM's own compendiums, and anything made with the [Skill Creator](GM-Guide#skill-creator). Picking one gives the crawler that exact skill or spell at Rank 3, with its Attacks row. An attack skill that uses no weapon adds no starting weapon. Unarmed Combat and Slice Attack aren't listed again here.
- The GM can leave out the system's own homebrew backgrounds, starting weapons and combat options with the **Character builder homebrew** setting. The book's choices, and anything made in the world, stay.
- The Homebrew Skills compendium has the starting skills, such as **Unarmed Combat**, **Slice Attack** and **Heal**, with their attacks and unarmed damage.

Skills, spells and weapons that match a compendium entry copy its properties. Anything without a match is created with only its name and starting rank, for the GM to fill in. The starting weapon shows on the Attacks table, ready to attack.

A name typed in **Create Actor** before opening the builder is kept. The backgrounds you chose fill in the sheet's background fields.

### Randomize everything

**Randomize everything**, at the bottom of every step, makes a whole crawler at random and takes you straight to the recap: name, crawler number, backgrounds and their skills, combat choice, stats, story and starting gear. A random attack spell only comes with INT 4 or higher. Look it over, go **Back** to change anything, or click it again for another.

![The recap after Randomize everything](images/Player-Guide/builder-randomize.png)

### Adding a race, class or background later

On the sheet, the search button beside the **race** and **class** fields opens a selection window. It lists every race or class in the world and the Item compendiums, with a search box. **Preview** opens one read-only, and **Select** applies it, as a drop would. The button beside the field opens your current race or class.

The search button beside the background and deity fields opens the compendiums that hold them, at the right folder. Drop one onto the sheet to fill the field.

A race or class brings its benefits and detriments as abilities, with their rules. Some ask you to choose when they are applied:

- **A choice inside a benefit**, such as "+2 in a Weapon Skill of your choice" or "+2 to a stat of your choice". You pick the skill or stat, and the benefit's rules use it.
- **Pick one**: a group of benefits, such as a race's subraces, of which you take one. Only the one you pick becomes an ability, with its rules and spells.
- **Choices for the race or class as a whole**, such as a passive spell to learn.

Replacing a race or class takes away the abilities it brought.

Dropping a background on a crawler asks for two of its three skills, which are added at that stage's rank. A background's sheet asks human or animal first; animal backgrounds use the animal stage names.

## Your sheet

The crawler sheet is described on [[Character Sheet]]. Things you'll use every session:

- **Click a stat, skill or spell** to roll it. A dialog opens:
  - roll mode: normal, advantage or disadvantage;
  - an extra situational modifier;
  - for plain checks, a **floor check** option (skill DC 10 + twice the floor; stat DC 10 + the floor).

  A skill at **Rank 0** rolls with Disadvantage. An **opposed** skill or spell (Int-Opposed and the like) rolls against each target's stat: target first (see [Opposed checks](Combat#opposed-checks)).

  **Shift-click** skips the dialog.
- **Click an attack** on the Attacks table to roll it against your targets. Target tokens first (T, or double right-click) and the card shows hit or miss for each target.
- **Health slots** in the sidebar can be clicked to set health. **Shield slots** can be clicked to spend one.

## Chat cards

Attack, check and damage cards have buttons:

![Attacking, applying damage and undoing it](images/Player-Guide/attack-damage-undo.gif)

*Attack with two mobs targeted: a Hit result per target, then Damage, then the GM applies it to the selected mob. The mob drops and is marked dead; Undo puts it back.*

![Casting with cast options, then a scroll](images/Player-Guide/cast-options-and-scroll.gif)

*A spell with cast options posts a card with a button per option, each with its Mana cost. Casting from a scroll uses one up.*


| Button | Does |
| --- | --- |
| **Roll damage** | Rolls damage for the hit. Amazing hits add floor damage; critical hits double the dice. |
| **Apply ×½ / ×1 / ×2** | Applies the damage to the selected tokens, after DR, resistances and shields. |
| **Heal** | Heals the selected tokens by that many slots. The Heal spell always heals its caster. |
| **Undo** | Reverses the whole action: health, conditions, dying and dead, kills and the tracker's defeated mark (see [Combat](Combat#what-happens-when-damage-is-applied)). |

You can only select tokens you own, so the GM applies your damage to mobs. When someone heals you, select your token and click **Heal** on their card. See [Applying damage and healing](Combat#applying-damage-and-healing).

Using an item says so on its chat card: "Kim used Rope." A consumable adds "Healing Potion consumed." Using the last one removes it from the sheet. Posting an item with the chat button doesn't add this.

Item cards that give a condition (a poison, a buff scroll) list it with a crosshair button. Click it to apply the condition to your targets, or drag the condition onto a token.

To keep a card in view, right-click it in the chat log and choose **Pop Out Message**. It opens in its own window, in the CrawlSpace frame, with its buttons still working.

## Reacting in combat

When a mob declares an attack on you, the declaration card gives you these buttons:

- **Evade**: roll Evade against the attack.
- **Tank**: take it.
- **Block**: roll Shield Block. On a success the attack still hits, but its damage is halved.
- **Blade Clap**: for crawlers who have it.

When you have answered, click **Done for this phase** in the combat tracker. See [[Combat]].

## Hotlist and Actions

The **hotlist** holds items, potions, scrolls and spells you can reach mid-fight. Its size comes from your stats and effects.

![The Actions tab](images/Player-Guide/actions-tab.png)

1. The hotlist: one button per slot, with the count left on stacks
2. Pop out the hotlist, or Configure it
3. A spell cooling down: an hourglass and the time left
4. Loaded ammunition, with the count
5. A scroll in Attacks casts its spell and uses one
6. The same cooldown on its Actions row, counting down live, with its reset button


The hotlist is one row of square buttons, like Foundry's macro hotbar. Each shows its slot number and, for stacks, how many are left.

- **Click** a button to use it. **Right-click** for more: use, post to chat, edit, reset its cooldown, or remove it.
- **Hover** for its details. A scroll's card shows the spell it holds, at the scroll's Rank: range, damage and description, as on the spell's own button. This works on the sheet, the pop-out hotlist and the Action HUD.
- **Drag** an item, skill or spell from your sheet onto a button to add it, or drag a button onto another to swap them. **Configure** opens the slots in a window, and the **Inventory**, **Skills** and **Spells** tabs have a hotlist button too.
- **Pop out** opens the hotlist in its own small window, which works with the sheet closed.
- A skill, spell or item that is cooling down shows an hourglass and the time left over its button. On the Attacks and Actions tables, its row shows a live countdown with a reset button.

The keys **Shift+1** to **Shift+0** use hotlist slots 1 to 10 (change them under **Configure Controls**). They use the crawler the [Action HUD](#action-hud) shows, or else your own character.

What the hotlist adds to your tables:

- **Spells:** an attack spell joins the Attacks table; any other spell joins the Actions tables.
- **Scrolls:** the same, listed under the scroll's own name. Using a scroll casts its spell (the chat card is the spell's) and uses up one scroll. A scroll is a consumable with **Spell** and **Spell Rank** set in its Details. It costs no Mana. **Casts spell** suggests every spell in the world and the compendiums as you type, and you can drop a spell on it. A blank scroll (such as "Spell Scroll (Standard)") asks which spell it holds and at what Rank when you add it to a sheet, import it, or drop it into a loot box; it is then renamed "Scroll of" that spell.
- **Tomes:** a tome is a consumable with **Spell** and **Spell Rank** set and **Teaches the spell (tome)** ticked (an item named "Tome of ..." counts as one too). A blank tome asks for its spell and Rank when you add it to a sheet, import it or open it from a loot box; a "Tome of" a known spell finds the spell without asking. Using it teaches you the spell at that Rank: the spell joins your Spells tab to cast with Mana and advance as usual, and the tome is used up. If you already know the spell, the tome isn't used.
- **Weapons:** a hotlisted weapon you aren't holding is listed in the Attacks table too. Attacking with it swaps it in as part of the attack: it goes in the hand of the weapon you were holding, and that weapon takes its hotlist slot. Its Attacks row shows the to-hit and damage it will have once equipped (its equipped bonuses included), but those bonuses only apply once it is actually equipped. Cancelling the roll swaps them back.

The **Actions** tab lists your Actions and Interrupt Actions. Click **Configure** above the table to edit them:

- drag items, skills, spells or abilities from your sheet onto a table;
- or open the magnifier and drag in entries from the **Actions** and **Interrupt Actions** compendiums;
- drag a row onto the other table to move it.

Each action's edit button (the pen on its row) sets what it does when used:

- post to chat;
- roll a check;
- roll Evade;
- use a hotlist item;
- use a healing hotlist item;
- show your movement;
- bump fists (adds [Chat Log](#chat-log) contacts).

## Hotbar macros

Drag any of these onto Foundry's macro hotbar to make a macro that uses it:

- an item;
- a row from the Attacks table;
- a row from the Actions tables.

Each player gets a macro of their own. These are script macros, so your role needs Foundry's **Use Script Macros** permission (the GM sets it under **Configure Permissions**). Without it, a warning says so and no macro is made.

## Action HUD

The Action HUD is a floating bar for fights: your hotlist, plus **Attacks**, **Actions** and **Interrupts** buttons. Each button opens its table above the bar, the same tables as on the Actions tab, so you can play without opening the sheet.

![The Action HUD with its Attacks table open](images/Player-Guide/action-hud.png)

1. Portrait: opens the sheet
2. Attacks, Actions and Interrupts: each opens its table
3. The hotlist (Shift+1 to Shift+0)
4. A spell cooling down
5. The open table, with the same buttons as on the sheet

- It shows your own character. Select another token you own (a second crawler, a mob, a pet, a mount or a minion) and it shows that one's attacks and abilities instead.
- Click the portrait to open the sheet.
- Drag the bar by any spot that isn't a button. It remembers where you left it.
- Turn it off under **Configure Settings**: **Action HUD** is a setting for each user.

## Chat Log

The **Chat Log** is a messenger for characters. Its button sits above the CarlRPG controls on the left. Messages in it stay out of the main chat; the GM can read every chat.

![The Chat Log](images/Player-Guide/chat-log.png)

1. Chatting as: which of your characters is talking
2. New chat
3. Search chats
4. Your party's chat
5. Unread messages in a chat
6. Add people (starts a group)
7. Type here; Enter sends

- **Chatting as** picks which of your characters is talking. You can switch to any character you own.
- **New chat**: pick one character for a two-person chat, or several (or give it a name) for a group. Groups can be renamed and have people added.
- Crawlers can only message characters they have **bumped fists** with. Use the **Bump Fists** action on the Actions tab: pick who (or target their tokens first). Crawlers, friendly NPCs, mercenaries and tourists can bump fists. Dungeon staff and gods can message anyone.
- Each party has its own chat. The GM can start a **quest chat** for a quest and close it again.
- Hover your own message to edit or delete it. **Search chats** finds a chat by name.
- When the window is minimized, new messages show in a preview in the corner and the button blinks with the unread count.
- **Clear Chat Log** in Foundry's chat tab leaves these messages alone.

## The party screen

The **Party Screen** (the **P** key, the button in the crawler frames' header, or the CarlRPG group in the left controls) shows the whole party in big frames, the party's skills and spells at their best rank, and the quests the party has accepted. The party leader, the crawler with the most unenhanced stat points, can rename the party and give titles. See [[Party Screen]].

## Crafting

**Crafting**, in the CarlRPG group, opens the crafting window for your crawler: recipes you know or can unlock, what each needs against what you have, recipe books to study, and a bench for experiments the GM judges. See [[Crafting]].

## Personal Space

If your crawler has a [Personal Space](Personal-Spaces), turn on **here now** beside your name on its sheet while you're in it (the GM can share the sheet with you, or set the toggle on the rest and grinding panels). Its upgrades only help (faster or better rests, grinding hours, crafting tables) while the toggle is on.

## Making a skill

When the GM allows the [Skill Creator](GM-Guide#skill-creator), a hobby you draw from the Hobby Tables has a **Make skill** button that builds a homebrew skill for your crawler.

## Equipment

**Equipment**, on the Inventory tab, opens the equipment slots, laid out like a body: head; arms, torso and legs; hands and feet; then both hands. An empty slot shows an icon for what goes there. Drop gear on a slot to wear it:

- **Weapons and shields** go in a hand. Equipping a two-handed weapon puts away what was in your hands.
- **Accessories** have their own area.

Weapons, equipment and tattoos only give their effects while equipped.

**On-use abilities.** A weapon or equipment can have abilities that are neither skills nor spells, such as a jacket that turns you invisible once per floor. In the item's Details, tick **Has on-use abilities**, then add them:

- **Table:** Action, Interrupt, or both.
- **Cooldown:** a time (10 minutes, 1 hour, 1 day), or once per floor, combat, long rest, safe room or day. The clock button picks one.
- **Applies effect:** one of the item's own effects (from its Rules tab), put on you or your targets when the ability is used. For invisibility, give the item an Invisible effect. For a cure, give the effect a [Reduce Condition](Effects-and-Rules#reduce-condition) rule.

Using an ability also fires the item's [On use](Effects-and-Rules#triggers) rules.

While the item is equipped, each ability is listed in your Actions tables as **Ability (Item)** with its cooldown. A timed cooldown counts down live, and a once-per-floor or once-per-combat one shows **Used**.

A **broken** item does nothing until it is repaired: no effects, no DR, and it can't be used. A successful Repair check posts a **Repair Item** button. Your shields also have their own repair button on the sheet.

## Looting the dead

A dead mob, NPC or crawler can be looted. Double-click its token to open its loot window: everything it carried, equipped or not, and its Gold. A dead mob also carries some Misc. Junk, and Gold from Floor 2 down. Spells, skills and the like stay with the body.

- **Take** moves one item to your crawler. For a stack, set how many first.
- **Take all** moves everything.
- **Loot as** picks which of your crawlers gets it, if you have more than one.

Taken gear comes unequipped, and stacks join the ones you already have. A chat card says who took what. The GM's client moves the items, so a GM must be connected.

**The killer loots first.** The crawler who dealt the killing blow (or whose pet or minion did) gets first pick. Everyone else sees a countdown:

- Once the killer opens the loot window, the body is theirs until they close it. Then anyone may loot.
- If the killer doesn't open it within 60 seconds, anyone may loot. For a body that fell in combat, the 60 seconds start when the combat ends; until then it is the killer's alone.

The GM can change the wait, or turn the rule off so anyone may loot at once (see [GM Guide](GM-Guide#looting-the-dead)). A body the GM marked dead, with no killing blow on it, is open to everyone at once.

Your own dead pet or crawler opens its sheet as usual.

**The loot bag.** A small gold bag at the bottom of a dead body's token means one of your crawlers may loot it now. While the killer has first pick, only the killer's player sees it. A body with nothing left has none.

**Loot chests** open the same way when the GM has unlocked them. Some items may be locked (shown with a lock instead of Take), and some may be there for certain crawlers only. An item marked ∞ stays in the chest when you take it, so everyone can have one.

**Handing items over.** Drag an item from your inventory onto another crawler's token or sheet to give it to them. On your own actors you can also drop items from the Items sidebar, compendiums or journals; hold Ctrl to copy instead of move.

## Upkeep

The **Upkeep** button on your sheet offers:

- rests;
- safe-room and end-of-session advancement;
- stat point assignment;
- level up.

Player upkeep is off unless the GM turns on **Allow player upkeep without time skips**. When it is on, your choice goes to the GM as a request. The GM approves or declines it. Player upkeep never moves the clock.

A rest posts one card for the whole party, showing what each crawler got back.

The hourglass beside **Level** on your sheet shows your grinding hours toward the next level. Click it to see them, with today's hours and the hours banked on each skill and spell, and to correct any of them (see [Grinding](GM-Guide#grinding)). If a correction gives you enough hours for a level or for a skill's next rank, it asks whether to level up or make the advancement check now.

## Making a token

**Make token** turns a portrait into a round token, like the token maker in the CrawlSpace app. Open it from the menu (⋮) at the top of any actor sheet you own, or right-click the actor in the Actors sidebar.

![The token maker](images/Player-Guide/token-maker.gif)

*Open the token maker, tick pop-out, zoom, erase what should stay inside the ring, and Use token.*


- It starts from the actor's portrait. **Choose image** picks another image from the world's files.
- Drag the portrait, or use the arrow keys, to position it (Shift moves further). Scroll to zoom. **Fit creature** centers it again.
- Pick the **ring** color, the **border** (classic, thin, thick or double), the **fill** behind the art, and the **ring size** of the PNG (256, 512 or 1024 px).
- **Background removal.** When the image has a plain background, the token maker cuts the creature out of it on its own; the checkerboard shows what is now transparent. Bestiary portraits come with their own cut-out.
- **Pop-out effects** let the art reach past the ring:
  - **Auto-select** lets the creature's top half (head, raised hands, weapons) reach past the ring, along with anything hanging down from it outside the ring, such as arms, claws and wings. Legs and bodies leaving the bottom of the ring stay inside it.
  - Switch the tool to **Reveal** or **Erase** and brush to adjust what pops out. The faint silhouette shows where the creature is.
  - The brush has a **size** and a **softness**. **[** and **]** change the size, and holding **Alt** switches Reveal and Erase while you paint. **Undo** and **Redo** (Ctrl+Z, Ctrl+Shift+Z) step through your strokes.
  - **Ctrl + scroll** zooms the view in to paint fine edges; hold Space or the middle mouse button and drag to look around. The **lock** keeps the artwork where it is, so plain scroll and drag move the view instead. **Larger view** makes the preview bigger.

![The token maker with the background removed and Auto-select on](images/Player-Guide/token-maker-background.png)
- **Use token** saves the PNG into the world and makes it the actor's token. Linked tokens already on scenes change too. A pop-out token is drawn larger than its square so the art can spill over. Opened from a token's own sheet, it changes only that token.
- **Download PNG** saves the file to your computer instead. Players who can't upload files in this world only get this button.

## Making a headshot

**Make headshot**, next to **Make token** in the same menus, crops a headshot from your portrait for the boss battle splash. See [[Boss Battles]].

## Crawler frames

Every player sees their own party's crawler frames beside the scene list: health, mana, defenses, effects and followers. Skulls and stars beside a name count that crawler's kills. Click a name to open the sheet, if you can see it. Each player can turn the skulls and stars, and the player names, off in the system settings.

## The minimap

The round radar in the corner shows the scene and the tokens you can see. Drag it to move it, and use **Minimap** in the token controls to hide it. With the [[CrawlSpace Atlas]] module, it is replaced by Atlas's minimap.

## Token tooltips

Hold **Shift** while hovering a token. A mob or NPC shows its flavor text. A mob or boss shows its **level** under its name too. A crawler shows its crawler number, name, level, race and class.

![Shift-hover cards](images/Player-Guide/token-tooltips.png)

*Hold Shift over a token: a crawler shows its System card; a mob shows its level and flavor text.*


## Effects on tokens

A token's effects show as round badges on an arc around it. When the first arc is full, a second ring starts. A stacked condition shows its stack count at its badge's lower right. Gear set bonuses show no badge.

## Pets, mounts and minions

How to tame and guide a pet, ride a mount, and command a minion is on [Pets, Mounts and Minions](Pets-Mounts-and-Minions).
