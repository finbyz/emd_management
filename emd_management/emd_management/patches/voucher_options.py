import frappe
from frappe.custom.doctype.property_setter.property_setter import make_property_setter


def execute():
	add_emd_entry_voucher_type()


def add_emd_entry_voucher_type():
	"""Add "EMD Entry" to the standard Journal Entry voucher types of the installed ERPNext version."""
	standard = frappe.db.get_value(
		"DocField", {"parent": "Journal Entry", "fieldname": "voucher_type"}, "options"
	) or ""
	options = [o for o in standard.split("\n") if o]
	if "EMD Entry" not in options:
		options.append("EMD Entry")

	make_property_setter(
		"Journal Entry",
		"voucher_type",
		"options",
		"\n".join(options),
		"Text",
		validate_fields_for_doctype=False,
	)
