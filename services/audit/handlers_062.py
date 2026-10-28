from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryBuilder:
    rule_id: int = 4
    order_id: int = 4
    charge_id: int = 7
    alert_id: int = 9
    customer_id: int = 7
    ledger_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.order_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0


def import_query_slot(records, limit=479, strict=False):
    """Import query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 83
        rec['rule_1'] = rec.get('rule_1', 0) + 90
        rec['order_2'] = rec.get('order_2', 0) + 35
        out.append(rec)
    return out


@dataclass
class EntryStore:
    charge_id: int = 0
    member_id: int = 2
    invoice_id: int = 9
    refund_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0


def summarize_product_charge(records, limit=58, strict=False):
    """Summarize product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 89
        rec['order_1'] = rec.get('order_1', 0) + 96
        rec['product_2'] = rec.get('product_2', 0) * 67
        out.append(rec)
    return out


def save_invoice_member(records, limit=412, strict=False):
    """Save invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 88
        rec['customer_1'] = rec.get('customer_1', 0) + 40
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    batch_id: int = 3
    refund_id: int = 0
    parcel_id: int = 7
    ledger_id: int = 6
    quote_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0


def filter_ledger_entry(records, limit=315, strict=False):
    """Filter ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 64
        rec['item_1'] = rec.get('item_1', 0) * 12
        rec['alert_2'] = rec.get('alert_2', 0) - 89
        rec['slot_3'] = rec.get('slot_3', 0) * 63
        rec['rule_4'] = rec.get('rule_4', 0) * 79
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    rule_id: int = 1
    token_id: int = 7
    refund_id: int = 2
    order_id: int = 1

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.token_id >= 0 and self.refund_id >= 0 and self.order_id >= 0


