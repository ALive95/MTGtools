# Codebook (fixed before coding; do not change it)
Code each TOOL from its post text ONLY (step 1). Site findings go in separate fields (step 2).
If a tool has several posts, use all of them together. For the 7 tools of the shared post 4, code each tool on its own paragraph only.
Mark a feature 1 only if the text says the tool HAS it now. Planned / "coming soon" = 0. Do not infer. Do not use 1 because "such tools usually have it".

## primary (exactly one): the main job a user would open it for. Decide by title and opening sentences, not by the length of the feature list.
collection  - record/organise/value the cards you own (includes scanner apps whose purpose is cataloguing)
scanner     - card recognition itself is the product, with little or no collection management described
deckbuild   - create or edit deck lists (includes building from owned cards, AI builders)
deckcheck   - judge or tune an EXISTING list: bracket, power, mana base, what to cut
life        - at-table life counter / in-game paper state tracker
podlog      - log games, stats, rankings for a playgroup; leagues, pairings, event organisation, player finding
play        - play Magic games on a screen (rules engine, AI opponents, virtual tabletop)
search      - find/explore cards or art (search engine, similarity, discovery)
market      - prices, shopping, deals, investing, pack/sealed value
game        - quiz, puzzle, daily game, novelty/joke generator
matchtrack  - personal match tracker for competitive or digital play (Arena, endstep, tournament journal, sideboard plans)
rules       - rules lookup or rules Q&A
tokens      - represent tokens at the table (digital, e-ink, printed)
picker      - choose a commander or choose which deck to play
content     - news, articles, creators, tournament results aggregation
physical    - printable or physical accessories (labels, sleeves, boxes)
suite       - explicitly sold as all-in-one / "everything in one place" with no single dominant job
other       - none of the above

## features (0/1 each)
own_cards      record a collection of owned cards (import counts)
scan           recognise cards with a camera/scanner
value          show value of collection/cards over time or in total
deck_edit      create/edit/save deck lists
suggest        recommend cards to add or cut, or auto-build a deck
from_owned     compare a deck with, or build from, cards you own
bracket        Commander bracket / power rating
combos         find combos
goldfish       solo hand testing / goldfishing without opponents
engine         automated rules enforcement or AI/bot opponent
online_play    play a game with other people through the tool
life_counter   life totals / commander damage at a paper table
game_log       record who won / win rates / match stats
events         leagues, tournaments, pairings, event or player finder
card_search    search or browse the general card pool
plain_english  natural-language card search
price_compare  compare prices across shops or find deals
alerts         price, stock or release alerts
wantlist       wishlist / missing-cards list / buy list
trade          trade, borrow or lend between users
draft          draft, sealed, cube or pack opening (help or simulation)
quiz           game, puzzle, quiz or daily challenge
rules_help     rules lookup, rulings or rules Q&A
token_tool     display, print or track tokens
news           news, content, metagame or tournament decklists
llm_inside     the product itself uses a generative-AI model for users
mcp            exposes an MCP server / lets the user's own AI connect

## other fields
platform: list from [web, ios, android, windows, mac, linux, extension, hardware]
ai_built: none | some (assist/pair/minor, author wrote much of it) | heavy (AI wrote most, copilot/auto/"vibe coded") | unclear  -- how the tool was BUILT, per its disclosure
differentiator: max 15 words, your own words: what the author says makes it different from existing tools. "none stated" if nothing.
unique_idea: 0/1 - 1 only if its MAIN job is something you would not expect any other tool in the category to do
summary: max 25 words, your own words, neutral
