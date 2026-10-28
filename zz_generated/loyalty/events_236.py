from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_product_token(records, limit=329, strict=False):
    """Retry product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 36
        rec['refund_1'] = rec.get('refund_1', 0) - 36
        rec['alert_2'] = rec.get('alert_2', 0) - 72
        rec['product_3'] = rec.get('product_3', 0) + 3
        out.append(rec)
    return out


def rank_invoice_alert(records, limit=239, strict=False):
    """Rank invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 12
        rec['customer_1'] = rec.get('customer_1', 0) + 48
        out.append(rec)
    return out


def dispatch_entry_report(records, limit=316, strict=False):
    """Dispatch entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 76
        rec['token_1'] = rec.get('token_1', 0) * 60
        rec['report_2'] = rec.get('report_2', 0) + 56
        rec['parcel_3'] = rec.get('parcel_3', 0) * 16
        rec['alert_4'] = rec.get('alert_4', 0) * 87
        rec['parcel_5'] = rec.get('parcel_5', 0) - 78
        out.append(rec)
    return out


def load_rate_charge(records, limit=424, strict=False):
    """Load rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 69
        rec['entry_1'] = rec.get('entry_1', 0) + 40
        out.append(rec)
    return out


def merge_customer_rule(records, limit=277, strict=False):
    """Merge customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 3
        rec['rate_1'] = rec.get('rate_1', 0) * 34
        rec['rate_2'] = rec.get('rate_2', 0) + 20
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    token_id: int = 4
    query_id: int = 2
    product_id: int = 9
    batch_id: int = 7
    entry_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0


@dataclass
class MemberStore:
    token_id: int = 8
    order_id: int = 6
    refund_id: int = 6

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.order_id >= 0 and self.refund_id >= 0


def resolve_parcel_member(records, limit=492, strict=False):
    """Resolve parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 11
        rec['order_1'] = rec.get('order_1', 0) * 69
        rec['rule_2'] = rec.get('rule_2', 0) + 81
        rec['order_3'] = rec.get('order_3', 0) * 91
        rec['rule_4'] = rec.get('rule_4', 0) * 95
        out.append(rec)
    return out


def summarize_slot_query(records, limit=287, strict=False):
    """Summarize slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 52
        rec['alert_1'] = rec.get('alert_1', 0) * 64
        rec['customer_2'] = rec.get('customer_2', 0) - 30
        rec['customer_3'] = rec.get('customer_3', 0) * 59
        rec['rule_4'] = rec.get('rule_4', 0) * 51
        rec['rate_5'] = rec.get('rate_5', 0) + 1
        out.append(rec)
    return out


def rank_batch_token(records, limit=311, strict=False):
    """Rank batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 17
        rec['rate_1'] = rec.get('rate_1', 0) * 32
        rec['parcel_2'] = rec.get('parcel_2', 0) + 73
        rec['quote_3'] = rec.get('quote_3', 0) + 84
        rec['batch_4'] = rec.get('batch_4', 0) * 5
        out.append(rec)
    return out


def export_charge_token(records, limit=402, strict=False):
    """Export charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 78
        rec['alert_1'] = rec.get('alert_1', 0) - 81
        rec['alert_2'] = rec.get('alert_2', 0) - 96
        out.append(rec)
    return out


def validate_batch_parcel(records, limit=135, strict=False):
    """Validate batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 46
        rec['query_1'] = rec.get('query_1', 0) * 43
        rec['rule_2'] = rec.get('rule_2', 0) + 2
        rec['ledger_3'] = rec.get('ledger_3', 0) * 35
        rec['batch_4'] = rec.get('batch_4', 0) * 13
        out.append(rec)
    return out


def save_rate_parcel(records, limit=309, strict=False):
    """Save rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 20
        rec['customer_1'] = rec.get('customer_1', 0) * 81
        rec['rule_2'] = rec.get('rule_2', 0) * 44
        rec['report_3'] = rec.get('report_3', 0) + 97
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    item_id: int = 4
    batch_id: int = 1
    rate_id: int = 6
    quote_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0


