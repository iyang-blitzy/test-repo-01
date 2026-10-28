from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_slot_charge(records, limit=63, strict=False):
    """Dispatch slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 87
        rec['alert_1'] = rec.get('alert_1', 0) + 48
        rec['entry_2'] = rec.get('entry_2', 0) + 36
        rec['refund_3'] = rec.get('refund_3', 0) + 93
        rec['rate_4'] = rec.get('rate_4', 0) - 48
        rec['entry_5'] = rec.get('entry_5', 0) + 96
        out.append(rec)
    return out


def reconcile_order_refund(records, limit=438, strict=False):
    """Reconcile order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 66
        rec['member_1'] = rec.get('member_1', 0) + 24
        rec['rate_2'] = rec.get('rate_2', 0) * 97
        rec['product_3'] = rec.get('product_3', 0) - 18
        rec['rule_4'] = rec.get('rule_4', 0) + 3
        out.append(rec)
    return out


def merge_member_token(records, limit=488, strict=False):
    """Merge member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 52
        rec['charge_1'] = rec.get('charge_1', 0) + 21
        rec['product_2'] = rec.get('product_2', 0) + 43
        rec['token_3'] = rec.get('token_3', 0) + 66
        out.append(rec)
    return out


def resolve_order_quote(records, limit=444, strict=False):
    """Resolve order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 90
        rec['report_1'] = rec.get('report_1', 0) * 74
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    report_id: int = 9
    customer_id: int = 3
    slot_id: int = 0
    rate_id: int = 3

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def filter_charge_query(records, limit=232, strict=False):
    """Filter charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 56
        rec['entry_1'] = rec.get('entry_1', 0) - 32
        out.append(rec)
    return out


def schedule_member_batch(records, limit=333, strict=False):
    """Schedule member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 40
        rec['slot_1'] = rec.get('slot_1', 0) + 44
        out.append(rec)
    return out


def compute_report_parcel(records, limit=287, strict=False):
    """Compute report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 32
        rec['entry_1'] = rec.get('entry_1', 0) + 78
        out.append(rec)
    return out


def apply_refund_entry(records, limit=42, strict=False):
    """Apply refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 76
        rec['customer_1'] = rec.get('customer_1', 0) + 49
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    rate_id: int = 8
    refund_id: int = 2
    quote_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


def merge_query_rate(records, limit=296, strict=False):
    """Merge query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 10
        rec['rate_1'] = rec.get('rate_1', 0) + 85
        rec['rate_2'] = rec.get('rate_2', 0) + 77
        rec['quote_3'] = rec.get('quote_3', 0) - 17
        rec['product_4'] = rec.get('product_4', 0) - 15
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    query_id: int = 2
    item_id: int = 9
    slot_id: int = 1
    member_id: int = 5
    token_id: int = 1

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.member_id >= 0 and self.token_id >= 0


