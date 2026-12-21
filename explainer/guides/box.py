"""Guide for the box quiz reel. Keyword: BOX."""
from guide import GOLD, WHITE, MUTED, UP, DN, font, F_BODY

SPEC = {
 "en": dict(handle="@xauexplained", tag="FREE GUIDE  ·  BOX", title="THE DAILY BOX: WHEN TO BUY, SELL OR WAIT",
   sub="One box on your chart tells you where gold trades are worth taking and where they are not. It takes 1 minute to draw every morning.",
   steps=[("Draw the box from yesterday's candle",
           "On the daily chart, mark yesterday's high and yesterday's low. Draw a box between them and a dashed line through the middle."),
          ("Top of the box: look for sells only",
           "When price reaches yesterday's high, buyers often run out. Only look for sell setups up there, never chase a buy."),
          ("Bottom of the box: look for buys only",
           "When price reaches yesterday's low, sellers often run out. Only look for buy setups down there, never chase a sell."),
          ("Middle of the box: do nothing",
           "Price in the middle chops up and down. Most fake signals happen here. Sit on your hands and wait for an edge."),
          ("At the edge, wait for a long wick",
           "A candle that pokes outside the box and closes back inside shows price was rejected. Enter after that candle closes, stop just past the wick.")],
   mistake=("Common mistake", "Buying near the top of the box because the candles look strong. You are buying where sellers are waiting. Let price come to the bottom first."),
   foot="Education only, not financial advice. Charts are illustrations. Always use a stop loss and risk only what you can afford to lose.",
   labels=("YESTERDAY HIGH", "YESTERDAY LOW", "ONLY SELLS", "DO NOTHING", "ONLY BUYS")),
}


def draw(c, x, y, w, h, lang):
    L = SPEC[lang]["labels"]; pad = 60; x0, x1 = x + pad, x + w - pad
    top, bot = y + 60, y + h - 50; mid = (top + bot) / 2; band = (bot - top) * .22
    for (a, b, col, al) in ((top, top + band, DN, .22), (mid - band / 2, mid + band / 2, MUTED, .18), (bot - band, bot, UP, .22)):
        c.set_source_rgba(*col, al); c.rectangle(x0, a, x1 - x0, b - a); c.fill()
    c.set_source_rgb(*GOLD); c.set_line_width(4)
    for yy in (top, bot): c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()
    c.set_dash([14, 10]); c.set_line_width(3); c.move_to(x0, mid); c.line_to(x1, mid); c.stroke(); c.set_dash([])
    font(c, F_BODY, 22, True)
    c.set_source_rgb(*GOLD); c.move_to(x0, top - 12); c.show_text(L[0]); c.move_to(x0, bot + 30); c.show_text(L[1])
    font(c, F_BODY, 26, True)
    for txt, yy, col in ((L[2], top + band / 2 + 9, DN), (L[3], mid + 9, WHITE), (L[4], bot - band / 2 + 9, UP)):
        e = c.text_extents(txt); tx = x0 + (x1 - x0) * .3 - e[4] / 2
        if col == WHITE: c.set_source_rgb(.16, .16, .18); c.rectangle(tx - 14, yy - 28, e[4] + 28, 38); c.fill()
        c.set_source_rgb(*col); c.move_to(x0 + (x1 - x0) * .3 - e[4] / 2, yy); c.show_text(txt)
    # wick candle at the bottom edge
    cx = x0 + (x1 - x0) * .78; c.set_source_rgb(*UP); c.set_line_width(5)
    c.move_to(cx, bot + 40); c.line_to(cx, bot - band - 20); c.stroke()
    c.rectangle(cx - 18, bot - band - 10, 36, 40); c.fill()
