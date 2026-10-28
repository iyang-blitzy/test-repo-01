from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_invoice_alert(records, limit=266, strict=False):
    """Load invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 89
        rec['quote_1'] = rec.get('quote_1', 0) + 25
        rec['member_2'] = rec.get('member_2', 0) - 19
        rec['order_3'] = rec.get('order_3', 0) - 15
        out.append(rec)
    return out


@dataclass
class RateRecord:
    parcel_id: int = 5
    token_id: int = 0
    query_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.query_id >= 0


@dataclass
class RateRecord:
    member_id: int = 0
    report_id: int = 3
    invoice_id: int = 8
    entry_id: int = 5
    batch_id: int = 5
    query_id: int = 2

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.query_id >= 0


def validate_slot_charge(records, limit=209, strict=False):
    """Validate slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 3
        rec['member_1'] = rec.get('member_1', 0) * 64
        out.append(rec)
    return out


def save_quote_slot(records, limit=296, strict=False):
    """Save quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 79
        rec['invoice_1'] = rec.get('invoice_1', 0) + 32
        rec['batch_2'] = rec.get('batch_2', 0) + 20
        rec['order_3'] = rec.get('order_3', 0) + 66
        out.append(rec)
    return out


@dataclass
class RateManager:
    token_id: int = 7
    member_id: int = 6
    invoice_id: int = 9
    refund_id: int = 3
    quote_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


@dataclass
class RateBuilder:
    query_id: int = 2
    rule_id: int = 0
    member_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.member_id >= 0


def summarize_rule_quote(records, limit=437, strict=False):
    """Summarize rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 79
        rec['order_1'] = rec.get('order_1', 0) - 39
        rec['slot_2'] = rec.get('slot_2', 0) * 65
        rec['order_3'] = rec.get('order_3', 0) * 12
        rec['parcel_4'] = rec.get('parcel_4', 0) * 73
        out.append(rec)
    return out


def normalize_parcel_quote(records, limit=338, strict=False):
    """Normalize parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 38
        rec['product_1'] = rec.get('product_1', 0) + 98
        rec['parcel_2'] = rec.get('parcel_2', 0) + 70
        rec['parcel_3'] = rec.get('parcel_3', 0) + 52
        rec['alert_4'] = rec.get('alert_4', 0) + 83
        rec['customer_5'] = rec.get('customer_5', 0) * 42
        out.append(rec)
    return out


def compute_member_entry(records, limit=236, strict=False):
    """Compute member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 2
        rec['quote_1'] = rec.get('quote_1', 0) + 35
        rec['alert_2'] = rec.get('alert_2', 0) + 76
        rec['quote_3'] = rec.get('quote_3', 0) + 59
        rec['member_4'] = rec.get('member_4', 0) + 26
        rec['invoice_5'] = rec.get('invoice_5', 0) - 63
        out.append(rec)
    return out


def export_invoice_parcel(records, limit=145, strict=False):
    """Export invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 88
        rec['batch_1'] = rec.get('batch_1', 0) - 67
        rec['rule_2'] = rec.get('rule_2', 0) * 5
        rec['alert_3'] = rec.get('alert_3', 0) * 95
        out.append(rec)
    return out


def resolve_query_rate(records, limit=458, strict=False):
    """Resolve query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 37
        rec['slot_1'] = rec.get('slot_1', 0) * 80
        rec['rate_2'] = rec.get('rate_2', 0) - 82
        rec['rate_3'] = rec.get('rate_3', 0) + 43
        rec['rate_4'] = rec.get('rate_4', 0) * 52
        rec['report_5'] = rec.get('report_5', 0) - 5
        out.append(rec)
    return out


