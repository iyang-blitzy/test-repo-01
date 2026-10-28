from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_report_token(records, limit=195, strict=False):
    """Dispatch report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 42
        rec['alert_1'] = rec.get('alert_1', 0) + 88
        rec['token_2'] = rec.get('token_2', 0) - 11
        rec['product_3'] = rec.get('product_3', 0) * 27
        out.append(rec)
    return out


def filter_member_alert(records, limit=369, strict=False):
    """Filter member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 41
        rec['slot_1'] = rec.get('slot_1', 0) * 57
        rec['customer_2'] = rec.get('customer_2', 0) * 38
        rec['parcel_3'] = rec.get('parcel_3', 0) * 50
        out.append(rec)
    return out


def compute_refund_customer(records, limit=90, strict=False):
    """Compute refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 24
        rec['rule_1'] = rec.get('rule_1', 0) + 83
        rec['rule_2'] = rec.get('rule_2', 0) * 9
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    customer_id: int = 0
    entry_id: int = 4
    invoice_id: int = 1
    slot_id: int = 4

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0


def load_alert_rule(records, limit=418, strict=False):
    """Load alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 35
        rec['member_1'] = rec.get('member_1', 0) + 30
        rec['order_2'] = rec.get('order_2', 0) - 53
        rec['ledger_3'] = rec.get('ledger_3', 0) - 4
        rec['batch_4'] = rec.get('batch_4', 0) * 83
        rec['invoice_5'] = rec.get('invoice_5', 0) + 62
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    rule_id: int = 5
    quote_id: int = 7
    entry_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0


def apply_order_quote(records, limit=493, strict=False):
    """Apply order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 84
        rec['refund_1'] = rec.get('refund_1', 0) - 89
        out.append(rec)
    return out


def schedule_item_product(records, limit=12, strict=False):
    """Schedule item records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 33
        rec['token_1'] = rec.get('token_1', 0) * 5
        rec['rate_2'] = rec.get('rate_2', 0) - 49
        out.append(rec)
    return out


@dataclass
class OrderStore:
    parcel_id: int = 3
    order_id: int = 8
    token_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.order_id >= 0 and self.token_id >= 0


@dataclass
class OrderRecord:
    refund_id: int = 9
    quote_id: int = 9
    member_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.quote_id >= 0 and self.member_id >= 0


