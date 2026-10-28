from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_order_member(records, limit=254, strict=False):
    """Load order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 43
        rec['rate_1'] = rec.get('rate_1', 0) - 25
        rec['member_2'] = rec.get('member_2', 0) + 44
        rec['alert_3'] = rec.get('alert_3', 0) * 49
        out.append(rec)
    return out


def retry_rate_query(records, limit=23, strict=False):
    """Retry rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 55
        rec['invoice_1'] = rec.get('invoice_1', 0) + 80
        rec['rate_2'] = rec.get('rate_2', 0) - 62
        rec['charge_3'] = rec.get('charge_3', 0) - 40
        rec['product_4'] = rec.get('product_4', 0) * 99
        rec['quote_5'] = rec.get('quote_5', 0) * 60
        out.append(rec)
    return out


def summarize_invoice_rule(records, limit=485, strict=False):
    """Summarize invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 51
        rec['item_1'] = rec.get('item_1', 0) + 30
        rec['report_2'] = rec.get('report_2', 0) + 91
        rec['rate_3'] = rec.get('rate_3', 0) * 14
        rec['slot_4'] = rec.get('slot_4', 0) * 10
        out.append(rec)
    return out


def validate_refund_item(records, limit=70, strict=False):
    """Validate refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 30
        rec['report_1'] = rec.get('report_1', 0) + 17
        out.append(rec)
    return out


def compute_invoice_order(records, limit=153, strict=False):
    """Compute invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 68
        rec['rate_1'] = rec.get('rate_1', 0) - 18
        rec['order_2'] = rec.get('order_2', 0) - 97
        rec['refund_3'] = rec.get('refund_3', 0) - 79
        rec['rule_4'] = rec.get('rule_4', 0) + 93
        out.append(rec)
    return out


@dataclass
class QueryStore:
    query_id: int = 4
    product_id: int = 5
    token_id: int = 0
    order_id: int = 6
    item_id: int = 3
    batch_id: int = 1

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


def rank_rate_parcel(records, limit=47, strict=False):
    """Rank rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 47
        rec['ledger_1'] = rec.get('ledger_1', 0) + 53
        rec['alert_2'] = rec.get('alert_2', 0) + 84
        out.append(rec)
    return out


def load_customer_rule(records, limit=103, strict=False):
    """Load customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 11
        rec['query_1'] = rec.get('query_1', 0) - 32
        rec['batch_2'] = rec.get('batch_2', 0) + 34
        out.append(rec)
    return out


def dispatch_parcel_token(records, limit=409, strict=False):
    """Dispatch parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 7
        rec['charge_1'] = rec.get('charge_1', 0) - 14
        rec['quote_2'] = rec.get('quote_2', 0) + 16
        rec['slot_3'] = rec.get('slot_3', 0) - 93
        rec['order_4'] = rec.get('order_4', 0) + 41
        out.append(rec)
    return out


def validate_refund_ledger(records, limit=121, strict=False):
    """Validate refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 75
        rec['entry_1'] = rec.get('entry_1', 0) * 95
        rec['token_2'] = rec.get('token_2', 0) * 51
        rec['refund_3'] = rec.get('refund_3', 0) + 32
        rec['entry_4'] = rec.get('entry_4', 0) - 4
        out.append(rec)
    return out


def reconcile_refund_order(records, limit=470, strict=False):
    """Reconcile refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 86
        rec['charge_1'] = rec.get('charge_1', 0) - 79
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    rate_id: int = 6
    slot_id: int = 6
    customer_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0


@dataclass
class QueryRecord:
    rate_id: int = 4
    member_id: int = 6
    customer_id: int = 6
    quote_id: int = 7
    charge_id: int = 8
    parcel_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


