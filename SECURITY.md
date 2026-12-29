# Security

**Report a problem** by opening [an issue](https://github.com/talhashahzadsi/research-funnel/issues/new) that says only that you found
a security problem. Leave the details out, and we will agree on a private way to share them.

**What the tool does and does not do**

- It never uses the network. A web address given as proof is checked for its shape and never opened.
- It writes only inside the `.funnel` folder, and refuses one that is a link to somewhere else.
- To check a proof it reads files inside the project folder, never outside it. Links that lead outside are refused.
- It runs one other program: `git rev-parse`, to see if a commit exists, with fetching switched off.
- It has no dependencies.

**What to keep in mind**

- Cards are text from your research, and research can come from anywhere. A card can hold words that try to steer an agent.
  What the tool prints has line breaks, terminal codes and most hidden characters taken out, so a card cannot fake a heading,
  and packs say that cards are information. This lowers the risk. It does not remove it. Look at the cards before you let an agent build from research you do not trust.
- A cloned project can bring its own `.funnel` folder, written by someone else. The same care applies to it.
- Do not put passwords or keys in research files or cards. The `.funnel` folder is meant to be committed to git.
