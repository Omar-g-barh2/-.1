import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from CRS.Presentation_UI.MenuUI import MenuUI

ui = MenuUI(
    menu_file=str(ROOT / "menu.json"),
    cart_file=str(ROOT / "cart.json"),
)

print("=== UC1: Browse Menu ===")
for item in ui.browse_menu():
    print(f"- [{item['id']}] {item['name']} | {item['category']} | ${item['price']}")

print("\n=== UC1: Search (Burger) ===")
print(ui.search_menu(keyword="Burger"))

print("\n=== UC1: Search Alternative (Not Found) ===")
print(ui.search_menu(keyword="Sushi"))

print("\n=== UC2: Add to Cart ===")
print(ui.add_to_cart(item_id=1, quantity=2))
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from CRS.Presentation_UI.MenuUI import MenuUI


cart_path = ROOT / "cart.json"
cart_path.write_text("[]", encoding="utf-8")

ui = MenuUI(
    menu_file=str(ROOT / "menu.json"),
    cart_file=str(cart_path),
)

print("=== TC-01: Browse Menu ===")
menu_items = ui.browse_menu()
print(menu_items)

print("\n=== TC-02: Search Existing (Burger) ===")
print(ui.search_menu(keyword="Burger"))

print("\n=== TC-03: Search Missing (Sushi) ===")
print(ui.search_menu(keyword="Sushi"))

print("\n=== TC-04: Add Available Item ===")
print(ui.add_to_cart(item_id=1, quantity=2))

print("\n=== TC-05: Add Unavailable Item (id=4) ===")
print(ui.add_to_cart(item_id=4, quantity=1))

print("\n=== TC-06: Invalid Quantity (0) ===")
print(ui.add_to_cart(item_id=1, quantity=0))

print("\n=== Persisted cart.json ===")
print(cart_path.read_text(encoding="utf-8"))
