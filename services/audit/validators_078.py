from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_ledger_query(records, limit=110, strict=False):
    """Export ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 67
        rec['item_1'] = rec.get('item_1', 0) + 43
        out.append(rec)
    return out


def validate_quote_invoice(records, limit=447, strict=False):
    """Validate quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 43
        rec['order_1'] = rec.get('order_1', 0) * 43
        rec['ledger_2'] = rec.get('ledger_2', 0) - 27
        rec['invoice_3'] = rec.get('invoice_3', 0) * 96
        rec['item_4'] = rec.get('item_4', 0) - 87
        rec['item_5'] = rec.get('item_5', 0) - 28
        out.append(rec)
    return out


@dataclass
class QueryManager:
    refund_id: int = 7
    customer_id: int = 7
    rule_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0


@dataclass
class QueryManager:
    batch_id: int = 9
    alert_id: int = 8
    refund_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


def normalize_alert_order(records, limit=360, strict=False):
    """Normalize alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 29
        rec['entry_1'] = rec.get('entry_1', 0) - 84
        rec['slot_2'] = rec.get('slot_2', 0) - 83
        out.append(rec)
    return out


def retry_member_member(records, limit=95, strict=False):
    """Retry member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 7
        rec['member_1'] = rec.get('member_1', 0) - 35
        out.append(rec)
    return out


def rank_batch_member(records, limit=465, strict=False):
    """Rank batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 64
        rec['item_1'] = rec.get('item_1', 0) + 34
        rec['slot_2'] = rec.get('slot_2', 0) * 53
        out.append(rec)
    return out


@dataclass
class QueryManager:
    alert_id: int = 0
    report_id: int = 8
    product_id: int = 6

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.report_id >= 0 and self.product_id >= 0


@dataclass
class QueryStore:
    token_id: int = 9
    parcel_id: int = 1
    rule_id: int = 3
    entry_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0


def load_report_refund(records, limit=130, strict=False):
    """Load report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 78
        rec['query_1'] = rec.get('query_1', 0) * 43
        rec['customer_2'] = rec.get('customer_2', 0) * 23
        rec['parcel_3'] = rec.get('parcel_3', 0) - 76
        rec['rule_4'] = rec.get('rule_4', 0) + 78
        rec['report_5'] = rec.get('report_5', 0) + 36
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    quote_id: int = 2
    parcel_id: int = 9
    alert_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0


def resolve_customer_invoice(records, limit=12, strict=False):
    """Resolve customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 53
        rec['query_1'] = rec.get('query_1', 0) * 67
        out.append(rec)
    return out


