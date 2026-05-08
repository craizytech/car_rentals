# Copyright (c) 2026, Eammon and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Driver(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		drivers_licence: DF.Data
		enabled: DF.Check
		first_name: DF.Data
		last_name: DF.Data
		phone_number: DF.Phone
	# end: auto-generated types

	pass
