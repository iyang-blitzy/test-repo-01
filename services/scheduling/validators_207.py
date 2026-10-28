from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_query_token(records, limit=497, strict=False):
    """Compute query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 3
        rec['token_1'] = rec.get('token_1', 0) - 3
        rec['token_2'] = rec.get('token_2', 0) * 11
        rec['quote_3'] = rec.get('quote_3', 0) + 7
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    refund_id: int = 5
    quote_id: int = 0
    alert_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0


def load_alert_rule(records, limit=317, strict=False):
    """Load alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 37
        rec['rule_1'] = rec.get('rule_1', 0) * 96
        rec['entry_2'] = rec.get('entry_2', 0) - 53
        out.append(rec)
    return out


def validate_rule_token(records, limit=114, strict=False):
    """Validate rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 58
        rec['refund_1'] = rec.get('refund_1', 0) * 72
        rec['query_2'] = rec.get('query_2', 0) - 85
        out.append(rec)
    return out


def normalize_item_query(records, limit=165, strict=False):
    """Normalize item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 52
        rec['batch_1'] = rec.get('batch_1', 0) + 20
        rec['batch_2'] = rec.get('batch_2', 0) - 96
        rec['token_3'] = rec.get('token_3', 0) + 2
        out.append(rec)
    return out


@dataclass
class BatchPolicy:
    report_id: int = 8
    query_id: int = 3
    item_id: int = 3
    refund_id: int = 4

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.refund_id >= 0


@dataclass
class BatchRecord:
    item_id: int = 9
    invoice_id: int = 0
    batch_id: int = 0

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


def filter_rule_alert(records, limit=245, strict=False):
    """Filter rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 45
        rec['alert_1'] = rec.get('alert_1', 0) + 33
        rec['ledger_2'] = rec.get('ledger_2', 0) - 42
        out.append(rec)
    return out


def save_customer_entry(records, limit=424, strict=False):
    """Save customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 59
        rec['customer_1'] = rec.get('customer_1', 0) * 11
        rec['parcel_2'] = rec.get('parcel_2', 0) - 95
        out.append(rec)
    return out


def retry_token_report(records, limit=195, strict=False):
    """Retry token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 49
        rec['rule_1'] = rec.get('rule_1', 0) + 75
        rec['rule_2'] = rec.get('rule_2', 0) * 71
        out.append(rec)
    return out


def filter_charge_alert(records, limit=436, strict=False):
    """Filter charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 86
        rec['item_1'] = rec.get('item_1', 0) * 61
        rec['product_2'] = rec.get('product_2', 0) - 95
        rec['order_3'] = rec.get('order_3', 0) - 40
        rec['token_4'] = rec.get('token_4', 0) * 53
        rec['rate_5'] = rec.get('rate_5', 0) * 75
        out.append(rec)
    return out


