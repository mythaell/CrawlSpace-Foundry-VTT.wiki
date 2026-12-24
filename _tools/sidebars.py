"""Per-page wiki sidebars: each page lives in its own folder with a _Sidebar.md that lists every page and expands
that page's ## headings. GitHub wikis use the _Sidebar.md nearest a page's file. The root _Sidebar.md (no page
expanded) covers anything left at the top level.

Run after adding a page or changing a page's ## headings: python _tools/sidebars.py [Page-Name ...]  (no names: every page)"""
import os, re, subprocess, sys

W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')).replace(os.sep, '/') + '/'

# Sidebar layout: (group title or None, [(label, page)])
LAYOUT = [
    (None, [('Home', 'Home')]),
    ('Getting started', [('Installing', 'Installing'), ('Importing from CrawlSpace', 'Importing-from-CrawlSpace')]),
    ('Playing', [('Player Guide', 'Player-Guide'), ('Character Sheet', 'Character-Sheet'), ('Combat', 'Combat'), ('Pets, Mounts and Minions', 'Pets-Mounts-and-Minions'),
                 ('Party Screen', 'Party-Screen'), ('Crafting', 'Crafting'), ('Item Value', 'Item-Value')]),
    ('Running the game', [('GM Guide', 'GM-Guide'), ('Boss Battles', 'Boss-Battles'), ('Personal Spaces', 'Personal-Spaces'), ('Gear Sets', 'Gear-Sets'), ('House Rules', 'House-Rules'),
                          ('Atlas Journals', 'Atlas-Journals'), ('Automation', 'Automation'), ('Effects and Rules', 'Effects-and-Rules'), ('Damage Formulas', 'Damage-Formulas')]),
    ('Modules', [('CrawlSpace Atlas', 'CrawlSpace-Atlas'), ('CrawlSpace Bridge', 'CrawlSpace-Bridge'), ('Point Mongo Homebrew', 'Point-Mongo-Homebrew')]),
    ('Advanced', [('Macros and API', 'Macros-and-API'), ('Development', 'Development'), ('Changelog', 'Changelog')]),
]


def find(page):
    for p in (f'{W}{page}/{page}.md', f'{W}{page}.md'):
        if os.path.exists(p):
            return p
    raise FileNotFoundError(page)


def slug(text):
    """GitHub's heading anchor: lower case, punctuation dropped (hyphens and underscores kept), spaces to hyphens."""
    text = re.sub(r'`([^`]*)`', r'\1', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'[*_]{1,2}([^*_]+)[*_]{1,2}', r'\1', text)
    text = text.strip().lower()
    text = re.sub(r'[^\w\- ]', '', text)
    return text.replace(' ', '-')


def headings(page):
    out, seen, fence = [], {}, False
    for line in open(find(page), encoding='utf-8'):
        if line.startswith('```'):
            fence = not fence
        if fence:
            continue
        m = re.match(r'^## (.+?)\s*#*\s*$', line)
        if m:
            label = re.sub(r'`([^`]*)`', r'\1', m.group(1)).replace('**', '')
            s = slug(m.group(1))
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.append((label, s if n == 0 else f'{s}-{n}'))
    return out


def sidebar(current=None):
    lines = []
    for group, pages in LAYOUT:
        if group:
            lines += ['', f'**{group}**']
        for label, page in pages:
            here = page == current
            text = f'**{label}**' if here else label
            lines.append(f'- [{text}]({page})' if group else f'**[{label}]({page})**')
            if here:
                for h, s in headings(page):
                    lines.append(f'  - [{h}]({page}#{s})')
    return '\n'.join(lines).lstrip('\n') + '\n'


def git(*args):
    subprocess.run(['git', *args], cwd=W, check=True)


all_pages = [p for _, ps in LAYOUT for _, p in ps]
targets = sys.argv[1:] or all_pages
for page in targets:
    src = find(page)
    folder = f'{W}{page}'
    dest = f'{folder}/{page}.md'
    if src != dest:
        os.makedirs(folder, exist_ok=True)
        os.replace(src, dest)  # git add -A picks up the move
    open(f'{folder}/_Sidebar.md', 'w', encoding='utf-8', newline='\n').write(sidebar(page))
    print(page, len(headings(page)), 'headings')
open(W + '_Sidebar.md', 'w', encoding='utf-8', newline='\n').write(sidebar())
