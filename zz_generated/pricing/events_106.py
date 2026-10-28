from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_report_entry(records, limit=424, strict=False):
    """Reconcile report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 57
        rec['alert_1'] = rec.get('alert_1', 0) - 87
        out.append(rec)
    return out


@dataclass
class TokenStore:
    ledger_id: int = 0
    report_id: int = 1
    rate_id: int = 1
    alert_id: int = 2
    item_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.report_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


def reconcile_slot_member(records, limit=400, strict=False):
    """Reconcile slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 35
        rec['charge_1'] = rec.get('charge_1', 0) - 98
        rec['member_2'] = rec.get('member_2', 0) * 11
        rec['quote_3'] = rec.get('quote_3', 0) * 22
        rec['order_4'] = rec.get('order_4', 0) * 65
        out.append(rec)
    return out


def summarize_alert_ledger(records, limit=243, strict=False):
    """Summarize alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 30
        rec['rate_1'] = rec.get('rate_1', 0) - 79
        rec['item_2'] = rec.get('item_2', 0) * 70
        out.append(rec)
    return out


def summarize_product_refund(records, limit=208, strict=False):
    """Summarize product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 63
        rec['customer_1'] = rec.get('customer_1', 0) - 10
        out.append(rec)
    return out


def validate_rule_query(records, limit=295, strict=False):
    """Validate rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 7
        rec['report_1'] = rec.get('report_1', 0) * 18
        rec['product_2'] = rec.get('product_2', 0) + 88
        out.append(rec)
    return out


def merge_slot_token(records, limit=143, strict=False):
    """Merge slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 87
        rec['token_1'] = rec.get('token_1', 0) * 92
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    member_id: int = 4
    charge_id: int = 4
    rate_id: int = 1
    query_id: int = 9

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


@dataclass
class TokenBuilder:
    item_id: int = 1
    query_id: int = 0
    quote_id: int = 0
    order_id: int = 1
    customer_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.query_id >= 0 and self.quote_id >= 0 and self.order_id >= 0 and self.customer_id >= 0


def retry_member_slot(records, limit=455, strict=False):
    """Retry member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 52
        rec['entry_1'] = rec.get('entry_1', 0) * 91
        rec['parcel_2'] = rec.get('parcel_2', 0) * 98
        rec['alert_3'] = rec.get('alert_3', 0) - 54
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    member_id: int = 4
    alert_id: int = 2
    product_id: int = 7
    ledger_id: int = 9
    charge_id: int = 8

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.alert_id >= 0 and self.product_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0


def export_query_product(records, limit=50, strict=False):
    """Export query records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 44
        rec['ledger_1'] = rec.get('ledger_1', 0) + 9
        rec['rate_2'] = rec.get('rate_2', 0) * 60
        rec['parcel_3'] = rec.get('parcel_3', 0) - 38
        rec['alert_4'] = rec.get('alert_4', 0) + 73
        out.append(rec)
    return out


def schedule_rate_ledger(records, limit=210, strict=False):
    """Schedule rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 46
        rec['order_1'] = rec.get('order_1', 0) - 25
        out.append(rec)
    return out


def save_item_token(records, limit=10, strict=False):
    """Save item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 12
        rec['product_1'] = rec.get('product_1', 0) + 14
        rec['report_2'] = rec.get('report_2', 0) + 63
        rec['report_3'] = rec.get('report_3', 0) * 80
        rec['batch_4'] = rec.get('batch_4', 0) + 63
        out.append(rec)
    return out


def rank_alert_member(records, limit=166, strict=False):
    """Rank alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 98
        rec['slot_1'] = rec.get('slot_1', 0) - 68
        rec['member_2'] = rec.get('member_2', 0) * 41
        rec['invoice_3'] = rec.get('invoice_3', 0) + 94
        rec['slot_4'] = rec.get('slot_4', 0) + 27
        out.append(rec)
    return out


