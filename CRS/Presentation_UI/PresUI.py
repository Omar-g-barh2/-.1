#!/usr/bin/python
# -*- coding: UTF-8 -*-
try:
    from Control_Ap_Lo.ControlApplicationLogic.ConlAL import ConlAL as ConAL
except ImportError:
    ConAL = None
from CRS.Presentation_UI import CheckoutUI
from CRS.Presentation_UI import AuthUI
from CRS.Presentation_UI import PaymentUI
from CRS.Presentation_UI import StaffUI
from CRS.Presentation_UI import DriverUI
from CRS.Presentation_UI import MenuUI
from CRS.Presentation_UI import OrderUI

class PresUI(object):
	def __init__(self):
		self._unnamed_ConAL_ = None
		# @AssociationType CRS.ControlApplicationLogic.ConAL
		# @AssociationKind Aggregation
		self._checkoutUI = None
		# @AssociationType CRS.Presentation UI.CheckoutUI
		# @AssociationKind Aggregation
		self._authUI = None
		# @AssociationType CRS.Presentation UI.AuthUI
		# @AssociationKind Aggregation
		self._paymentUI = None
		# @AssociationType CRS.Presentation UI.PaymentUI
		# @AssociationKind Aggregation
		self._staffUI = None
		# @AssociationType CRS.Presentation UI.StaffUI
		# @AssociationKind Aggregation
		self._driverUI = None
		# @AssociationType CRS.Presentation UI.DriverUI
		# @AssociationKind Aggregation
		self._menuUI = None
		# @AssociationType CRS.Presentation UI.MenuUI
		# @AssociationKind Composition
		self._orderUI = None
		# @AssociationType CRS.Presentation UI.OrderUI
		# @AssociationKind Composition

