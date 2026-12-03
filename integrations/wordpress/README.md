# Sports Copy Desk for WordPress

An editor can check whether a full-game basketball moneyline belongs to the assigned fixture and reached the desk by deadline. Four fictional examples exercise identity, late arrival and a missing market timestamp.

[Open the field guide and WordPress Playground demo](https://jacobiusmakes.github.io/parlayapi-notebooks/sports-copy-desk/).

To install on an existing WordPress site, upload `docs/downloads/sports-copy-desk-1.0.0.zip`, activate the plugin, then open **Tools → Sports Copy Desk**. The menu and page require `edit_others_posts`. All comparisons run locally in the admin page. Read the [bundled usage notes](sports-copy-desk/readme.txt) for data handling.

From the repository root, run:

```sh
node --test integrations/wordpress/desk.test.cjs
python3 integrations/wordpress/build.py
```

The build writes a ZIP with fixed timestamps and permissions. It contains the five files in `sports-copy-desk/`. The Playground Blueprint installs the published ZIP from an immutable commit.
