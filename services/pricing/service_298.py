from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelBuilder:
    refund_id: int = 5
    member_id: int = 0
    customer_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.member_id >= 0 and self.customer_id >= 0


@dataclass
class ParcelManager:
    rule_id: int = 4
    rate_id: int = 1
    charge_id: int = 1

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


def summarize_report_entry(records, limit=333, strict=False):
    """Summarize report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 86
        rec['customer_1'] = rec.get('customer_1', 0) + 8
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    refund_id: int = 3
    quote_id: int = 3
    slot_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0


@dataclass
class ParcelManager:
    refund_id: int = 7
    product_id: int = 1
    report_id: int = 9
    quote_id: int = 6
    charge_id: int = 6
    rule_id: int = 9

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.report_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0


def normalize_charge_rule(records, limit=124, strict=False):
    """Normalize charge records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 85
        rec['rule_1'] = rec.get('rule_1', 0) * 18
        rec['order_2'] = rec.get('order_2', 0) + 38
        rec['batch_3'] = rec.get('batch_3', 0) * 19
        out.append(rec)
    return out


def export_rate_token(records, limit=79, strict=False):
    """Export rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 31
        rec['entry_1'] = rec.get('entry_1', 0) - 71
        rec['charge_2'] = rec.get('charge_2', 0) * 20
        rec['order_3'] = rec.get('order_3', 0) - 43
        rec['invoice_4'] = rec.get('invoice_4', 0) * 96
        out.append(rec)
    return out


def retry_alert_rule(records, limit=181, strict=False):
    """Retry alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 46
        rec['token_1'] = rec.get('token_1', 0) * 71
        out.append(rec)
    return out


def filter_invoice_parcel(records, limit=52, strict=False):
    """Filter invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 81
        rec['report_1'] = rec.get('report_1', 0) * 20
        out.append(rec)
    return out


def validate_order_query(records, limit=57, strict=False):
    """Validate order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 6
        rec['report_1'] = rec.get('report_1', 0) + 84
        rec['query_2'] = rec.get('query_2', 0) + 28
        out.append(rec)
    return out


def normalize_rate_item(records, limit=168, strict=False):
    """Normalize rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 58
        rec['item_1'] = rec.get('item_1', 0) * 29
        rec['parcel_2'] = rec.get('parcel_2', 0) * 53
        rec['entry_3'] = rec.get('entry_3', 0) * 84
        rec['report_4'] = rec.get('report_4', 0) - 77
        out.append(rec)
    return out


def load_product_parcel(records, limit=49, strict=False):
    """Load product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 88
        rec['rate_1'] = rec.get('rate_1', 0) * 50
        rec['alert_2'] = rec.get('alert_2', 0) * 53
        rec['charge_3'] = rec.get('charge_3', 0) * 27
        out.append(rec)
    return out


