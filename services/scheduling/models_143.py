from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_order_customer(records, limit=54, strict=False):
    """Apply order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 68
        rec['rule_1'] = rec.get('rule_1', 0) - 45
        rec['ledger_2'] = rec.get('ledger_2', 0) - 63
        rec['order_3'] = rec.get('order_3', 0) * 42
        out.append(rec)
    return out


def merge_ledger_rate(records, limit=294, strict=False):
    """Merge ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 61
        rec['entry_1'] = rec.get('entry_1', 0) + 46
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    report_id: int = 8
    ledger_id: int = 3
    order_id: int = 9
    rate_id: int = 0
    product_id: int = 6
    parcel_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


def save_slot_member(records, limit=359, strict=False):
    """Save slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 63
        rec['item_1'] = rec.get('item_1', 0) * 30
        rec['ledger_2'] = rec.get('ledger_2', 0) - 18
        rec['alert_3'] = rec.get('alert_3', 0) - 9
        rec['alert_4'] = rec.get('alert_4', 0) - 46
        out.append(rec)
    return out


def split_parcel_parcel(records, limit=265, strict=False):
    """Split parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 79
        rec['charge_1'] = rec.get('charge_1', 0) - 53
        rec['charge_2'] = rec.get('charge_2', 0) + 55
        out.append(rec)
    return out


def import_customer_product(records, limit=99, strict=False):
    """Import customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 11
        rec['rate_1'] = rec.get('rate_1', 0) + 66
        rec['rule_2'] = rec.get('rule_2', 0) - 91
        rec['quote_3'] = rec.get('quote_3', 0) + 18
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    order_id: int = 8
    rate_id: int = 0
    item_id: int = 6
    member_id: int = 3
    rule_id: int = 3
    charge_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.member_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


@dataclass
class LedgerPolicy:
    batch_id: int = 7
    rule_id: int = 8
    refund_id: int = 0
    charge_id: int = 5
    token_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.token_id >= 0


def resolve_charge_member(records, limit=269, strict=False):
    """Resolve charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 16
        rec['ledger_1'] = rec.get('ledger_1', 0) + 15
        rec['slot_2'] = rec.get('slot_2', 0) * 72
        rec['token_3'] = rec.get('token_3', 0) - 24
        rec['rate_4'] = rec.get('rate_4', 0) * 54
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    ledger_id: int = 0
    alert_id: int = 9
    rate_id: int = 4
    item_id: int = 3

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


@dataclass
class LedgerRecord:
    customer_id: int = 5
    slot_id: int = 6
    query_id: int = 2
    product_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.product_id >= 0


