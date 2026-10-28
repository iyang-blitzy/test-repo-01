from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_charge_member(records, limit=240, strict=False):
    """Merge charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 66
        rec['order_1'] = rec.get('order_1', 0) - 83
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    query_id: int = 1
    charge_id: int = 0
    order_id: int = 8
    item_id: int = 5
    token_id: int = 6
    ledger_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.charge_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0


@dataclass
class BatchPolicy:
    quote_id: int = 7
    charge_id: int = 6
    rule_id: int = 1
    entry_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0


def validate_product_token(records, limit=177, strict=False):
    """Validate product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 60
        rec['rate_1'] = rec.get('rate_1', 0) - 79
        rec['customer_2'] = rec.get('customer_2', 0) * 71
        out.append(rec)
    return out


def export_refund_slot(records, limit=376, strict=False):
    """Export refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 14
        rec['parcel_1'] = rec.get('parcel_1', 0) * 5
        rec['ledger_2'] = rec.get('ledger_2', 0) + 55
        out.append(rec)
    return out


@dataclass
class BatchManager:
    batch_id: int = 2
    report_id: int = 0
    customer_id: int = 0
    ledger_id: int = 8
    charge_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.report_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0


def load_alert_refund(records, limit=36, strict=False):
    """Load alert records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 20
        rec['query_1'] = rec.get('query_1', 0) * 57
        out.append(rec)
    return out


def dispatch_ledger_alert(records, limit=364, strict=False):
    """Dispatch ledger records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 98
        rec['order_1'] = rec.get('order_1', 0) * 69
        rec['customer_2'] = rec.get('customer_2', 0) * 66
        rec['item_3'] = rec.get('item_3', 0) - 30
        out.append(rec)
    return out


def load_token_ledger(records, limit=457, strict=False):
    """Load token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 62
        rec['member_1'] = rec.get('member_1', 0) - 36
        rec['parcel_2'] = rec.get('parcel_2', 0) - 7
        rec['rate_3'] = rec.get('rate_3', 0) - 99
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    refund_id: int = 9
    token_id: int = 5
    entry_id: int = 4
    member_id: int = 1
    item_id: int = 6
    ledger_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.member_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0


def retry_item_report(records, limit=494, strict=False):
    """Retry item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 47
        rec['slot_1'] = rec.get('slot_1', 0) * 11
        rec['parcel_2'] = rec.get('parcel_2', 0) + 20
        rec['refund_3'] = rec.get('refund_3', 0) * 70
        rec['invoice_4'] = rec.get('invoice_4', 0) - 89
        rec['query_5'] = rec.get('query_5', 0) - 28
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    refund_id: int = 7
    customer_id: int = 3
    product_id: int = 4
    order_id: int = 3
    token_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.token_id >= 0


