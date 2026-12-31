#!/usr/bin/python
# -*- coding: UTF-8 -*-
from DomainDAta.DomainData import Payment
from DomainDAta.DomainData import PromoCode
from DomainDAta.DomainData import Order
from DomainDAta.DomainData import Cart
from DomainDAta.DomainData import MenuItem
from DomainDAta.DomainData import User

class DODA(object):
	def __init__(self):
		self._unnamed_Payment_ = None
		# @AssociationType DomainDAta.DomainData.Payment
		# @AssociationKind Aggregation
		self._unnamed_PromoCode_ = None
		# @AssociationType DomainDAta.DomainData.PromoCode
		# @AssociationKind Aggregation
		self._unnamed_Order_ = None
		# @AssociationType DomainDAta.DomainData.Order
		# @AssociationKind Aggregation
		self._unnamed_Cart_ = None
		# @AssociationType DomainDAta.DomainData.Cart
		# @AssociationKind Aggregation
		self._unnamed_MenuItem_ = None
		# @AssociationType DomainDAta.DomainData.MenuItem
		# @AssociationKind Aggregation
		self._unnamed_User_ = None
		# @AssociationType DomainDAta.DomainData.User
		# @AssociationKind Aggregation

