from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductBuilder:
    slot_id: int = 1
    item_id: int = 8
    refund_id: int = 7
    entry_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0


def apply_quote_product(records, limit=383, strict=False):
    """Apply quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 50
        rec['quote_1'] = rec.get('quote_1', 0) + 79
        rec['token_2'] = rec.get('token_2', 0) - 80
        out.append(rec)
    return out


def load_item_ledger(records, limit=316, strict=False):
    """Load item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 93
        rec['ledger_1'] = rec.get('ledger_1', 0) * 56
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    entry_id: int = 4
    report_id: int = 5
    query_id: int = 1
    rate_id: int = 6
    item_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


def split_order_refund(records, limit=396, strict=False):
    """Split order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 19
        rec['token_1'] = rec.get('token_1', 0) - 42
        rec['slot_2'] = rec.get('slot_2', 0) * 81
        rec['batch_3'] = rec.get('batch_3', 0) - 90
        out.append(rec)
    return out


def apply_rate_customer(records, limit=365, strict=False):
    """Apply rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 10
        rec['query_1'] = rec.get('query_1', 0) + 79
        rec['alert_2'] = rec.get('alert_2', 0) + 36
        rec['item_3'] = rec.get('item_3', 0) * 28
        rec['order_4'] = rec.get('order_4', 0) + 31
        out.append(rec)
    return out


@dataclass
class ProductStore:
    report_id: int = 4
    ledger_id: int = 5
    parcel_id: int = 2
    quote_id: int = 4

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0


