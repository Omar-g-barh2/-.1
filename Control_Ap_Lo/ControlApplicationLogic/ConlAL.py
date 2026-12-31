#!/usr/bin/python
# -*- coding: UTF-8 -*-
from Control_Ap_Lo.ControlApplicationLogic import ManagementSystem
from Control_Ap_Lo.ControlApplicationLogic import DeliverySystem
from Control_Ap_Lo.ControlApplicationLogic import PaymentSystem
from Control_Ap_Lo.ControlApplicationLogic import PromoSystem
from Control_Ap_Lo.ControlApplicationLogic import AuthSystem
from Control_Ap_Lo.ControlApplicationLogic import OrderSystem
from Control_Ap_Lo.ControlApplicationLogic import MenuSystem
from Control_Ap_Lo.ControlApplicationLogic import CartSystem

class ConlAL(object):
	def __init__(self):
		self._unnamed_ManagementSystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.ManagementSystem
		# @AssociationKind Aggregation
		self._unnamed_DeliverySystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.DeliverySystem
		# @AssociationKind Aggregation
		self._unnamed_PaymentSystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.PaymentSystem
		# @AssociationKind Aggregation
		self._unnamed_PromoSystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.PromoSystem
		# @AssociationKind Aggregation
		self._unnamed_AuthSystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.AuthSystem
		# @AssociationKind Aggregation
		self._unnamed_OrderSystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.OrderSystem
		# @AssociationKind Aggregation
		self._unnamed_MenuSystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.MenuSystem
		# @AssociationKind Aggregation
		self._unnamed_CartSystem_ = None
		# @AssociationType Control Ap Lo.ControlApplicationLogic.CartSystem
		# @AssociationKind Aggregation

