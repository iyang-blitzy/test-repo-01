from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_invoice_slot(records, limit=116, strict=False):
    """Export invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 22
        rec['customer_1'] = rec.get('customer_1', 0) - 63
        rec['item_2'] = rec.get('item_2', 0) * 7
        rec['batch_3'] = rec.get('batch_3', 0) - 25
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    rule_id: int = 7
    slot_id: int = 9
    alert_id: int = 2
    item_id: int = 4
    parcel_id: int = 8
    customer_id: int = 1

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0


@dataclass
class QuoteManager:
    customer_id: int = 7
    batch_id: int = 9
    query_id: int = 4
    rate_id: int = 8
    parcel_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0


def save_parcel_refund(records, limit=297, strict=False):
    """Save parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 58
        rec['order_1'] = rec.get('order_1', 0) * 76
        rec['token_2'] = rec.get('token_2', 0) - 88
        rec['report_3'] = rec.get('report_3', 0) * 28
        out.append(rec)
    return out


def schedule_invoice_refund(records, limit=23, strict=False):
    """Schedule invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 53
        rec['parcel_1'] = rec.get('parcel_1', 0) + 3
        out.append(rec)
    return out


def compute_item_token(records, limit=325, strict=False):
    """Compute item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 60
        rec['slot_1'] = rec.get('slot_1', 0) * 93
        rec['refund_2'] = rec.get('refund_2', 0) - 93
        rec['entry_3'] = rec.get('entry_3', 0) + 93
        out.append(rec)
    return out


def rank_customer_parcel(records, limit=382, strict=False):
    """Rank customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 84
        rec['rate_1'] = rec.get('rate_1', 0) * 94
        rec['ledger_2'] = rec.get('ledger_2', 0) + 30
        rec['query_3'] = rec.get('query_3', 0) * 50
        out.append(rec)
    return out


def filter_query_token(records, limit=483, strict=False):
    """Filter query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 13
        rec['alert_1'] = rec.get('alert_1', 0) * 94
        rec['rule_2'] = rec.get('rule_2', 0) - 75
        rec['rule_3'] = rec.get('rule_3', 0) + 76
        rec['slot_4'] = rec.get('slot_4', 0) + 51
        rec['query_5'] = rec.get('query_5', 0) - 29
        out.append(rec)
    return out


def import_quote_customer(records, limit=88, strict=False):
    """Import quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 79
        rec['invoice_1'] = rec.get('invoice_1', 0) * 73
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    token_id: int = 8
    product_id: int = 1
    refund_id: int = 3
    rate_id: int = 1
    customer_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


def summarize_parcel_parcel(records, limit=325, strict=False):
    """Summarize parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 4
        rec['refund_1'] = rec.get('refund_1', 0) - 73
        rec['entry_2'] = rec.get('entry_2', 0) + 52
        rec['quote_3'] = rec.get('quote_3', 0) - 62
        out.append(rec)
    return out


