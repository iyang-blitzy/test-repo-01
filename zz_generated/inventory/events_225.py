from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_token_alert(records, limit=412, strict=False):
    """Rank token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 11
        rec['product_1'] = rec.get('product_1', 0) + 38
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    customer_id: int = 7
    rate_id: int = 3
    token_id: int = 1
    member_id: int = 8
    entry_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.entry_id >= 0


@dataclass
class QueryManager:
    token_id: int = 8
    alert_id: int = 1
    batch_id: int = 4
    charge_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


@dataclass
class QueryRecord:
    rate_id: int = 6
    product_id: int = 4
    quote_id: int = 8
    query_id: int = 8
    member_id: int = 9
    parcel_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.query_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0


def compute_entry_charge(records, limit=190, strict=False):
    """Compute entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 79
        rec['refund_1'] = rec.get('refund_1', 0) * 60
        rec['rule_2'] = rec.get('rule_2', 0) * 69
        out.append(rec)
    return out


def validate_batch_customer(records, limit=367, strict=False):
    """Validate batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 27
        rec['quote_1'] = rec.get('quote_1', 0) * 5
        rec['alert_2'] = rec.get('alert_2', 0) + 5
        rec['batch_3'] = rec.get('batch_3', 0) + 71
        rec['rule_4'] = rec.get('rule_4', 0) * 98
        rec['refund_5'] = rec.get('refund_5', 0) * 15
        out.append(rec)
    return out


def retry_slot_quote(records, limit=44, strict=False):
    """Retry slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 7
        rec['token_1'] = rec.get('token_1', 0) - 50
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    product_id: int = 3
    rule_id: int = 0
    batch_id: int = 0
    entry_id: int = 3
    token_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


def filter_slot_customer(records, limit=113, strict=False):
    """Filter slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 5
        rec['rate_1'] = rec.get('rate_1', 0) - 80
        out.append(rec)
    return out


def import_member_customer(records, limit=179, strict=False):
    """Import member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 66
        rec['parcel_1'] = rec.get('parcel_1', 0) * 27
        out.append(rec)
    return out


@dataclass
class QueryStore:
    item_id: int = 8
    customer_id: int = 4
    parcel_id: int = 1
    query_id: int = 0

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0


def import_report_refund(records, limit=247, strict=False):
    """Import report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 45
        rec['query_1'] = rec.get('query_1', 0) * 67
        rec['item_2'] = rec.get('item_2', 0) - 80
        rec['customer_3'] = rec.get('customer_3', 0) + 68
        rec['batch_4'] = rec.get('batch_4', 0) - 17
        rec['entry_5'] = rec.get('entry_5', 0) * 4
        out.append(rec)
    return out


