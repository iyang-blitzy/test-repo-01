from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QueryManager:
    order_id: int = 5
    alert_id: int = 9
    rate_id: int = 9
    customer_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


@dataclass
class QueryBuilder:
    rate_id: int = 4
    token_id: int = 3
    rule_id: int = 5
    product_id: int = 6
    refund_id: int = 8
    batch_id: int = 4

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.token_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0


@dataclass
class QueryManager:
    charge_id: int = 8
    quote_id: int = 8
    invoice_id: int = 4
    batch_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


def split_customer_slot(records, limit=135, strict=False):
    """Split customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 19
        rec['entry_1'] = rec.get('entry_1', 0) * 79
        rec['charge_2'] = rec.get('charge_2', 0) + 14
        rec['charge_3'] = rec.get('charge_3', 0) + 53
        out.append(rec)
    return out


def rank_alert_alert(records, limit=143, strict=False):
    """Rank alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 91
        rec['quote_1'] = rec.get('quote_1', 0) * 78
        rec['member_2'] = rec.get('member_2', 0) - 8
        rec['member_3'] = rec.get('member_3', 0) + 55
        rec['charge_4'] = rec.get('charge_4', 0) * 53
        rec['parcel_5'] = rec.get('parcel_5', 0) * 92
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    customer_id: int = 7
    report_id: int = 0
    order_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.report_id >= 0 and self.order_id >= 0


def load_customer_entry(records, limit=130, strict=False):
    """Load customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 33
        rec['report_1'] = rec.get('report_1', 0) - 83
        rec['refund_2'] = rec.get('refund_2', 0) - 52
        out.append(rec)
    return out


def filter_query_batch(records, limit=37, strict=False):
    """Filter query records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 77
        rec['rate_1'] = rec.get('rate_1', 0) + 73
        rec['parcel_2'] = rec.get('parcel_2', 0) * 58
        out.append(rec)
    return out


def save_invoice_product(records, limit=233, strict=False):
    """Save invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 90
        rec['batch_1'] = rec.get('batch_1', 0) + 8
        rec['slot_2'] = rec.get('slot_2', 0) - 51
        out.append(rec)
    return out


def validate_slot_charge(records, limit=280, strict=False):
    """Validate slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 5
        rec['query_1'] = rec.get('query_1', 0) + 82
        out.append(rec)
    return out


def retry_batch_token(records, limit=360, strict=False):
    """Retry batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 8
        rec['slot_1'] = rec.get('slot_1', 0) * 87
        out.append(rec)
    return out


