#!/usr/bin/python
# -*- coding: UTF-8 -*-
import json
from pathlib import Path
from typing import Dict, List, Optional

from CRS.Presentation_UI import PresUI


class MenuUI(object):
	def __init__(self, menu_file: str = "menu.json", cart_file: str = "cart.json"):
		self._menuUI = None
		# @AssociationType CRS.Presentation UI.PresUI MenuUI
		self.pres_ui = PresUI() if callable(PresUI) else None
		self.menu_path = Path(menu_file)
		self.cart_path = Path(cart_file)
		self.selected_item_id: Optional[int] = None
		self._ensure_files()

	def _ensure_files(self) -> None:
		if not self.menu_path.exists():
			default_menu = [
				{"id": 1, "name": "Chicken Burger", "category": "Burgers", "price": 6.5, "available": True},
				{"id": 2, "name": "Beef Burger", "category": "Burgers", "price": 7.5, "available": True},
				{"id": 3, "name": "Margherita Pizza", "category": "Pizza", "price": 8.0, "available": True},
				{"id": 4, "name": "Caesar Salad", "category": "Salads", "price": 5.0, "available": False},
			]
			self.menu_path.write_text(json.dumps(default_menu, indent=2, ensure_ascii=False), encoding="utf-8")

		if not self.cart_path.exists():
			self.cart_path.write_text(json.dumps([], indent=2, ensure_ascii=False), encoding="utf-8")

	# UC1: Browse Menu & Search
	def browse_menu(self) -> List[Dict]:
		items = json.loads(self.menu_path.read_text(encoding="utf-8"))
		return [item for item in items if item.get("available", True)]

	def search_menu(self, keyword: str = "", category: str = "") -> Dict:
		kw = keyword.strip().lower()
		cat = category.strip().lower()
		results = []
		for item in self.browse_menu():
			ok_kw = not kw or kw in item["name"].lower()
			ok_cat = not cat or cat == "all" or cat == item["category"].lower()
			if ok_kw and ok_cat:
				results.append(item)

		if not results:
			return {"found": False, "message": "No matching items found", "items": []}
		return {"found": True, "items": results}

	# UC2: Add Items to Cart
	def add_to_cart(self, item_id: int, quantity: int = 1) -> Dict:
		if quantity <= 0:
			return {"ok": False, "message": "Quantity must be greater than zero."}

		items = json.loads(self.menu_path.read_text(encoding="utf-8"))
		target = next((i for i in items if i["id"] == item_id), None)
		if not target:
			return {"ok": False, "message": "Item not found."}
		if not target.get("available", False):
			return {"ok": False, "message": "Item currently unavailable."}

		cart = json.loads(self.cart_path.read_text(encoding="utf-8"))
		existing = next((c for c in cart if c["id"] == item_id), None)
		if existing:
			existing["quantity"] += quantity
		else:
			cart.append({
				"id": target["id"],
				"name": target["name"],
				"price": target["price"],
				"quantity": quantity,
			})

		self.cart_path.write_text(json.dumps(cart, indent=2, ensure_ascii=False), encoding="utf-8")
		subtotal = round(sum(c["price"] * c["quantity"] for c in cart), 2)
		return {"ok": True, "message": "Added to cart.", "cart": cart, "subtotal": subtotal}