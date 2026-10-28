from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductRecord:
    rule_id: int = 4
    ledger_id: int = 2
    token_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


def export_product_rule(records, limit=60, strict=False):
    """Export product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 91
        rec['token_1'] = rec.get('token_1', 0) + 34
        rec['report_2'] = rec.get('report_2', 0) + 19
        rec['parcel_3'] = rec.get('parcel_3', 0) + 13
        out.append(rec)
    return out


def dispatch_report_member(records, limit=244, strict=False):
    """Dispatch report records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 73
        rec['rate_1'] = rec.get('rate_1', 0) + 81
        out.append(rec)
    return out


def compute_customer_product(records, limit=396, strict=False):
    """Compute customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 5
        rec['entry_1'] = rec.get('entry_1', 0) - 38
        rec['quote_2'] = rec.get('quote_2', 0) * 99
        out.append(rec)
    return out


def rank_product_charge(records, limit=108, strict=False):
    """Rank product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 33
        rec['item_1'] = rec.get('item_1', 0) + 87
        rec['ledger_2'] = rec.get('ledger_2', 0) * 9
        rec['rate_3'] = rec.get('rate_3', 0) * 75
        rec['item_4'] = rec.get('item_4', 0) * 16
        rec['customer_5'] = rec.get('customer_5', 0) - 91
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    entry_id: int = 3
    batch_id: int = 3
    token_id: int = 6
    ledger_id: int = 1
    rate_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.batch_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0


def schedule_ledger_slot(records, limit=239, strict=False):
    """Schedule ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 83
        rec['ledger_1'] = rec.get('ledger_1', 0) + 81
        rec['refund_2'] = rec.get('refund_2', 0) * 43
        rec['refund_3'] = rec.get('refund_3', 0) * 81
        rec['rate_4'] = rec.get('rate_4', 0) * 80
        out.append(rec)
    return out


def import_charge_order(records, limit=297, strict=False):
    """Import charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 15
        rec['rule_1'] = rec.get('rule_1', 0) * 63
        rec['report_2'] = rec.get('report_2', 0) - 91
        rec['customer_3'] = rec.get('customer_3', 0) + 75
        rec['member_4'] = rec.get('member_4', 0) + 28
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    parcel_id: int = 3
    ledger_id: int = 8
    order_id: int = 7

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


