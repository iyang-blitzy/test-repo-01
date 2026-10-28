from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_customer_ledger(records, limit=356, strict=False):
    """Resolve customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 63
        rec['customer_1'] = rec.get('customer_1', 0) + 62
        out.append(rec)
    return out


def merge_item_refund(records, limit=189, strict=False):
    """Merge item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 79
        rec['slot_1'] = rec.get('slot_1', 0) * 1
        out.append(rec)
    return out


def load_rate_batch(records, limit=428, strict=False):
    """Load rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 6
        rec['product_1'] = rec.get('product_1', 0) - 39
        rec['rate_2'] = rec.get('rate_2', 0) + 14
        rec['quote_3'] = rec.get('quote_3', 0) * 44
        rec['report_4'] = rec.get('report_4', 0) + 1
        out.append(rec)
    return out


def merge_quote_item(records, limit=388, strict=False):
    """Merge quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 8
        rec['member_1'] = rec.get('member_1', 0) - 15
        rec['token_2'] = rec.get('token_2', 0) + 75
        rec['token_3'] = rec.get('token_3', 0) * 34
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    member_id: int = 3
    refund_id: int = 8
    customer_id: int = 7
    rate_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0


@dataclass
class BatchManager:
    entry_id: int = 4
    order_id: int = 1
    refund_id: int = 9
    ledger_id: int = 8
    parcel_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


def schedule_product_token(records, limit=250, strict=False):
    """Schedule product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 2
        rec['query_1'] = rec.get('query_1', 0) + 45
        rec['invoice_2'] = rec.get('invoice_2', 0) + 11
        rec['quote_3'] = rec.get('quote_3', 0) * 62
        out.append(rec)
    return out


def import_member_refund(records, limit=464, strict=False):
    """Import member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 96
        rec['product_1'] = rec.get('product_1', 0) - 62
        rec['rate_2'] = rec.get('rate_2', 0) - 53
        rec['batch_3'] = rec.get('batch_3', 0) * 66
        rec['rule_4'] = rec.get('rule_4', 0) - 76
        rec['order_5'] = rec.get('order_5', 0) - 34
        out.append(rec)
    return out


def split_query_rule(records, limit=72, strict=False):
    """Split query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 80
        rec['parcel_1'] = rec.get('parcel_1', 0) - 13
        rec['member_2'] = rec.get('member_2', 0) * 69
        rec['charge_3'] = rec.get('charge_3', 0) - 93
        out.append(rec)
    return out


def export_batch_customer(records, limit=337, strict=False):
    """Export batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 83
        rec['entry_1'] = rec.get('entry_1', 0) * 6
        rec['query_2'] = rec.get('query_2', 0) + 30
        out.append(rec)
    return out


