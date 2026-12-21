"""Guide for the candle quiz reel. Keyword: CANDLE."""
from guide import GOLD, WHITE, MUTED, UP, DN, font, F_BODY

SPEC = {
 "en": dict(handle="@xauexplained", tag="FREE GUIDE  ·  CANDLE", title="3 CANDLES: WHEN TO BUY, SELL OR WAIT",
   sub="A candle only means something in the right place. Check where price is first, then read the wick.",
   steps=[("Shooting star at the top of a rally: think sell",
           "Small body at the bottom, long wick on top. Buyers pushed up and got slammed back down. Sell only after the next candle closes below it, stop above the wick."),
          ("Hammer at the bottom of a drop: think buy",
           "Small body at the top, long wick below. Sellers pushed down and buyers took it all back. Buy only after the next candle closes above it, stop below the wick."),
          ("Doji anywhere: wait",
           "Tiny body, wicks on both sides. Nobody is in control. Let the next candle pick a side before you do anything."),
          ("Location beats shape",
           "A hammer in the middle of nowhere means little. The same candle at yesterday's low or a big support level means a lot."),
          ("The wick tells the story",
           "The longer the wick compared to the body, the harder price was rejected. Short wicks are weak signals.")],
   mistake=("Common mistake", "Entering the moment you see the shape. Always wait for the next candle to confirm, or you will get caught by fake signals."),
   foot="Education only, not financial advice. Charts are illustrations. Always use a stop loss and risk only what you can afford to lose.",
   labels=("SHOOTING STAR", "HAMMER", "DOJI", "SELL", "BUY", "WAIT")),
}


def draw(c, x, y, w, h, lang):
    L = SPEC[lang]["labels"]; cw = w / 3
    shapes = ((DN, .78, .76, .2, .78), (UP, .26, .24, .24, .8), (UP, .5, .51, .2, .8))  # col, o, cl, low, high (frac of h, 0 top)
    for i, (col, o, cl, lo, hi) in enumerate(((DN, .66, .9, .92, .0), (UP, .02, .26, .92, .0), (WHITE, .46, .49, .92, .02))):
        cx = x + cw * (i + .5); top = y + 30; H = h - 120
        c.set_source_rgb(*col); c.set_line_width(6); c.move_to(cx, top + H * hi); c.line_to(cx, top + H * lo); c.stroke()
        b0, b1 = sorted((o, cl)); c.rectangle(cx - 26, top + H * b0, 52, max(8, H * (b1 - b0))); c.fill()
        font(c, F_BODY, 24, True); e = c.text_extents(L[i]); c.set_source_rgb(*GOLD); c.move_to(cx - e[4] / 2, y + h - 52); c.show_text(L[i])
        font(c, F_BODY, 22); e = c.text_extents(L[i + 3]); c.set_source_rgb(*MUTED); c.move_to(cx - e[4] / 2, y + h - 20); c.show_text(L[i + 3])
