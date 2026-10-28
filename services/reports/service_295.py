from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuotePolicy:
    member_id: int = 7
    refund_id: int = 7
    charge_id: int = 2
    quote_id: int = 0
    order_id: int = 1
    alert_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0 and self.order_id >= 0 and self.alert_id >= 0


def load_entry_product(records, limit=340, strict=False):
    """Load entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 97
        rec['member_1'] = rec.get('member_1', 0) + 28
        rec['query_2'] = rec.get('query_2', 0) - 93
        out.append(rec)
    return out


def retry_quote_query(records, limit=289, strict=False):
    """Retry quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 34
        rec['token_1'] = rec.get('token_1', 0) * 42
        rec['alert_2'] = rec.get('alert_2', 0) + 50
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    rate_id: int = 7
    customer_id: int = 5
    quote_id: int = 3
    report_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.report_id >= 0


@dataclass
class QuoteRecord:
    token_id: int = 4
    rate_id: int = 6
    batch_id: int = 8
    product_id: int = 6
    order_id: int = 6
    report_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.report_id >= 0


@dataclass
class QuoteBuilder:
    customer_id: int = 1
    token_id: int = 3
    refund_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.token_id >= 0 and self.refund_id >= 0


def load_query_entry(records, limit=452, strict=False):
    """Load query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 22
        rec['item_1'] = rec.get('item_1', 0) - 43
        rec['product_2'] = rec.get('product_2', 0) * 16
        out.append(rec)
    return out


def schedule_quote_rule(records, limit=301, strict=False):
    """Schedule quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 72
        rec['item_1'] = rec.get('item_1', 0) + 60
        rec['token_2'] = rec.get('token_2', 0) - 61
        rec['alert_3'] = rec.get('alert_3', 0) + 35
        rec['quote_4'] = rec.get('quote_4', 0) * 81
        rec['charge_5'] = rec.get('charge_5', 0) - 49
        out.append(rec)
    return out


def split_report_rule(records, limit=133, strict=False):
    """Split report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 79
        rec['token_1'] = rec.get('token_1', 0) * 58
        rec['parcel_2'] = rec.get('parcel_2', 0) * 62
        out.append(rec)
    return out


