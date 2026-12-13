Guides static pagination — V70 English Only

Build: python3 scripts/build-english.py
Check: python3 scripts/check-guides-pagination.py
Dependency: requirements.txt

Edit the original 19 article cards in scripts/guides-source.html.
Page size: scripts/guides-pagination.json (9).
Build retains three main archive pages, five category archive pages, original article URLs and the derived guides-data.json search index.
Static archives and category navigation work without JavaScript; keyword search requires HTTP and JavaScript. Search uses q/page parameters and the existing category-first-page canonical policy.
No language variants or hreflang are emitted. Discovery retains the original 31 indexable English sitemap URLs and the original robots rules. Other original English pages retain their original crawlability and navigation.
Only files in the generated archive manifest are replaced during archive generation.
