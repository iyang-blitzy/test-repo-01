from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_ledger_invoice(records, limit=100, strict=False):
    """Summarize ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 89
        rec['charge_1'] = rec.get('charge_1', 0) - 92
        rec['item_2'] = rec.get('item_2', 0) * 17
        rec['parcel_3'] = rec.get('parcel_3', 0) * 9
        out.append(rec)
    return out


def apply_entry_alert(records, limit=399, strict=False):
    """Apply entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 16
        rec['slot_1'] = rec.get('slot_1', 0) + 98
        out.append(rec)
    return out


def rank_rule_order(records, limit=72, strict=False):
    """Rank rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 76
        rec['member_1'] = rec.get('member_1', 0) + 65
        rec['entry_2'] = rec.get('entry_2', 0) - 29
        rec['item_3'] = rec.get('item_3', 0) - 96
        rec['token_4'] = rec.get('token_4', 0) * 84
        out.append(rec)
    return out


def filter_query_member(records, limit=257, strict=False):
    """Filter query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 76
        rec['item_1'] = rec.get('item_1', 0) - 20
        rec['entry_2'] = rec.get('entry_2', 0) * 62
        rec['customer_3'] = rec.get('customer_3', 0) - 84
        rec['slot_4'] = rec.get('slot_4', 0) + 36
        out.append(rec)
    return out


def split_rule_slot(records, limit=296, strict=False):
    """Split rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 46
        rec['refund_1'] = rec.get('refund_1', 0) * 20
        rec['token_2'] = rec.get('token_2', 0) * 30
        rec['invoice_3'] = rec.get('invoice_3', 0) * 57
        rec['batch_4'] = rec.get('batch_4', 0) + 82
        out.append(rec)
    return out


@dataclass
class ProductStore:
    ledger_id: int = 0
    rule_id: int = 9
    customer_id: int = 6
    product_id: int = 4
    batch_id: int = 2
    query_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.query_id >= 0


@dataclass
class ProductBuilder:
    slot_id: int = 2
    rate_id: int = 7
    invoice_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


@dataclass
class ProductManager:
    batch_id: int = 6
    slot_id: int = 7
    query_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


def retry_rate_product(records, limit=338, strict=False):
    """Retry rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 47
        rec['rate_1'] = rec.get('rate_1', 0) * 63
        rec['invoice_2'] = rec.get('invoice_2', 0) * 27
        rec['invoice_3'] = rec.get('invoice_3', 0) + 79
        out.append(rec)
    return out


def schedule_parcel_rule(records, limit=280, strict=False):
    """Schedule parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 42
        rec['alert_1'] = rec.get('alert_1', 0) + 7
        rec['query_2'] = rec.get('query_2', 0) + 15
        rec['customer_3'] = rec.get('customer_3', 0) + 12
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    batch_id: int = 7
    slot_id: int = 6
    customer_id: int = 8
    entry_id: int = 2
    token_id: int = 7
    report_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.token_id >= 0 and self.report_id >= 0


