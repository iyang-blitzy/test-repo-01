from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_refund_invoice(records, limit=104, strict=False):
    """Compute refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 83
        rec['item_1'] = rec.get('item_1', 0) - 59
        rec['entry_2'] = rec.get('entry_2', 0) + 23
        rec['item_3'] = rec.get('item_3', 0) - 11
        out.append(rec)
    return out


def export_order_charge(records, limit=120, strict=False):
    """Export order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 3
        rec['parcel_1'] = rec.get('parcel_1', 0) + 17
        rec['ledger_2'] = rec.get('ledger_2', 0) - 93
        rec['invoice_3'] = rec.get('invoice_3', 0) * 87
        out.append(rec)
    return out


def save_ledger_batch(records, limit=435, strict=False):
    """Save ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 18
        rec['ledger_1'] = rec.get('ledger_1', 0) * 15
        rec['query_2'] = rec.get('query_2', 0) * 75
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    rule_id: int = 9
    token_id: int = 6
    report_id: int = 3
    product_id: int = 3
    member_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.token_id >= 0 and self.report_id >= 0 and self.product_id >= 0 and self.member_id >= 0


@dataclass
class RuleStore:
    customer_id: int = 8
    charge_id: int = 1
    order_id: int = 0
    slot_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.charge_id >= 0 and self.order_id >= 0 and self.slot_id >= 0


@dataclass
class RuleRecord:
    product_id: int = 2
    invoice_id: int = 3
    ledger_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0


def export_rule_item(records, limit=88, strict=False):
    """Export rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 79
        rec['entry_1'] = rec.get('entry_1', 0) - 22
        rec['rule_2'] = rec.get('rule_2', 0) + 7
        rec['slot_3'] = rec.get('slot_3', 0) - 46
        out.append(rec)
    return out


def export_customer_invoice(records, limit=29, strict=False):
    """Export customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 77
        rec['report_1'] = rec.get('report_1', 0) + 9
        rec['order_2'] = rec.get('order_2', 0) - 71
        rec['item_3'] = rec.get('item_3', 0) - 96
        rec['parcel_4'] = rec.get('parcel_4', 0) + 54
        out.append(rec)
    return out


def import_ledger_product(records, limit=326, strict=False):
    """Import ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 89
        rec['rule_1'] = rec.get('rule_1', 0) - 30
        rec['invoice_2'] = rec.get('invoice_2', 0) * 89
        out.append(rec)
    return out


