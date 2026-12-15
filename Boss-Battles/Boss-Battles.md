A boss fight gets two extras: a **boss battle splash** that sets the crawlers against the enemies, and a **boss health bar** across the top of the screen.

A boss is a mob whose **Kind** is **Boss** on its sheet (see [GM Guide](GM-Guide#mobs-bosses-and-npcs)).

## The boss battle splash

On every client, the screen dims and the two sides face each other across a **VS.**:

![The boss battle splash](images/Boss-Battles/boss-splash.gif)

![The boss battle splash, still](images/Boss-Battles/boss-splash.png)

1. Party banner
2. The boss, in its own row on top
3. Name and level tags


- **Crawlers** on one side, grouped under party banners: the players' party first, then other parties, then **Solo** for crawlers in none (see [GM Guide](GM-Guide#parties)). Each crawler has a name and level tag.
- **Enemies** on the other side. Bosses stand in the centre, above the other enemies.

Each side shows up to 12 headshots in up to 8 groups. A sound bite plays at the same time.

### Starting it

- **By itself.** When the GM starts a combat with a visible boss in it, the splash starts for everyone. The world setting **Boss battle when a boss encounter starts** turns this off.
- **By hand.** The GM's **Start a boss battle** button (the skull and crossbones in the [CarlRPG group](GM-Guide#the-carlrpg-toolbar-group)) starts it at any time.

### Who is on each side

**Enemies:**

- The GM's selected tokens, leaving out party members and friendly tokens.
- With nothing selected, the current combat's visible hostile combatants.
- When the splash starts by itself, always the combat's hostile combatants, never the selection.

**Crawlers:** the players' party, plus other crawlers in the fight who aren't hostile. A friendly crawler the GM has selected also counts. Pets, mounts and minions never count as enemies, and they don't get a headshot either.

Each crawler or enemy appears once, however many tokens it has.

### Closing it

Click, or press Escape, to close it for yourself. When the GM closes it, it closes for everyone. It also fades out by itself after 12 seconds.

### The sound bite

The splash plays the sound bite that comes with CrawlSpace. To use your own, pick an audio file in **Boss battle sound** (a world setting). Each user can turn sound bites off for their own computer with **Play sound bites**.

The same box has **New achievement sound** and **New quest sound**. Both are blank (silent) until you pick a file. An achievement's sound plays only for the players who own the crawler that gets it; a quest's plays for the players with a crawler when you accept the quest. The GM doesn't hear either.

## Headshots

The splash shows each actor's **headshot**: a square crop of its face, shown in a circle. Without a headshot it uses the portrait, then the token art.

**Make headshot** crops one from the portrait. Open it from:

- the menu (⋮) at the top of an actor sheet you own;
- or the actor's right-click menu in the Actors sidebar.

In the headshot maker:

- drag the image, or use the arrow keys, to frame the face;
- scroll, or use the slider, to zoom;
- **Reset crop** starts over;
- **Choose image** crops another image instead of the portrait;
- **Use as headshot** saves it.

The current headshot shows beside the preview. **Remove** clears it.

## The boss health bar

Once a combat with a boss has started, a bar for each boss runs across the top of the screen. It starts green and turns red as the boss loses health slots, like the crawler frames. It shows no numbers. When a boss takes a hit, the bar previews the loss before draining to the new health.

![The boss health bar](images/Boss-Battles/boss-bar.png)

1. Drag the bar by its body
2. Resize corner


- **Hidden bosses** only show for the GM.
- **The boss's name** shows to players only when its token shows its name to everyone. The GM always sees it.
- **Moving it.** Drag it anywhere on the bar, and resize it from the corner. Double-click puts it back. Each user's spot is remembered.
- **Waits for the splash.** When an encounter starts with the splash, the bar appears once the splash closes.

Each user can turn the bar off with the **Boss health bar** setting.

## Settings

| Setting | Scope | Default |
| --- | --- | --- |
| Boss battle when a boss encounter starts | World | On |
| Boss health bar | Each user | On |
| Boss battle sound | World | The bundled sound |
| New achievement sound | World | None (silent) |
| New quest sound | World | None (silent) |
| Play sound bites | Each user | On |

These are in the **Boss Battles & Sounds** box of the system settings.

## From a macro

```js
game.crawlspace.startBossBattle()
game.crawlspace.openHeadshotMaker(actor)
```
