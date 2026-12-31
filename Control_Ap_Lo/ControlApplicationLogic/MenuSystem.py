#!/usr/bin/python
# -*- coding: UTF-8 -*-
import json
from pathlib import Path
from typing import Dict, List, Optional
from Control_Ap_Lo.ControlApplicationLogic import ConlAL


class MenuSystem(object):
	def __init__(self, menu_file: str = "menu.json"):
		self._unnamed_ConlAL_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.ConlAL
		self.control_logic = ConlAL() if callable(ConlAL) else None
		self.menu_path = Path(menu_file)
		self._ensure_menu_file()

	def _ensure_menu_file(self) -> None:
		if not self.menu_path.exists():
			default_menu = [
				{"id": 1, "name": "Chicken Burger", "category": "Burgers", "price": 6.5, "available": True},
				{"id": 2, "name": "Beef Burger", "category": "Burgers", "price": 7.5, "available": True},
				{"id": 3, "name": "Margherita Pizza", "category": "Pizza", "price": 8.0, "available": True},
				{"id": 4, "name": "Caesar Salad", "category": "Salads", "price": 5.0, "available": False},
			]
			self.menu_path.write_text(
				json.dumps(default_menu, indent=2, ensure_ascii=False),
				encoding="utf-8",
			)

	def load_all_items(self) -> List[Dict]:
		return json.loads(self.menu_path.read_text(encoding="utf-8"))

	def get_menu(self) -> List[Dict]:
		return [item for item in self.load_all_items() if item.get("available", True)]

	def get_item_by_id(self, item_id: int) -> Optional[Dict]:
		return next((item for item in self.load_all_items() if item.get("id") == item_id), None)

	def search_items(self, keyword: str = "", category: str = "") -> Dict:
		kw = keyword.strip().lower()
		cat = category.strip().lower()
		results = []
		for item in self.get_menu():
			ok_kw = not kw or kw in item.get("name", "").lower()
			ok_cat = not cat or cat == "all" or cat == item.get("category", "").lower()
			if ok_kw and ok_cat:
				results.append(item)

		if not results:
			return {"found": False, "message": "No matching items found", "items": []}
		return {"found": True, "items": results}

