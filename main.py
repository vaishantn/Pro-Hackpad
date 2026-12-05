
import board
import busio


from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners.keypad import KeysScanner
from kmk.keys import KC
from kmk.modules.macros import Press, Release, Tap, Macros
from kmk.extensions.display import Display, TextEntry
from kmk.extensions.display.ssd1306 import SSD1306


keyboard = KMKKeyboard()


macros = Macros()
keyboard.modules.append(macros)

i2c_bus = busio.I2C(board.GP7, board.GP6)

driver = SSD1306(i2c=i2c_bus, device_address=0x3C)

display = Display(display=driver, width=128, height=32, entries=[TextEntry(text="Pro Hackpad", x=0, y=0), TextEntry(text="Layer: Base", x=0, y=16, layer=0)] )
keyboard.extensions.append(display)


PINS = [board.D7, board.D8, board.D9, board.D10]


keyboard.matrix = KeysScanner(
    pins=PINS,
    value_when_pressed=False,
)


keyboard.keymap = [
    [KC.A, KC.DELETE, KC.MACRO("Hello world!"), KC.Macro(Press(KC.LCMD), Tap(KC.S), Release(KC.LCMD)),]
]


if __name__ == '__main__':
    keyboard.go()
