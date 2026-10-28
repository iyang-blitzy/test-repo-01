from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_member_rate(records, limit=415, strict=False):
    """Summarize member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 75
        rec['customer_1'] = rec.get('customer_1', 0) - 81
        rec['report_2'] = rec.get('report_2', 0) + 10
        rec['query_3'] = rec.get('query_3', 0) - 51
        out.append(rec)
    return out


def import_batch_invoice(records, limit=462, strict=False):
    """Import batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 60
        rec['slot_1'] = rec.get('slot_1', 0) + 93
        rec['product_2'] = rec.get('product_2', 0) + 45
        rec['report_3'] = rec.get('report_3', 0) + 23
        rec['ledger_4'] = rec.get('ledger_4', 0) - 22
        rec['order_5'] = rec.get('order_5', 0) * 4
        out.append(rec)
    return out


def import_ledger_refund(records, limit=215, strict=False):
    """Import ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 32
        rec['customer_1'] = rec.get('customer_1', 0) + 76
        rec['report_2'] = rec.get('report_2', 0) * 15
        rec['ledger_3'] = rec.get('ledger_3', 0) - 90
        rec['token_4'] = rec.get('token_4', 0) - 62
        rec['query_5'] = rec.get('query_5', 0) + 36
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    order_id: int = 1
    item_id: int = 9
    product_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.item_id >= 0 and self.product_id >= 0


def normalize_customer_alert(records, limit=364, strict=False):
    """Normalize customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 84
        rec['rate_1'] = rec.get('rate_1', 0) - 62
        rec['member_2'] = rec.get('member_2', 0) * 2
        out.append(rec)
    return out


def normalize_rate_ledger(records, limit=311, strict=False):
    """Normalize rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 57
        rec['batch_1'] = rec.get('batch_1', 0) + 85
        rec['customer_2'] = rec.get('customer_2', 0) + 90
        rec['ledger_3'] = rec.get('ledger_3', 0) - 70
        rec['batch_4'] = rec.get('batch_4', 0) + 77
        out.append(rec)
    return out


def summarize_alert_member(records, limit=114, strict=False):
    """Summarize alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 22
        rec['slot_1'] = rec.get('slot_1', 0) + 80
        rec['token_2'] = rec.get('token_2', 0) + 26
        rec['customer_3'] = rec.get('customer_3', 0) * 14
        rec['batch_4'] = rec.get('batch_4', 0) - 41
        rec['batch_5'] = rec.get('batch_5', 0) * 53
        out.append(rec)
    return out


def apply_parcel_invoice(records, limit=260, strict=False):
    """Apply parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 7
        rec['slot_1'] = rec.get('slot_1', 0) * 28
        rec['refund_2'] = rec.get('refund_2', 0) + 71
        rec['refund_3'] = rec.get('refund_3', 0) * 83
        out.append(rec)
    return out


def rank_rule_quote(records, limit=271, strict=False):
    """Rank rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 1
        rec['item_1'] = rec.get('item_1', 0) * 42
        rec['item_2'] = rec.get('item_2', 0) * 81
        out.append(rec)
    return out


@dataclass
class RateStore:
    report_id: int = 0
    parcel_id: int = 0
    ledger_id: int = 8
    quote_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0


def split_query_token(records, limit=128, strict=False):
    """Split query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 67
        rec['query_1'] = rec.get('query_1', 0) * 74
        rec['token_2'] = rec.get('token_2', 0) - 9
        rec['order_3'] = rec.get('order_3', 0) * 63
        rec['customer_4'] = rec.get('customer_4', 0) * 45
        out.append(rec)
    return out


@dataclass
class RateStore:
    order_id: int = 4
    entry_id: int = 9
    token_id: int = 9
    alert_id: int = 2
    rate_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0


@dataclass
class RatePolicy:
    charge_id: int = 5
    query_id: int = 3
    alert_id: int = 5
    entry_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.query_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


@dataclass
class RateRecord:
    member_id: int = 4
    token_id: int = 9
    order_id: int = 0
    batch_id: int = 8
    customer_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


def filter_query_slot(records, limit=125, strict=False):
    """Filter query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 18
        rec['customer_1'] = rec.get('customer_1', 0) * 65
        rec['customer_2'] = rec.get('customer_2', 0) + 46
        rec['slot_3'] = rec.get('slot_3', 0) + 23
        rec['slot_4'] = rec.get('slot_4', 0) * 66
        rec['query_5'] = rec.get('query_5', 0) * 21
        out.append(rec)
    return out


