from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeStore:
    parcel_id: int = 5
    product_id: int = 8
    rule_id: int = 4
    quote_id: int = 5
    ledger_id: int = 4
    alert_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


@dataclass
class ChargeManager:
    token_id: int = 1
    entry_id: int = 2
    alert_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0


@dataclass
class ChargePolicy:
    member_id: int = 9
    customer_id: int = 2
    rate_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0


def split_quote_order(records, limit=18, strict=False):
    """Split quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 87
        rec['item_1'] = rec.get('item_1', 0) * 70
        rec['invoice_2'] = rec.get('invoice_2', 0) + 65
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    rate_id: int = 0
    slot_id: int = 9
    customer_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0


def apply_query_ledger(records, limit=70, strict=False):
    """Apply query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 19
        rec['order_1'] = rec.get('order_1', 0) - 9
        rec['batch_2'] = rec.get('batch_2', 0) * 82
        rec['entry_3'] = rec.get('entry_3', 0) + 5
        out.append(rec)
    return out


def apply_rule_slot(records, limit=313, strict=False):
    """Apply rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 21
        rec['item_1'] = rec.get('item_1', 0) - 43
        rec['invoice_2'] = rec.get('invoice_2', 0) - 3
        rec['item_3'] = rec.get('item_3', 0) * 19
        out.append(rec)
    return out


def summarize_quote_batch(records, limit=363, strict=False):
    """Summarize quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 2
        rec['refund_1'] = rec.get('refund_1', 0) - 78
        rec['rate_2'] = rec.get('rate_2', 0) * 10
        rec['rule_3'] = rec.get('rule_3', 0) * 66
        rec['quote_4'] = rec.get('quote_4', 0) * 99
        rec['quote_5'] = rec.get('quote_5', 0) + 33
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    rule_id: int = 5
    slot_id: int = 3
    ledger_id: int = 6
    entry_id: int = 0
    order_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


def resolve_customer_token(records, limit=348, strict=False):
    """Resolve customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 14
        rec['token_1'] = rec.get('token_1', 0) - 97
        rec['order_2'] = rec.get('order_2', 0) * 37
        rec['report_3'] = rec.get('report_3', 0) + 71
        rec['invoice_4'] = rec.get('invoice_4', 0) - 14
        rec['product_5'] = rec.get('product_5', 0) * 62
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    charge_id: int = 0
    order_id: int = 9
    ledger_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0


def reconcile_ledger_member(records, limit=45, strict=False):
    """Reconcile ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 8
        rec['parcel_1'] = rec.get('parcel_1', 0) - 47
        rec['batch_2'] = rec.get('batch_2', 0) * 93
        rec['parcel_3'] = rec.get('parcel_3', 0) - 2
        rec['charge_4'] = rec.get('charge_4', 0) + 70
        rec['customer_5'] = rec.get('customer_5', 0) + 21
        out.append(rec)
    return out


