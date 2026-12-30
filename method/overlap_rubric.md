# Overlap rating
Compare each tool ONLY with the other tools in tools_table.md (all posted in the same forum). Ignore outside tools such as Moxfield, ManaBox, Scryfall. Ignore who posted first. Compare across main-job groups too: a suite or deck builder can duplicate a tracker.
Rate the tool's MAIN job, not extras bolted on.
D = duplicate: at least one other tool in the table does the same main job for the same kind of user, and what this tool says is different is only look, polish, platform, price, open source, privacy, engine/implementation, accuracy claims, or extra side features.
V = variation: another tool in the table does the same main job, but this one does that job in a functionally different way that would be a concrete reason to choose it (say what).
U = distinct: no other tool in the table does this main job.
Do not aim for any particular split. When torn between two, choose by the definitions, not by sympathy for the author or for the duplication theory.
Output JSON array of {"key","rating":"D|V|U","twin":[up to 3 keys of the closest tools; empty for U],"reason":"max 20 words, own words"}; 105 objects.
