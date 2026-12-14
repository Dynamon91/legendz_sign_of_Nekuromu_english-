# Two English Tundra chest labels

The native field captions now say **Magic Stone** and **MP Essence**, matching their existing English item names. The isolated candidate modifies only field pickups of IDs 38 and 50 that use the original field-message path; the underlying effects, item tables, and story flags are unchanged.

Paired exact stock/candidate inputs reproduced both chests and both native Saves. The paired 131,072-byte outputs matched byte-for-byte, and both cold Continue checks stayed unchanged. At native 240×160, the Magic Stone difference was confined to its text; MP Essence differed only in its text and the blinking continue arrow. The source checks the base ROM, expected original table entries, previous lookup, and free space.

**[████░░░░░░] 4/10 milestones verified.** Next milestone step: finish the Penantos route while keeping the public preview and release patch unchanged. No ROMs, batteries, states, or patches distributed.
