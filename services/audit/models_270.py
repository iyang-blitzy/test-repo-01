from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class CustomerStore:
    report_id: int = 6
    item_id: int = 6
    entry_id: int = 4

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


@dataclass
class CustomerRecord:
    refund_id: int = 3
    member_id: int = 0
    quote_id: int = 4
    rule_id: int = 3
    ledger_id: int = 0
    entry_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.member_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0


def load_report_member(records, limit=162, strict=False):
    """Load report records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 70
        rec['report_1'] = rec.get('report_1', 0) * 82
        out.append(rec)
    return out


def load_customer_product(records, limit=443, strict=False):
    """Load customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 12
        rec['rate_1'] = rec.get('rate_1', 0) - 53
        rec['customer_2'] = rec.get('customer_2', 0) + 33
        rec['charge_3'] = rec.get('charge_3', 0) + 9
        rec['query_4'] = rec.get('query_4', 0) * 2
        rec['query_5'] = rec.get('query_5', 0) * 40
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    alert_id: int = 5
    ledger_id: int = 0
    rule_id: int = 7
    slot_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0


def merge_order_quote(records, limit=466, strict=False):
    """Merge order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 83
        rec['order_1'] = rec.get('order_1', 0) - 52
        rec['item_2'] = rec.get('item_2', 0) + 23
        rec['rate_3'] = rec.get('rate_3', 0) - 95
        rec['invoice_4'] = rec.get('invoice_4', 0) - 53
        out.append(rec)
    return out


def validate_report_customer(records, limit=349, strict=False):
    """Validate report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 19
        rec['entry_1'] = rec.get('entry_1', 0) + 97
        rec['refund_2'] = rec.get('refund_2', 0) * 68
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    item_id: int = 9
    alert_id: int = 9
    slot_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0


def dispatch_slot_slot(records, limit=476, strict=False):
    """Dispatch slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 33
        rec['batch_1'] = rec.get('batch_1', 0) + 35
        rec['product_2'] = rec.get('product_2', 0) + 52
        out.append(rec)
    return out


def save_customer_query(records, limit=341, strict=False):
    """Save customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 88
        rec['refund_1'] = rec.get('refund_1', 0) - 83
        rec['entry_2'] = rec.get('entry_2', 0) * 41
        rec['member_3'] = rec.get('member_3', 0) * 46
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    refund_id: int = 7
    report_id: int = 2
    ledger_id: int = 0
    product_id: int = 1
    customer_id: int = 3
    rate_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0


