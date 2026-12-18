"""Guide for the DXY vs gold reel. Keyword: DXY."""
import math
from guide import GOLD, WHITE, MUTED, UP, DN, font, F_BODY

FOOT = {"en": "Education only, not financial advice. Charts are illustrations. Always use a stop loss and risk only what you can afford to lose.",
        "hi": "Sirf education ke liye, financial advice nahi. Chart sirf example hain. Hamesha stop loss lagao aur utna hi risk lo jitna kho sakte ho."}

SPEC = {
 "en": dict(handle="@xauexplained", tag="FREE GUIDE  ·  DXY", title="CHECK THE DXY BEFORE EVERY GOLD TRADE",
   sub="The DXY (US dollar index) measures the dollar against 6 big currencies: EUR, JPY, GBP, CAD, SEK and CHF. Gold is priced in dollars, so the two usually move in opposite directions.",
   steps=[("Open the DXY next to gold, same timeframe",
           "Put DXY and XAUUSD side by side on the timeframe you trade. You are reading one chart through the other."),
          ("Dollar up usually means gold down, and the other way round",
           "A stronger dollar makes gold more expensive for the rest of the world, so demand drops. A weaker dollar does the opposite."),
          ("Buy check: did the DXY just make a new lower low?",
           "Before a gold buy, look for the DXY breaking below its last low. If it did, the dollar is weakening and your buy has a strong confirmation."),
          ("Sell check: did the DXY just make a new higher high?",
           "Before a gold sell, look for the DXY breaking above its last high. That confirms dollar strength behind your sell."),
          ("Watch for gold absorbing pressure",
           "If the DXY jumps hard but gold barely falls, buyers are holding gold up. When the dollar pulls back even a little, gold can move up fast.")],
   mistake=("Common mistake", "Taking a gold buy while the DXY is breaking out to new highs. You are fighting the dollar. Wait for the DXY to agree, or skip the trade."),
   foot=FOOT["en"], labels=("DXY", "GOLD", "opposite directions")),
 "hi": dict(handle="@xauexplainedhindi", tag="FREE GUIDE  ·  DXY", title="HAR GOLD TRADE SE PEHLE DXY CHECK KARO",
   sub="DXY yaani US dollar index: dollar 6 badi currencies ke muqable kitna strong hai (EUR, JPY, GBP, CAD, SEK, CHF). Gold dollar mein bikta hai, isliye dono aksar ulta chalte hain.",
   steps=[("DXY aur gold ko ek saath kholo, same timeframe",
           "Jis timeframe pe trade karte ho, wahi DXY aur XAUUSD dono pe lagao. Ek chart ko doosre ke saath padho."),
          ("Dollar upar toh gold aksar neeche, aur ulta bhi",
           "Dollar strong hua toh baaki duniya ke liye gold mehenga ho jaata hai, demand girti hai. Dollar kamzor hua toh ulta."),
          ("Buy check: kya DXY ne naya lower low banaya?",
           "Gold buy se pehle dekho, kya DXY ne apna pichhla low toda. Agar haan, dollar kamzor ho raha hai aur buy ko strong confirmation mila."),
          ("Sell check: kya DXY ne naya higher high banaya?",
           "Gold sell se pehle dekho, kya DXY ne pichhla high toda. Toh dollar ki taakat tumhare sell ke saath hai."),
          ("Dekho gold dabaav jhel raha hai ya nahi",
           "DXY zor se upar jaaye par gold bas thoda gire, matlab buyers gold ko pakad ke baithe hain. Dollar thoda bhi peeche aaye toh gold tez upar ja sakta hai.")],
   mistake=("Sabse common galti", "DXY naye high bana raha ho aur tum gold buy le lo. Tum dollar se lad rahe ho. DXY ke saath aane ka wait karo, warna trade chhod do."),
   foot=FOOT["hi"], labels=("DXY", "GOLD", "ulta chalte hain")),
}


def draw(c, x, y, w, h, lang):
    lab = SPEC[lang]["labels"]
    n = 60; pad = 60; x0, x1 = x + pad, x + w - pad; ym = y + h / 2 + 10
    def path(sign, col):
        c.set_source_rgb(*col); c.set_line_width(7); c.set_line_cap(1); c.set_line_join(1)
        for i in range(n + 1):
            t = i / n; px = x0 + (x1 - x0) * t
            py = ym + sign * (-55 * math.sin(t * 2.6 * math.pi) - 30 * (t - .5)) + (8 * math.sin(t * 19))
            (c.move_to if i == 0 else c.line_to)(px, py)
        c.stroke()
    path(1, UP); path(-1, GOLD)
    font(c, F_BODY, 30, True)
    c.set_source_rgb(*UP); c.move_to(x0, y + 54); c.show_text(lab[0])
    c.set_source_rgb(*GOLD); c.move_to(x0 + 110, y + 54); c.show_text(lab[1])
    font(c, F_BODY, 24); c.set_source_rgb(*MUTED); e = c.text_extents(lab[2]); c.move_to(x0 + (x1 - x0) * .42 - e[4] / 2, y + h - 20); c.show_text(lab[2])
