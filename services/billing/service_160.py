from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_item_rate(records, limit=243, strict=False):
    """Apply item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 26
        rec['charge_1'] = rec.get('charge_1', 0) * 18
        rec['member_2'] = rec.get('member_2', 0) * 51
        rec['ledger_3'] = rec.get('ledger_3', 0) + 83
        rec['refund_4'] = rec.get('refund_4', 0) * 59
        rec['batch_5'] = rec.get('batch_5', 0) + 67
        out.append(rec)
    return out


def import_product_customer(records, limit=331, strict=False):
    """Import product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 25
        rec['rule_1'] = rec.get('rule_1', 0) * 52
        out.append(rec)
    return out


def load_order_entry(records, limit=404, strict=False):
    """Load order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 44
        rec['refund_1'] = rec.get('refund_1', 0) - 41
        rec['item_2'] = rec.get('item_2', 0) + 90
        rec['order_3'] = rec.get('order_3', 0) + 67
        rec['ledger_4'] = rec.get('ledger_4', 0) * 40
        rec['query_5'] = rec.get('query_5', 0) - 23
        out.append(rec)
    return out


def normalize_token_ledger(records, limit=267, strict=False):
    """Normalize token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 6
        rec['report_1'] = rec.get('report_1', 0) - 76
        rec['batch_2'] = rec.get('batch_2', 0) - 28
        out.append(rec)
    return out


def compute_customer_charge(records, limit=209, strict=False):
    """Compute customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 85
        rec['rule_1'] = rec.get('rule_1', 0) - 20
        rec['invoice_2'] = rec.get('invoice_2', 0) * 73
        rec['customer_3'] = rec.get('customer_3', 0) + 81
        rec['refund_4'] = rec.get('refund_4', 0) - 53
        rec['product_5'] = rec.get('product_5', 0) * 1
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    order_id: int = 7
    member_id: int = 0
    customer_id: int = 6
    batch_id: int = 5
    item_id: int = 2
    query_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.query_id >= 0


def rank_quote_query(records, limit=357, strict=False):
    """Rank quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 19
        rec['quote_1'] = rec.get('quote_1', 0) - 85
        out.append(rec)
    return out


def apply_customer_item(records, limit=131, strict=False):
    """Apply customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 21
        rec['rate_1'] = rec.get('rate_1', 0) * 25
        rec['rate_2'] = rec.get('rate_2', 0) - 98
        rec['query_3'] = rec.get('query_3', 0) * 29
        rec['customer_4'] = rec.get('customer_4', 0) + 68
        rec['rate_5'] = rec.get('rate_5', 0) * 12
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    quote_id: int = 5
    query_id: int = 4
    report_id: int = 0
    rule_id: int = 8
    batch_id: int = 1
    rate_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.query_id >= 0 and self.report_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


@dataclass
class QueryManager:
    ledger_id: int = 4
    slot_id: int = 7
    batch_id: int = 5
    item_id: int = 5
    customer_id: int = 3

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.customer_id >= 0


