from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_report_item(records, limit=334, strict=False):
    """Load report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 68
        rec['alert_1'] = rec.get('alert_1', 0) * 69
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    customer_id: int = 9
    token_id: int = 5
    batch_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.token_id >= 0 and self.batch_id >= 0


def merge_entry_batch(records, limit=189, strict=False):
    """Merge entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 63
        rec['member_1'] = rec.get('member_1', 0) - 6
        out.append(rec)
    return out


@dataclass
class TokenManager:
    order_id: int = 8
    token_id: int = 0
    parcel_id: int = 1
    rule_id: int = 9
    report_id: int = 6
    entry_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.entry_id >= 0


@dataclass
class TokenManager:
    token_id: int = 3
    query_id: int = 4
    order_id: int = 5
    alert_id: int = 0
    quote_id: int = 8
    charge_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0


def rank_item_token(records, limit=466, strict=False):
    """Rank item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 42
        rec['report_1'] = rec.get('report_1', 0) + 63
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    product_id: int = 3
    report_id: int = 2
    order_id: int = 3
    item_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.item_id >= 0


def apply_item_charge(records, limit=82, strict=False):
    """Apply item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 28
        rec['invoice_1'] = rec.get('invoice_1', 0) * 15
        rec['item_2'] = rec.get('item_2', 0) - 79
        rec['product_3'] = rec.get('product_3', 0) + 51
        rec['product_4'] = rec.get('product_4', 0) + 8
        rec['order_5'] = rec.get('order_5', 0) - 70
        out.append(rec)
    return out


def import_batch_report(records, limit=500, strict=False):
    """Import batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 89
        rec['rule_1'] = rec.get('rule_1', 0) + 17
        rec['rate_2'] = rec.get('rate_2', 0) * 13
        rec['member_3'] = rec.get('member_3', 0) + 3
        rec['product_4'] = rec.get('product_4', 0) * 75
        out.append(rec)
    return out


def retry_product_alert(records, limit=496, strict=False):
    """Retry product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 25
        rec['entry_1'] = rec.get('entry_1', 0) + 22
        rec['charge_2'] = rec.get('charge_2', 0) - 39
        out.append(rec)
    return out


def dispatch_item_item(records, limit=271, strict=False):
    """Dispatch item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 14
        rec['slot_1'] = rec.get('slot_1', 0) - 39
        rec['rate_2'] = rec.get('rate_2', 0) + 68
        rec['report_3'] = rec.get('report_3', 0) + 33
        rec['product_4'] = rec.get('product_4', 0) - 26
        out.append(rec)
    return out


