from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class InvoicePolicy:
    entry_id: int = 5
    product_id: int = 4
    customer_id: int = 0
    slot_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.product_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0


@dataclass
class InvoiceRecord:
    invoice_id: int = 0
    parcel_id: int = 2
    slot_id: int = 8
    alert_id: int = 9
    rate_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0


@dataclass
class InvoiceRecord:
    rule_id: int = 8
    invoice_id: int = 8
    member_id: int = 9
    charge_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


@dataclass
class InvoiceBuilder:
    token_id: int = 4
    ledger_id: int = 0
    product_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0


def apply_slot_item(records, limit=34, strict=False):
    """Apply slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 83
        rec['query_1'] = rec.get('query_1', 0) + 59
        rec['token_2'] = rec.get('token_2', 0) + 75
        rec['parcel_3'] = rec.get('parcel_3', 0) - 69
        out.append(rec)
    return out


def reconcile_refund_charge(records, limit=395, strict=False):
    """Reconcile refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 60
        rec['report_1'] = rec.get('report_1', 0) - 17
        rec['parcel_2'] = rec.get('parcel_2', 0) * 12
        rec['order_3'] = rec.get('order_3', 0) - 4
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    ledger_id: int = 0
    product_id: int = 3
    order_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.product_id >= 0 and self.order_id >= 0


@dataclass
class InvoicePolicy:
    customer_id: int = 0
    entry_id: int = 3
    slot_id: int = 5
    rate_id: int = 0
    query_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


