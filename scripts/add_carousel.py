#!/usr/bin/env python3
"""Add a published LinkedIn carousel to the site. See PORTFOLIO-CAROUSELS.md.

    python3 scripts/add_carousel.py --number 37 --pdf deck.pdf \
        --id govuk --tag "GOV.UK" --title "..." --description "..." --link https://www.linkedin.com/feed/update/urn:li:activity:.../

Needs: pip install pymupdf pillow
"""
import argparse
import html
import io
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
SIZE = (1080, 1350)
HOME_CARDS = 3  # shown on every screen; one more is kept for the tablet grid
CARD = re.compile(r'^<article class="ux-card ux-card-with-image insight-carousel-card.*</article>$', re.M)
CHIPS = '<div class="filter-row" role="group" aria-label="Topic filters">'


def fail(message):
    sys.exit(f'add_carousel: {message}')


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--number', type=int, required=True, help='issue number, e.g. 37')
    p.add_argument('--pdf', type=pathlib.Path, required=True, help='the PDF that was posted on LinkedIn')
    p.add_argument('--id', required=True, help='anchor of the card, e.g. govuk')
    p.add_argument('--tag', required=True, help='topic on the card, e.g. "Design Systems"')
    p.add_argument('--chip', help='text of the topic filter; defaults to --tag')
    p.add_argument('--no-chip', action='store_true', help='the topic already has a filter')
    p.add_argument('--title', required=True, help='headline from the cover')
    p.add_argument('--description', required=True, help='what is inside, without the series name and number')
    p.add_argument('--link', required=True, help='link to the LinkedIn post')
    return p.parse_args()


def render(pdf, number):
    import pymupdf
    from PIL import Image
    pages = []
    for page in pymupdf.open(pdf):
        w, h = page.rect.width, page.rect.height
        if abs(h / w - SIZE[1] / SIZE[0]) > 0.005:
            fail(f'page {page.number + 1} is not 4:5 ({w:.0f} x {h:.0f})')
        zoom = 2 * SIZE[0] / w
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
        image = Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')
        image = image.crop((0, 0, 2 * SIZE[0], 2 * SIZE[1])).resize(SIZE, Image.LANCZOS)
        name = f'images/insights/UX{number:02d}-4x5-{page.number + 1}.webp'
        pages.append((name, image))
    return pages


def card(a, slides, home):
    title, tag = html.escape(a.title), html.escape(a.tag)
    meta = tag if home else f'#{a.number} · {tag}'
    srcs = [f'{s}?v=1' for s in slides]
    return (
        f'<article class="ux-card ux-card-with-image insight-carousel-card" id="{a.id}">'
        f'<button class="carousel-preview" type="button" data-insight-carousel data-carousel-title="{title}"'
        f' data-carousel-link="{html.escape(a.link)}" data-carousel-slides="{",".join(srcs)}"'
        f' aria-label="Open carousel: {title}"><img class="article-cover carousel-cover" src="{srcs[0]}"'
        f' width="1080" height="1350" alt="First slide of the {title} carousel" decoding="async" loading="lazy">'
        f'<span>Open carousel ↗</span></button><div class="card-meta"><span>{meta}</span><span>Carousel</span></div>'
        f'<h3>{title}</h3><p>UX, Explained Simply #{a.number} — {html.escape(a.description, quote=False)}</p></article>'
    )


def main():
    a = parse_args()
    if not re.fullmatch(r'[a-z][a-z0-9-]*', a.id):
        fail('--id must be lowercase words joined by hyphens')
    if not re.match(r'https://(www\.linkedin\.com/|lnkd\.in/)', a.link):
        fail('--link must be a LinkedIn link')
    insights, home = DOCS / 'insights.html', DOCS / 'index.html'
    ins, idx = insights.read_text('utf-8'), home.read_text('utf-8')
    if f'UX{a.number:02d}-4x5-' in ins:
        fail(f'#{a.number} is already on the Insights page')
    if f'id="{a.id}"' in ins or f'id="{a.id}"' in idx:
        fail(f'id "{a.id}" is already used')

    first, cards = CARD.search(ins), list(CARD.finditer(idx))
    if not first or not cards or CHIPS not in ins:
        fail('page markup has changed, update this script')
    pages = render(a.pdf, a.number)
    slides = [name for name, _ in pages]

    ins = ins[:first.start()] + card(a, slides, False) + '\n' + ins[first.start():]
    if not a.no_chip:
        ins = ins.replace(CHIPS, f'{CHIPS}<a href="#{a.id}">{html.escape(a.chip or a.tag)}</a>', 1)

    kept = [card(a, slides, True)] + [c.group().replace(' insight-tablet-only', '', 1) for c in cards]
    kept = kept[:HOME_CARDS + 1]
    if len(kept) > HOME_CARDS:
        kept[-1] = kept[-1].replace('insight-carousel-card"', 'insight-carousel-card insight-tablet-only"', 1)
    idx = idx[:cards[0].start()] + '\n'.join(kept) + idx[cards[-1].end():]

    for name, image in pages:
        image.save(DOCS / name, 'WEBP', quality=86, method=6)
    insights.write_text(ins, 'utf-8')
    home.write_text(idx, 'utf-8')
    print(f'#{a.number}: {len(slides)} slides, Insights and the homepage updated')


if __name__ == '__main__':
    main()
