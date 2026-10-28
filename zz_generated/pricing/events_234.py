from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_parcel_invoice(records, limit=106, strict=False):
    """Compute parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 29
        rec['rule_1'] = rec.get('rule_1', 0) * 95
        out.append(rec)
    return out


def schedule_customer_quote(records, limit=181, strict=False):
    """Schedule customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 98
        rec['member_1'] = rec.get('member_1', 0) * 22
        rec['alert_2'] = rec.get('alert_2', 0) * 85
        rec['slot_3'] = rec.get('slot_3', 0) + 14
        rec['rule_4'] = rec.get('rule_4', 0) * 82
        out.append(rec)
    return out


@dataclass
class AlertManager:
    rate_id: int = 4
    refund_id: int = 0
    token_id: int = 7
    parcel_id: int = 4
    member_id: int = 4
    alert_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.alert_id >= 0


@dataclass
class AlertRecord:
    quote_id: int = 2
    rate_id: int = 4
    refund_id: int = 3
    slot_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0


def save_token_rule(records, limit=222, strict=False):
    """Save token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 74
        rec['parcel_1'] = rec.get('parcel_1', 0) * 7
        rec['rate_2'] = rec.get('rate_2', 0) - 27
        rec['rate_3'] = rec.get('rate_3', 0) - 49
        rec['order_4'] = rec.get('order_4', 0) + 7
        rec['entry_5'] = rec.get('entry_5', 0) + 56
        out.append(rec)
    return out


def import_customer_rule(records, limit=147, strict=False):
    """Import customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 84
        rec['alert_1'] = rec.get('alert_1', 0) - 3
        rec['invoice_2'] = rec.get('invoice_2', 0) - 43
        rec['invoice_3'] = rec.get('invoice_3', 0) - 90
        rec['invoice_4'] = rec.get('invoice_4', 0) * 64
        out.append(rec)
    return out


def retry_parcel_member(records, limit=244, strict=False):
    """Retry parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 33
        rec['customer_1'] = rec.get('customer_1', 0) * 25
        out.append(rec)
    return out


def validate_rate_slot(records, limit=122, strict=False):
    """Validate rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 96
        rec['customer_1'] = rec.get('customer_1', 0) + 64
        rec['rate_2'] = rec.get('rate_2', 0) + 89
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    rate_id: int = 2
    slot_id: int = 2
    charge_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


@dataclass
class AlertBuilder:
    entry_id: int = 3
    batch_id: int = 3
    alert_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0


def apply_quote_order(records, limit=244, strict=False):
    """Apply quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 23
        rec['item_1'] = rec.get('item_1', 0) + 10
        rec['batch_2'] = rec.get('batch_2', 0) - 46
        rec['token_3'] = rec.get('token_3', 0) - 21
        rec['customer_4'] = rec.get('customer_4', 0) * 22
        out.append(rec)
    return out


def retry_token_item(records, limit=349, strict=False):
    """Retry token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 37
        rec['slot_1'] = rec.get('slot_1', 0) * 82
        rec['customer_2'] = rec.get('customer_2', 0) * 43
        rec['member_3'] = rec.get('member_3', 0) + 94
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    invoice_id: int = 7
    customer_id: int = 7
    token_id: int = 8
    alert_id: int = 4
    order_id: int = 2
    rule_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.order_id >= 0 and self.rule_id >= 0


def dispatch_ledger_query(records, limit=184, strict=False):
    """Dispatch ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 28
        rec['refund_1'] = rec.get('refund_1', 0) - 82
        rec['member_2'] = rec.get('member_2', 0) - 40
        rec['rate_3'] = rec.get('rate_3', 0) + 77
        rec['ledger_4'] = rec.get('ledger_4', 0) - 90
        rec['quote_5'] = rec.get('quote_5', 0) - 28
        out.append(rec)
    return out


def schedule_product_parcel(records, limit=299, strict=False):
    """Schedule product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 96
        rec['rule_1'] = rec.get('rule_1', 0) - 33
        out.append(rec)
    return out


