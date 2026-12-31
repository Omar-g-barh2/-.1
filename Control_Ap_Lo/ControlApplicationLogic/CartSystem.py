#!/usr/bin/python
# -*- coding: UTF-8 -*-
import json
from pathlib import Path
from typing import Dict, List, Optional

from Control_Ap_Lo.ControlApplicationLogic import ConlAL


class CartSystem(object):
	def __init__(self, menu_file: str = "menu.json", cart_file: str = "cart.json"):
		self._unnamed_ConlAL_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.ConlAL
		self.control_logic = ConlAL() if callable(ConlAL) else None
		self.menu_path = Path(menu_file)
		self.cart_path = Path(cart_file)
		self._ensure_cart_file()

	def _ensure_cart_file(self) -> None:
		if not self.cart_path.exists():
			self.cart_path.write_text(json.dumps([], indent=2, ensure_ascii=False), encoding="utf-8")

	def load_cart(self) -> List[Dict]:
		if not self.cart_path.exists():
			return []
		return json.loads(self.cart_path.read_text(encoding="utf-8"))

	def save_cart(self, cart: List[Dict]) -> None:
		self.cart_path.write_text(json.dumps(cart, indent=2, ensure_ascii=False), encoding="utf-8")

	def _load_menu(self) -> List[Dict]:
		if not self.menu_path.exists():
			return []
		return json.loads(self.menu_path.read_text(encoding="utf-8"))

	def add_item(self, item_id: int, quantity: int = 1) -> Dict:
		if quantity <= 0:
			return {"ok": False, "message": "Quantity must be greater than zero."}

		menu = self._load_menu()
		item: Optional[Dict] = next((i for i in menu if i.get("id") == item_id), None)
		if not item:
			return {"ok": False, "message": "Item not found."}
		if not item.get("available", False):
			return {"ok": False, "message": "Item currently unavailable."}

		cart = self.load_cart()
		existing = next((c for c in cart if c.get("id") == item_id), None)
		if existing:
			existing["quantity"] += quantity
		else:
			cart.append({
				"id": item["id"],
				"name": item["name"],
				"price": item["price"],
				"quantity": quantity,
			})

		self.save_cart(cart)
		return {
			"ok": True,
			"message": "Added to cart.",
			"cart": cart,
			"subtotal": self.get_subtotal(),
		}

	def get_subtotal(self) -> float:
		cart = self.load_cart()
		return round(sum(c.get("price", 0) * c.get("quantity", 0) for c in cart), 2)

	def clear_cart(self) -> None:
		self.save_cart([])

