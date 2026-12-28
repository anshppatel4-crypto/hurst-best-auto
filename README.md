# Hurst Best Auto Repair & Tires website

One page in English and one in Spanish. Static files: no framework, database or monthly software.

- `build.py`: shop facts and all text. Edit, then run `python3 build.py`.
- `site/`: the finished website. This is the folder you upload.
- Preview: `cd site && python3 -m http.server 5192`, then open http://localhost:5192

## Confirm with the shop before launch
- Weekday opening time: listings disagree between 8:00 and 8:30. The site says 8:00.
- Saturday closing time: most listings say 4 pm, Yelp says 5 pm. The site says 4.
- The service list. Most of it is read off the shop's painted window; oil changes come from directory listings.
- Credit and debit cards (from directory listings).
- Permission to use the two photos (from the shop's Google listing) and the three Google reviews.
- The domain. Listings show hurstbestauto.com, which no longer loads. Set `DOMAIN` in `build.py`.

## Update the preview
Commit and push `main`, then `git subtree push --prefix site origin gh-pages`.

## Launch
Set `PREVIEW = False` in `build.py`, rebuild, and upload `site/`. Until then Google is told not to index it.
