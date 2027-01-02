# Adding a LinkedIn carousel to the site

For every new issue of "UX, Explained Simply", after it is live on LinkedIn. Do not edit the cards by hand: the script writes them in the same pattern every time.

## What you need
- The exact PDF that was posted (4:5 pages).
- The link to the post: LinkedIn profile → All activity → Documents → the post. Use the `https://www.linkedin.com/feed/update/urn:li:activity:…/` form.
- The headline from the cover.

## Steps
1. Start a branch from the latest `main`: `insights-NN-topic`.
2. Run the script (`pip install pymupdf pillow` first):

   ```
   python3 scripts/add_carousel.py --number 37 --pdf deck.pdf \
     --id govuk --tag "GOV.UK" \
     --title "The most boring website in the UK is a UX masterclass." \
     --description "what GOV.UK gets right and what I’d borrow for any product: …" \
     --link "https://www.linkedin.com/feed/update/urn:li:activity:7545112106485018625/"
   ```

3. Check: `npm ci`, `npm run test:html`, `npm run test:links`. Look at the homepage and Insights on desktop and mobile, and open the carousel.
4. Open a pull request, wait for the checks, squash merge into `main`. Then confirm the card on https://olesyalevytska.com/insights.html

## What the script does
- Saves the slides as `docs/images/insights/UXNN-4x5-N.webp`, 1080 × 1350.
- Puts the card first on `docs/insights.html` and first on the homepage.
- Keeps three cards on the homepage, plus a fourth that only tablets show.
- Adds the topic filter at the start of the row. If the topic already has one, pass `--no-chip`. For a filter shorter than the tag, pass `--chip "Release"`.
- Stops without changing anything if the issue or the id is already there.

## Writing the card
- `--title` is the cover headline, word for word.
- `--description` starts in lower case, because the script puts "UX, Explained Simply #NN — " before it. One sentence: what the reader gets, then the main points.
- `--tag` is one or two words. Reuse an existing topic when one fits.
- No client names: describe the product in general words instead.

## Replacing slides later
Save the new file under the same name and raise `?v=1` to `?v=2` for that slide in both HTML files, otherwise browsers keep showing the old one.
