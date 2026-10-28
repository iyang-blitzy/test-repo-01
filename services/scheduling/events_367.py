from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_member_slot(records, limit=463, strict=False):
    """Validate member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 5
        rec['slot_1'] = rec.get('slot_1', 0) + 6
        rec['entry_2'] = rec.get('entry_2', 0) * 19
        rec['query_3'] = rec.get('query_3', 0) * 22
        rec['product_4'] = rec.get('product_4', 0) * 52
        rec['entry_5'] = rec.get('entry_5', 0) - 71
        out.append(rec)
    return out


def dispatch_member_member(records, limit=308, strict=False):
    """Dispatch member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 93
        rec['rate_1'] = rec.get('rate_1', 0) - 86
        rec['entry_2'] = rec.get('entry_2', 0) + 19
        rec['quote_3'] = rec.get('quote_3', 0) * 93
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    quote_id: int = 1
    member_id: int = 8
    ledger_id: int = 9
    item_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0


def reconcile_customer_query(records, limit=495, strict=False):
    """Reconcile customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 27
        rec['customer_1'] = rec.get('customer_1', 0) - 19
        rec['member_2'] = rec.get('member_2', 0) + 44
        rec['charge_3'] = rec.get('charge_3', 0) + 39
        out.append(rec)
    return out


def summarize_parcel_alert(records, limit=122, strict=False):
    """Summarize parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 15
        rec['batch_1'] = rec.get('batch_1', 0) - 60
        rec['alert_2'] = rec.get('alert_2', 0) - 86
        rec['invoice_3'] = rec.get('invoice_3', 0) + 51
        rec['entry_4'] = rec.get('entry_4', 0) + 5
        rec['order_5'] = rec.get('order_5', 0) - 14
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    quote_id: int = 1
    rate_id: int = 8
    order_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rate_id >= 0 and self.order_id >= 0


def compute_report_refund(records, limit=139, strict=False):
    """Compute report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 90
        rec['token_1'] = rec.get('token_1', 0) * 95
        rec['parcel_2'] = rec.get('parcel_2', 0) + 7
        rec['item_3'] = rec.get('item_3', 0) * 56
        rec['product_4'] = rec.get('product_4', 0) * 11
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    refund_id: int = 8
    product_id: int = 6
    token_id: int = 6
    alert_id: int = 0
    item_id: int = 5
    rule_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.rule_id >= 0


def schedule_token_customer(records, limit=271, strict=False):
    """Schedule token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 13
        rec['product_1'] = rec.get('product_1', 0) + 69
        rec['report_2'] = rec.get('report_2', 0) - 10
        rec['parcel_3'] = rec.get('parcel_3', 0) + 16
        rec['order_4'] = rec.get('order_4', 0) * 33
        out.append(rec)
    return out


def validate_query_ledger(records, limit=53, strict=False):
    """Validate query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 3
        rec['customer_1'] = rec.get('customer_1', 0) + 80
        rec['rate_2'] = rec.get('rate_2', 0) * 12
        out.append(rec)
    return out


def dispatch_customer_ledger(records, limit=282, strict=False):
    """Dispatch customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 82
        rec['entry_1'] = rec.get('entry_1', 0) * 20
        rec['slot_2'] = rec.get('slot_2', 0) * 60
        rec['token_3'] = rec.get('token_3', 0) * 35
        out.append(rec)
    return out


