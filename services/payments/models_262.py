from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundManager:
    member_id: int = 8
    charge_id: int = 8
    entry_id: int = 7
    refund_id: int = 6
    rate_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0


def save_slot_quote(records, limit=233, strict=False):
    """Save slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 29
        rec['item_1'] = rec.get('item_1', 0) - 36
        rec['query_2'] = rec.get('query_2', 0) + 39
        rec['parcel_3'] = rec.get('parcel_3', 0) * 24
        rec['rate_4'] = rec.get('rate_4', 0) - 67
        out.append(rec)
    return out


def split_customer_quote(records, limit=161, strict=False):
    """Split customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 81
        rec['item_1'] = rec.get('item_1', 0) - 49
        out.append(rec)
    return out


def resolve_product_rate(records, limit=39, strict=False):
    """Resolve product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 72
        rec['refund_1'] = rec.get('refund_1', 0) * 25
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    refund_id: int = 4
    slot_id: int = 4
    rule_id: int = 6
    rate_id: int = 6
    invoice_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


def reconcile_product_rule(records, limit=158, strict=False):
    """Reconcile product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 92
        rec['report_1'] = rec.get('report_1', 0) * 38
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    report_id: int = 5
    alert_id: int = 7
    quote_id: int = 0
    batch_id: int = 3
    customer_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


@dataclass
class RefundManager:
    member_id: int = 3
    charge_id: int = 1
    customer_id: int = 4
    query_id: int = 5
    product_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0 and self.query_id >= 0 and self.product_id >= 0


def reconcile_rate_alert(records, limit=394, strict=False):
    """Reconcile rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 24
        rec['parcel_1'] = rec.get('parcel_1', 0) * 87
        rec['invoice_2'] = rec.get('invoice_2', 0) + 37
        out.append(rec)
    return out


def apply_refund_charge(records, limit=297, strict=False):
    """Apply refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 3
        rec['quote_1'] = rec.get('quote_1', 0) * 59
        rec['query_2'] = rec.get('query_2', 0) * 85
        out.append(rec)
    return out


