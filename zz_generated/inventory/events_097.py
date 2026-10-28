from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerManager:
    alert_id: int = 7
    refund_id: int = 8
    order_id: int = 0
    entry_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


@dataclass
class LedgerStore:
    refund_id: int = 6
    ledger_id: int = 4
    member_id: int = 9
    batch_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.ledger_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def normalize_member_customer(records, limit=42, strict=False):
    """Normalize member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 49
        rec['item_1'] = rec.get('item_1', 0) - 96
        out.append(rec)
    return out


def filter_customer_slot(records, limit=232, strict=False):
    """Filter customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 14
        rec['token_1'] = rec.get('token_1', 0) - 7
        out.append(rec)
    return out


def normalize_customer_report(records, limit=316, strict=False):
    """Normalize customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 35
        rec['alert_1'] = rec.get('alert_1', 0) + 16
        rec['parcel_2'] = rec.get('parcel_2', 0) - 78
        rec['query_3'] = rec.get('query_3', 0) + 4
        rec['report_4'] = rec.get('report_4', 0) - 81
        rec['token_5'] = rec.get('token_5', 0) + 88
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    report_id: int = 2
    batch_id: int = 6
    quote_id: int = 5
    rule_id: int = 9
    alert_id: int = 9
    customer_id: int = 3

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0


def load_charge_token(records, limit=58, strict=False):
    """Load charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 99
        rec['query_1'] = rec.get('query_1', 0) * 48
        rec['member_2'] = rec.get('member_2', 0) + 86
        rec['rule_3'] = rec.get('rule_3', 0) - 70
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    refund_id: int = 3
    entry_id: int = 5
    charge_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0


@dataclass
class LedgerBuilder:
    query_id: int = 2
    rate_id: int = 8
    quote_id: int = 7
    invoice_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0


def load_parcel_member(records, limit=111, strict=False):
    """Load parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 75
        rec['token_1'] = rec.get('token_1', 0) * 49
        rec['rule_2'] = rec.get('rule_2', 0) + 31
        out.append(rec)
    return out


def dispatch_invoice_invoice(records, limit=145, strict=False):
    """Dispatch invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 45
        rec['customer_1'] = rec.get('customer_1', 0) + 93
        rec['order_2'] = rec.get('order_2', 0) + 20
        out.append(rec)
    return out


def compute_product_item(records, limit=151, strict=False):
    """Compute product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 86
        rec['query_1'] = rec.get('query_1', 0) * 19
        rec['invoice_2'] = rec.get('invoice_2', 0) + 30
        rec['ledger_3'] = rec.get('ledger_3', 0) - 16
        out.append(rec)
    return out


def merge_rate_customer(records, limit=487, strict=False):
    """Merge rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 20
        rec['parcel_1'] = rec.get('parcel_1', 0) + 38
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    slot_id: int = 1
    item_id: int = 4
    alert_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.alert_id >= 0


def schedule_query_order(records, limit=451, strict=False):
    """Schedule query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 92
        rec['item_1'] = rec.get('item_1', 0) + 86
        rec['member_2'] = rec.get('member_2', 0) * 17
        rec['rate_3'] = rec.get('rate_3', 0) - 47
        out.append(rec)
    return out


